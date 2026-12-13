New in 1.3.0. Eight generators for game layouts and diagrams. Each writes `recipe.json`, a data file and `map.svg`; `mpw.py check DIR` runs its proof bars and regenerates it byte for byte. Rules, measured numbers and sources: [references/more-map-types.md](https://github.com/m4bwav/mapwright/blob/main/references/more-map-types.md).

## Run node map

floors of rooms on non-crossing paths to a boss; room types by odds and rules (no early elites, no repeats, distinct exits).

```
mpw.py gen nodemap --seed 4 --out run
```

![Run node map](gallery/more-nodemap.png)

## Room-grid floor

rooms grown on a grid from the middle; boss on the farthest dead end, treasure, shop and a secret room.

```
mpw.py gen roomgrid --seed 4 --level 1 --out floor
```

![Room-grid floor](gallery/more-roomgrid.png)

## Side-view platformer level

4 x 4 rooms with a guaranteed drop-down route from entrance (green) to exit (red).

```
mpw.py gen platformer --seed 4 --out level
```

![Side-view platformer level](gallery/more-platformer.png)

## Wave function collapse tiles

eight terrains, every neighbour pair allowed; `--clump` grows patches, `--island` pre-fills a sea border and land core.

```
mpw.py gen wfc --seed 4 --out tiles
```

![Wave function collapse tiles](gallery/more-wfc.png)

## Fair skirmish map

2 or 4 players, rotational symmetry, resources in distance rings, equal walks to each resource.

```
mpw.py gen skirmish --seed 4 --players 2 --out arena
```

![Fair skirmish map](gallery/more-skirmish.png)

## Metro diagram

lines at 45-degree angles, bends of 45 degrees at most, interchanges, named stations.

```
mpw.py gen metro --seed 4 --lines 5 --out metro
```

![Metro diagram](gallery/more-metro.png)

## Maze

backtracker, wilson, prim or kruskal, optional `--braid` loops, solution drawn faintly.

```
mpw.py gen maze --seed 4 --algo backtracker --out maze
```

![Maze](gallery/more-maze.png)

## Political realms

capitals from a world's settlements grow over land by travel cost; each realm in one piece.

```
mpw.py gen realms --parent world --count 6 --out realms
```

![Political realms](gallery/more-realms.png)
