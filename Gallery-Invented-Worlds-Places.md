[Back to Invented worlds](Gallery-Invented-Worlds)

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
