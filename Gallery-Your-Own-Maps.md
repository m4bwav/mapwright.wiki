[Back to the gallery](Gallery)

Maps that began as a finished picture or as the export of another tool. How it works: [Import a map](Import-Maps) and [Draw on your map](Draw-On-Your-Map).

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

## A finished picture, imported

**The picture.** It stands in for a map from another tool.

![The picture to import](gallery/import-before.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py render old -o drawn.png
```

**Redrawn by hand, as it were.** The coast, lakes and rivers come from the picture. The mountains stand in the boxes given with `--mountain-box`.

![Imported map in the fantasy style](gallery/import-fantasy.jpg)

```sh
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --mountain-box 590,125,685,300 --mountain-box 545,300,670,430 --mountain-box 520,430,600,545 --mountain-box 330,700,395,800 --mountain-box 225,800,370,935 --title "The Seven Reaches" --out mine
python scripts/mpw.py render mine -o mine-fantasy.png --style fantasy
```

**With estimated heights.** The picture holds no heights; these are worked out from the coast, the rivers and the boxes.

![Imported map with estimated heights](gallery/import-heights-marked.jpg)

```sh
python scripts/mpw.py render mine -o mine.png
```

**Its climate.** Koppen classes from the coast, the latitude and the estimated heights.

![Koppen climates of the imported map](gallery/import-koppen.jpg)

```sh
python scripts/mpw.py render mine -o mine-koppen.png --style koppen
```

## Exports of Watabou's generators

**A coastal city** from [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator). [This city](https://watabou.github.io/city-generator/?size=15&seed=12345), exported as JSON.

![Imported city](gallery/import-city.jpg)

```sh
python scripts/mpw.py import brightwood.json --out city
python scripts/mpw.py render city --style fantasy -o import-city.png
```

**A dungeon** from [One Page Dungeon](https://watabou.itch.io/one-page-dungeon): [crypt_of_keverr.json](https://github.com/rendall/one-page-dungeon-navigator/blob/master/static/dungeons/crypt_of_keverr.json).

![Imported dungeon](gallery/import-dungeon.jpg)

```sh
python scripts/mpw.py import crypt_of_keverr.json --out crypt
python scripts/mpw.py render crypt -o import-dungeon.png
```

**Its player copy**, without the secret doors and the notes.

![Player copy](gallery/import-dungeon-players.jpg)

```sh
python scripts/mpw.py export crypt --to player -o crypt-players
python scripts/mpw.py render crypt-players -o import-dungeon-players.png
```
