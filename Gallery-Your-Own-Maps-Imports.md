[Back to your own maps](Gallery-Your-Own-Maps)

Finished pictures and Watabou exports that became mapwright folders.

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

**Plates that would explain it.** Fitted to the mountains and coasts of the picture: one plausible answer among many.

![Plates fitted to the imported map](gallery/import-plates.jpg)

```sh
python scripts/mpw.py gen tectonic --parent mine --out mine-plates
python scripts/mpw.py render mine-plates -o import-plates.png
```

**The same land with five plates.**

![Five plates fitted to the imported map](gallery/import-plates-few.jpg)

```sh
python scripts/mpw.py gen tectonic --parent mine --plates 5 --out mine-plates-5
python scripts/mpw.py render mine-plates-5 -o import-plates-few.png
```

## Drawn peaks become high ground

**The picture.** A flat map with drawn peaks. It holds no heights.

![A flat map with drawn peaks](gallery/picture-symbols.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py render flat --style atlas --title "Flat map" -o flat.png
python scripts/mpw.py render flat.png --mountains "#bab0a8" --mountains "#a89f98" --mountains "#958d87" --forest "#5f7f5a" --forest "#4f8a63" --forest "#3f7f4a" --tol 12 --ignore 0,660,225,1000 -o symbols.png
```

**Peaks left out.** Heights from the coast and the rivers alone: an even upland.

![Estimated heights with the peaks left out](gallery/import-symbols-off.jpg)

```sh
python scripts/mpw.py import symbols.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --no-find-mountains --out off
python scripts/mpw.py render off --style topographic -o off.png
```

**Peaks found.** 85 of the drawn peaks were found by their shape, and both ranges stand where they were drawn.

![Estimated heights with the peaks found](gallery/import-symbols-on.jpg)

```sh
python scripts/mpw.py import symbols.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --out on
python scripts/mpw.py render on --style topographic -o on.png
```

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
