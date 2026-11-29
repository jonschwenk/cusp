from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import geopandas as gpd
import numpy as np
import pandas as pd
from pyproj import Transformer
from shapely.geometry import Point, Polygon, box

from cusp.aggregate import (
    AggregationPaths,
    CUSTOM_AGGREGATED_COLUMNS,
    REQUIRED_INPUT_COLUMNS,
    build_aggregation_tables,
    lock_output_paths,
    parse_args,
    resolve_aggregation_paths,
    write_aggregation_outputs,
)
from cusp.aggregation_grid import assign_polygon_cells, load_custom_grid, validate_custom_grid
from cusp.build import sha256_file
from cusp.citations import extract_source_keys
from cusp.features.io import detect_id_column, load_sampling_table
from cusp.qc.cli import run_aggregated_validation


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "grids"
SYNTHETIC = FIXTURES / "synthetic_irregular.geojson"
MPAS = FIXTURES / "mpas_arctic_subset.geojson"
ORIGIN = Transformer.from_crs(4326, 3338, always_xy=True).transform(-147, 65)


def observation_table(
    coordinates: list[tuple[float, float]], dates: list[str] | None = None, *, local: bool = True,
) -> pd.DataFrame:
    """Build small canonical inputs from known fixture offsets or WGS84 locations."""

    if local:
        eastings, northings = zip(*[(ORIGIN[0] + x, ORIGIN[1] + y) for x, y in coordinates])
        lons, lats = Transformer.from_crs(3338, 4326, always_xy=True).transform(eastings, northings)
    else:
        lons, lats = zip(*coordinates)
    dates = dates or ["2020-07-01"] * len(coordinates)
    return pd.DataFrame([
        {
            "cusp_obs_id": f"obs_{index:03d}", "source": "A", "site_id": "site",
            "lat": lat, "lon": lon, "date": date, "pf_observed": 1,
            "thaw_depth": 40.0, "pf_depth": 40.0, "obs_limit": 120.0,
            "method": "tp", "quality_flags": "",
        }
        for index, (lon, lat, date) in enumerate(zip(lons, lats, dates))
    ])


def write_bundle(outputs, directory: Path) -> AggregationPaths:
    paths = resolve_aggregation_paths(directory, custom_grid=True)
    write_aggregation_outputs(
        outputs, aggregated_path=paths.aggregated_output, membership_path=paths.membership_output,
        flags_path=paths.flags_output, excluded_path=paths.excluded_output,
        gpkg_path=paths.gpkg_output, manifest_path=paths.manifest_output,
    )
    return paths


