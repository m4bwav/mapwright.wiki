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

**Read back and redrawn** (1.22.0). The coast and the borders come from the picture. Its lettering is not read, so the kingdoms are numbered and the towns are new. This is a good case: 98 percent of the land fell in the right kingdom, against 86 percent on average over 12 maps.

![The same six kingdoms in the fantasy style](gallery/borders-picture-read.jpg)

```sh
python scripts/mpw.py import kingdoms.png --border-colour "#7b2d62" --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --out read
python scripts/mpw.py gen realms --parent read --out readr
python scripts/mpw.py render read --style fantasy --realms readr -o read.png
```

**With its own names** (1.23.0). The names were read off the picture by eye and listed with their pixels, so the kingdoms, towns and ranges are the ones of the original.

![The six kingdoms with their own names](gallery/borders-picture-named.jpg)

Save this as `places.csv`:

```
kind,x,y,name
realm,240,310,Zikaa
realm,590,325,Saabunaam
realm,475,515,Kaataa
realm,180,600,Kutu
realm,345,740,Shaaha
realm,720,775,Qizi
city,200,335,Uvervovor
city,463,564,Ebodevira
city,532,616,Lenuostra
city,427,680,Cemsiostra
city,772,846,Iaripus
city,779,129,Daneu
town,226,174,Naseisaostra
town,185,197,Piopa
town,263,281,Susinionvira
town,376,341,Vuviocar
town,525,352,Luculita
town,553,305,Lemioruna
town,614,390,Lunianlita
town,792,209,Tiorubia
town,107,550,Lomioseostra
town,182,561,Quini
town,150,615,Biasrevira
town,576,657,Bilo
town,501,884,Tiasfinquolita
village,663,867,Piosnun
village,648,925,Coo
village,889,115,Bitio
range,535,473,Pidepesia
range,120,325,Iasiofeo
sea,950,428,Inin
```

```sh
python scripts/mpw.py import kingdoms.png places.csv --border-colour "#7b2d62" --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --title "The six kingdoms" --out named
python scripts/mpw.py gen realms --parent named --out namedr
python scripts/mpw.py render named --style fantasy --realms namedr -o named.png
```

## Borders from names alone

**Six kingdoms, no borders** (1.28.0). The same world, drawn without its borders. Only the names of the kingdoms and six towns were listed, and the borders were worked out from there. Compare them with the first picture on this page.

![Six kingdoms with borders grown from their names](gallery/borders-names-only.jpg)

Save this as `names.csv`:

```
kind,x,y,name
realm,240,310,Zikaa
realm,590,325,Saabunaam
realm,475,515,Kaataa
realm,180,600,Kutu
realm,345,740,Shaaha
realm,720,775,Qizi
city,200,335,Uvervovor
city,463,564,Ebodevira
city,532,616,Lenuostra
city,427,680,Cemsiostra
city,772,846,Iaripus
city,779,129,Daneu
```

```sh
python scripts/mpw.py render w17 --style atlas -o plain.png
python scripts/mpw.py import plain.png names.csv --ignore 0,0,180,52 --ignore 947,5,997,77 --ignore 0,640,225,1000 --ignore 862,947,1000,1000 --cells 8000 --title "Six kingdoms by name" --out grown
python scripts/mpw.py gen realms --parent grown --out grownr
python scripts/mpw.py render grown --style fantasy --realms grownr -o grown.png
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
