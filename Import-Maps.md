Added in 1.6.0; `--ignore` in 1.6.1; Watabou dungeons and cities in 1.7.0. `import` turns a map you already have into a world folder, so every world command runs on it: restyle it, zoom into a region, give it a climate, roads, realms and travel times.

## An example from start to end

**The map to import.** A finished picture with labels, roads, a legend, a title, a scale bar and a north arrow. It stands in for a map from another tool.

![A finished map picture](gallery/import-before.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py render old -o drawn.png
```

Import it. Each `--ignore` is a box in pixels around the title, the north arrow, the legend and the scale bar; without them those boxes come in as land.

```sh
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --title "The Seven Reaches" --out mine
```

```text
wrote mine: 16129 cells, 44% land, 59 rivers, 17 lakes, 88 settlements, 100 roads in 3.9 s
imported:  coast, lakes, rivers
computed:  names, settlements, climate, biomes, roads
filled in: heights, latitude, plates
drawn rivers: 194 cells; 22 gaps bridged, 10 carried on to water; bed lowered in 65 cells, at most 168.3 m
note: heights are a placeholder (higher away from the coast), so relief and climate are too
note: 2141 specks under 50 pixels dropped (--min-px)
```

The coast, lakes and rivers come from the picture. Names and towns are new, because lettering is not read. The heights are a placeholder: land rises away from the coast, and the mountains drawn on the picture are not read. Against the world the picture was made from, land and sea agree on 96 percent of cells.

**The imported map in the fantasy style.** Same coast and lakes, redrawn.

![The imported map, fantasy style](gallery/import-fantasy.jpg)

```sh
python scripts/mpw.py render mine -o mine-fantasy.png --style fantasy
```

**Climate on the imported map.** Koppen classes computed from the coast, the latitude band and the placeholder heights.

![Koppen climates of the imported map](gallery/import-koppen.jpg)

```sh
python scripts/mpw.py render mine -o mine-koppen.png --style koppen
```

Regions and kingdoms grow on it the same way: `zoom mine --out part` and `gen realms --parent mine --seed 1 --out realms`.

## What you can give it

| Input | What is kept | Options that matter |
|---|---|---|
| Picture (PNG; others need Pillow) | coast, lakes, rivers drawn as thin blue lines | `--sea-colour`, `--land-colour`, `--ignore`, `--river-px`, `--min-px` |
| Greyscale heightmap PNG | heights, and the coast at sea level | `--sea-value` (grey value at sea level), `--high-m` (metres of the highest value) |
| GeoJSON | land and lake polygons, closed coast lines, rivers, named towns | `--bbox W,S,E,N`, `--polygons water` |
| Azgaar's Fantasy Map Generator `.map` | heights, coast, lakes, towns with names, latitude, and rivers when the save holds them | none |

Give more than one file to combine them. The first sets the frame and later ones add what it lacks:

```
mpw.py import my.map rivers.geojson --out mine
mpw.py import dem.png rivers.geojson --sea-value 1000 --high-m 4200 --out mine
```

Newer Azgaar saves may hold no drawn rivers. Export the rivers as GeoJSON from the generator and add that file, as in the first line.

## Watabou dungeons and cities

The JSON export of [One Page Dungeon](https://watabou.itch.io/one-page-dungeon) becomes a dungeon folder, and that of [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator) a city folder. Both generators let you use their maps freely.

**A coastal city.** Buildings, roads, walls, sea, piers, fields and named districts come from the export. Gates are worked out where a road meets the wall.

![Imported city, fantasy style](gallery/import-city.jpg)

Open [this city](https://watabou.github.io/city-generator/?size=15&seed=12345), choose Menu, Export as, JSON, then:

```sh
python scripts/mpw.py import brightwood.json --out city
python scripts/mpw.py render city --style fantasy -o import-city.png
```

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

- The longer side becomes 1000 map units, read as km by `travel` and by the spacing of computed towns. Distances are only right when your map is about 1000 km across.
- Latitude drives the climate. Set it with `--lat-top` and `--lat-bottom`; the default is 60 to 0.
- Drawn rivers win over the heights: the bed is lowered until it runs downhill, and the command prints how much.
- `gen tectonic` runs on an import, but its plates come from the seed and are not fitted to your land.
- The licence of the source map still applies.
- `check mine` rebuilds the folder from its own `import.json`, so you do not need the original file again.

All options: `python scripts/mpw.py import --help`. Method, measurements and sources: [references/importing-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/importing-maps.md).
