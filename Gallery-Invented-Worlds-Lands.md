[Back to Invented worlds](Gallery-Invented-Worlds)

## The Elder Coasts

The fantasy style: drawn peaks, forest clumps, shore ripples, compass rose. Names from a soft sound pattern.

![The Elder Coasts](gallery/fic-elder-coasts.jpg)

```
mpw.py gen world --seed 11 --cells 30000 --style soft --out elf
mpw.py render elf --style fantasy --title "The Elder Coasts" -o fic-elder-coasts.png
```

## The Elder Coasts, closer

A region zoomed from the world above. Peaks grow with the map scale.

![The Elder Coasts, closer](gallery/fic-elder-region.jpg)

```
mpw.py gen region --parent elf --out elfreg
mpw.py render elfreg --style fantasy --title "The Elder Coasts: the Inner Sea" -o fic-elder-region.png
```

## The Broken Marches

Same fantasy style, harsh names, a broken coast.

![The Broken Marches](gallery/fic-broken-marches.jpg)

```
mpw.py gen world --seed 42 --cells 30000 --style harsh --out dwarf
mpw.py render dwarf --style fantasy --title "The Broken Marches" -o fic-broken-marches.png
```

## Qaddar Isles

Satellite look with the warm and cold ocean currents.

![Qaddar Isles](gallery/fic-qaddar.jpg)

```
mpw.py gen world --seed 88 --cells 30000 --style desert --out sand
mpw.py render sand --style satellite --currents --title "Qaddar Isles" -o fic-qaddar.png
```

## Dunmark, topographic

Topographic: height tints and hillshade.

![Dunmark, topographic](gallery/fic-topo.jpg)

```
mpw.py gen world --seed 42 --cells 30000 --style nordic --out topo
mpw.py render topo --style topographic --title Dunmark -o fic-topo.png
```

## Frostmark

Atlas look on an arctic world hook.

![Frostmark](gallery/fic-frostmark.jpg)

```
mpw.py gen world --seed 5 --cells 30000 --hook arctic --style nordic --out ice
mpw.py render ice --style atlas --title Frostmark -o fic-frostmark.png
```

## Six styles, one world

One recipe in every world style.

![Six styles, one world](gallery/fic-styles.jpg)

```
mpw.py sheet elf --cols 3 -o fic-styles.png
```

## Round old-style mountains

**A fantasy map with humps for mountains** (1.29.0). `--peaks` picks the outline: `pointed`, `notched`, `twin`, `rounded`, `spire` or `hump`.

![A fantasy map with round humps](gallery/fic-humps.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py render flat --style fantasy --peaks hump -o hump.png
```

## Six realms

Realms grown from the towns of a world, drawn on its fantasy map.

![Six realms on a fantasy map](gallery/fic-realms.jpg)

```
mpw.py gen world --seed 7 --out w7
mpw.py gen realms --parent w7 --count 6 --out realms
mpw.py render w7 --style fantasy --realms realms -o fic-realms.png
```

## Ocean gyres

Currents worked out from the winds and the coast. Red is warm, blue is cold, grey runs east or west, and a thick arrow is a fast current.

![Ocean gyres around an invented continent](gallery/fic-gyres.jpg)

```
mpw.py gen world --seed 7 --out w7
mpw.py render w7 --style atlas --gyres -o fic-gyres.png
```
