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

## Borders that stay

**Four countries from a GeoJSON file.** The coast, the towns and the borders come from the file. Heights, rivers and forests are filled in.

![Four countries in the fantasy style](gallery/import-countries.jpg)

Save this as `countries.geojson`:

```json
{"type": "FeatureCollection", "features": [
{"type": "Feature", "properties": {"kind": "country", "name": "Harrowmark"}, "geometry": {"type": "Polygon", "coordinates": [[[2,50],[5,52.5],[9,53],[12,52],[13,50],[12,48.5],[13,47],[10,46.5],[8,47.5],[5,46],[3,47],[2,50]]]}},
{"type": "Feature", "properties": {"kind": "country", "name": "Estwater"}, "geometry": {"type": "Polygon", "coordinates": [[[12,52],[15,53.5],[19,52.5],[21,50],[20,47.5],[17,46.5],[15,47.5],[13,47],[12,48.5],[13,50],[12,52]]]}},
{"type": "Feature", "properties": {"kind": "country", "name": "Low Calder"}, "geometry": {"type": "Polygon", "coordinates": [[[3,47],[5,46],[8,47.5],[10,46.5],[13,47],[12.5,44.5],[10,42],[7,41.5],[4,43],[3,47]]]}},
{"type": "Feature", "properties": {"kind": "country", "name": "The Reach"}, "geometry": {"type": "Polygon", "coordinates": [[[13,47],[15,47.5],[17,46.5],[20,47.5],[21.5,45],[20,42],[16,41],[14,42.5],[12.5,44.5],[13,47]]]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Harrow", "capital": "yes"}, "geometry": {"type": "Point", "coordinates": [6,49.5]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Estmouth", "capital": "yes"}, "geometry": {"type": "Point", "coordinates": [18.5,51.5]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Calder", "population": 40000}, "geometry": {"type": "Point", "coordinates": [6,43]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Farhold", "population": 9000}, "geometry": {"type": "Point", "coordinates": [18,43]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Midford", "population": 25000}, "geometry": {"type": "Point", "coordinates": [14.5,45]}}
]}
```

```sh
python scripts/mpw.py import countries.geojson --cells 8000 --out lands
python scripts/mpw.py render lands --style fantasy -o lands.png
```

**The same map as realms.** Names, borders and capitals are the ones in the file.

![The four countries with their own borders](gallery/import-borders.jpg)

```sh
python scripts/mpw.py gen realms --parent lands --out kept
python scripts/mpw.py render kept -o kept.png
```

**On the drawn map.** The same borders and names in the fantasy style (1.21.0).

![The four countries on the fantasy map](gallery/import-realms-fantasy.jpg)

```sh
python scripts/mpw.py render lands --style fantasy --realms kept -o lands-realms.png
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
