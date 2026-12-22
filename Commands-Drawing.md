[Back to Commands](Commands)

# Drawing

Styling, rendering, labelling and serving a recipe. Every output was printed by a real run (see [Commands](Commands)).

## style

The six looks; see [Styles](Styles).

```sh
python scripts/mpw.py style --list
```

```text
atlas              biome colours, soft hillshade, flat sea, serif labels
blueprint          white line work on blueprint blue, monospace
fantasy            hand-drawn fantasy map: drawn peaks, hills and trees, shore ripples, aged parchment, compass rose
ink-and-parchment  parchment land, ink lines, old serif
koppen             land by Koppen-Geiger climate class (climate model 2 worlds)
limned             fantasy map with limned colour: a green wash only along the coasts, fading inland, as on hand-coloured atlases
satellite          dark natural colour with strong relief, white labels
star-chart         night palette with a decorative star field (real stars: mpw.py sky)
topographic        hypsometric tints, hillshade, depth-tinted sea
```

## relief

Since 0.42.0. A shaded relief map of a real place from open elevation tiles (Terrain Tiles on AWS Open Data), cached in `--cache`.

```
python scripts/mpw.py relief --bbox=5.9,45.0,8.4,46.95 --look relief --places alps.csv --title "The Western Alps" -o alps.png
```

`--bbox` is W,S,E,N in degrees. Looks: `relief`, `desert`, `swiss`, `contour`, `antique`, `night`. `--places` is a CSV of `name,lat,lon,kind` with kind city, town, peak, water or region. Lakes are found as dead-flat areas (`--no-lakes` turns that off). The scale bar is true at the centre latitude (Web Mercator). The credit line is drawn on the map; keep it. Examples with their commands: [Gallery](Gallery).

Set `MAPWRIGHT_PNG_SCALE=2` before any PNG export for twice the pixels.

## render

Recipe folder to `.svg`, `.png` or `.pdf`. Options: `--style`, `--title`, `--font F.ttf` (its widths measure the labels), `--view scale` for a system drawn to scale. PNG and PDF need Chrome or Edge. Every recipe kind renders: cities, dungeons and battle maps in `ink-and-parchment` or `blueprint`, space maps in their own drawing; see the generate pages.

```sh
python scripts/mpw.py render isles.map -o isles.svg --style atlas
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles.svg: style atlas, 80 labels (60 dropped), 20 legend entries, 0.63 s
```

```sh
python scripts/mpw.py render isles.map -o isles.pdf --style blueprint --title "The Isles"
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles.pdf: style blueprint, 84 labels (56 dropped), 10 legend entries, 0.61 s
```

## label

Places the labels and runs the three label bars without drawing.

```sh
python scripts/mpw.py label isles.map
```

```text
84 labels placed, 56 dropped (no free spot)
PASS: labels: none overlap (84 labels, 0 overlapping pairs)
PASS: labels: none cut by the edge (0 cut)
SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

## legend

Only the symbols this map uses. `-o legend.svg` also draws it.

```sh
python scripts/mpw.py legend isles.map --style topographic -o legend.svg
```

```text
swatch 0-200 m
swatch 200-500 m
swatch 500-1000 m
swatch 1000-2000 m
swatch 2000-3000 m
swatch 3000-4500 m
swatch 4500 m+
swatch sea
line   coast
line   river
swatch lake
line   major road
line   minor road
dot    city
dot    town
dot    village
```

## sheet

Several styles, or several seeds, side by side in one SVG, PNG or PDF.

```sh
python scripts/mpw.py sheet isles.map --styles atlas,blueprint,star-chart -o pick.png
```

```text
wrote pick.png: 3 maps
```

```sh
python scripts/mpw.py sheet isles.map --seeds 1,2,3,4 --cols 2 -o seeds.svg
```

```text
wrote seeds.svg: 4 maps
```

## serve

With `--edit --out NEW` (1.32.0) this is a page to [draw changes on](Edit-A-World#draw-on-the-map). `serve PICTURE --out NEW` (1.33.0) is a page to [mark a picture and import it](Import-Maps#mark-the-picture-in-your-browser).

A pan and zoom page of the rendered map, bound to 127.0.0.1 only. Ctrl+C stops it.

```sh
python scripts/mpw.py serve isles.map --port 8765
```

```text
serving http://127.0.0.1:8765/ (127.0.0.1 only; Ctrl+C stops)
```

## aistyle

Optional. Repaints a world or region on your own ComfyUI server and keeps the geography: the model gets the map without text, then lakes, rivers, roads, symbols, labels, the legend, the scale bar and the north arrow are set in code on top, and the coast is measured against the recipe. The server comes from `--host` or `MAPWRIGHT_COMFYUI`; there is no default. `--denoise` defaults to 0.45, the measured ceiling. `--dry-run` writes the control picture and the workflow JSON and contacts nothing.

Since 0.24.0 `--control canny` or `--control depth` adds a ControlNet hint drawn from the recipe itself (canny: the coast edge; depth: grey from the heights) through the Z-Image Fun ControlNet Union model, with `--strength` (default 0.9). Measured on a seed 3 world over two looks and two seeds, canny at 0.9 kept the coast inside the bar on every picture up to denoise 0.75 (land IoU 0.95 to 0.96) and on 3 of 4 at 0.9; without control only denoise 0.45 passed. The command warns above 0.75 with control on.

```sh
python scripts/mpw.py aistyle --list
```

```text
ink-and-parchment  over ink-and-parchment  brown ink on aged parchment, hachures, shore lines
painted-atlas      over atlas              gouache atlas plate: soft greens, painted relief, pale blue sea
satellite          over satellite          natural-colour orbital picture: deep ocean, forest, bare ground, relief
watercolour        over topographic        loose washes on cold-press paper
```

```sh
python scripts/mpw.py aistyle isles.map --look painted-atlas --dry-run
```

```text
dry run: wrote isles.map\aistyle-painted-atlas.control.png and isles.map\aistyle-painted-atlas.workflow.json (1024x1024, painted-atlas, seed 0, denoise 0.45 runs as 0.450); no server contacted
```

The path separator is the machine's (this run was on Windows). A real pass was not run for this wiki; `check` adds one bar per `*.aistyle.json` sidecar it finds in the folder.
