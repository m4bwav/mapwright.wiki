Added in 1.6.0; `--ignore` in 1.6.1; Watabou dungeons and cities in 1.7.0, villages in 1.43.0; `--km` in 1.8.0; estimated heights in 1.9.0. `import` turns a map you already have into a world folder, so every world command runs on it: restyle it, zoom into a region, give it a climate, roads, realms and travel times.

To add drawn mountains and trees to the picture itself, without importing it, see [Draw on your map](Draw-On-Your-Map).

## Mark the picture in your browser

Added in 1.33.0. This is the easy way: no pixels to count.

![The page: a map picture with the legend boxed and a town named](gallery/marks-page.jpg)

```sh
python scripts/mpw.py serve my-map.png --out mine --open
```

1. **Not map**: drag a box around the legend, title, compass and scale bar.
2. **Place**: click a town, or anywhere in a realm, and type its name. Names you leave out are made up. **Find the towns** marks every round dot for you (1.39.0): click a name field to see that town up close, type, and press Enter for the next.
3. **Scale**: drag along the scale bar and give its length.
4. **Mountains**: drag an outline around each range, or tick the box if the map shows relief by light and shadow.
5. **Sea colour** and **Borders**: click them if the sea is not blue, or to keep the borders of realms.
6. Press Import. The page shows the new map and what it read, estimated and filled in. Change the marks and import again until it fits.

