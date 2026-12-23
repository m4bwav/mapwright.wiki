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

## Run the plates forward

Added in 1.41.0. A new world whose land was made by its plates moving:

```sh
python scripts/mpw.py gen drift --seed 11 --out past
```

Or a map you have, some million years on:

```sh
python scripts/mpw.py gen drift --parent w --out later --myr 50
```

`w` can be a generated world, an [imported map](Import-Maps), a plate map from `gen tectonic` (fitted or [drawn by hand](#draw-the-plates-yourself)), or a world that was run on before. The map itself is not changed.

| Option | What it sets |
|---|---|
| `--myr 50` | how many million years, 0 to 300 |
| `--speed 5` | cm a year of the fastest plate, at most 15; most plates of the Earth do about 4 |
| `--seed`, `--cells`, `--lat-top`, `--lat-bottom` | a new world: its number, detail and place on the globe, which also sets how many km it is across |

The new folder is an ordinary world, so `render`, `zoom`, `edit`, `gen realms` and `export` run on it. It also holds:

- `history.svg`: six stages from the start to the end, with the plates and their letters.
- `plates.svg`: the plates at the end, with the sea floor by age.
- `history.txt`: what tore apart, what met, what went under, and why each range stands. The command prints it too.
- `drift.json`: the whole run in numbers.

What happens on the way:

- Where plates part, land is stretched and breaks, and new sea floor fills the gap.
- Sea floor goes under land, and older sea floor under younger. Volcanoes rise behind the trench.
- Where continents meet, a range is pushed up. They slow each other down and become one plate in the end.
- High ground wears down again.

What it is not:

- It is a rule of thumb with published numbers, not a simulation of the Earth, and one plausible outcome among many.
- The land changes, so a finished map comes out as another map. Lands and ranges that can be recognised keep their names; towns, rivers and roads are worked out again.
- The map is flat and has an edge. What drifts over it is gone. On a small map use fewer years.
- Plates shift and do not turn, and none breaks up by itself. [Draw the break](#draw-the-plates-yourself) and run that folder on.

[See examples](Gallery-Your-Own-Maps-Drift). The numbers and their sources: [references/geologic-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/geologic-maps.md).

## Put the lands back together

`gen drift --back` goes the other way. It closes the seas of a map and shows the one continent its lands may have come from (1.42.0). A made-up map has no past, so this is a guess.

Give it a map of the whole world when you have one: 360 by 180 degrees, a picture twice as wide as high. The lands then move on the globe, and every continent comes back in full (1.44.0). On a map of a region a land that runs off the map is completed beyond its edge, so there too whole continents lie together (1.45.0). What is made up is drawn paler.

```sh
python scripts/mpw.py gen world --seed 6 --out six
python scripts/mpw.py gen drift --back --parent six --out first
```

| Option | What it does |
|---|---|
| `--parent` | a world, generated, imported or drifted, or a plate map of one |
| `--guess 2` to `--guess 5` | another arrangement, in which at least one pair of neighbours lies clearly otherwise |
| `--beside "A+B"` | two places that lay side by side, each the name of a town on the map or `x,y` in map units. One pair says where a land lay, a second one how it was turned (1.44.0) |
| `--cut "X,Y X,Y ..."` | a line along which a land comes apart, such as India from Asia, or through a strait to set an island free (1.44.0) |
| `--speed` | how fast two lands part, in cm a year (4). With the width of the seas it gives the time |
| `--myr` | the time in million years, instead of the speed |
| `--seed` | on a map of a region: other coasts for the land that is made up beyond the edge (1.45.0) |
| `--no-beyond` | on a map of a region: each land ends where the map ends (1.45.0) |

`--beside` and `--cut` can be given more than once, or once with `;` between several.

The new folder is an ordinary world without towns and roads, so `render`, `zoom`, `edit` and `export` run on it. The map it came from stays as it is. The folder also holds:

- `plates.svg`: the lands of today laid together, each in its colour, beside the map of today. For a whole world both are views of the globe that keep areas true. For a region a dashed line shows where your map ends, and what lies beyond it is paler.
- `history.svg`: six stages from the old continent to the map.
- `history.txt`: which sea opened when, which coasts lay side by side and how well they fit, and how far each land came and turned. The command prints it too.
- `drift.json`: the motion of every land.

How it works:

- Every land is a piece. Lands that hang together by a narrow neck are separate pieces, and small islands ride with the land beside them. With a plate map as the parent, the plates are the pieces.
- Each piece shifts and turns until as much coast as possible lies beside a coast it faces. That is how the Atlantic was fitted by computer in 1965.
- The widest sea opened first. Each land keeps its shape and its mountains, and low ground lies along the seams.
- On a map of a region the fit goes by the real coasts alone. Then the old continent is completed as one, and the crack between two lands goes on beyond the edge. So the parts that are made up fit each other too. A range that the edge cuts goes on for some hundred km.

What it is not:

- It is one guess among many. The coasts of an invented map fit by chance, unless you drew them to fit. Even the real Earth needs a few pairs of places before all its lands go right.
- Coasts do not tell which lands came from elsewhere and ran into the others later. They are laid in with the rest.
- What lies beyond the edge of a region is made up. On 48 maps cut out of larger worlds, 62 percent of the made-up land stood where the larger world has land. When you have the wider map, use that one.
- A map of a region is flat, so give it a projection that keeps the shapes of the lands. A map of the whole world has to be the plain one, with even steps of latitude and longitude ([project](Commands-Files-and-measuring#project) makes it from others).

[See examples](Gallery-Your-Own-Maps-Back). The numbers and their sources: [references/geologic-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/geologic-maps.md).

## 3D maps with polywright

`block.obj` is in metres (x east, y up, z south) with the vertical exaggeration applied and a colour per vertex. Hand it, or a world's `export -o t.obj`, to [polywright](https://github.com/m4bwav/polywright): its Blender skill renders it, its print skill makes it printable, its finish skill makes a game asset.

Research and sources: [references/geologic-maps.md](https://github.com/m4bwav/mapwright/blob/main/references/geologic-maps.md).
