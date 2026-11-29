"""Aggregate CUSP observations within generated cells or a supplied polygon grid."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import tempfile
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

from cusp.build import display_path, sha256_file
from cusp.aggregation_grid import assign_polygon_cells, load_custom_grid


DEFAULT_DATA_DIR = Path("data")
DEFAULT_CANONICAL_INPUT = DEFAULT_DATA_DIR / "cusp_observations.csv"
DEFAULT_AGGREGATED_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m.csv"
DEFAULT_MEMBERSHIP_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m_membership.csv"
DEFAULT_FLAGS_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m_qc_flags.csv"
DEFAULT_EXCLUDED_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m_excluded_rows.csv"
DEFAULT_GPKG_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m.gpkg"
DEFAULT_GPKG_LAYER = "aggregated_30m"
DEFAULT_MANIFEST_OUTPUT = DEFAULT_DATA_DIR / "aggregated_30m_manifest.json"

DEFAULT_DISTANCE_M = 30.0
DEFAULT_TEMPORAL_LINK_DAYS = 31
DEFAULT_PROJECTED_CRS = "EPSG:3413"

REQUIRED_INPUT_COLUMNS = [
    "cusp_obs_id",
    "source",
    "site_id",
    "lat",
    "lon",
    "date",
    "pf_observed",
    "thaw_depth",
    "pf_depth",
    "obs_limit",
    "method",
    "quality_flags",
]

AGGREGATED_COLUMNS = [
    "cusp_30m_id",
    "year",
    "date",
    "lat",
    "lon",
    "pf_observed",
    "thaw_depth",
    "pf_depth",
    "obs_limit",
    "method",
    "quality_flags",
    "aggregated_sources",
    "n_grouped",
]

CUSTOM_AGGREGATED_COLUMNS = ["cusp_agg_id", "grid_id"] + AGGREGATED_COLUMNS[1:]
EXCLUDED_COLUMNS = [
    "cusp_obs_id", "source", "site_id", "lat", "lon", "date", "year",
    "exclusion_reason", "window_start_date", "latest_group_date",
]


@dataclass(frozen=True)
class AggregationOutputs:
    aggregated: pd.DataFrame
    membership: pd.DataFrame
    qc_flags: pd.DataFrame
    excluded_rows: pd.DataFrame
    aggregated_gdf: gpd.GeoDataFrame
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class AggregationPaths:
    canonical_input: Path
    aggregated_output: Path
    membership_output: Path
    flags_output: Path
    excluded_output: Path
    gpkg_output: Path
    manifest_output: Path


def resolve_aggregation_paths(
    data_dir: Path = DEFAULT_DATA_DIR,
    *,
    canonical_input: Path | None = None,
    aggregated_output: Path | None = None,
    membership_output: Path | None = None,
    flags_output: Path | None = None,
    excluded_output: Path | None = None,
    gpkg_output: Path | None = None,
    manifest_output: Path | None = None,
    custom_grid: bool = False,
) -> AggregationPaths:
    """Resolve CLI paths without relying on the package installation directory."""

    stem = "aggregated_custom_grid" if custom_grid else "aggregated_30m"
    return AggregationPaths(
        canonical_input=canonical_input or data_dir / DEFAULT_CANONICAL_INPUT.name,
        aggregated_output=aggregated_output or data_dir / f"{stem}.csv",
        membership_output=membership_output or data_dir / f"{stem}_membership.csv",
        flags_output=flags_output or data_dir / f"{stem}_qc_flags.csv",
        excluded_output=excluded_output or data_dir / f"{stem}_excluded_rows.csv",
        gpkg_output=gpkg_output or data_dir / f"{stem}.gpkg",
        manifest_output=manifest_output or data_dir / f"{stem}_manifest.json",
    )


def stable_scalar_string(value: object) -> str:
    """Serialize a scalar into a deterministic string for IDs/details."""

    if pd.isna(value):
        return ""
    if isinstance(value, (float, np.floating)):
        return format(float(value), ".12g")
    if isinstance(value, (int, np.integer)):
        return str(int(value))
    return str(value)


def load_canonical_observations(path: Path = DEFAULT_CANONICAL_INPUT) -> pd.DataFrame:
    """Load the canonical observation-level table used for supported aggregation."""

    if not path.is_file():
        raise FileNotFoundError(
            f"Canonical observation table not found at {path}. "
            "Pass --input PATH for a downloaded CUSP release CSV, or use "
            "--data-dir DIR to select the directory containing cusp_observations.csv."
        )

    df = pd.read_csv(path, low_memory=False)
    missing = [column for column in REQUIRED_INPUT_COLUMNS if column not in df.columns]
    if missing:
        raise RuntimeError(
            "The canonical observation table is missing required aggregation columns: "
            f"{missing}. Re-run `python -m cusp.build` first."
        )

    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
    return df


def assign_spatial_cells(
    df: pd.DataFrame,
    distance_m: float = DEFAULT_DISTANCE_M,
    projected_crs: str = DEFAULT_PROJECTED_CRS,
) -> pd.DataFrame:
    """Assign deterministic 30 m grid cells in projected coordinates."""

    working = df.copy()
    working["date"] = pd.to_datetime(working["date"], format="mixed", errors="raise")

    gdf = gpd.GeoDataFrame(
        working,
        geometry=gpd.points_from_xy(working["lon"], working["lat"]),
        crs="EPSG:4326",
    ).to_crs(projected_crs)
    gdf["_x_m"] = gdf.geometry.x
    gdf["_y_m"] = gdf.geometry.y
    gdf["_cell_x"] = np.floor(gdf["_x_m"] / distance_m).astype("int64")
    gdf["_cell_y"] = np.floor(gdf["_y_m"] / distance_m).astype("int64")
    gdf["year"] = gdf["date"].dt.year.astype("int64")
    return pd.DataFrame(gdf.drop(columns="geometry"))


def assign_temporal_groups(
    df: pd.DataFrame,
    temporal_link_days: int = DEFAULT_TEMPORAL_LINK_DAYS,
    *,
    spatial_columns: tuple[str, ...] = ("_cell_x", "_cell_y"),
) -> pd.DataFrame:
    """Split each spatial cell-year group into temporal linkage groups."""

    group_cols = [*spatial_columns, "year"]
    working = df.copy().sort_values(group_cols + ["date", "cusp_obs_id"], kind="mergesort").reset_index(drop=True)
    working["_date_gap_days"] = (
        working.groupby(group_cols, sort=True)["date"].diff().dt.total_seconds().div(86400.0)
    )
    working["_temporal_break"] = working["_date_gap_days"].gt(temporal_link_days).fillna(False)
    working["_time_group"] = working.groupby(group_cols, sort=True)["_temporal_break"].cumsum().astype("int64")
    return working


def build_cusp_30m_id(member_obs_ids: list[str]) -> str:
    """Build a deterministic aggregation ID from the sorted member observation IDs."""

    payload = "|".join(sorted(member_obs_ids))
    return f"agg30m_{hashlib.sha256(payload.encode('utf-8')).hexdigest()[:16]}"


def build_custom_aggregation_id(grid_id: str, member_obs_ids: list[str]) -> str:
    """Identify custom groups independently of input and grid feature ordering."""

    payload = json.dumps([grid_id, sorted(member_obs_ids)], ensure_ascii=False, separators=(",", ":"))
    return f"agg_{hashlib.sha256(payload.encode('utf-8')).hexdigest()[:16]}"


def median_or_nan(values: pd.Series) -> float:
    """Return a median while preserving NaN for fully missing groups."""

    non_null = values.dropna()
    if non_null.empty:
        return np.nan
    return float(non_null.median())


def max_or_nan(values: pd.Series) -> float:
    """Return a max while preserving NaN for fully missing groups."""

    non_null = values.dropna()
    if non_null.empty:
        return np.nan
    return float(non_null.max())


def build_qc_flag_rows(
    group: pd.DataFrame, cusp_30m_id: str, pf_mean: float, *, id_column: str = "cusp_30m_id",
) -> list[dict[str, object]]:
    """Build long-form QC flags for one aggregated group."""

    flags: list[dict[str, object]] = []
    methods = sorted(stable_scalar_string(value) for value in group["method"].dropna().unique())
    sources = sorted(stable_scalar_string(value) for value in group["source"].dropna().unique())
    pf_unique = sorted(stable_scalar_string(value) for value in group["pf_observed"].dropna().unique())
    if len(pf_unique) > 1:
        flags.append(
            {
                id_column: cusp_30m_id,
                "flag": "mixed_pf_observed",
                "detail": stable_scalar_string(pf_mean),
            }
        )
    if len(methods) > 1:
        flags.append(
            {
                id_column: cusp_30m_id,
                "flag": "mixed_method",
                "detail": ",".join(methods),
            }
        )
    if len(sources) > 1:
        flags.append(
            {
                id_column: cusp_30m_id,
                "flag": "mixed_source",
                "detail": ",".join(sources),
            }
        )
    unique_dates = sorted(group["date"].dropna().astype(str).unique())
    if len(unique_dates) > 1:
        flags.append(
            {
                id_column: cusp_30m_id,
                "flag": "multi_date_window",
                "detail": f"{unique_dates[0]}..{unique_dates[-1]}",
            }
        )

    return flags


def aggregate_groups(
    retained: pd.DataFrame,
    *,
    spatial_columns: tuple[str, ...] = ("_cell_x", "_cell_y"),
    id_column: str = "cusp_30m_id",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Summarize temporally linked cell-year groups with membership and flags."""

    group_cols = [*spatial_columns, "year", "_time_group"]
    custom_grid = id_column == "cusp_agg_id"
    columns = CUSTOM_AGGREGATED_COLUMNS if custom_grid else AGGREGATED_COLUMNS
    aggregated_rows: list[dict[str, object]] = []
    membership_rows: list[dict[str, object]] = []
    qc_flag_rows: list[dict[str, object]] = []

    for _, group in retained.groupby(group_cols, sort=True, dropna=False):
        member_obs_ids = group["cusp_obs_id"].astype(str).tolist()
        grid_fields: dict[str, object] = {}
        lat = float(group["lat"].mean())
        lon = float(group["lon"].mean())
        if custom_grid:
            grid_id = str(group["grid_id"].iloc[0])
            cusp_30m_id = build_custom_aggregation_id(grid_id, member_obs_ids)
            grid_fields = {"grid_id": grid_id}
            squared_distance = (
                (group["_grid_x"] - group["_grid_x"].mean()) ** 2
                + (group["_grid_y"] - group["_grid_y"].mean()) ** 2
            )
            representative = group.assign(_distance=squared_distance).sort_values(
                ["_distance", "cusp_obs_id"], kind="mergesort",
            ).iloc[0]
            lat, lon = float(representative["lat"]), float(representative["lon"])
        else:
            cusp_30m_id = build_cusp_30m_id(member_obs_ids)

        pf_mean = float(group["pf_observed"].astype(float).mean())
        method_values = sorted(stable_scalar_string(value) for value in group["method"].dropna().unique())
        method = method_values[0] if len(method_values) == 1 else "mixed"
        quality_flags = sorted(
            {
                flag
                for value in group["quality_flags"].dropna().astype(str)
                for flag in value.split(";")
                if flag
            }
        )
        aggregated_sources = ",".join(sorted(stable_scalar_string(value) for value in group["source"].dropna().unique()))

        aggregated_rows.append(
            {
                id_column: cusp_30m_id,
                **grid_fields,
                "year": int(group["year"].iloc[0]),
                "date": max(group["date"].astype(str)),
                "lat": lat,
                "lon": lon,
                "pf_observed": pf_mean,
                "thaw_depth": median_or_nan(group["thaw_depth"]),
                "pf_depth": median_or_nan(group["pf_depth"]),
                "obs_limit": max_or_nan(group["obs_limit"]),
                "method": method,
                "quality_flags": ";".join(quality_flags),
                "aggregated_sources": aggregated_sources,
                "n_grouped": int(len(group)),
            }
        )

        membership_rows.extend(
            {
                id_column: cusp_30m_id,
                "cusp_obs_id": obs_id,
            }
            for obs_id in sorted(member_obs_ids)
        )
        qc_flag_rows.extend(build_qc_flag_rows(group, cusp_30m_id=cusp_30m_id, pf_mean=pf_mean, id_column=id_column))

    aggregated = pd.DataFrame.from_records(aggregated_rows, columns=columns)
    if not aggregated.empty:
        aggregated = aggregated.sort_values(
            ["year", "date", "lat", "lon", id_column],
            kind="mergesort",
            na_position="last",
        ).reset_index(drop=True)

    membership = pd.DataFrame.from_records(membership_rows, columns=[id_column, "cusp_obs_id"])
    if not membership.empty:
        membership = membership.sort_values([id_column, "cusp_obs_id"], kind="mergesort").reset_index(drop=True)

    qc_flags = pd.DataFrame.from_records(qc_flag_rows, columns=[id_column, "flag", "detail"])
    if not qc_flags.empty:
        qc_flags = qc_flags.sort_values(["flag", id_column, "detail"], kind="mergesort").reset_index(drop=True)

    return aggregated, membership, qc_flags