class CustomGridTests(unittest.TestCase):
    def test_projected_irregular_grid_membership_holes_and_multipart(self) -> None:
        data = observation_table([(50, 300), (350, 300), (650, 200), (1150, 200), (1730, 30), (2030, 30), (200, 300), (1300, 200), (-200, 0)])
        outputs = build_aggregation_tables(data, grid=load_custom_grid(SYNTHETIC))
        mapping = outputs.membership.merge(outputs.aggregated[["cusp_agg_id", "grid_id"]], on="cusp_agg_id")
        self.assertEqual(dict(zip(mapping.cusp_obs_id, mapping.grid_id)), {
            "obs_000": "001", "obs_001": "001", "obs_002": "002", "obs_003": "hole",
            "obs_004": "multipart", "obs_005": "multipart",
        })
        self.assertEqual(outputs.excluded_rows.cusp_obs_id.tolist(), ["obs_006", "obs_007", "obs_008"])
        self.assertEqual(set(outputs.excluded_rows.exclusion_reason), {"outside_grid"})
        self.assertEqual(outputs.aggregated.columns.tolist(), CUSTOM_AGGREGATED_COLUMNS)
        self.assertEqual(outputs.aggregated.n_grouped.sum(), 6)
        self.assertEqual(outputs.metadata["grid"]["feature_count"], 5)
        concave = outputs.aggregated.set_index("grid_id").loc["001"]
        self.assertIn((concave.lon, concave.lat), list(zip(data.lon[:2], data.lat[:2])))
        member_point = gpd.GeoSeries([Point(concave.lon, concave.lat)], crs=4326).to_crs(3338).iloc[0]
        grid = load_custom_grid(SYNTHETIC).set_index("grid_id")
        self.assertTrue(grid.loc["001"].geometry.covers(member_point))
        self.assertFalse(grid.loc["001"].geometry.covers(Point(ORIGIN[0] + 200, ORIGIN[1] + 300)))

    def test_temporal_linkage_field_summaries_and_year_separation(self) -> None:
        dates = ["2020-06-01", "2020-07-02", "2020-08-02", "2020-09-03", "2021-06-01"]
        data = observation_table([(50, 300)] * 5, dates)
        data.loc[:2, "pf_observed"] = [0, 1, 1]
        data.loc[:2, "thaw_depth"] = [np.nan, 20, 80]
        data.loc[:2, "pf_depth"] = [np.nan, 30, 90]
        data.loc[:2, "obs_limit"] = [120, 150, 100]
        data.loc[1, ["source", "method", "quality_flags"]] = ["B", "pit", "GI;LB"]
        data.loc[2, "quality_flags"] = "GI"
        outputs = build_aggregation_tables(data, grid=load_custom_grid(SYNTHETIC))
        self.assertEqual(len(outputs.aggregated), 3)
        group = outputs.aggregated.loc[outputs.aggregated.n_grouped.eq(3)].iloc[0]
        self.assertAlmostEqual(group.pf_observed, 2 / 3)
        self.assertEqual((group.thaw_depth, group.pf_depth, group.obs_limit), (50, 60, 150))
        self.assertEqual((group.date, group.year), ("2020-08-02", 2020))
        self.assertEqual((group.method, group.aggregated_sources, group.quality_flags), ("mixed", "A,B", "GI;LB"))
        self.assertEqual(set(outputs.qc_flags.flag), {"mixed_pf_observed", "mixed_method", "mixed_source", "multi_date_window"})

    def test_shared_boundaries_vertices_and_overlap(self) -> None:
        grid = gpd.GeoDataFrame({"grid_id": ["B", "A"]}, geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1)], crs=4326)
        data = observation_table([(1, 0.5), (1, 1), (0, 0.5), (1.5, 0.5)], local=False)
        retained, excluded, metadata = assign_polygon_cells(data, grid)
        self.assertEqual(retained.grid_id.tolist(), ["A", "A", "B", "A"])
        self.assertTrue(excluded.empty)
        self.assertEqual(metadata["boundary_tie_rows"], 2)
        # An interior match wins over a second cell's boundary.
        overlap = gpd.GeoDataFrame({"grid_id": ["A", "B"]}, geometry=[box(0, 0, 2, 2), box(1, 0, 3, 2)], crs=4326)
        retained, _, _ = assign_polygon_cells(observation_table([(1, 1)], local=False), overlap)
        self.assertEqual(retained.grid_id.tolist(), ["A"])
        with self.assertRaisesRegex(ValueError, "overlapping.*obs_000"):
            assign_polygon_cells(observation_table([(1.5, 1)], local=False), overlap)

    def test_input_order_does_not_change_outputs_or_ids(self) -> None:
        data = observation_table([(50, 300), (350, 300), (600, 100), (2030, 30), (-100, 0)])
        grid = load_custom_grid(SYNTHETIC)
        first = build_aggregation_tables(data, grid=grid)
        second = build_aggregation_tables(data.sample(frac=1, random_state=42), grid=grid.sample(frac=1, random_state=73))
        for name in ("aggregated", "membership", "qc_flags", "excluded_rows"):
            pd.testing.assert_frame_equal(getattr(first, name), getattr(second, name))
        self.assertEqual(first.metadata, second.metadata)

    def test_reporter_mesh_subset_through_cli(self) -> None:
        mesh = gpd.read_file(MPAS)
        locations = mesh.geometry.representative_point()
        data = observation_table([(p.x, p.y) for p in locations], local=False)
        self.assertEqual(mesh.cell_id.tolist(), [9129, 9130, 9133, 9134])
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            input_path = directory / "observations.csv"
            data.to_csv(input_path, index=False)
            result = subprocess.run(
                [sys.executable, "-m", "cusp.aggregate", "--input", str(input_path), "--grid", str(MPAS),
                 "--grid-id-column", "cell_id", "--data-dir", str(directory)],
                cwd=REPO_ROOT, capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            paths = resolve_aggregation_paths(directory, custom_grid=True)
            self.assertTrue(run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output).ok)
            aggregate = pd.read_csv(paths.aggregated_output, converters={"grid_id": str})
            membership = pd.read_csv(paths.membership_output)
            joined = membership.merge(aggregate[["cusp_agg_id", "grid_id"]], on="cusp_agg_id")
            self.assertEqual(dict(zip(joined.cusp_obs_id, joined.grid_id)), {f"obs_{i:03d}": str(cell) for i, cell in enumerate(mesh.cell_id)})
            manifest = json.loads(paths.manifest_output.read_text())
            self.assertEqual(manifest["input"]["sha256"], sha256_file(input_path))
            self.assertEqual(manifest["aggregation_parameters"]["grid"]["files"][0]["sha256"], sha256_file(MPAS))
            self.assertEqual(manifest["aggregation_parameters"]["grid"]["layer"], "mpas_arctic_subset")

    def test_bundle_qa_manifest_downstream_and_empty_output(self) -> None:
        grid = load_custom_grid(SYNTHETIC)
        for coordinates in ([(50, 300), (650, 200), (-100, 0)], [(-100, 0)]):
            with self.subTest(coordinates=coordinates), tempfile.TemporaryDirectory() as temporary:
                data = observation_table(coordinates)
                outputs = build_aggregation_tables(data, grid=grid, temporal_link_days=14)
                paths = write_bundle(outputs, Path(temporary))
                result = run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output)
                self.assertTrue(result.ok, result.summary)
                exported = gpd.read_file(paths.gpkg_output)
                self.assertEqual(exported.crs.to_epsg(), 4326)
                self.assertEqual(len(exported), len(outputs.aggregated))
                table = load_sampling_table(paths.aggregated_output)
                self.assertEqual(table.id_column, "cusp_agg_id")
                self.assertEqual(set(table.frame.grid_id), set(outputs.aggregated.grid_id))
                manifest = json.loads(paths.manifest_output.read_text())
                self.assertEqual(manifest["build_scope"], "aggregated_custom_grid")
                self.assertEqual(manifest["aggregation_parameters"]["temporal_link_days"], 14)
                self.assertEqual(manifest["summary"]["input_rows"], len(data))
                self.assertEqual(manifest["summary"]["retained_rows"] + manifest["summary"]["excluded_rows"], len(data))
                for artifact in manifest["artifacts"].values():
                    self.assertEqual(artifact["sha256"], sha256_file(Path(artifact["path"])))
                if not outputs.aggregated.empty:
                    self.assertEqual(extract_source_keys(outputs.aggregated), ["A"])
                    self.assertIn("001", table.frame.grid_id.tolist())

    def test_grid_id_tokens_survive_csv_round_trip(self) -> None:
        tokens = ["NA", "N/A", "NaN", "NULL", "None", "null", "nan", "001", "cell,quoted"]
        grid = gpd.GeoDataFrame(
            {"grid_id": tokens}, geometry=[box(3 * i, 0, 3 * i + 2, 2) for i in range(len(tokens))],
            crs=4326,
        )
        data = observation_table([(3 * i + 1, 1) for i in range(len(tokens))], local=False)
        data.loc[0, ["thaw_depth", "pf_depth"]] = np.nan
        outputs = build_aggregation_tables(data, grid=grid)
        with tempfile.TemporaryDirectory() as temporary:
            paths = write_bundle(outputs, Path(temporary))
            for ending in ("\n", "\r\n"):
                with self.subTest(line_ending=repr(ending)):
                    outputs.aggregated.to_csv(paths.aggregated_output, index=False, lineterminator=ending)
                    result = run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output)
                    self.assertTrue(result.ok, result.summary)
                    for suffix, separator in ((".csv", ","), (".tsv", "\t")):
                        with self.subTest(suffix=suffix):
                            input_path = Path(temporary) / f"sampling{suffix}"
                            table = outputs.aggregated.assign(optional_measurement="N/A")
                            table.to_csv(input_path, sep=separator, index=False, lineterminator=ending)
                            loaded = load_sampling_table(input_path).frame
                            self.assertEqual(loaded.grid_id.tolist(), tokens)
                            self.assertTrue(pd.isna(loaded.thaw_depth.iloc[0]))
                            self.assertTrue(loaded.optional_measurement.isna().all())

    def test_grid_layer_selection_and_shapefile_provenance(self) -> None:
        grid = load_custom_grid(SYNTHETIC)
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            package = directory / "layers.gpkg"
            grid.to_file(package, layer="one", driver="GPKG")
            grid.to_file(package, layer="two", driver="GPKG")
            with self.assertRaisesRegex(ValueError, "--grid-layer"):
                load_custom_grid(package)
            self.assertEqual(len(load_custom_grid(package, layer="two")), 5)
            with self.assertRaisesRegex(ValueError, "unavailable"):
                load_custom_grid(package, layer="absent")
            shape = directory / "grid.shp"
            grid.to_file(shape)
            loaded = load_custom_grid(shape)
            self.assertEqual(loaded.grid_id.tolist(), grid.grid_id.tolist())
            recorded = {Path(item["path"]).suffix for item in loaded.attrs["grid_source"]["files"]}
            self.assertTrue({".shp", ".shx", ".dbf", ".prj"}.issubset(recorded))

    def test_invalid_grids_and_normalized_ids(self) -> None:
        valid = load_custom_grid(SYNTHETIC).iloc[:2].copy()
        variants = []
        invalid = valid.copy()
        invalid = invalid.set_crs(None, allow_override=True)
        variants.append(invalid)
        variants.append(valid.iloc[:0])
        variants.append(valid.drop(columns="grid_id"))
        for identifiers in (["A", "A"], [1, "1"], [None, "A"], [" ", "A"], [1.5, 2.5]):
            invalid = valid.copy()
            invalid["grid_id"] = identifiers
            variants.append(invalid)
        for geometry in (None, Polygon(), Point(0, 0), Polygon([(0, 0), (2, 2), (2, 0), (0, 2), (0, 0)])):
            invalid = valid.copy()
            invalid.loc[invalid.index[0], "geometry"] = geometry
            variants.append(invalid)
        for invalid in variants:
            with self.subTest(grid=invalid), self.assertRaises(ValueError):
                validate_custom_grid(invalid)
        valid["grid_id"] = [1, 2]
        self.assertEqual(validate_custom_grid(valid).grid_id.tolist(), ["1", "2"])

    def test_invalid_observations_and_parameters(self) -> None:
        grid = load_custom_grid(SYNTHETIC)
        data = observation_table([(50, 300), (650, 200)])
        for column, value in (("lon", np.nan), ("lat", 100), ("date", None), ("cusp_obs_id", "")):
            bad = data.copy()
            bad.loc[0, column] = value
            with self.subTest(column=column), self.assertRaises(ValueError):
                build_aggregation_tables(bad, grid=grid)
        with self.assertRaises(ValueError):
            build_aggregation_tables(pd.concat([data, data]), grid=grid)
        for arguments in ({"distance_m": 30, "grid": grid}, {"distance_m": 0}, {"distance_m": float("nan")}, {"temporal_link_days": -1}):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                build_aggregation_tables(data, **arguments)
        for arguments in (["--grid", "a.gpkg", "--distance-m", "30"], ["--grid-layer", "cells"], ["--grid-id-column", "cell_id"]):
            with self.subTest(arguments=arguments), self.assertRaises(SystemExit):
                parse_args(arguments)

    def test_qc_rejects_corrupt_membership_and_missing_columns(self) -> None:
        data = observation_table([(50, 300), (650, 200)])
        outputs = build_aggregation_tables(data, grid=load_custom_grid(SYNTHETIC))
        with tempfile.TemporaryDirectory() as temporary:
            paths = write_bundle(outputs, Path(temporary))
            variants = [
                outputs.membership.iloc[:0],
                outputs.membership.drop(columns="cusp_obs_id"),
                outputs.membership.assign(cusp_agg_id="absent"),
                outputs.membership.assign(cusp_obs_id="same_observation"),
            ]
            for membership in variants:
                membership.to_csv(paths.membership_output, index=False)
                self.assertFalse(run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output).ok)
            outputs.membership.to_csv(paths.membership_output, index=False)
            bad = outputs.aggregated.copy()
            bad.loc[0, "n_grouped"] = 99
            bad.to_csv(paths.aggregated_output, index=False)
            self.assertFalse(run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output).ok)
            bad.drop(columns="n_grouped").to_csv(paths.aggregated_output, index=False)
            self.assertFalse(run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output).ok)

    def test_write_failure_preserves_bundle_and_publication_can_retry(self) -> None:
        outputs = build_aggregation_tables(observation_table([(50, 300)]), grid=load_custom_grid(SYNTHETIC))
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            paths = write_bundle(outputs, directory)
            original = paths.manifest_output.read_bytes()
            with patch.object(gpd.GeoDataFrame, "to_file", side_effect=OSError("simulated")):
                with self.assertRaises(OSError):
                    write_bundle(outputs, directory)
            self.assertEqual(paths.manifest_output.read_bytes(), original)
            replace = os.replace
            count = 0

            def fail_during_publication(source, destination):
                nonlocal count
                count += 1
                if count == 2:
                    raise OSError("simulated publication failure")
                return replace(source, destination)

            with patch("cusp.aggregate.os.replace", side_effect=fail_during_publication):
                with self.assertRaises(OSError):
                    write_bundle(outputs, directory)
            self.assertFalse(paths.manifest_output.exists())
            write_bundle(outputs, directory)
            self.assertTrue(run_aggregated_validation(paths.aggregated_output, membership_path=paths.membership_output).ok)
            self.assertFalse(list(directory.glob(".cusp-aggregation-*")))

    def test_conflicting_output_paths_and_concurrent_publication(self) -> None:
        outputs = build_aggregation_tables(observation_table([(50, 300)]), grid=load_custom_grid(SYNTHETIC))
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            with self.assertRaisesRegex(ValueError, "distinct"):
                write_aggregation_outputs(outputs, aggregated_path=directory / "same.csv", membership_path=directory / "same.csv")
            target = directory / "busy.csv"
            with lock_output_paths([target]):
                result = subprocess.run(
                    [sys.executable, "-c", "from pathlib import Path; from cusp.aggregate import lock_output_paths; "
                     f"\nwith lock_output_paths([Path({str(target)!r})]): pass"],
                    cwd=REPO_ROOT, capture_output=True, text=True, check=False,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Another aggregation is writing", result.stderr)
            with lock_output_paths([target]):
                pass

    def test_custom_id_detection_and_explicit_override(self) -> None:
        table = pd.DataFrame({"cusp_agg_id": ["agg_1"], "cusp_obs_id": ["obs_1"]})
        with self.assertRaisesRegex(ValueError, "multiple"):
            detect_id_column(table)
        self.assertEqual(detect_id_column(table, "cusp_agg_id"), "cusp_agg_id")

    def test_python_api_id_attribute_and_empty_input(self) -> None:
        grid = gpd.read_file(MPAS)
        point = grid.geometry.iloc[0].representative_point()
        outputs = build_aggregation_tables(
            observation_table([(point.x, point.y)], local=False), grid=grid, grid_id_column="cell_id",
        )
        self.assertEqual(outputs.aggregated.grid_id.tolist(), [str(grid.cell_id.iloc[0])])
        empty = build_aggregation_tables(pd.DataFrame(columns=REQUIRED_INPUT_COLUMNS), grid=grid, grid_id_column="cell_id")
        self.assertEqual(empty.aggregated.columns.tolist(), CUSTOM_AGGREGATED_COLUMNS)
        self.assertTrue(empty.membership.empty)
        self.assertTrue(empty.excluded_rows.empty)

    def test_representative_tie_and_nonfinite_projection(self) -> None:
        shape = Polygon([(0, 0), (4, 0), (4, 4), (3, 4), (3, 1), (1, 1), (1, 4), (0, 4)])
        grid = gpd.GeoDataFrame({"grid_id": ["cell"]}, geometry=[shape], crs=4326)
        data = observation_table([(0.5, 3), (3.5, 3)], local=False)
        outputs = build_aggregation_tables(data.iloc[::-1], grid=grid)
        self.assertEqual(outputs.aggregated[["lon", "lat"]].iloc[0].tolist(), [0.5, 3])
        polar = gpd.GeoDataFrame(
            {"grid_id": ["north"]}, geometry=[box(-1000, -1000, 1000, 1000)],
            crs="+proj=ortho +lat_0=90 +lon_0=0 +datum=WGS84 +units=m +no_defs",
        )
        with self.assertRaisesRegex(ValueError, "nonfinite"):
            build_aggregation_tables(observation_table([(0, -30)], local=False), grid=polar)

    def test_existing_geopackage_layers_are_retained(self) -> None:
        grid = load_custom_grid(SYNTHETIC)
        outputs = build_aggregation_tables(observation_table([(50, 300)]), grid=grid)
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            paths = write_bundle(outputs, directory)
            grid.to_file(paths.gpkg_output, layer="other_cells", driver="GPKG")
            original_layer = gpd.read_file(paths.gpkg_output, layer="other_cells")
            write_bundle(outputs, directory)
            self.assertEqual(set(gpd.list_layers(paths.gpkg_output)["name"]), {"aggregated_custom_grid", "other_cells"})
            pd.testing.assert_frame_equal(gpd.read_file(paths.gpkg_output, layer="other_cells"), original_layer)


if __name__ == "__main__":
    unittest.main()
