"""Read polygon grids and assign each observation to one supplied cell."""

from __future__ import annotations

import hashlib
import json
from numbers import Integral
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely

from cusp.build import sha256_file


def validate_custom_grid(grid: gpd.GeoDataFrame, id_column: str = "grid_id") -> gpd.GeoDataFrame:
    """Return a minimal grid with unique string IDs and valid polygon geometry."""

    if not isinstance(grid, gpd.GeoDataFrame) or grid.crs is None:
        raise ValueError("The custom grid must be a GeoDataFrame with a defined CRS.")
    if grid.empty:
        raise ValueError("The custom grid contains no cells.")
    if id_column not in grid.columns or id_column == grid.geometry.name:
        raise ValueError(f"Grid ID column {id_column!r} was not found among the attribute columns.")

    identifiers = grid[id_column]
    supported = identifiers.map(lambda value: isinstance(value, (str, Integral)) and not isinstance(value, bool))
    if identifiers.isna().any() or not supported.all():
        raise ValueError("Grid IDs must be nonmissing strings or integers.")
    normalized = identifiers.map(str)
    invalid_ids = normalized.str.strip().eq("") | normalized.duplicated(keep=False)
    if invalid_ids.any():
        raise ValueError(f"Grid IDs must be nonblank and unique after conversion to strings: {normalized[invalid_ids].head(10).tolist()}")

    invalid_geometry = (
        grid.geometry.isna()
        | grid.geometry.is_empty
        | ~grid.geometry.is_valid
        | ~grid.geometry.geom_type.isin(["Polygon", "MultiPolygon"])
    )
    if invalid_geometry.any():
        raise ValueError(f"Grid cells require valid, nonempty Polygon or MultiPolygon geometry: {normalized[invalid_geometry].head(10).tolist()}")

    result = gpd.GeoDataFrame(
        {"grid_id": normalized.to_numpy()},
        geometry=grid.geometry.to_numpy(),
        crs=grid.crs,
    )
    result.attrs.update(grid.attrs)
    return result


def load_custom_grid(path: Path, id_column: str = "grid_id", layer: str | None = None) -> gpd.GeoDataFrame:
    """Load one local vector layer and retain checksums of its source files."""

    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Custom grid not found at {path}.")
    layers = gpd.list_layers(path)
    spatial_layers = layers.loc[layers["geometry_type"].notna(), "name"].tolist()
    if layer is None:
        if len(spatial_layers) != 1:
            raise ValueError(f"Select --grid-layer from the spatial layers in {path}: {spatial_layers}")
        layer = spatial_layers[0]
    if layer not in spatial_layers:
        raise ValueError(f"Grid layer {layer!r} is unavailable. Spatial layers: {spatial_layers}")

    grid = gpd.read_file(path, layer=layer, columns=[id_column])
    # Validate using the caller's attribute name, then expose the normalized ID.
    result = validate_custom_grid(grid, id_column)
    files = [path]
    if path.suffix.lower() == ".shp":
        sidecar_suffixes = {".dbf", ".shx", ".prj", ".cpg", ".qix", ".sbn", ".sbx", ".qpj"}
        files.extend(
            item for item in path.parent.iterdir()
            if item.stem == path.stem and item.suffix.lower() in sidecar_suffixes
        )
    result.attrs["grid_source"] = {
        "path": str(path.resolve()),
        "layer": layer,
        "id_column": id_column,
        "files": [{"path": str(item.resolve()), "sha256": sha256_file(item)} for item in sorted(files)],
    }
    return result


def assign_polygon_cells(
    observations: pd.DataFrame,
    grid: gpd.GeoDataFrame,
    id_column: str = "grid_id",
) -> tuple[pd.DataFrame, pd.DataFrame, dict[str, object]]:
    """Assign covered points once, resolve shared edges by ID, and reject interior overlap."""

    cells = validate_custom_grid(grid, id_column)
    working = observations.copy().reset_index(drop=True)
    ids = working["cusp_obs_id"].astype("string")
    if ids.isna().any() or ids.str.strip().eq("").any() or ids.duplicated().any():
        raise ValueError("Input cusp_obs_id values must be nonblank and unique.")
    working["date"] = pd.to_datetime(working["date"], format="mixed", errors="raise")
    if working["date"].isna().any():
        raise ValueError("Input observations must have dates.")
    working["year"] = working["date"].dt.year.astype("int64")
    coordinates = working[["lon", "lat"]].apply(pd.to_numeric, errors="coerce").astype(float)
    valid_coordinates = (
        np.isfinite(coordinates).all(axis=1)
        & coordinates["lon"].between(-180, 180)
        & coordinates["lat"].between(-90, 90)
    )
    if not valid_coordinates.all():
        raise ValueError(f"Invalid WGS84 coordinates for observations: {ids[~valid_coordinates].head(10).tolist()}")
    points = gpd.GeoDataFrame(
        geometry=gpd.points_from_xy(coordinates["lon"], coordinates["lat"]), crs="EPSG:4326",
    ).to_crs(cells.crs)
    if not (np.isfinite(points.geometry.x).all() and np.isfinite(points.geometry.y).all()):
        raise ValueError("Transforming observations into the grid CRS produced nonfinite coordinates.")
    working["_grid_x"] = points.geometry.x
    working["_grid_y"] = points.geometry.y

    matches = gpd.sjoin(points, cells, how="left", predicate="covered_by")
    covered = matches[matches["grid_id"].notna()].copy()
    covered["_interior"] = shapely.within(
        covered.geometry.array,
        cells.geometry.array.take(covered["index_right"].astype(int).to_numpy()),
    )
    interior_counts = covered.groupby(level=0)["_interior"].sum()
    ambiguous_rows = interior_counts[interior_counts > 1].index
    if len(ambiguous_rows):
        details = {
            str(working.loc[row, "cusp_obs_id"]): sorted(covered.loc[[row], "grid_id"].tolist())
            for row in ambiguous_rows[:10]
        }
        raise ValueError(f"Observations fall inside overlapping grid cells: {details}")

    match_counts = covered.groupby(level=0).size()
    boundary_ties = int(((match_counts > 1) & interior_counts.eq(0)).sum())
    selected = covered.sort_values(["_interior", "grid_id"], ascending=[False, True], kind="mergesort")
    selected = selected.loc[~selected.index.duplicated()]
    working["grid_id"] = selected["grid_id"].reindex(working.index)
    retained = working.loc[working["grid_id"].notna()].copy()
    excluded = working.loc[working["grid_id"].isna()].copy()
    excluded["exclusion_reason"] = "outside_grid"

    grid_payload = [[row.grid_id, row.geometry.wkb_hex] for row in cells.sort_values("grid_id").itertuples()]
    metadata = {
        "mode": "custom_grid",
        "grid": {
            **grid.attrs.get("grid_source", {}),
            "id_column": grid.attrs.get("grid_source", {}).get("id_column", id_column),
            "crs": cells.crs.to_wkt(),
            "feature_count": len(cells),
            "geometry_sha256": hashlib.sha256(json.dumps(grid_payload).encode("utf-8")).hexdigest(),
        },
        "input_rows": len(working),
        "boundary_tie_rows": boundary_ties,
        "boundary_rule": "prefer_single_interior_then_smallest_string_grid_id",
        "overlap_rule": "error_on_multiple_interior_matches",
        "coordinate_rule": "member_nearest_mean_grid_coordinates_ties_by_cusp_obs_id",
    }
    return retained, excluded, metadata
