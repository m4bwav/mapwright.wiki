[Back to the gallery](Gallery)

How they are made and what the symbols mean: [Geologic maps](Geologic-Maps).

## Bedrock geologic map

Folded, faulted layers cut by the land surface: contacts bend across the valley, the fault offsets them, a granite pluton cuts them and alluvium fills the valley floor. Strike and dip, the section A-A' and the stratigraphic column come from the same model.

![Geologic map with cross-section](gallery/geo-map.png)

```
mpw.py gen geology --seed 3 --out geo
mpw.py render geo -o geo-map.png
```

## Block diagram

The same ground as a block with two cut faces. `block.obj` holds it as a vertex-coloured mesh for polywright.

![Geologic block diagram](gallery/geo-block.png)

```
mpw.py gen geology --seed 3 --out geo
(open geo/block.svg, or geo/block.obj in a 3D tool)
```

## Plate tectonic map

The plates under a generated world: convergent boundaries with subduction teeth, divergent and transform boundaries, arc volcanoes and plate motion.

![Plate tectonic map](gallery/geo-tectonic.png)

```
mpw.py gen world --seed 7 --out w
mpw.py gen tectonic --seed 1 --parent w --out tect
mpw.py render tect -o geo-tectonic.png
```
