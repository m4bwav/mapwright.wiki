[Back to your own maps](Gallery-Your-Own-Maps)

Finished pictures that became mapwright folders. Maps saved by other programs are on [their own page](Gallery-Your-Own-Maps-Exports).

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

**Peaks found.** 84 of the drawn peaks were found by their shape, and both ranges stand where they were drawn.

![Estimated heights with the peaks found](gallery/import-symbols-on.jpg)

```sh
python scripts/mpw.py import symbols.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --out on
python scripts/mpw.py render on --style topographic -o on.png
```

## Round humps become high ground

**The picture.** The same flat map, with its mountains drawn as round humps.

![A flat map with round humps](gallery/humps-picture.jpg)

```sh
python scripts/mpw.py render flat.png --mountains "#bab0a8" --mountains "#a89f98" --mountains "#958d87" --tol 12 --ignore 0,660,225,1000 --peaks hump -o humps.png
```

**Humps found** (1.29.0). 121 mountain symbols were found, and the great range in the north-east stands where it was drawn. The small range in the south-west was missed.

![Heights estimated from the round humps](gallery/humps-read.jpg)

```sh
python scripts/mpw.py import humps.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,660,225,1000 --ignore 862,947,1000,1000 --cells 6000 --out hon
python scripts/mpw.py render hon --style topographic -o hon.png
```

## A map drawn in ink

**The picture.** Ink on paper: the sea has the same colour as the land, and only the coast line parts them. It stands in for a drawn or scanned map.

![An ink map on parchment](gallery/outline-drawn.jpg)

```sh
python scripts/mpw.py gen world --seed 20 --cells 5000 --out isles
python scripts/mpw.py render isles --style fantasy -o drawn.png
```

**The world read from it** (1.38.0). The coasts, rivers, lakes, 60 mountain symbols and 110 hill symbols come from the drawing. Heights are estimated from them. Towns, roads and names are new, and so are the six kingdoms.

![The ink map as a world with heights and kingdoms](gallery/outline-inked.jpg)

```sh
python scripts/mpw.py import drawn.png --outline --river-colour "#46607a" --ignore 0,0,265,70 --ignore 905,5,997,97 --ignore 0,768,132,1000 --ignore 860,945,1000,1000 --km 1000 --out inked
python scripts/mpw.py gen realms --parent inked --count 6 --out crowns
python scripts/mpw.py render inked --style topographic --realms crowns -o inked.png
```
