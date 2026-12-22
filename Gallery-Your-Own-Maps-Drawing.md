[Back to your own maps](Gallery-Your-Own-Maps)

Mountains, forests, numbered hexes and one hex opened into small ones.

## Mountains and forests on a flat map

**Before.** A flat-coloured map with labels, roads and a legend.

![Flat map before](gallery/picture-before.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py render flat --style atlas --title "Flat map" -o flat.png
```

**After.** Drawn peaks and trees in the colours named on the command line. Labels, roads in ink, rivers and coast stay clear.

![The same map with drawn mountains and forests](gallery/picture-symbols.jpg)

```sh
python scripts/mpw.py render flat.png --mountains "#bab0a8" --mountains "#a89f98" --mountains "#958d87" --forest "#5f7f5a" --forest "#4f8a63" --forest "#3f7f4a" --tol 12 --ignore 0,660,225,1000 -o symbols.png
```

**The symbols alone.** A clear layer of the same size, to lay over the map in a drawing program.

![Symbols on a clear layer](gallery/picture-layer.png)

```sh
python scripts/mpw.py render flat.png --mountains "#bab0a8" --mountains "#a89f98" --mountains "#958d87" --forest "#5f7f5a" --forest "#4f8a63" --forest "#3f7f4a" --tol 12 --ignore 0,660,225,1000 --layer -o layer.png
```

## Symbols placed by the import

**No area was named** (1.31.0). `import` found the high ground from the shading of the picture, and the symbols follow it. The picture before is with [heights read from light and shadow](Gallery-Your-Own-Maps-Colours#heights-read-from-light-and-shadow).

![A shaded map with symbols placed by the import](gallery/symbols-from.jpg)

```sh
python scripts/mpw.py gen world --seed 8 --cells 6000 --out w8
python scripts/mpw.py render w8 --style atlas -o shaded.png
python scripts/mpw.py import shaded.png --shaded-relief --high-m 5000 --ignore 0,0,205,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --out relief
python scripts/mpw.py render shaded.png --symbols-from relief --ignore 0,0,205,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 -o symbols-from.png
```

## Hexes over a finished map

**A world in 50 km hexes**, numbered like a hexcrawl. The grid lies under the labels, and `--hex-table` lists what each hex holds.

![World map with numbered hexes](gallery/hexes-world.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py render flat --style atlas --title "Flat map" --hexes 50km --hex-table hexes.csv -o hexes-world.png
```

**A city in 100 m hexes.**

![City map with numbered hexes](gallery/hexes-city.jpg)

```sh
python scripts/mpw.py gen city --seed 5 --sea 90 --river 20 --out port
python scripts/mpw.py render port --hexes 100m -o hexes-city.png
```

## One hex in detail

**Hex 1208 of a world in 6.25 km hexes.** Land, roads and the town are read off the world. Pale hexes belong to the neighbour they lie on.

![One hex of a world map in small hexes](gallery/subhex-world.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 20000 --out fine
python scripts/mpw.py gen hexcrawl --parent fine --hex-size 50km --hex 1208 --ratio 8 --out hex-1208
python scripts/mpw.py render hex-1208 -o subhex-world.png
```

**Hex 0807 of a hexcrawl in 1 mile hexes.** Most of it keeps the parent's heath, and marsh and grassland come in from the neighbours.

![One hex of a hexcrawl in small hexes](gallery/subhex-hexcrawl.jpg)

```sh
python scripts/mpw.py gen hexcrawl --seed 7 --out reach
python scripts/mpw.py gen hexcrawl --parent reach --hex 0807 --out hex-0807
python scripts/mpw.py render hex-0807 -o subhex-hexcrawl.png
```
