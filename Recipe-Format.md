Every `gen` command and `zoom` write a folder, the recipe. This page details worlds and regions; the other kinds are listed at the end. Every other command reads only these files, so a folder can be zipped, moved and rendered elsewhere. The same recipe gives byte-identical files on every run ([Proof bars](Proof-Bars), bar 4).

## World and region files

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
{"kind":"world","seed":7,"generator":"gen-1","tool":"mapwright","tool_version":"0.11.0","params":{"cells":16000,"cells_actual":15876,"spacing_km":7.936507936507937,"plates":12,"erosion_steps":15,"lat_top":60.0,"lat_bottom":0.0}}
```

- Coordinates are local metres, x east and y north, over a 1000 km square (`extent_m` 0 to 1000000). Latitude is linear in y: 60 at the north edge, 0 at the south edge by default.
- Heights in `heights.png` are metres plus 10000.
- A child's `parent` is a path relative to the child folder, so move parent and child together. Absolute paths written by older versions still read.
- Since 0.25.0 `params` ends with `"climate": {"model": 2, "hadley": 30.0, "ferrel": 60.0, "upwind": "sea"}`; a recipe without it is climate model 1 ([Generate worlds](Generate-Worlds#climate-model-2-since-0250)).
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

Seed 7 at 16000 cells has 92 roads (94 before 0.25.0, or with `--climate-model 1`), 81 settlements, 48 rivers, 22 lakes, 6 coast lines, 5 ranges, 3 seas, 2 landmasses and 1 ocean.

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

## Other kinds

From the runs on [Generate places](Generate-Places) and [Generate space](Generate-Space) (`ls` of each folder right after `gen`):

| Kind | Files |
|---|---|
| city | `features.geojson`, `map.svg`, `names.json`, `recipe.json`, `sources.json` |
| dungeon, battle | `features.geojson`, `grid.json`, `map.png`, `map.svg`, `names.json`, `recipe.json`, `sources.json` |
| sector | `map.svg`, `names.json`, `recipe.json`, `sector.json`, `sector.tab`, `sources.json` |
| system | `map.svg`, `names.json`, `orbits.svg`, `recipe.json`, `sources.json`, `system.json` |
| planet | `map.svg`, `planet.json`, `recipe.json`, `sources.json`, `texture.png` |
| deck | `deck.json`, `map.svg`, `names.json`, `recipe.json`, `sources.json` |

A world made with `gen drift` (1.41.0) is a world folder that also holds `drift.json` (the start, the end, the events and the balance of the crust), `history.svg`, `plates.svg` and `history.txt`. The key `drift` in its `recipe.json` says how many years it ran and from what.

With `gen drift --back` (1.42.0) the same files tell the way back. `drift.json` holds the motion of every land: a turn and a shift on a flat map (`back-1`), a turn about a pole on a map of the whole world (`back-2`, 1.44.0). On a map of a region whose lands run off it (`back-3`, 1.45.0) it also holds the wider map in `wide`, with the place of your map in it. `history.svg` runs from the old continent to the map. In `recipe.json` the key `drift` has `back`, the million years it went back, and `before`, the date of the world, which is below 0 in the past. `max_places` is -1: nobody lives there yet.

`grid.json` holds the grid and, since 0.9.0, the entrance and goal; `deck.json` holds each deck as rows of characters (`#` wall, `.` floor, `+` door, `L` lift, `A` airlock, blank for outside). `path`, `travel`, `check --chokepoints` and `check --fair` add their own files to the folder (`path.json`, `path.geojson`, `path.svg`, `field.json`, `travel.json`, `chokepoints.json`, `fair.json`); `check --range` writes to a new folder such as `range-bsp`.

`tool_version` in `recipe.json` is 0.10.0 for recipes made by v0.10.1 and v0.10.2; from v0.10.3 it matches the tag ([Versions and upgrading](Versions-and-Upgrading)).
