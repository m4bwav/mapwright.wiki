# Gallery

Every map here came out of `mpw.py` with the command under it. Nothing was painted over or retouched. The real maps use open elevation data (Terrain Tiles on AWS Open Data); the place lists are in [gallery/places](gallery/places). Fictional maps are seeded, so the same command gives the same map.

PNG exports were made with `MAPWRIGHT_PNG_SCALE=2` and saved as JPEG for this page.

## Real places

`mpw.py relief` (since 0.42.0): tints, a three-light hillshade, lakes, labels, scale bar and credit line.

### The Western Alps

![The Western Alps](gallery/real-alps.jpg)

```
mpw.py relief --bbox=5.9,45.0,8.4,46.95 --look relief --places alps.csv --title "The Western Alps" -o alps.png --exaggerate 1.2
```

### The Grand Canyon

![The Grand Canyon](gallery/real-canyon.jpg)

```
mpw.py relief --bbox=-114.4,35.65,-111.3,37.05 --look desert --places canyon.csv --title "The Grand Canyon" -o canyon.png
```

### Hawai'i, the Big Island

![Hawai'i, the Big Island](gallery/real-hawaii.jpg)

```
mpw.py relief --bbox=-156.15,18.85,-154.75,20.35 --look relief --places hawaii.csv --title "Hawai'i, the Big Island" -o hawaii.png
```

### Iceland

![Iceland](gallery/real-iceland.jpg)

```
mpw.py relief --bbox=-24.6,63.2,-13.3,66.6 --look swiss --places iceland.csv --title "Iceland" -o iceland.png
```

### Mount Fuji

![Mount Fuji](gallery/real-fuji.jpg)

```
mpw.py relief --bbox=138.35,35.05,139.15,35.6 --look relief --places fuji.csv --title "Mount Fuji" -o fuji.png
```

### Everest and the Khumbu

![Everest and the Khumbu](gallery/real-everest.jpg)

```
mpw.py relief --bbox=86.5,27.6,87.25,28.3 --look night --places everest.csv --title "Everest and the Khumbu" -o everest.png
```

### The Scottish Highlands

![The Scottish Highlands](gallery/real-scotland.jpg)

```
mpw.py relief --bbox=-7.6,56.2,-3.2,58.2 --look antique --places scotland.csv --title "The Scottish Highlands" -o scotland.png
```

### Yosemite and the High Sierra

![Yosemite and the High Sierra](gallery/real-yosemite.jpg)

```
mpw.py relief --bbox=-119.9,37.6,-119.0,38.1 --look contour --places yosemite.csv --title "Yosemite and the High Sierra" -o yosemite.png
```

### Cascade Volcanoes

![Cascade Volcanoes](gallery/real-helens.jpg)

```
mpw.py relief --bbox=-123.2,45.3,-120.4,47.0 --look relief --places helens.csv --title "Cascade Volcanoes" -o helens.png
```

### Te Waipounamu, the South Island

![Te Waipounamu, the South Island](gallery/real-nz.jpg)

```
mpw.py relief --bbox=166.3,-46.75,174.4,-40.4 --look relief --places nz.csv --title "Te Waipounamu, the South Island" -o nz.png
```

### Crater Lake

![Crater Lake](gallery/real-crater.jpg)

```
mpw.py relief --bbox=-122.25,42.84,-121.96,43.03 --look contour --places crater.csv --title "Crater Lake" -o crater.png
```

### The Aegean

![The Aegean](gallery/real-aegean.jpg)

```
mpw.py relief --bbox=21.0,34.7,28.8,41.0 --look relief --places aegean.csv --title "The Aegean" -o aegean.png
```

### Kilimanjaro and Meru

![Kilimanjaro and Meru](gallery/real-kilimanjaro.jpg)

```
mpw.py relief --bbox=36.55,-3.5,37.7,-2.55 --look desert --places kilimanjaro.csv --title "Kilimanjaro and Meru" -o kilimanjaro.png
```

## Invented worlds

### The Elder Coasts

![The Elder Coasts](gallery/fic-elder-coasts.jpg)

Plates, erosion, rivers, lakes, climate and biomes, names from a soft sound pattern, an old-style look with an index grid.

```
mpw.py gen world --seed 11 --cells 30000 --style soft --out elf
mpw.py render elf -o map.png --style ink-and-parchment --title "The Elder Coasts" --grid 8
```

### The Elder Coasts, closer

![The Elder Coasts, closer](gallery/fic-elder-coasts-region.jpg)

A child region zoomed from the world above: same coast and rivers, more detail.

```
mpw.py gen region --parent elf --out elfreg
mpw.py render elfreg -o map.png --style ink-and-parchment
```

### The Broken Marches

![The Broken Marches](gallery/fic-broken-marches.jpg)

Hypsometric tints and depth-tinted sea.

```
mpw.py gen world --seed 42 --cells 30000 --style harsh --out dwarf
mpw.py render dwarf -o map.png --style topographic --title "The Broken Marches"
```

### Qaddar Isles

![Qaddar Isles](gallery/fic-qaddar-isles.jpg)

Satellite look with the warm and cold ocean currents the climate model applies.

```
mpw.py gen world --seed 88 --cells 30000 --style desert --out sand
mpw.py render sand -o map.png --style satellite --title "Qaddar Isles" --currents
```

### Frostmark

![Frostmark](gallery/fic-frostmark.jpg)

A world hook preset (arctic) sets the character before generation.

```
mpw.py gen world --seed 5 --cells 30000 --hook arctic --style nordic --out ice
mpw.py render ice -o map.png --style atlas --title Frostmark
```

### Six styles, one world

![Six styles, one world](gallery/fic-six-styles.jpg)

The same recipe in all six named looks.

```
mpw.py gen world --seed 11 --cells 30000 --style soft --out elf
mpw.py sheet elf -o sheet.png --cols 3
```

### A walled city

![A walled city](gallery/fic-city.jpg)

Streets, blocks, lots, a wall with gates, districts and a river.

```
mpw.py gen city --seed 9 --bands 7 --sea 1.57 --river 0.4 --out city
mpw.py render city -o map.png
```

### Hexcrawl sandbox

![Hexcrawl sandbox](gallery/fic-hexcrawl.jpg)

Terrain patches lettered A to Z, keyed hexes, landmarks; writes a sandbox.json to fill in.

```
mpw.py gen hexcrawl --seed 4 --cols 24 --rows 18 --out hex
mpw.py render hex -o map.png
```

### Dungeon with loops

![Dungeon with loops](gallery/fic-dungeon.jpg)

A cyclic lock-and-key dungeon: loops, side branches, doors, entrance and goal.

```
mpw.py gen dungeon --seed 3 --method cyclic --branches 4 --out cyc
mpw.py render cyc -o map.png
```

### Star sector

![Star sector](gallery/fic-star-sector.jpg)

A full hex sector with connected jump routes and a T5 tab file.

```
mpw.py gen sector --seed 12 --size sector --out sec
mpw.py render sec -o map.png
```

### Ship deck plan

![Ship deck plan](gallery/fic-deck-plan.jpg)

Two decks, airlock, lifts, every room reachable.

```
mpw.py gen deck --seed 3 --out deck
mpw.py render deck -o map.png
```

### Survey chart

![Survey chart](gallery/fic-survey-chart.jpg)

A world in the star-chart look, for a sci-fi colony.

```
mpw.py gen world --seed 31 --cells 30000 --style latinate --out alien
mpw.py render alien -o map.png --style star-chart --title "Survey Chart: Kepler-c Colony"
```

### Ocean planet

![Ocean planet](gallery/fic-ocean-planet.jpg)

An equirectangular sphere texture with no seam or pole pinch, ready to wrap on a globe.

```
mpw.py gen planet --seed 6 --kind ocean --width 2048 --out pl
mpw.py render pl -o map.png
```