def build_aggregated_gdf(aggregated: pd.DataFrame) -> gpd.GeoDataFrame:
    """Build the aggregate point export in WGS84."""

    return gpd.GeoDataFrame(
        aggregated.copy(),
        geometry=gpd.points_from_xy(aggregated["lon"], aggregated["lat"]),
        crs="EPSG:4326",
    )


def build_aggregation_tables(
    canonical: pd.DataFrame,
    distance_m: float | None = None,
    temporal_link_days: int = DEFAULT_TEMPORAL_LINK_DAYS,
    *,
    grid: gpd.GeoDataFrame | None = None,
    grid_id_column: str = "grid_id",
) -> AggregationOutputs:
    """Assign spatial cells, link dates, and summarize the observation release."""

    if temporal_link_days < 0:
        raise ValueError("temporal_link_days must be nonnegative.")
    spatial_columns = ("_cell_x", "_cell_y")
    id_column = "cusp_30m_id"
    metadata: dict[str, object] = {"temporal_link_days": temporal_link_days}
    excluded = pd.DataFrame(columns=EXCLUDED_COLUMNS)
    if grid is None:
        distance_m = DEFAULT_DISTANCE_M if distance_m is None else distance_m
        if not np.isfinite(distance_m) or distance_m <= 0:
            raise ValueError("distance_m must be finite and positive.")
        with_cells = assign_spatial_cells(canonical, distance_m=distance_m)
        metadata["distance_m"] = distance_m
    else:
        if distance_m is not None:
            raise ValueError("A custom grid and distance_m cannot be supplied together.")
        with_cells, uncovered, grid_metadata = assign_polygon_cells(canonical, grid, grid_id_column)
        excluded = uncovered.reindex(columns=EXCLUDED_COLUMNS).sort_values("cusp_obs_id", kind="mergesort").reset_index(drop=True)
        metadata.update(grid_metadata)
        spatial_columns, id_column = ("grid_id",), "cusp_agg_id"
    retained = assign_temporal_groups(with_cells, temporal_link_days=temporal_link_days, spatial_columns=spatial_columns)
    aggregated, membership, qc_flags = aggregate_groups(retained, spatial_columns=spatial_columns, id_column=id_column)
    aggregated_gdf = build_aggregated_gdf(aggregated)

    if grid is not None:
        accounted = pd.concat([membership["cusp_obs_id"], excluded["cusp_obs_id"]]).astype(str)
        if accounted.duplicated().any() or sorted(accounted) != sorted(canonical["cusp_obs_id"].astype(str)):
            raise RuntimeError("Custom aggregation did not account for every input observation exactly once.")
        group_counts = membership.groupby(id_column).size().reindex(aggregated[id_column], fill_value=0).to_numpy()
        if not np.array_equal(group_counts, aggregated["n_grouped"].to_numpy()):
            raise RuntimeError("Custom aggregation membership counts disagree with n_grouped.")

    return AggregationOutputs(
        aggregated=aggregated,
        membership=membership,
        qc_flags=qc_flags,
        excluded_rows=excluded,
        aggregated_gdf=aggregated_gdf,
        metadata=metadata,
    )