- Your picture is never changed. The marks are kept beside the new folder in `mine-marks.csv` and `mine-marks.geojson`.
- The page also shows the command it ran, so you can repeat it or add options.
- To change the imported map afterwards, [draw on it](Edit-A-World#draw-on-the-map): `serve mine --edit --in-place --open`.
- The page runs on your computer only and loads nothing from the internet.

## An example from start to end

**The map to import.** A finished picture with labels, roads, a legend, a title, a scale bar and a north arrow. It stands in for a map from another tool.

![A finished map picture](gallery/import-before.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py render old -o drawn.png
```

Import it. Each `--ignore` is a box in pixels around the title, the north arrow, the legend and the scale bar; without them those boxes come in as land. Each `--mountain-box` is a box around mountains.

```sh
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --mountain-box 590,125,685,300 --mountain-box 545,300,670,430 --mountain-box 520,430,600,545 --mountain-box 330,700,395,800 --mountain-box 225,800,370,935 --title "The Seven Reaches" --out mine
```

```text
wrote mine: 16129 cells, 44% land, 56 rivers, 18 lakes, 86 settlements, 95 roads in 3.8 s
scale:     1,000 km across (assumed; --km states the real width)
imported:  coast, lakes, rivers, mountains
computed:  names, settlements, climate, biomes, roads
estimated: heights
filled in: latitude, plates, scale
drawn rivers: 194 cells; 22 gaps bridged, 10 carried on to water; bed lowered in 0 cells, at most 0 m
note: heights are an estimate from the coast, the rivers and the mountain marks, not a reading of the map; relief and climate follow it
note: 2141 specks under 50 pixels dropped (--min-px)
```

The coast, lakes and rivers come from the picture. Names and towns are new, because lettering is not read. The heights are an estimate, explained below. Against the world the picture was made from, land and sea agree on 98 percent of cells.

**The imported map in the fantasy style.** Same coast and lakes, redrawn.

![The imported map, fantasy style](gallery/import-fantasy.jpg)

```sh
python scripts/mpw.py render mine -o mine-fantasy.png --style fantasy
```

**Climate on the imported map.** Koppen classes computed from the coast, the latitude band and the estimated heights.

![Koppen climates of the imported map](gallery/import-koppen.jpg)

```sh
python scripts/mpw.py render mine -o mine-koppen.png --style koppen
```

Regions and kingdoms grow on it the same way: `zoom mine --out part` and `gen realms --parent mine --seed 1 --out realms`.

## Maps drawn in lines

On an ink map the sea has the colour of the land. Add `--outline` (1.36.0): the sea is then what can be reached from the edge of the picture without crossing a line.

```sh
python scripts/mpw.py import drawn.png --outline --river-colour "#46607a" --ignore 0,0,265,70 --ignore 905,5,997,97 --ignore 0,768,132,1000 --ignore 860,945,1000,1000 --km 1000 --out inked
```

[See the map before and after](Gallery-Your-Own-Maps-Imports#a-map-drawn-in-ink).

- Draw each box around the border of a legend or title, not inside it.
- Small gaps in the coast are closed. If land is missing, raise `--gap PX`. If two islands grew together, lower it.
- If land runs off the picture, or a lake should be water, name a pixel in every sea and lake: `--sea-at 40,500 --sea-at 310,220`. Once you name one, only the named waters are water.
- `--river-colour` (1.37.0) is the colour the rivers are drawn in. Lines of that colour become rivers, and a closed one becomes a lake. It also helps on coloured maps whose rivers are thin or not blue. Leave it out when rivers have the same ink as roads: new rivers are then computed from the estimated heights.
- Very small islands are dropped, because the inside of a letter looks like one. Lower `--min-px` to keep them.

On the marking page, tick "The coast is a drawn line" and click the waters with the Water tool. The Rivers tool picks the colour of the rivers.

On twelve test pictures 1000 pixels wide, land and sea came out right on 97 to 99.7 percent of cells.

## Borders and capitals

Added in 1.20.0. A map that has borders keeps them:

- GeoJSON polygons with `kind` set to `country`, `state`, `realm` or `kingdom`, and a `name`.
- The states of an Azgaar map, from the `.map` save or the JSON export.

```sh
python scripts/mpw.py import my.map cells.geojson --out mine
python scripts/mpw.py gen realms --parent mine --out realms
```

A map without borders gets grown ones. They start from its marked capitals, then from its largest towns. Name the towns yourself with `--capitals`:

```sh
python scripts/mpw.py gen realms --parent mine --capitals "Harrow;Midford" --out two
```

On a picture, name the colour of the border lines (1.22.0). They may be solid or dashed:

```sh
python scripts/mpw.py import map.png --border-colour "#7b2d62" --ignore 0,640,225,1000 --out mine
```

The areas between the lines become realms. They are numbered, unless you [list the names](#names-from-a-picture). Give an `--ignore` box for the legend and the title, and raise `--tol` above 40 when a thin line is only partly picked up. Look at the result before you use it: on 12 test maps 86 percent of the land fell in the right realm on average, and 58 percent on the worst. The lines need a colour of their own, unlike the roads and the lettering.

[See examples](Gallery-Your-Own-Maps-Borders).

## Names from a picture

Added in 1.23.0. The program does not read lettering. Write down what the picture says, one name a line, with the pixel it stands at:

```
kind,x,y,name,population
capital,200,335,Uvervovor,
town,263,281,Susinionvira,4000
realm,240,310,Zikaa,
range,120,325,Iasiofeo,
```

```sh
python scripts/mpw.py import map.png places.csv --border-colour "#7b2d62" --out mine
```

- Kinds: `capital`, `city`, `town`, `village`, `realm`, `river`, `lake`, `sea`, `ocean`, `land`, `range`. The population column may be left out.
- Point at the dot of a town, and anywhere inside a realm. With no `--border-colour`, realms [grow from their names](#realms-by-name).
- Two rows with the same realm name join their areas. That mends a realm that was split at a narrow neck.
- A river, lake, sea or range takes the nearest one of its kind. A `range` also raises the ground there.
- The command lists every name it found no feature for.

**Let it find the towns** (1.39.0). No need to measure each dot:

```sh
python scripts/mpw.py read map.png --towns towns.csv --ignore 0,720,143,1000
```

This writes the list with the names left empty, and `towns.png` with a numbered close-up of every dot. Fill in the names, delete rows that are no town, add any that were missed, and import. A town left without a name gets a new one. It looks for round, dark, filled dots, so rings, squares and little houses are not found. On clean maps 93 to 99 percent of the finds were right. On maps full of drawn trees it was little more than half, so look at the close-ups. [See an example](Gallery-Your-Own-Maps-Imports#towns-found-by-their-dots).

An AI agent that can see the picture can write the list for you. Check a few points first. [See an example](Gallery-Your-Own-Maps-Borders#borders-read-off-a-picture).

## Heights from a tinted map

Added in 1.25.0. A map that goes from green lowland to brown and white peaks states its heights. Give the colours of its legend in metres:

```sh
python scripts/mpw.py import tinted.png --height-colours "#8fbf7f=0,#e3e2a0=500,#b88a5a=2000,#f2f0ee=4500" --out mine
```

- Add `--height-bands` when each colour is one flat band that starts at its height.
- A hillshade over the colours is fine. Lettering, roads and the shoreline are left out and filled in from around them.
- Ground above the top colour cannot be read.
- Biome and political colours are not heights. Do not use this on them.

On eight test maps the result followed the true heights closely (correlation 0.95, mean error about 200 m). The estimate without colours gave 0.25 and 735 m. [See an example](Gallery-Your-Own-Maps-Colours#heights-read-from-the-colours).

## Heights from shaded relief

Added in 1.30.0. Some maps show their mountains by light and shadow alone. Add `--shaded-relief`:

```sh
python scripts/mpw.py import shaded.png --shaded-relief --high-m 4000 --out mine
```

- The light is taken to come from the upper left, as on most maps. Name another corner with `--shaded-relief ne`, `sw` or `se`.
- The picture tells high ground from low. It does not tell metres: `--high-m` sets the highest ground (3000 unless given).
- Smooth plateaus and ice caps cast little shadow and come out too low.
- Do not use it on a map with drawn mountain symbols only.
- With height tints under the shading, use [`--height-colours`](#heights-from-a-tinted-map), which reads metres.

It was tried on shaded maps of nine real regions, from Cuba to Honshu. The correlation with the true heights was 0.64 on average, against 0.43 without the option. On two of the nine, Iceland and Tasmania, it was worse than without. [See an example](Gallery-Your-Own-Maps-Colours#heights-read-from-light-and-shadow).

## Realms by name

Added in 1.28.0. Many maps write the names of their kingdoms and draw no borders. List each name where it stands, and the capitals if you know them:

```
kind,x,y,name
realm,240,310,Zikaa
realm,590,325,Saabunaam
capital,200,335,Uvervovor
```

```sh
python scripts/mpw.py import map.png places.csv --out mine
python scripts/mpw.py gen realms --parent mine --out realms
```

- Each realm spreads from its name and its capital. Hills, high ground and rivers slow it down.
- The borders are a guess. On eight test maps 71 to 85 percent of the land fell in the right realm, depending on how the true borders were made.
- A name written in the sea means the nearest land. A name on two rows is one realm in two parts.

[See an example](Gallery-Your-Own-Maps-Borders#borders-from-names-alone).

## The colours of a legend

Added in 1.27.0. The options for heights and biomes want exact colours. `read` finds the swatches of the legend and lists them:

```sh
python scripts/mpw.py read painted.png
```

Its `legend` part ends with a line to paste, shortened here:

<!-- outputs: skip (a shortened excerpt) -->
```text
"for_import": "#c9c7a7=?,#5f7f5a=?,#c8c58a=?,#d8cfae=?,..."
```

- Put in the name of each swatch, or its metres for `--height-colours`. Leave out the water.
- Count the swatches: a JPEG can lose some. `--legend x0,y0,x1,y1`, in pixels, looks closer inside a box.
- Smooth colour bars and round swatches are not read.

On 72 test legends it found 99 percent of the swatches in a clean picture and 92 percent in a good JPEG. [See an example](Gallery-Your-Own-Maps-Colours#biomes-read-from-the-colours).

## Biomes from a painted map

Added in 1.26.0. A map that paints forest, desert and grassland keeps them when you name its colours:

```sh
python scripts/mpw.py import painted.png --biome-colours "#5f7f5a=taiga,#7fa26a=forest,#e6d29a=desert,#b9b2a6=rock" --out mine
```

- Short names: `forest`, `desert`, `grassland`, `steppe`, `jungle`, `taiga`, `snow`, `rock`, `mountains`. The full list is the one in the legend of a generated world.
- Several colours may name one biome.
- `rock` and `mountains` also raise the ground in the height estimate.
- Regions cut from the map and later edits keep the painted biomes. Temperature and rain are still computed.
- Two colours that are nearly the same are mixed up.

On eight test maps 77 percent of the land kept its biome, against 46 percent when the biomes are computed. [See an example](Gallery-Your-Own-Maps-Colours#biomes-read-from-the-colours).

## Heights from a flat drawing

A drawing without heights gets estimated ones. Every piece of land drains to a drawn river or the coast, and the ground climbs upstream, so every drawn river runs downhill. The coast and rivers do not say how high the land is, so point at the mountains when you can.

**Coast and rivers only.** An even upland with valleys where the rivers run.

![Estimated heights without mountain marks](gallery/import-heights-plain.jpg)

```sh
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --title "The Seven Reaches" --out plain
python scripts/mpw.py render plain -o plain.png
```

**With the mountains boxed.** The same picture and five boxes, as in the example above. The ranges stand where the drawing has them.

![Estimated heights with mountain boxes](gallery/import-heights-marked.jpg)

```sh
python scripts/mpw.py render mine -o mine.png
```

**Drawn peaks are found by their shape** (1.19.0). One picture, imported with its peaks left out and with them found, is in the [gallery](Gallery-Your-Own-Maps-Imports#drawn-peaks-become-high-ground). The command prints how many it found. A zigzag road can pass for a peak, so look at the result; `--no-find-mountains` turns it off. **Drawn hills count too** (1.38.0). Small arcs, at least four near each other, are taken for hills. That ground rises more gently than the mountains and more than the plain around it. About two in three are found; an arc that touches a road, a name or another symbol is missed. [See a map with both](Gallery-Your-Own-Maps-Imports#a-map-drawn-in-ink).

Three ways to mark mountains yourself, which replace the ones found:

- `--mountain-colour #rrggbb` on a picture that draws them in one colour.
- `--mountain-box x0,y0,x1,y1` in pixels, as often as needed.
- GeoJSON polygons, lines or points with `kind` set to `mountains`, `range`, `ridge`, `peak` or `volcano`.

Round humps are found too (1.29.0), when the map draws its mountains that way. In a dense range only part of them is found, and a small range can be missed. [See an example](Gallery-Your-Own-Maps-Imports#round-humps-become-high-ground).

Hill symbols are not found by shape. For shaded relief there is [`--shaded-relief`](#heights-from-shaded-relief).

## The real size of the map

`--km WIDTH` states how wide the map is. Travel times, town spacing, climate distances and the scale bar follow it. An Azgaar save, a GeoJSON in degrees or `--units m` brings its own size. Without any of these the longer side is taken as 1000 km.

```
mpw.py import coast.geojson --km 2500 --out mine
mpw.py travel mine --from 540,210 --to 740,380
```

## How far to trust it

Four generated worlds were exported, imported again and compared with the originals. The [test notes](https://github.com/m4bwav/mapwright/blob/main/TESTS.md) hold the full tables (T-20261221-4 and T-20261221-5).

| Input | Mean land height, % of the original | Koppen group the same |
|---|---|---|
| with heights | taken from the input | 88 to 91 % |
| flat, mountains marked exactly | 96 to 104 % | 71 to 81 % |
| flat, no marks | 59 to 83 % | 59 to 73 % |

Boxes are rougher than exact marks, so expect something between the last two rows. Ocean currents need only the coast and the latitude.

## What you can give it

| Input | What is kept | Options that matter |
|---|---|---|
| Picture (PNG; others need Pillow) | coast, lakes, rivers drawn as thin blue lines | `--sea-colour`, `--land-colour`, `--outline`, `--sea-at`, `--gap`, `--river-colour`, `--ignore`, `--mountain-colour`, `--mountain-box`, `--no-find-mountains`, `--border-colour`, `--height-colours`, `--shaded-relief`, `--biome-colours`, `--river-px`, `--min-px` |
| List of places `.csv`, after a picture or heightmap | towns, capitals, realms and other names by pixel | none |
| Greyscale heightmap PNG | heights, and the coast at sea level | `--sea-value` (grey value at sea level), `--high-m` (metres of the highest value) |
| GeoJSON | land and lake polygons, closed coast lines, rivers, mountains, named towns, countries; the cells of an Azgaar map with their heights, lakes, biomes and borders | `--bbox W,S,E,N`, `--polygons water` |
| Azgaar's Fantasy Map Generator: `.map` save, or JSON export (Full) | heights, coast, lakes with their water level, rivers, towns, all with their names, states with borders, biomes, latitude and size | none |

Give more than one file to combine them. The first sets the frame and later ones add what it lacks:

```
mpw.py import my.map rivers.geojson --out mine
mpw.py import dem.png rivers.geojson --sea-value 1000 --high-m 4200 --out mine
```

An Azgaar `.map` save and its full JSON export both work (1.35.0). The JSON is the more exact of the two: Export, then Full under "Export to JSON". The cells exported as GeoJSON work as well (1.43.0), but hold no names or towns. Cultures, religions, provinces and routes are not kept, and wetland takes the biome beside it. [See examples](Gallery-Your-Own-Maps-Exports).

A lake or river that shares its name with a town is called "Lake Driz" or "Dorg River", since a name stands on a map once. Lakes on very low ground have their shore raised to 12 m, so that they stay lakes.

## Watabou dungeons, cities and villages

The JSON export of [One Page Dungeon](https://watabou.itch.io/one-page-dungeon) becomes a dungeon folder, and that of [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator) or [Village Generator](https://watabou.github.io/village-generator/) a city folder. Their author [lets you use the maps freely](https://watabou.github.io/faq.html).

**A coastal city.** Buildings, roads, walls, sea, piers, fields and named districts come from the export. Gates are worked out where a road meets the wall, and bridges where a road crosses water.

![Imported city, fantasy style](gallery/import-city.jpg)

Open [this city](https://watabou.github.io/city-generator/?size=15&seed=12345), choose Menu, Export as, JSON, then:

```sh
python scripts/mpw.py import brightwood.json --out city
python scripts/mpw.py render city --style fantasy -o import-city.png
```

**A village** (1.43.0). Houses, paths, the palisade with its gates, square, fields, woods, water and piers. The name comes from the file name, so keep it or give `--title`. [See one](Gallery-Your-Own-Maps-Exports#exports-of-watabous-generators).

**A dungeon.** Rooms, doors, secret doors, notes, columns and water are kept. The numbers are the note numbers of the export; the note texts are in `features.geojson`.

![Imported dungeon](gallery/import-dungeon.jpg)

The file is [crypt_of_keverr.json](https://github.com/rendall/one-page-dungeon-navigator/blob/master/static/dungeons/crypt_of_keverr.json) from a public sample set.

```sh
python scripts/mpw.py import crypt_of_keverr.json --out crypt
python scripts/mpw.py render crypt -o import-dungeon.png
python scripts/mpw.py export crypt -o crypt.dd2vtt
```

The last line writes a Universal VTT file with walls and doors.

**The same dungeon for players.** Secret doors are walled up, and what lies behind them and the note texts are gone.

![Player copy without the secrets](gallery/import-dungeon-players.jpg)

```sh
python scripts/mpw.py export crypt --to player -o crypt-players
python scripts/mpw.py render crypt-players -o import-dungeon-players.png
```

## What to know

- Names and page margins are not taken for land (1.34.0). Lettering with a white rim is left out, and so is a frame or a margin of one colour. Where a word lies across the coast, the coast under it is a guess. If a large coloured word still turns into islands, box it with `--ignore` or raise `--min-px`.

- The longer side becomes 1000 map units. Windows, `--from` and `--to` use those units, whatever the size in km.
- Latitude drives the climate. Set it with `--lat-top` and `--lat-bottom`; the default follows the known size, centred on 40 north, or else is 60 to 0.
- Drawn rivers win over the heights: the bed is lowered until it runs downhill, and the command prints how much.
- `edit` moves a coast, raises a range or turns a river on it and keeps the rest (1.15.0). See [Edit a world](Edit-A-World).
- `gen tectonic` fits plates to your land (1.14.0). It is one plausible answer among many, and little better than a guess when the map has neither heights nor marked mountains. See [Geologic maps](Geologic-Maps#plates-fitted-to-your-map).
- `gen drift` moves those plates for some million years and builds the map they leave (1.41.0). Your map stays as it is. See [Run the plates forward](Geologic-Maps#run-the-plates-forward).
- `gen drift --back` lays its lands together as the one continent they may have come from (1.42.0). Give it a map of the whole world when you have one: a picture twice as wide as high with `--lat-top 90 --lat-bottom -90`, or open data in degrees (1.44.0). On a map of a region the lands that run off it are completed beyond its edge (1.45.0). See [Put the lands back together](Geologic-Maps#put-the-lands-back-together).
- The licence of the source map still applies.
- `check mine` rebuilds the folder from its own `import.json`, so you do not need the original file again. Folders imported before 1.9.0 keep their old placeholder heights; import again to get the estimate.

All options: `python scripts/mpw.py import --help`. Method, measurements and sources: [references/importing-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/importing-maps.md).
