Every map here came out of `mpw.py` (0.43.0; the site maps 1.2.1; game maps and Koppen 1.4.0) with the commands under it. Nothing was painted over, and no AI image model was used. Real maps use open elevation data (Terrain Tiles on AWS Open Data) and Natural Earth rivers and coasts; the place lists are CSV files in the wiki repository's `gallery/places` folder, such as [alps.csv](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/places/alps.csv). Invented maps are seeded, so the same commands give the same map.

PNGs were exported with `MAPWRIGHT_PNG_SCALE=2` and saved as JPEG for this page (flat-colour game maps as 64-colour PNG).

## Real places

### The Western Alps

![The Western Alps](gallery/real-alps.jpg)

```
mpw.py relief --bbox=5.9,45.0,8.4,46.95 --look relief --places alps.csv --title "The Western Alps" --frame --graticule 1 -o real-alps.png
```

### The Grand Canyon

![The Grand Canyon](gallery/real-canyon.jpg)

```
mpw.py relief --bbox=-114.4,35.65,-111.3,37.05 --look desert --places canyon.csv --title "The Grand Canyon" --frame --graticule 1 -o real-canyon.png
```

### Hawai'i, the Big Island

![Hawai'i, the Big Island](gallery/real-hawaii.jpg)

```
mpw.py relief --bbox=-156.15,18.85,-154.75,20.35 --look relief --places hawaii.csv --title "Hawai'i, the Big Island" --frame --graticule 0.5 -o real-hawaii.png
```

### Iceland

![Iceland](gallery/real-iceland.jpg)

```
mpw.py relief --bbox=-24.6,63.2,-13.3,66.6 --look swiss --places iceland.csv --title Iceland --frame --graticule 2 -o real-iceland.png
```

### Mount Fuji

![Mount Fuji](gallery/real-fuji.jpg)

```
mpw.py relief --bbox=138.35,35.05,139.15,35.6 --look relief --places fuji.csv --title "Mount Fuji" --frame --graticule 0.25 -o real-fuji.png
```

### Everest and the Khumbu

![Everest and the Khumbu](gallery/real-everest.jpg)

```
mpw.py relief --bbox=86.5,27.6,87.25,28.3 --look night --places everest.csv --title "Everest and the Khumbu" --frame --graticule 0.25 -o real-everest.png
```

### The Scottish Highlands

![The Scottish Highlands](gallery/real-scotland.jpg)

```
mpw.py relief --bbox=-7.6,56.2,-3.2,58.2 --look antique --places scotland.csv --title "The Scottish Highlands" --frame --graticule 1 -o real-scotland.png
```

### Yosemite and the High Sierra

![Yosemite and the High Sierra](gallery/real-yosemite.jpg)

```
mpw.py relief --bbox=-119.9,37.6,-119.0,38.1 --look contour --places yosemite.csv --title "Yosemite and the High Sierra" --frame --graticule 0.25 -o real-yosemite.png
```

### Cascade Volcanoes

![Cascade Volcanoes](gallery/real-helens.jpg)

```
mpw.py relief --bbox=-123.2,45.3,-120.4,47.0 --look relief --places helens.csv --title "Cascade Volcanoes" --frame --graticule 1 -o real-helens.png
```

### Te Waipounamu, the South Island

![Te Waipounamu, the South Island](gallery/real-nz.jpg)

```
mpw.py relief --bbox=166.3,-46.75,174.4,-40.4 --look relief --places nz.csv --title "Te Waipounamu, the South Island" --frame --graticule 2 -o real-nz.png
```

### Crater Lake

![Crater Lake](gallery/real-crater.jpg)

```
mpw.py relief --bbox=-122.25,42.84,-121.96,43.03 --look contour --places crater.csv --title "Crater Lake" --frame --graticule 0.1 -o real-crater.png
```

### The Aegean

![The Aegean](gallery/real-aegean.jpg)

```
mpw.py relief --bbox=21.0,34.7,28.8,41.0 --look relief --places aegean.csv --title "The Aegean" --frame --graticule 2 -o real-aegean.png
```

### Kilimanjaro and Meru

![Kilimanjaro and Meru](gallery/real-kilimanjaro.jpg)

```
mpw.py relief --bbox=36.55,-3.5,37.7,-2.55 --look desert --places kilimanjaro.csv --title "Kilimanjaro and Meru" --frame --graticule 0.5 -o real-kilimanjaro.png
```

## Site maps for land and real estate

Outlines over an aerial photo or a topographic sheet, at lot scale. The lots here are invented; they are not real property lines. The photos are public-domain USGS imagery, which is soft at this scale. How to make your own: [Site maps](Site-Maps).

### Aerial

![Aerial site map](gallery/site-aerial.jpg)

What is on the ground now. One run with `--views all` made this sheet and the next two on the same frame.

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site.png --views all --imagery usgs --title "Example site" --subtitle "Invented lots" --outlines "invented lots"
```

### Topo

![Topographic site map](gallery/site-topo.jpg)

Elevation tint, hillshade, contours labelled in feet and an elevation key.

### Aerial with contours

![Aerial site map with contours](gallery/site-aerial-contours.jpg)

The photo with the contour lines on it: slope read against what is on the ground.

### Assemblage

![Assemblage map](gallery/site-assemblage.jpg)

Several lots, a colour each, from a `color` property on every feature. The file is [site-colours.geojson](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/places/site-colours.geojson).

```
mpw.py site --geojson site-colours.geojson -o site-assemblage.png --base aerial --imagery usgs --title "Assemblage" --subtitle "Invented lots, a colour per owner" --outlines "invented lots"
```

### Neighbourhood

![Neighbourhood map](gallery/site-neighbourhood.jpg)

The same lots in a wider frame, neighbours in thin lines.

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site-neighbourhood.png --base aerial --imagery usgs --bbox=-105.2181,39.7726,-105.1979,39.7886 --title "Neighbourhood" --subtitle "Invented lots" --outlines "invented lots"
```

### Setting

![Setting map](gallery/site-setting.jpg)

Where the site sits: shaded relief of the wider area with named places, from [site-places.csv](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/places/site-places.csv).

```
mpw.py relief --bbox=-105.302,39.708,-105.114,39.853 --look relief --places site-places.csv --title "Setting" -o site-setting.png
```

## Invented worlds

### The Elder Coasts

![The Elder Coasts](gallery/fic-elder-coasts.jpg)

The fantasy style: drawn peaks, forest clumps, shore ripples, compass rose. Names from a soft sound pattern.

```
mpw.py gen world --seed 11 --cells 30000 --style soft --out elf
mpw.py render elf --style fantasy --title "The Elder Coasts" -o fic-elder-coasts.png
```

### The Elder Coasts, closer

![The Elder Coasts, closer](gallery/fic-elder-region.jpg)

A region zoomed from the world above. Peaks grow with the map scale.

```
mpw.py gen region --parent elf --out elfreg
mpw.py render elfreg --style fantasy --title "The Elder Coasts: the Inner Sea" -o fic-elder-region.png
```

### The Broken Marches

![The Broken Marches](gallery/fic-broken-marches.jpg)

Same fantasy style, harsh names, a broken coast.

```
mpw.py gen world --seed 42 --cells 30000 --style harsh --out dwarf
mpw.py render dwarf --style fantasy --title "The Broken Marches" -o fic-broken-marches.png
```

### Qaddar Isles

![Qaddar Isles](gallery/fic-qaddar.jpg)

Satellite look with the warm and cold ocean currents.

```
mpw.py gen world --seed 88 --cells 30000 --style desert --out sand
mpw.py render sand --style satellite --currents --title "Qaddar Isles" -o fic-qaddar.png
```

### Dunmark, topographic

![Dunmark, topographic](gallery/fic-topo.jpg)

Topographic: height tints and hillshade.

```
mpw.py gen world --seed 42 --cells 30000 --style nordic --out topo
mpw.py render topo --style topographic --title Dunmark -o fic-topo.png
```

### Frostmark

![Frostmark](gallery/fic-frostmark.jpg)

Atlas look on an arctic world hook.

```
mpw.py gen world --seed 5 --cells 30000 --hook arctic --style nordic --out ice
mpw.py render ice --style atlas --title Frostmark -o fic-frostmark.png
```

### Six styles, one world

![Six styles, one world](gallery/fic-styles.jpg)

One recipe in every world style.

```
mpw.py sheet elf --cols 3 -o fic-styles.png
```

### A walled city

![A walled city](gallery/fic-city.jpg)

Streets, lots with roofs, a wall with towers, a river with bridges, docks.

```
mpw.py gen city --seed 9 --bands 7 --sea 1.57 --river 0.4 --out city
mpw.py render city --style fantasy -o fic-city.png
```

### Hexcrawl sandbox

![Hexcrawl sandbox](gallery/fic-hexcrawl.jpg)

Terrain patches lettered A to Z, keyed hexes, landmarks; writes a sandbox.json.

```
mpw.py gen hexcrawl --seed 4 --cols 24 --rows 18 --out hex
mpw.py render hex -o fic-hexcrawl.png
```

### Old-school dungeon

![Old-school dungeon](gallery/fic-dungeon-old.jpg)

Cyclic lock-and-key dungeon in the old-school blue look.

```
mpw.py gen dungeon --seed 3 --method cyclic --branches 4 --out cyc
mpw.py render cyc --style old-school -o fic-dungeon-old.png
```

### Vellum dungeon

![Vellum dungeon](gallery/fic-dungeon-vellum.jpg)

BSP dungeon in the black and white vellum look.

```
mpw.py gen dungeon --seed 5 --method bsp --out bsp
mpw.py render bsp --style vellum -o fic-dungeon-vellum.png
```

### Lava cave

![Lava cave](gallery/fic-lava-cave.jpg)

A lava cave: smooth walls, glowing lava, ledges.

```
mpw.py gen dungeon --seed 13 --method cave --cave-type lava --w 60 --h 45 --out lava
mpw.py render lava -o fic-lava-cave.png
```

### Battle map with a road

![Battle map with a road](gallery/fic-battle-road.jpg)

Battle map: trees, boulders, ruined walls, torchlight and a road.

```
mpw.py gen battle --seed 7 --road --out road
mpw.py render road -o fic-battle-road.png
```

### Swamp battle map

![Swamp battle map](gallery/fic-battle-swamp.jpg)

Swamp biome: open water, reeds and banks.

```
mpw.py gen battle --seed 7 --biome swamp --out swamp
mpw.py render swamp -o fic-battle-swamp.png
```

### Star sector

![Star sector](gallery/fic-sector.jpg)

A subsector: star colours, world symbols, starports, routes by jump.

```
mpw.py gen sector --seed 12 --out sub
mpw.py render sub -o fic-sector.png
```

### Star system chart

![Star system chart](gallery/fic-system.jpg)

A star system on a log distance axis, with the habitable zone, snow line and data table.

```
mpw.py gen system --seed 4 --out sys
mpw.py render sys -o fic-system.png
```

### Star system, to scale

![Star system, to scale](gallery/fic-system-top.jpg)

The same system from above, to scale, with an inner-system inset.

```
mpw.py render sys --view scale -o fic-system-top.png
```

### Ship deck plan

![Ship deck plan](gallery/fic-deck.jpg)

A two-deck ship plan: rooms by function, doors, airlock, lift.

```
mpw.py gen deck --seed 3 --out deck
mpw.py render deck -o fic-deck.png
```

### Ocean world

![Ocean world](gallery/fic-ocean-globe.jpg)

An ocean planet with clouds as a lit globe, texture beside it.

```
mpw.py gen planet --seed 6 --kind ocean --clouds --out pl
mpw.py render pl --view globe -o fic-ocean-globe.png
```

### Gas giant

![Gas giant](gallery/fic-gas-globe.jpg)

A gas giant globe with bands and a storm.

```
mpw.py gen planet --seed 9 --kind gas --out gas
mpw.py render gas --view globe -o fic-gas-globe.png
```

### Survey chart

![Survey chart](gallery/fic-survey.jpg)

A world in the star-chart look, for a sci-fi colony.

```
mpw.py gen world --seed 31 --cells 30000 --style latinate --out alien
mpw.py render alien --style star-chart --title "Survey Chart: Kepler-c Colony" -o fic-survey.png
```

## Game maps and climate

More generators and the rest of the commands: [Generate game maps](Generate-Game-Maps).

### Metroidvania world

![Metroidvania world](gallery/game-metroidvania.png)

Areas behind ability gates; the legend says where each ability is found and what it opens.

```
mpw.py gen metroidvania --seed 3 --out mv
mpw.py render mv -o game-metroidvania.png
```

### Metro diagram

![Metro diagram](gallery/game-metro.png)

Five lines on 45-degree angles; every station label placed clear of the others and of the canvas edge.

```
mpw.py gen metro --seed 4 --lines 5 --out metro
mpw.py render metro -o game-metro.png
```

### Koppen climates

![Koppen climates](gallery/fic-koppen.jpg)

A climate model 2 world coloured by Koppen-Geiger class, with monsoon, savanna and dry-winter climates from the seasonal rain.

```
mpw.py gen world --seed 7 --cells 3000 --out w7
mpw.py render w7 --style koppen --title "Koppen climates" -o fic-koppen.png
```

### Political realms

![Political realms](gallery/game-realms.png)

Six realms grown from the cities of that world by travel cost.

```
mpw.py gen realms --parent w7 --count 6 --out realms
mpw.py render realms -o game-realms.png
```

### Run node map

![Run node map](gallery/game-nodemap.png)

Floors of rooms on non-crossing paths to a boss.

```
mpw.py gen nodemap --seed 4 --out run
mpw.py render run -o game-nodemap.png
```

### Skirmish arena

![Skirmish arena](gallery/game-skirmish.png)

A two-player map with fair starts and resources.

```
mpw.py gen skirmish --seed 4 --players 2 --out arena
mpw.py render arena -o game-skirmish.png
```

### Maze

![Maze](gallery/game-maze.png)

Recursive backtracker, with the solution drawn.

```
mpw.py gen maze --seed 4 --algo backtracker --out maze
mpw.py render maze -o game-maze.png
```

## Geologic maps

How they are made and what the symbols mean: [Geologic maps](Geologic-Maps).

### Bedrock geologic map

![Geologic map with cross-section](gallery/geo-map.png)

Folded, faulted layers cut by the land surface: contacts bend across the valley, the fault offsets them, a granite pluton cuts them and alluvium fills the valley floor. Strike and dip, the section A-A' and the stratigraphic column come from the same model.

```
mpw.py gen geology --seed 3 --out geo
mpw.py render geo -o geo-map.png
```

### Block diagram

![Geologic block diagram](gallery/geo-block.png)

The same ground as a block with two cut faces. `block.obj` holds it as a vertex-coloured mesh for polywright.

```
mpw.py gen geology --seed 3 --out geo
(open geo/block.svg, or geo/block.obj in a 3D tool)
```

### Plate tectonic map

![Plate tectonic map](gallery/geo-tectonic.png)

The plates under a generated world: convergent boundaries with subduction teeth, divergent and transform boundaries, arc volcanoes and plate motion.

```
mpw.py gen world --seed 7 --out w
mpw.py gen tectonic --seed 1 --parent w --out tect
mpw.py render tect -o geo-tectonic.png
```

## 3D maps

Five 3D looks from one seeded world and one city, as the recipes in [3d-map-types.md](https://github.com/m4bwav/mapwright/blob/main/references/3d-map-types.md) describe. mapwright wrote the heightmaps and the city; [render3d.py](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/tools/render3d.py) (numpy, Pillow, matplotlib, about a minute for all five) drew them. Building heights in the city picture are invented by the script (taller toward the centre); gen city writes footprints, not heights.

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o h257.png --size 257
mpw.py export w --to godot -o h65.png --size 65
mpw.py export w --to godot -o h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py . c out
```

### Raytraced terrain

![Raytraced terrain](gallery/3d-raytraced-terrain.jpg)

### Stylized city

![Stylized city](gallery/3d-stylized-city.jpg)

### Extruded hexbin

![Extruded hexbin](gallery/3d-extruded-hexbin.jpg)

### Voxel

![Voxel](gallery/3d-voxel.jpg)

### Low-poly

![Low-poly](gallery/3d-low-poly.jpg)
