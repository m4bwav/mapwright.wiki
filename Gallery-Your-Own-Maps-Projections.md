[Back to your own maps](Gallery-Your-Own-Maps)

A world picture and a region map moved to other projections.

## Another projection

**A world picture in the equirectangular projection.** The start of the next two.

![Equirectangular world picture](gallery/project-before.jpg)

```sh
python scripts/mpw.py gen planet --seed 5 --kind ocean --width 2048 --out sea-world
```

**The same picture on an equidistant conic.** Distances along every meridian are true.

![The world on an equidistant conic](gallery/project-conic.jpg)

```sh
python scripts/mpw.py project sea-world/texture.png --from equirectangular --to eqdc --width 1400 -o conic.png
```

**The same picture centred on 60 east, 40 north**, in the Lambert azimuthal equal-area projection.

![The world centred on another place](gallery/project-laea.jpg)

```sh
python scripts/mpw.py project sea-world/texture.png --from equirectangular --to laea --center 60,40 --width 1000 -o centred.png
```

**A finished map of one region, moved to a conic.** Its edges are given in degrees. The labels turn with the picture.

![A region map on a conic](gallery/project-region.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 20000 --out fine
python scripts/mpw.py render fine --style atlas --title "Flat map" --hexes 50km -o flat.png
python scripts/mpw.py project flat.png --from equirectangular --bounds=-10,30,40,65 --to eqdc -o region-conic.png
```
