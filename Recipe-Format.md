`gen world`, `gen region` and `zoom` write a folder, the recipe. Every other command reads only these files, so a folder can be zipped, moved and rendered elsewhere. The same recipe gives byte-identical files on every run ([Proof bars](Proof-Bars), bar 4).

## Files

| File | Holds |
|---|---|
| `recipe.json` | kind (`world` or `region`), seed, generator and tool version, parameters, projection, height encoding, extent, parent path, the naming language |
| `features.geojson` | coast, rivers, lakes, settlements, roads and named places, each with a `kind` property |
| `heights.png` + `heights.pgw` | a 16-bit greyscale heightmap and its world file |
| `mesh.json` | the cell mesh: positions, heights, flow, rivers, lakes, temperature, rain, biome |
| `names.json` | the seed, the language and every name |
| `sources.json` | data used and credit lines; a generated world says nothing was fetched |
| `map.svg` | a quick drawing written by `gen` |

## recipe.json

From `gen world --seed 7 --style nordic` (first keys):

<!-- outputs: skip (first keys of recipe.json, cut by hand) -->
```json
{"kind":"world","seed":7,"generator":"gen-1","tool":"mapwright","tool_version":"0.2.0","params":{"cells":16000,"cells_actual":15876,"spacing_km":7.936507936507937,"plates":12,"erosion_steps":15,"lat_top":60.0,"lat_bottom":0.0}}
```

- Coordinates are local metres, x east and y north, over a 1000 km square (`extent_m` 0 to 1000000). Latitude is linear in y: 60 at the north edge, 0 at the south edge by default.
- Heights in `heights.png` are metres plus 10000.
- A child's `parent` is a path relative to the child folder, so move parent and child together. Absolute paths written by older versions still read.
- `language` holds the sound pattern (C, V, F, S, N) used for the names; see `names` on [Commands](Commands).

## features.geojson kinds

| kind | geometry | properties besides kind |
|---|---|---|
| `coast` | LineString | none |
| `river` | LineString | id, acc (flow), stem, name, cells |
| `lake` | MultiPolygon | id, name, cells, outlets, level_m |
| `settlement` | Point | id, rank (city, town, village), name, cell, score |
| `road` | LineString | id, rank (major, minor), cells, from, to |
| `ocean`, `sea`, `land`, `range` | Point (label anchor) | id, name, cells, anchor |

Seed 7 at 16000 cells has 94 roads, 81 settlements, 48 rivers, 22 lakes, 6 coast lines, 5 ranges, 3 seas, 2 landmasses and 1 ocean.

## world file

`heights.pgw` for that world:

<!-- outputs: skip (heights.pgw contents, read with cat) -->
```text
1953.125000
0.0
0.0
-1953.125000
976.560000
999023.440000
```

The last two lines are the centre of the top-left pixel, half a pixel in from the corner.
