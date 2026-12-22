Added in 1.10.0. `render` takes a map picture as well as a recipe folder, and draws over it. The picture itself is not changed.

## Mountains, hills and trees

**A flat map with drawn symbols.** One command, no drawing program. The map before is in the [gallery](Gallery-Your-Own-Maps).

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

Nothing guesses where a forest should be. On a shaded map, give two or three shades with a small `--tol`; one shade with a wide `--tol` runs into its neighbours.

What helps:

- Lettering, coast lines, rivers and lakes stay clear. A road in another colour does not. `--cover` draws over everything, which a dark map needs.
- `--ignore X0,Y0,X1,Y1` keeps a legend or title free.
- `--symbol-size 1.5` makes the symbols larger, `--seed 2` rearranges them, `--ink "#1a3050"` changes the pen.
- `--layer` writes only the symbols on a clear ground.

The symbols are mapwright's own drawing, the same as in the [fantasy style](Styles). To redraw the whole map in that style, [import it](Import-Maps).
