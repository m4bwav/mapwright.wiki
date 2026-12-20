[Back to the gallery](Gallery)

Five 3D looks from one seeded world and one city, as the recipes in [3d-map-types.md](https://github.com/m4bwav/mapwright/blob/main/references/3d-map-types.md) describe. mapwright wrote the heightmaps and the city; [render3d.py](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/tools/render3d.py) (numpy, Pillow, matplotlib, about a minute for all five) drew them. Building heights in the city picture are invented by the script (taller toward the centre); gen city writes footprints, not heights.

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o h257.png --size 257
mpw.py export w --to godot -o h65.png --size 65
mpw.py export w --to godot -o h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py . c out
```

## Raytraced terrain

Shaded heightmap of seed 7's world with cast shadows, from the 257-pixel Godot export.

![Raytraced terrain](gallery/3d-raytraced-terrain.jpg)

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o w/h257.png --size 257
mpw.py export w --to godot -o w/h65.png --size 65
mpw.py export w --to godot -o w/h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py w c out   # writes out/3d-raytraced-terrain.png (function raytraced)
```

## Stylized city

The seed 7 city's footprints extruded as blocks; heights are invented by the script, taller toward the centre.

![Stylized city](gallery/3d-stylized-city.jpg)

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o w/h257.png --size 257
mpw.py export w --to godot -o w/h65.png --size 65
mpw.py export w --to godot -o w/h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py w c out   # writes out/3d-stylized-city.png (function city)
```

## Extruded hexbin

The 65-pixel heightmap binned into hexes, each extruded to its mean height.

![Extruded hexbin](gallery/3d-extruded-hexbin.jpg)

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o w/h257.png --size 257
mpw.py export w --to godot -o w/h65.png --size 65
mpw.py export w --to godot -o w/h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py w c out   # writes out/3d-extruded-hexbin.png (function hexbin)
```

## Voxel

The 49-pixel heightmap as stacked voxel columns coloured by height.

![Voxel](gallery/3d-voxel.jpg)

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o w/h257.png --size 257
mpw.py export w --to godot -o w/h65.png --size 65
mpw.py export w --to godot -o w/h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py w c out   # writes out/3d-voxel.png (function voxel)
```

## Low-poly

The 65-pixel heightmap triangulated into flat-shaded low-poly facets.

![Low-poly](gallery/3d-low-poly.jpg)

```
mpw.py gen world --seed 7 --out w
mpw.py export w --to godot -o w/h257.png --size 257
mpw.py export w --to godot -o w/h65.png --size 65
mpw.py export w --to godot -o w/h49.png --size 49
mpw.py gen city --seed 7 --out c
python render3d.py w c out   # writes out/3d-low-poly.png (function lowpoly)
```
