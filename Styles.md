`render`, `legend`, `label` and `sheet` take `--style NAME`. `style NAME` prints a look's palette as JSON.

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

## Legends follow the style

`atlas` colours land by biome, so its legend lists biome swatches; `topographic` colours by height, so it lists height bands. Only symbols on this map are listed.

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

## Comparing looks

```sh
python scripts/mpw.py sheet isles.map --styles atlas,blueprint,star-chart -o pick.png
```

```text
wrote pick.png: 3 maps
```

## Notes

- Same folder and style give byte-identical SVG.
- `koppen` (since 1.4.0) colours land by Koppen-Geiger class in the Peel et al. (2007) colours with a legend of the classes on the map. It needs a climate model 2 world or region; see [Generate worlds](Generate-Worlds#climate-model-2-since-0250).
- `star-chart` is a palette and a star field; it draws no catalogue stars yet.
- Labels use the style's font list. The widths come from a shipped table at least as wide as Georgia, Arial, Palatino and Times, or from a TTF passed with `--font`.
- City, dungeon and battle maps take `ink-and-parchment` or `blueprint` only.
- A painted look comes from `aistyle` (since 0.8.0) on your own ComfyUI server: four looks over a code style, with the labels and symbols set in code afterwards. See [Commands](Commands-Drawing#aistyle).


## Showpiece looks (0.43.0)

- `--peaks SHAPE[,SHAPE]` (1.29.0) picks the outline of the mountains in the fantasy styles: `pointed`, `notched`, `twin`, `rounded`, `spire`, or `hump` for the plain arches of old maps. [See an example](Gallery-Invented-Worlds-Lands#round-old-style-mountains).
- `fantasy`: worlds, regions and cities. Drawn peaks and foothills sized by map scale, forest clumps, shore ripples, parchment, compass rose, chequered border; cities get roofs, wall towers, bridges and docks.
- `old-school` (dungeon default) and `vellum`: hatched rock along the walls, cartouche, compass and scale. Caves get smooth walls, chambers (`gen dungeon --method cave --cave-type T --chambers N`), ledges, and a glow for lava.
- `battlemat` (battle default): textured ground, trees with shadows, boulders, ruined walls, torchlight; `gen battle --road`, `--biome swamp`.
- Space: `render SYSTEM --view schematic|scale|log`, `render PLANET --view globe` (`gen planet --clouds`); sectors and deck plans have a new chart look by default.
- Real places: `relief --frame --graticule DEG` with Natural Earth rivers, lakes and coast.

See them all in the [Gallery](Gallery).