def build_aggregation_manifest(
    outputs: AggregationOutputs,
    aggregated_path: Path,
    membership_path: Path,
    flags_path: Path,
    excluded_path: Path,
    gpkg_path: Path,
    distance_m: float,
    temporal_link_days: int,
    *,
    canonical_input: Path | None = None,
) -> dict[str, object]:
    """Build a JSON-serializable manifest for the selected aggregation mode."""

    custom_grid = outputs.metadata.get("mode") == "custom_grid"
    stem = "aggregated_custom_grid" if custom_grid else "aggregated_30m"
    temporal_link_days = outputs.metadata.get("temporal_link_days", temporal_link_days)
    distance_m = outputs.metadata.get("distance_m", distance_m)
    artifact_specs = [
        (f"{stem}.csv", aggregated_path, outputs.aggregated),
        (f"{stem}_membership.csv", membership_path, outputs.membership),
        (f"{stem}_qc_flags.csv", flags_path, outputs.qc_flags),
        (f"{stem}_excluded_rows.csv", excluded_path, outputs.excluded_rows),
        (f"{stem}.gpkg", gpkg_path, outputs.aggregated_gdf),
    ]

    artifacts: dict[str, dict[str, object]] = {}
    for artifact_name, path, frame in artifact_specs:
        artifacts[artifact_name] = {
            "path": display_path(path),
            "rows": int(len(frame)),
            "columns": list(frame.columns),
            "size_bytes": int(path.stat().st_size),
            "sha256": sha256_file(path),
        }

    summary = {
        "aggregated_rows": int(len(outputs.aggregated)),
        "membership_rows": int(len(outputs.membership)),
        "excluded_rows": int(len(outputs.excluded_rows)),
        "qc_flag_rows": int(len(outputs.qc_flags)),
        "year_min": int(outputs.aggregated["year"].min()) if not outputs.aggregated.empty else None,
        "year_max": int(outputs.aggregated["year"].max()) if not outputs.aggregated.empty else None,
        "pf_observed_min": float(outputs.aggregated["pf_observed"].min()) if not outputs.aggregated.empty else None,
        "pf_observed_max": float(outputs.aggregated["pf_observed"].max()) if not outputs.aggregated.empty else None,
    }

    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "build_scope": "aggregated_30m_release",
        "aggregation_parameters": {
            "distance_m": distance_m,
            "temporal_link_days": temporal_link_days,
            "temporal_window_total_days": temporal_link_days * 2,
            "projected_crs": DEFAULT_PROJECTED_CRS,
        },
        "summary": summary,
        "artifacts": artifacts,
    }
    if custom_grid:
        manifest["build_scope"] = "aggregated_custom_grid"
        manifest["aggregation_parameters"] = {
            **outputs.metadata,
            "temporal_link_days": temporal_link_days,
            "temporal_rule": "consecutive_date_gaps_within_calendar_year",
            "output_crs": "EPSG:4326",
        }
        manifest["input"] = {
            "path": display_path(canonical_input) if canonical_input is not None else None,
            "sha256": sha256_file(canonical_input) if canonical_input is not None else None,
        }
        summary["input_rows"] = outputs.metadata["input_rows"]
        summary["retained_rows"] = len(outputs.membership)
        summary["boundary_tie_rows"] = outputs.metadata["boundary_tie_rows"]
    return manifest


