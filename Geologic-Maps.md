# Geologic maps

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

## 3D maps with polywright

`block.obj` is in metres (x east, y up, z south) with the vertical exaggeration applied and a colour per vertex. Hand it, or a world's `export -o t.obj`, to [polywright](https://github.com/m4bwav/polywright): its Blender skill renders it, its print skill makes it printable, its finish skill makes a game asset.

Research and sources: [references/geologic-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/geologic-maps.md).
