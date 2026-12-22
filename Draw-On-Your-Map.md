Added in 1.10.0; hexes in 1.11.0; maps inside one hex in 1.12.0. `render` takes a map picture as well as a recipe folder, and draws over it. The picture itself is not changed.

## Mountains, hills and trees

**A flat map with drawn symbols.** One command, no drawing program. The map before is in the [gallery](Gallery-Your-Own-Maps-Drawing).

![Drawn mountains and forests on a flat map](gallery/picture-symbols.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py render flat --style atlas --title "Flat map" -o flat.png
python scripts/mpw.py render flat.png --mountains "#bab0a8" --mountains "#a89f98" --mountains "#958d87" --forest "#5f7f5a" --forest "#4f8a63" --forest "#3f7f4a" --tol 12 --ignore 0,660,225,1000 -o symbols.png
```

`--mountains`, `--hills` and `--forest` say where the symbols go. Each can be given more than once, and takes one of these:

| You give | Example | It means |
|---|---|---|
| a colour | `--forest "#4f8a63"` | everything in that colour, within `--tol` |
| a box | `--hills 120,300,420,520` | that box, in pixels from the top left |
| outlines | `--mountains ridge.geojson` | the polygons in the file, such as `trace` writes |

On a shaded map, give two or three shades with a small `--tol`; one shade with a wide `--tol` runs into its neighbours.

### Without pointing

Added in 1.31.0. If you [imported](Import-Maps) the picture, `--symbols-from` takes the places from that folder: peaks on the highest ground, hills below them, trees in the forests.

```sh
python scripts/mpw.py import map.png --shaded-relief --out mine
python scripts/mpw.py render map.png --symbols-from mine -o symbols.png
```

- It is only as good as the heights in the folder. Use it when the import read them from [height tints](Import-Maps#heights-from-a-tinted-map) or [shading](Import-Maps#heights-from-shaded-relief), or when you marked the mountains.
- An area you name with `--mountains`, `--hills` or `--forest` replaces that kind.

[See an example](Gallery-Your-Own-Maps-Drawing#symbols-placed-by-the-import).

What helps:

- Lettering, coast lines, rivers and lakes stay clear. A road in another colour does with `--avoid "#8a5a3a"` (1.16.0). `--cover` draws over everything, which a dark map needs.
- `--ignore X0,Y0,X1,Y1` keeps a legend or title free.
- `--symbol-size 1.5` makes the symbols larger, `--seed 2` rearranges them, `--ink "#1a3050"` changes the pen.
- `--layer` writes only the symbols on a clear ground.

The symbols are mapwright's own drawing, the same as in the [fantasy style](Styles). To redraw the whole map in that style, [import it](Import-Maps).

## Numbered hexes

`--hexes` lays a hex grid over a picture, a world, a region or a city. The size is the distance between the middles of two neighbouring hexes.

**A world in 50 km hexes.**

![World map with numbered hexes](gallery/hexes-world.jpg)

```sh
python scripts/mpw.py render flat --style atlas --title "Flat map" --hexes 50km --hex-table hexes.csv -o hexes-world.png
```

A picture needs a scale. Give one of these:

```
mpw.py render map.png --hexes 6mi --km 400 -o hexed.png
mpw.py render map.png --hexes 6mi --gcp 0,0,-10,60 --gcp 800,0,30,60 --gcp 0,400,-10,40 -o hexed.png
mpw.py render map.png --hexes 40px -o hexed.png
```

- `--km` is the real width of the picture. `--gcp px,py,lon,lat` ties three or more points to the globe. A world file beside the picture works too. With `px` the grid says nothing about distance.
- On a picture in degrees the hexes are true to size at its middle latitude. The command prints how far off the top and bottom edges are.
- Numbers are column then row, as in `gen hexcrawl`: 0101 is the top left hex. `--hex-origin X,Y` moves it, to match a grid you already use. `--hex-point` stands the hexes on a point.
- `--hex-table FILE.csv` lists the numbered hexes. On a world each row has the main land and its share, the mean height and the places.
- Hexes, symbols and `--layer` work together.

## One hex in detail

Import a map or make a world, lay hexes over it, then open the hexes you want.

```
mpw.py import my-world.png --km 2000 --out mine
mpw.py render mine --hexes 50km -o hexes.png
mpw.py gen hexcrawl --parent mine --hex-size 50km --hex 1208 --ratio 8 --out hex-1208
mpw.py check hex-1208
mpw.py render hex-1208 -o hex-1208.png
```

- `--ratio` is the number of small hexes across the large one, 2 to 12. The default is 6.
- Open the hexes in any order. Two child maps agree on every small hex they share.
- If you drew the grid with `--hex-point` or `--hex-origin`, give the same options here.
- Land, heights, rivers, roads and settlements are read off the world. No detail finer than the world's own cells is added. The command says so when the small hexes are finer.
- A `gen hexcrawl` folder works as the parent too, without `--hex-size`. There 80 percent of the small hexes keep the parent's terrain, and the finer layout is invented.
