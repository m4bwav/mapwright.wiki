[Back to Invented worlds](Gallery-Invented-Worlds)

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
