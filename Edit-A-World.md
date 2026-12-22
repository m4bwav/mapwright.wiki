`edit` changes one thing on a world and keeps the rest (1.15.0). It works on worlds from `gen world` and on [imported maps](Import-Maps).

![A world after four edits](gallery/edit-after.jpg)

```sh
python scripts/mpw.py edit w coast 420,430 --by 60 --reach 170 --out w2
```

```text
wrote w2: 1 edit in its recipe
ground: 237 of 12100 cells changed, up to 196 m up and 36 m down; new land 9669 km2, new sea 0 km2
rivers: changed Beirdvaa, Furd; new Stond; gone Dak
climate: rain changed in 454 cells, temperature in 456, biome in 177 (temperate seasonal forest to temperate grassland 18; temperate grassland to cold desert 15; temperate rainforest to temperate seasonal forest 11)
towns: 36 as they were; new: Gest, Gord
roads: 28 as they were, 7 changed; names: 71 kept, 1 gone, 3 new
```

## Draw on the map

Added in 1.32.0. No coordinates needed: this opens a page in your browser.

![The page: a range drawn on a map, with the tools beside it](gallery/edit-page.jpg)

```sh
python scripts/mpw.py serve w --edit --out w2 --open
```

1. Pick a tool: Raise, Lower, River, Land, Sea or Coast.
2. Drag over the map, or click for one spot. The pale band shows how far the change reaches. Tick "Fill the outline I draw" for an area.
3. Press Apply. The map is drawn again, and the page says what changed.

- Every change is saved in `w2` at once. The first folder stays as it is. With `--in-place` the page works on the folder itself.
- Undo takes off the changes of this sitting, one by one. If something is refused, such as a river that would run uphill, nothing changes and the page says why.
- The points of a drawing also stand in a text box. You can type them there, or the name of a town.
- The page runs on your computer only and loads nothing from the internet. Ctrl+C in the command window stops it.

## Actions

| Command | What it does |
|---|---|
| `edit w raise 210,170 330,250 --by 2600 --reach 50 --out w2` | A range along a line, 2600 m at the crest, 50 units to each side |
| `edit w lower 300,300 --by 400 --out w2` | Lower ground. `--lakes` lets water stand in the hollow |
| `edit w land 820,820 900,900 --reach 45 --out w2` | New land: an island, a land bridge, a filled bay |
| `edit w sea 500,400 --out w2` | New sea: a strait, a bay |
| `edit w coast 420,430 --by 60 --out w2` | Moves the coast near a point out to sea by 60 units; minus moves it inland |
| `edit w river 325,330 250,320 170,400 --out w2` | Leads the nearest river along a line; away from any river, a new one |
| `edit w2 list` | The edits so far |
| `edit w2 undo --in-place` | Takes the last edit off, exactly |

- **Points** are `x,y` in map units, 0 to 1000 along the longer side, y down. The name of a place works too: `edit w raise Stoosk --by 500 --out w2`.
- **Drawn shapes** (1.17.0): for work in a GIS, give one GeoJSON file in place of the points, as in `edit w land plan.geojson --reach 20 --out w2`. Open the world's `features.geojson` in QGIS or another GIS, draw points, lines or outlines over it, and save them in the same coordinates. Every shape becomes one edit, and an outline is filled.
- **`--fill`** takes the points as an outline.
- **`--keep-rivers`** with `raise`: rivers cut through the new range instead of turning.
- **`--out`** writes a new folder and leaves the old one alone. `--in-place` writes over it.

## What stays

- Ground out of reach does not change.
- A river holds its bed while the bed runs downhill. Where the coast moves out, rivers run on to the new coast.
- Towns keep their place, rank and name unless they are under water. New towns come only on new land.
- Seas, ranges, lakes and rivers keep their names while part of them is left.
- `python scripts/mpw.py check w2` proves it: one of its bars counts every change outside the reach of the edits.

## Limits

- Erosion does not run again. A new range has a rounded crest, without carved valleys.
- Water does not run uphill. A line that ends higher than it starts is refused, and nothing is written.
- Edits smaller than one cell do nothing. Use `--cells 12000` or more for a world you want to edit.
- Maps made from the world do not follow by themselves: see below.

## Maps made from the world

```sh
python scripts/mpw.py remake region
python scripts/mpw.py remake region --parent w2
```

`remake` (1.18.0) makes a folder again from its recipe, so a region, a realm map or a plate map follows its edited world. The second line makes it from another copy of the world. Pictures you rendered stay the old ones, and the command names them.

More pictures: [edited worlds](Gallery-Your-Own-Maps-Edits) and [in the browser](Gallery-Your-Own-Maps-Browser).
