[Back to the gallery](Gallery)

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

## A walled city

Streets, lots with roofs, a wall with towers, a river with bridges, docks.

![A walled city](gallery/fic-city.jpg)

```
mpw.py gen city --seed 9 --bands 7 --sea 1.57 --river 0.4 --out city
mpw.py render city --style fantasy -o fic-city.png
```

## Hexcrawl sandbox

Terrain patches lettered A to Z, keyed hexes, landmarks; writes a sandbox.json.

![Hexcrawl sandbox](gallery/fic-hexcrawl.jpg)

```
mpw.py gen hexcrawl --seed 4 --cols 24 --rows 18 --out hex
mpw.py render hex -o fic-hexcrawl.png
```

## Old-school dungeon

Cyclic lock-and-key dungeon in the old-school blue look.

![Old-school dungeon](gallery/fic-dungeon-old.jpg)

```
mpw.py gen dungeon --seed 3 --method cyclic --branches 4 --out cyc
mpw.py render cyc --style old-school -o fic-dungeon-old.png
```

## Vellum dungeon

BSP dungeon in the black and white vellum look.

![Vellum dungeon](gallery/fic-dungeon-vellum.jpg)

```
mpw.py gen dungeon --seed 5 --method bsp --out bsp
mpw.py render bsp --style vellum -o fic-dungeon-vellum.png
```

## Lava cave

A lava cave: smooth walls, glowing lava, ledges.

![Lava cave](gallery/fic-lava-cave.jpg)

```
mpw.py gen dungeon --seed 13 --method cave --cave-type lava --w 60 --h 45 --out lava
mpw.py render lava -o fic-lava-cave.png
```

## Battle map with a road

Battle map: trees, boulders, ruined walls, torchlight and a road.

![Battle map with a road](gallery/fic-battle-road.jpg)

```
mpw.py gen battle --seed 7 --road --out road
mpw.py render road -o fic-battle-road.png
```

## Swamp battle map

Swamp biome: open water, reeds and banks.

![Swamp battle map](gallery/fic-battle-swamp.jpg)

```
mpw.py gen battle --seed 7 --biome swamp --out swamp
mpw.py render swamp -o fic-battle-swamp.png
```

## Star sector

A subsector: star colours, world symbols, starports, routes by jump.

![Star sector](gallery/fic-sector.jpg)

```
mpw.py gen sector --seed 12 --out sub
mpw.py render sub -o fic-sector.png
```

## Star system chart

A star system on a log distance axis, with the habitable zone, snow line and data table.

![Star system chart](gallery/fic-system.jpg)

```
mpw.py gen system --seed 4 --out sys
mpw.py render sys -o fic-system.png
```

## Star system, to scale

The same system from above, to scale, with an inner-system inset.

![Star system, to scale](gallery/fic-system-top.jpg)

```
mpw.py render sys --view scale -o fic-system-top.png
```

## Ship deck plan

A two-deck ship plan: rooms by function, doors, airlock, lift.

![Ship deck plan](gallery/fic-deck.jpg)

```
mpw.py gen deck --seed 3 --out deck
mpw.py render deck -o fic-deck.png
```

## Ocean world

An ocean planet with clouds as a lit globe, texture beside it.

![Ocean world](gallery/fic-ocean-globe.jpg)

```
mpw.py gen planet --seed 6 --kind ocean --clouds --out pl
mpw.py render pl --view globe -o fic-ocean-globe.png
```

## Gas giant

A gas giant globe with bands and a storm.

![Gas giant](gallery/fic-gas-globe.jpg)

```
mpw.py gen planet --seed 9 --kind gas --out gas
mpw.py render gas --view globe -o fic-gas-globe.png
```

## Survey chart

A world in the star-chart look, for a sci-fi colony.

![Survey chart](gallery/fic-survey.jpg)

```
mpw.py gen world --seed 31 --cells 30000 --style latinate --out alien
mpw.py render alien --style star-chart --title "Survey Chart: Kepler-c Colony" -o fic-survey.png
```
