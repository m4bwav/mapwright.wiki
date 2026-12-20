[Back to the gallery](Gallery)

More generators and the rest of the commands: [Generate game maps](Generate-Game-Maps).

## Metroidvania world

Areas behind ability gates; the legend says where each ability is found and what it opens.

![Metroidvania world](gallery/game-metroidvania.png)

```
mpw.py gen metroidvania --seed 3 --out mv
mpw.py render mv -o game-metroidvania.png
```

## Metro diagram

Five lines on 45-degree angles; every station label placed clear of the others and of the canvas edge.

![Metro diagram](gallery/game-metro.png)

```
mpw.py gen metro --seed 4 --lines 5 --out metro
mpw.py render metro -o game-metro.png
```

## Koppen climates

A climate model 2 world coloured by Koppen-Geiger class, with monsoon, savanna and dry-winter climates from the seasonal rain.

![Koppen climates](gallery/fic-koppen.jpg)

```
mpw.py gen world --seed 7 --cells 3000 --out w7
mpw.py render w7 --style koppen --title "Koppen climates" -o fic-koppen.png
```

## Political realms

Six realms grown from the cities of that world by travel cost.

![Political realms](gallery/game-realms.png)

```
mpw.py gen realms --parent w7 --count 6 --out realms
mpw.py render realms -o game-realms.png
```

## Run node map

Floors of rooms on non-crossing paths to a boss.

![Run node map](gallery/game-nodemap.png)

```
mpw.py gen nodemap --seed 4 --out run
mpw.py render run -o game-nodemap.png
```

## Skirmish arena

A two-player map with fair starts and resources.

![Skirmish arena](gallery/game-skirmish.png)

```
mpw.py gen skirmish --seed 4 --players 2 --out arena
mpw.py render arena -o game-skirmish.png
```

## Maze

Recursive backtracker, with the solution drawn.

![Maze](gallery/game-maze.png)

```
mpw.py gen maze --seed 4 --algo backtracker --out maze
mpw.py render maze -o game-maze.png
```
