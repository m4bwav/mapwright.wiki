A world is a recipe folder: plates, erosion, rivers, lakes, climate, biomes, settlements, roads and names over a 1000 km square. A region is a child map inside a window of a world that keeps its parent's coast, rivers, settlements, roads and names. Files: [Recipe format](Recipe-Format). Other kinds: [Generate places](Generate-Places), [Generate space](Generate-Space).

`gen world` also takes `--plates`, `--erosion` (stream-power steps, 10 to 20), `--lat-top` and `--lat-bottom` (default 60 and 0) and `--raster` (heights.png width). `gen region` takes `--detail` (detail noise amplitude) and `--raster`.

## gen world

A new world as a recipe folder. Options: `--seed N`, `--cells` (default 16000), `--style S` or `--pattern P` for the names, `--out DIR`.

```sh
python scripts/mpw.py gen world --seed 7 --style nordic --out isles.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles.map: 15876 cells, 48 rivers, 22 lakes, 81 settlements, 92 roads, 162 names in 1.26 s
```

For a world with a past, use `gen drift`: it starts from one continent, moves the plates for 50 million years and tells why each range stands (1.41.0). See [Run the plates forward](Geologic-Maps#run-the-plates-forward). To go from a finished map back to one continent, use `gen drift --back` (1.42.0); on a map of the whole world it works on the globe (1.44.0), and on a map of a region it completes the lands beyond the edge (1.45.0). See [Put the lands back together](Geologic-Maps#put-the-lands-back-together).

## gen region and zoom

A child map inside a window of the parent, in map km (0 to 1000, y south). `zoom DIR --out DIR` picks the coast-richest quarter for you. The child stores its parent's path relative to itself, so move the two folders together.

```sh
python scripts/mpw.py gen region --parent isles.map --window 100,100,400,350 --cells 8000 --out isles-west.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles-west.map: 8036 cells, 32 rivers, 21 lakes, 36 settlements, 40 roads, 93 names in 0.77 s
```

```sh
python scripts/mpw.py zoom isles.map --out isles-south.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles-south.map: 16002 cells, 8 rivers, 3 lakes, 19 settlements, 22 roads, 35 names in 0.99 s
```

### Region chunks (since 0.18.0)

`gen region --chunk COL,ROW` takes chunk COL,ROW of a grid of `--chunk-km` squares (default 250 km) as the window, instead of `--window`. Its detail seed comes from the world seed and the chunk (`place_seed(world_seed, "region", "col,row@km")`) and is recorded under `place`, so one chunk can be made again alone, byte-identical, and `check` regenerates it. Coast and rivers still come from the parent. From a real run on v0.19.0 (seed 7 world):

```sh
python scripts/mpw.py gen region --parent isles.map --chunk 1,2 --out chunk-1-2.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote chunk-1-2.map: 16002 cells, 11 rivers, 17 lakes, 18 settlements, 23 roads, 51 names in 1.18 s
```

`recipe.json` then holds `"place": {"world_seed": 7, "chunk": [1, 2], "chunk_km": 250.0}`.

## Climate model 2 (since 0.25.0)

New worlds and regions use climate model 2: ocean currents (east coasts warmer and wetter at 15 to 35 degrees), marine west coasts (Cfb rather than ET or Dfc at 45 to 60 degrees), continentality (the yearly range grows inland), a snowline by latitude and Koppen classes after Peel (2007). `--hadley` and `--ferrel` set the circulation cell edges (defaults 30 and 60 degrees); `gen region --upwind sea|land|parent` says what lies upwind of the window edge. The recipe records it as `"climate": {"model": 2, "hadley": 30.0, "ferrel": 60.0, "upwind": "sea"}`, and `check` adds four climate bars ([Proof bars](Proof-Bars)).

**Ocean gyres** (1.24.0). `--gyres` draws the currents of the whole sea, worked out from the winds and the coast:

```
mpw.py render myworld --style atlas --gyres -o currents.png
```

It is the wind-driven model of Stommel (1948). Given the coast of the Earth, it sends 17 of 18 named currents the right way. Depth, ice and seasons are left out. The climate of the world uses a simpler rule, the one `--currents` draws, and the two differ on about 3 of 10 coast arrows. [See an example](Gallery-Invented-Worlds-Lands#ocean-gyres).

Since 1.4.0 model 2 splits each year's rain by month: the rain belt follows the sun, the subtropical high dries west coasts in summer, and east coasts get a summer monsoon. Yearly totals and the world itself are unchanged; only the Koppen classes move, so worlds now get Am, Aw, Cs, Cw and Dw. Seed 7 at 3000 cells: Cfb 88, Dfc 130 in bar 19. Over seeds 1 to 12: Am 56, Aw 36, Cwa 115, Cwb 168, Csb 9. Cs stays rare (one or two cells a world). Draw the classes with `render --style koppen` ([Styles](Styles)):

```sh
python scripts/mpw.py gen world --seed 7 --cells 3000 --out w7
python scripts/mpw.py render w7 --style koppen --title "Koppen climates" -o koppen.png
```

![Koppen climates](gallery/fic-koppen.jpg)

`--climate-model 1` keeps the old sweep: on v0.25.0, `gen world --seed 7 --climate-model 1` wrote the same files as `gen world --seed 7` on v0.24.0 apart from `tool_version` in `recipe.json` (checked with `diff -r`). Recipes made before 0.25.0 carry no climate block, so they regenerate and check as before.

## check

Runs the land bars and the label bars on a recipe folder and exits 1 on any failure. `--no-regen` skips the regeneration bars, `--no-labels` the label bars. Each bar is explained on [Proof bars](Proof-Bars).

```sh
python scripts/mpw.py check isles-south.map
```

```text
bar 1 PASS: every river runs downhill to the sea or through a lake to it (42 river cells, 0 failures)
bar 2 PASS: no river splits outside a marked delta (0 splits, 0 rivers that stop on land, 0 marked deltas)
bar 3 PASS: each lake has at most one outlet (3 lakes, max outlets 1)
bar 4 PASS: same recipe gives byte-identical files (all 8 files identical)
bar 5 PASS: child coast within 1 parent spacing of the parent coast (875 child coast segments, max 0.679, mean 0.177 parent spacings)
bar 6 PASS: parent rivers present in the child within 1 parent spacing (4 parent river points, max 0.128 parent spacings)
bar 7 PASS: climate: temperature falls poleward; lee of mountains drier (sea-level temp by 10-deg band 25.9/22.7; windward 0 vs leeward 32 cm/yr (too few samples, shadow not judged))
bar 8 PASS: every settlement on land and not in a lake (19 settlements, 0 in water)
bar 9 PASS: all settlements of one landmass connected by roads (3 landmasses with settlements, 0 split)
bar 10 PASS: roads never run through sea or lake cells (no ferries) and step cell to cell (22 roads, 515 road cells, 0 in water, 0 jumps)
bar 11 PASS: names unique and present for every named feature (35 names, 0 duplicates, 0 features unnamed, 0 feature names missing from names.json)
bar 12 PASS: same seed gives byte-identical names.json and features.geojson (identical)
bar 13 PASS: child keeps parent settlements and roads within 1 parent + 1 child spacing (6 parent settlements in window, 0 missing or renamed, max shift 1.42 km; 95 parent road points, max 1.38 km; tolerance 9.91 km)
bar 14 PASS: every port touches open sea (a lakeshore town is never a port), at most 25% of settlements (5 ports (cap 5), 0 off open sea)
bar 15 PASS: currents: lowland east coast 15-35 deg warmer than the west coast, band by band (n/a (0 west, 0 east lowland coastal cells in shared 5-deg bands))
bar 16 PASS: continentality: annual range 1500+ km inland at least 2x the windward coast's (n/a (no land 1500 km from the sea))
bar 17 PASS: snowline: no alpine cell more than 300 m below snowline(lat) (0 alpine cells below it)
bar 18 PASS: Koppen (Peel 2007): every land cell one class (Af 1169, BSh 1116, BWh 957, BSk 366, Aw 204, BWk 203; Cfb 61, Dfc 0)
bar 19 PASS: labels: none overlap (21 labels, 0 overlapping pairs)
bar 20 PASS: labels: none cut by the edge (0 cut)
bar 21 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

Same seed, same files: two runs of `gen world --seed 7` give byte-identical `features.geojson` (`cmp` prints nothing), and the counts above are from v0.25.0. New worlds use climate model 2 since 0.25.0, which moves biomes, settlements and roads (seed 7 had 94 roads before, 92 now); `--climate-model 1` gives the 0.24.0 files.

Next: [render](Commands-Drawing#render) the folder, [export](Export) it to an engine or a print, or route across it with [path and travel](Paths-and-Travel).
