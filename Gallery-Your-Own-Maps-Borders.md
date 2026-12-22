[Back to your own maps](Gallery-Your-Own-Maps)

Maps that came with borders and kept them. How it works: [Import a map](Import-Maps#borders-and-capitals).

## Borders read off a picture

**The picture.** A finished map with six kingdoms and dashed borders. It stands in for a map from another tool.

![A map with six kingdoms](gallery/borders-picture.jpg)

```sh
python scripts/mpw.py gen world --seed 17 --cells 5000 --out w17
python scripts/mpw.py gen realms --seed 1 --parent w17 --count 6 --out r17
python scripts/mpw.py render w17 --style atlas --realms r17 -o kingdoms.png
```

**Read back and redrawn** (1.22.0). The coast and the borders come from the picture. Its lettering is not read, so the kingdoms are numbered and the towns are new. This is a good case: 99 percent of the land fell in the right kingdom, against 86 percent on average over 12 maps.

![The same six kingdoms in the fantasy style](gallery/borders-picture-read.jpg)

```sh
python scripts/mpw.py import kingdoms.png --border-colour "#7b2d62" --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --out read
python scripts/mpw.py gen realms --parent read --out readr
python scripts/mpw.py render read --style fantasy --realms readr -o read.png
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
