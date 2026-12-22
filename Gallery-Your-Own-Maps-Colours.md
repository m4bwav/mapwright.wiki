[Back to your own maps](Gallery-Your-Own-Maps)

Maps that say something with their colours, and what `import` reads from them. How it works: [Import a map](Import-Maps).

## Heights read from the colours

**The picture.** A map in height tints with a hillshade. It stands in for a map from another tool.

![A map in height tints](gallery/tints-picture.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out w7
python scripts/mpw.py render w7 --style topographic -o tinted.png
```

**Redrawn by hand, as it were** (1.25.0). The colours of the legend were given with their heights, so both ranges stand where the tints put them. The towns and names are new.

![The same land in the fantasy style](gallery/tints-read.jpg)

```sh
python scripts/mpw.py import tinted.png --height-colours "#8fbf7f=0,#b5d38f=200,#e3e2a0=500,#d9b77a=1000,#b88a5a=2000,#a07860=3000,#f2f0ee=4500" --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --out heights
python scripts/mpw.py render heights --style fantasy -o heights.png
```

## Heights read from light and shadow

**The picture.** An atlas map with a soft hillshade. Its colours show biomes, not heights. It stands in for a map from another tool.

![An atlas map with a soft hillshade](gallery/shading-picture.jpg)

```sh
python scripts/mpw.py gen world --seed 8 --cells 6000 --out w8
python scripts/mpw.py render w8 --style atlas -o shaded.png
```

**Heights from the shading** (1.30.0). The two northern ranges and the ridge in the middle stand where the shadows put them. The southern land came out rougher than it was. The towns and names are new.

![Heights estimated from the shading](gallery/shading-read.jpg)

```sh
python scripts/mpw.py import shaded.png --shaded-relief --high-m 5000 --ignore 0,0,205,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --out relief
python scripts/mpw.py render relief --style topographic -o relief.png
```

## Biomes read from the colours

**The picture.** A map that paints its forests, deserts and high rock. It stands in for a map from another tool.

![A map with painted biomes](gallery/biomes-picture.jpg)

```sh
python scripts/mpw.py gen world --seed 13 --out w13
python scripts/mpw.py render w13 --style atlas -o painted.png
```

**Its legend** (1.27.0). `read` lists the colour of each swatch, so nobody has to pick them by hand.

```sh
python scripts/mpw.py read painted.png
```

**Imported** (1.26.0). The rock, the forests and the deserts stay where they were painted. The towns and names are new.

![The imported map with the same biomes](gallery/biomes-read.jpg)

```sh
python scripts/mpw.py import painted.png --biome-colours "#c9c7a7=tundra,#5f7f5a=taiga,#c8c58a=grassland,#d8cfae=cold desert,#7fa26a=forest,#4f8a63=temperate rainforest,#e6d29a=desert,#cfc077=savanna,#8fae5a=tropical seasonal forest,#3f7f4a=jungle,#b9b2a6=rock" --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --out biomes
python scripts/mpw.py render biomes --style atlas -o biomes.png
```
