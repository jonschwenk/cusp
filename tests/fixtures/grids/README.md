# Small aggregation grid fixtures

`synthetic_irregular.geojson` contains five synthetic cells near 65 N, 147 W
in EPSG:3338. The cells exercise concavity, a hole, multipart geometry, shared
edges, and a cell with zero observations. The coordinates use meter offsets
from the projected location of that WGS84 origin. This fixture was created
for CUSP issue #49.

`mpas_arctic_subset.geojson` contains four original polygons from the example
attached by `jsta` to issue #49. Cell IDs are 9129, 9130, 9133, and 9134. They
were selected as the four cells whose EPSG:3338 centroids are nearest to
66 N, 147 W. The original WGS84 coordinates and `cell_id` values are retained.
The full source has 13,896 cells in layer `mpas_cells`.

[Reporter example and generation notes](https://github.com/jonschwenk/cusp/issues/49#issuecomment-6990279592)

[Original mesh.gpkg.tar.gz attachment](https://github.com/user-attachments/files/35051901/mesh.gpkg.tar.gz)

Source SHA-256 values retrieved on 2026-11-19.

| File | SHA-256 |
| --- | --- |
| `mesh.gpkg.tar.gz` | `6ca496666592cbb701cf27ba1a59fa2e7d9006111312e8bebfcb3d3b5a95b6ba` |
| Extracted `mesh.gpkg` | `e1834a3ede100bdceda986de794d03daebd0622935230b7acef1558d02161126` |

Each committed GeoJSON is about 5 KB. Tests generate small observation tables
and temporary GeoPackages locally, and run without network access. The full
reporter attachment is a development input stored under the ignored `runs/`
directory.
