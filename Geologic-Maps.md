Added in 1.5.0. Two commands make five views.

| Command | Files | Shows |
|---|---|---|
| `gen geology` | `map.svg` | Bedrock map, contacts, fault (U and D sides), strike and dip, line of section, stratigraphic column |
| | `section.svg` | Cross-section A-A' with vertical exaggeration |
| | `block.svg`, `block.obj` | Block diagram; the same block as a vertex-coloured 3D mesh |
| `gen tectonic --parent WORLD` | `map.svg` | Plates, convergent, divergent and transform boundaries, subduction teeth, arc volcanoes, plate motion |

## gen geology

```
mpw.py gen geology --seed 3 --out geo [--units 7] [--w 160 --h 120 --cell 25] [--vex 2] [--no-fold] [--no-fault] [--no-pluton]
mpw.py check geo
mpw.py render geo -o geo.png
```

The geology is a model. Layers 35 to 110 m thick are stacked oldest at the bottom, folded, tilted and offset across one fault; a granite pluton and valley alluvium come last. The land surface cuts the stack, so the map follows superposition, the rule of Vs and fault offsets by construction. Colours are the CGMW period colours that USGS maps use; unit symbols are period plus rock (Ds = Devonian shale).

Proof bars: every cell is a legend unit; units in age order in their period colour; younger over older with no gaps down every section column; the section matches the map along A-A'; strike and dip within 0.5 degrees of the folded surface; the fault offsets contacts; byte-identical regeneration.

## gen tectonic

```
mpw.py gen world --seed 7 --out w
mpw.py gen tectonic --seed 1 --parent w --out tect
mpw.py check tect
```

Reads the plates the world was grown from. Only an oceanic plate subducts under a continent; teeth sit on the overriding plate, with volcanoes a little inland from the trench.

## Plates fitted to your map

An [imported map](Import-Maps) has no plates. Since 1.14.0 `gen tectonic` works out plates that would explain the land as you drew it.

![Plates fitted to an imported map](gallery/import-plates.jpg)

```sh
python scripts/mpw.py gen tectonic --parent mine --out mine-plates
python scripts/mpw.py render mine-plates -o import-plates.png
```

- Mountain belts, mountainous coasts, curved island chains and the middle of open seas count as signs of a boundary. Plates grow between them.
- Each plate gets one motion. Whether a boundary closes, opens or slides is read from the motions of the two plates.
- Red teeth stand on the upper plate, over sea floor that goes under. Dark teeth on both sides mean two continents collide.
- `--plates 5` sets the number of plates, 2 to 14. Another `--seed` gives another answer.
- `--fit` does this for a generated world, `--no-fit` draws the seed's plates.
- `tectonic.json` holds every plate with its velocity and every boundary with its kind and speed.

How far to trust it: on 12 generated worlds whose true plates were hidden, the closing boundaries matched at 0.60 (F1, within 7 percent of the map width). Plates of another world matched at 0.34. A map without heights and without marked mountains gives little better than a guess, so mark the mountains first with `--mountain-colour` or `--mountain-box`. The map is taken as flat, and nothing is said about how the plates moved in the past.

## Draw the plates yourself

Added in 1.40.0. Works on any world, generated or imported:

```sh
python scripts/mpw.py serve w --plates --out w-plates --open
```

Drag along the edges of your plates and say of each line whether the plates close, part or slide there. The plates change with every line. The world itself stays as it is.

- A loose end is joined to the nearest line or carried on to the next one, and the page shows where.
- **Let the land say** leaves the kind open: ranges nearby close, open sea parts.
- **Fit** starts you off with plates that suit the land. Remove a line and draw a better one.
- A red number marks a line that is not the kind you chose. A plate moves one way only, so some wishes do not go together. Often one more line helps, so that the far side becomes a plate of its own.

The same without the page, in map units:

```sh
python scripts/mpw.py gen tectonic --parent w --out w-plates --boundary "closing:640,40 650,200 530,560" --boundary "parting:30,480 490,600"
```

`--lines plates.geojson` reads the lines from a file. Plates shift here and do not turn, and the motions are one answer of several. [See an example](Gallery-Your-Own-Maps-Browser#plates-drawn-by-hand).

## 3D maps with polywright

`block.obj` is in metres (x east, y up, z south) with the vertical exaggeration applied and a colour per vertex. Hand it, or a world's `export -o t.obj`, to [polywright](https://github.com/m4bwav/polywright): its Blender skill renders it, its print skill makes it printable, its finish skill makes a game asset.

Research and sources: [references/geologic-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/geologic-maps.md).
