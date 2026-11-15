## Install

As a Claude Code plugin, add the repository as a marketplace or clone it and point your agent at `skills/mapwright/SKILL.md`. The script runs on its own too:

```sh
git clone https://github.com/m4bwav/mapwright
cd mapwright
python scripts/mpw.py --version
```

```text
0.2.0
```

## Check the machine

```sh
python scripts/mpw.py doctor
```

<!-- outputs: skip (machine-specific: versions and paths differ per machine) -->
```text
mapwright 0.2.0
python        3.14.6 ok
sqlite        3.50.4
browser       C:\Program Files\Google\Chrome\Application\chrome.exe
numpy         2.5.2
shapely       2.1.2
pyproj        absent (optional)
gdal          absent (optional)
geographiclib absent (optional)
```

Only Python is required. Without a browser, render to `.svg`.

## A first world

```sh
python scripts/mpw.py gen world --seed 7 --style nordic --out isles.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles.map: 15876 cells, 48 rivers, 22 lakes, 81 settlements, 94 roads, 162 names in 1.31 s
```

The same seed gives byte-identical files on every run. `isles.map` is a folder; see [Recipe format](Recipe-Format).

## Zoom in and check

```sh
python scripts/mpw.py zoom isles.map --out isles-south.map
python scripts/mpw.py check isles-south.map
```

`zoom` picks the coast-richest quarter and keeps the parent's coast, rivers, settlements, roads and names. `check` prints 16 bars and exits 1 if any fails ([Proof bars](Proof-Bars)).

## Render it

```sh
python scripts/mpw.py render isles.map -o isles.png --style ink-and-parchment
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote isles.png: style ink-and-parchment, 83 labels (57 dropped), 10 legend entries, 0.68 s
```

Labels that find no free spot are dropped, never squeezed in. Next: [Commands](Commands).