@contextmanager
def lock_output_paths(paths: list[Path]):
    """Hold OS locks for destination paths, releasing them even after a process exit."""

    lock_dir = Path(tempfile.gettempdir()) / "cusp-aggregation-locks"
    lock_dir.mkdir(exist_ok=True)
    with ExitStack() as stack:
        for path in sorted({item.resolve() for item in paths}):
            digest = hashlib.sha256(os.path.normcase(str(path)).encode("utf-8")).hexdigest()
            handle = stack.enter_context((lock_dir / digest).open("a+b"))
            if handle.seek(0, os.SEEK_END) == 0:
                handle.write(b"0")
                handle.flush()
            handle.seek(0)
            try:
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as error:
                raise RuntimeError(f"Another aggregation is writing {path}. Use a separate output directory or retry after it finishes.") from error
        yield


def write_aggregation_outputs(
    outputs: AggregationOutputs,
    aggregated_path: Path | None = None,
    membership_path: Path | None = None,
    flags_path: Path | None = None,
    excluded_path: Path | None = None,
    gpkg_path: Path | None = None,
    gpkg_layer: str | None = None,
    manifest_path: Path | None = None,
    distance_m: float = DEFAULT_DISTANCE_M,
    temporal_link_days: int = DEFAULT_TEMPORAL_LINK_DAYS,
    *,
    canonical_input: Path | None = None,
) -> None:
    """Stage the complete bundle and publish the manifest after its artifacts."""

    custom_grid = outputs.metadata.get("mode") == "custom_grid"
    paths = resolve_aggregation_paths(
        aggregated_output=aggregated_path, membership_output=membership_path,
        flags_output=flags_path, excluded_output=excluded_path, gpkg_output=gpkg_path,
        manifest_output=manifest_path, custom_grid=custom_grid,
    )
    destinations = [
        paths.aggregated_output, paths.membership_output, paths.flags_output,
        paths.excluded_output, paths.gpkg_output, paths.manifest_output,
    ]
    if len({path.resolve() for path in destinations}) != len(destinations):
        raise ValueError("Aggregation output paths must be distinct.")
    if canonical_input is not None and canonical_input.resolve() in {path.resolve() for path in destinations}:
        raise ValueError("An aggregation output would overwrite its observation input.")
    source_files = outputs.metadata.get("grid", {}).get("files", [])
    if {Path(item["path"]).resolve() for item in source_files} & {path.resolve() for path in destinations}:
        raise ValueError("An aggregation output would overwrite a grid input file.")
    for path in destinations:
        path.parent.mkdir(parents=True, exist_ok=True)

    gpkg_layer = gpkg_layer or ("aggregated_custom_grid" if custom_grid else DEFAULT_GPKG_LAYER)
    with lock_output_paths(destinations), ExitStack() as stack:
        staging_directories = {
            parent: Path(stack.enter_context(tempfile.TemporaryDirectory(prefix=".cusp-aggregation-", dir=parent)))
            for parent in {path.parent for path in destinations}
        }
        staged = [staging_directories[path.parent] / path.name for path in destinations]
        for frame, path in zip(
            [outputs.aggregated, outputs.membership, outputs.qc_flags, outputs.excluded_rows], staged[:4],
        ):
            frame.to_csv(path, index=False)
        if paths.gpkg_output.is_file():
            shutil.copyfile(paths.gpkg_output, staged[4])
        outputs.aggregated_gdf.to_file(staged[4], layer=gpkg_layer, driver="GPKG", geometry_type="Point")
        manifest = build_aggregation_manifest(
            outputs, *staged[:5], distance_m=distance_m, temporal_link_days=temporal_link_days,
            canonical_input=canonical_input,
        )
        for artifact, final_path in zip(manifest["artifacts"].values(), destinations[:5]):
            artifact["path"] = display_path(final_path)
        staged[5].write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        # An absent manifest identifies an interrupted publication. A retry replaces
        # every artifact before publishing the new completion record.
        paths.manifest_output.unlink(missing_ok=True)
        for temporary, destination in zip(staged, destinations):
            os.replace(temporary, destination)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for the supported aggregation build."""

    parser = argparse.ArgumentParser(description="Aggregate CUSP observations using square cells or a supplied polygon grid.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help="Directory used for default input and output paths. Default: ./data.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Canonical observation table to aggregate. Default: <data-dir>/cusp_observations.csv.",
    )
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--membership-output", type=Path, default=None)
    parser.add_argument("--flags-output", type=Path, default=None)
    parser.add_argument("--excluded-output", type=Path, default=None)
    parser.add_argument("--gpkg-output", type=Path, default=None)
    parser.add_argument("--gpkg-layer", default=None)
    parser.add_argument("--manifest-output", type=Path, default=None)
    spatial = parser.add_mutually_exclusive_group()
    spatial.add_argument("--distance-m", type=float, default=None, help="Generated square cell size in meters. Default: 30.")
    spatial.add_argument("--grid", type=Path, help="Polygon grid file, with CRS and a stable ID attribute.")
    parser.add_argument("--grid-layer", help="Spatial layer to read from the grid file.")
    parser.add_argument("--grid-id-column", default=None, help="Grid ID attribute. Default: grid_id.")
    parser.add_argument("--temporal-link-days", type=int, default=DEFAULT_TEMPORAL_LINK_DAYS)
    args = parser.parse_args(argv)
    if args.grid is None and (args.grid_layer is not None or args.grid_id_column is not None):
        parser.error("--grid-layer and --grid-id-column require --grid.")
    if args.grid is None and args.distance_m is None:
        args.distance_m = DEFAULT_DISTANCE_M
    args.grid_id_column = args.grid_id_column or "grid_id"
    return args


def main() -> None:
    """Build the aggregation bundle using the requested spatial assignment."""

    args = parse_args()
    paths = resolve_aggregation_paths(
        args.data_dir,
        canonical_input=args.input,
        aggregated_output=args.output,
        membership_output=args.membership_output,
        flags_output=args.flags_output,
        excluded_output=args.excluded_output,
        gpkg_output=args.gpkg_output,
        manifest_output=args.manifest_output,
        custom_grid=args.grid is not None,
    )
    canonical = load_canonical_observations(paths.canonical_input)
    grid = load_custom_grid(args.grid, args.grid_id_column, args.grid_layer) if args.grid is not None else None
    outputs = build_aggregation_tables(
        canonical,
        distance_m=args.distance_m,
        temporal_link_days=args.temporal_link_days,
        grid=grid,
    )
    write_aggregation_outputs(
        outputs,
        aggregated_path=paths.aggregated_output,
        membership_path=paths.membership_output,
        flags_path=paths.flags_output,
        excluded_path=paths.excluded_output,
        gpkg_path=paths.gpkg_output,
        gpkg_layer=args.gpkg_layer,
        manifest_path=paths.manifest_output,
        distance_m=args.distance_m,
        temporal_link_days=args.temporal_link_days,
        canonical_input=paths.canonical_input,
    )


if __name__ == "__main__":
    main()
