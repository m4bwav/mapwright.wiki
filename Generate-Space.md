Science fiction maps: a star map of hexes, a star system, a planet texture and a ship or station deck plan. Each is a recipe folder ([Recipe format](Recipe-Format)), checked by [proof bars](Proof-Bars) and exported where a tool takes it ([Export](Export)). All take `--seed`, `--out` and `--json`; the named ones take `--name-style`.

## gen sector

One world per occupied hex of a subsector (8 x 10, the default) or a sector (32 x 40, `--size sector`). `--density` is the share of hexes with a world; `--jump` the jump range in hexes. Worlds are joined by the relative neighbourhood graph plus the minimum spanning tree, so the route graph is always connected; routes longer than the jump range are marked long. It writes a T5 tab-delimited file (`sector.tab`) as well as the drawing.

```sh
python scripts/mpw.py gen sector --seed 5 --out spin.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote spin.map: Vovivio, 57 worlds, 90 routes (0 long) in 0.03 s
```

```sh
python scripts/mpw.py check spin.map
```

```text
bar 1 PASS: sector: route graph connected (57 worlds, 90 routes, 1 component(s), 6 bridges (chokepoints listed, not failed))
bar 2 PASS: sector: jump routes within jump 2, longer ones marked long (90 jump, 0 long, 0 mislabelled)
bar 3 PASS: sector: worlds inside the grid, one per hex (57 worlds, 0 outside, 0 sharing a hex)
bar 4 PASS: sector: T5 tab file reads back (57 rows read back by header, hex, name and UWP match: True)
bar 5 PASS: same seed gives byte-identical files (6 files identical)
bar 6 PASS: labels: none overlap (57 labels, 0 overlapping pairs)
bar 7 PASS: labels: none cut by the edge (0 cut)
bar 8 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

### Real near stars

`--real` places the stars of a small bundled table (`scripts/data/near-stars.csv`) by parallax; `--radius-pc` sets how far out, and `--jump` is then in parsecs.

```sh
python scripts/mpw.py gen sector --real --radius-pc 4 --out near.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote near.map: Near stars within 4.0 pc, 12 worlds, 13 routes (7 long) in 0.02 s
```

## gen system

A star (`--star M|K|G|F`), planets kept at least 12 mutual Hill radii apart, and moons inside each planet's Hill sphere. `--planets N` sets the count. It writes a schematic (`map.svg`) and an orbit diagram (`orbits.svg`); `render --view scale` draws the system to scale.

```sh
python scripts/mpw.py gen system --seed 5 --star G --out sol2.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote sol2.map: Quusa (G7 V), 5 planets, 0 moons in 0.02 s
```

```sh
python scripts/mpw.py check sol2.map
```

```text
bar 1 PASS: system: every orbit outside the star (5 planets, 0 too close; star radius 0.00482 AU)
bar 2 PASS: system: neighbours at least 10 mutual Hill radii apart (orbits ascending True, closest pair 35.9 mutual Hill radii)
bar 3 PASS: system: moons inside their planet's Hill sphere and outside the planet (0 moons, 0 outside the bounds)
bar 4 PASS: system: habitable zone scales with sqrt(L) and zones match it (1.037-1.823 AU for L = 1.1915, 0 bodies in the wrong zone)
bar 5 PASS: system: no orbit crosses its neighbour (apoapsis below the next periapsis) (0 crossing pairs)
bar 6 PASS: system: years follow Kepler's third law (0 of 5 planets off by more than 0.1%)
bar 7 PASS: same seed gives byte-identical files (6 files identical)
bar 8 PASS: labels: none overlap (10 labels, 0 overlapping pairs)
bar 9 PASS: labels: none cut by the edge (0 cut)
bar 10 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
bar 11 PASS: labels: none overlap (orbits.svg) (5 labels, 0 overlapping pairs)
bar 12 PASS: labels: none cut by the edge (orbits.svg) (0 cut)
bar 13 SKIP: labels: read back by OCR (orbits.svg) (skipped: tesseract not found (install it to run this bar))
```

The generator spaces planets at least 12 mutual Hill radii apart (CHANGELOG 0.6.0); the bar passes at 10, so it leaves a margin. Bars 5 and 6 came in 0.25.0.

### Orbits, days and temperatures (since 0.25.0)

Each planet in `system.json` now carries its eccentricity (`e`, `periapsis_au`, `apoapsis_au`), year (`year_yr`, `year_days`), day (`sidereal_day_h`, `solar_day_h`), axial tilt (`tilt_deg`), tidal lock (`tidally_locked`, `lock_time_gyr`) and temperatures (`albedo`, `t_eq_k`, `greenhouse_k`, `t_mean_k`, `t_peri_k`, `t_apo_k`). Planet d of the `sol2.map` run above:

<!-- outputs: skip (one entry of system.json, cut by hand) -->
```json
{"name": "Quusa d", "kind": "rocky", "a_au": 0.801659, "e": 0.055, "year_days": 256.485, "sidereal_day_h": 21.725, "tilt_deg": 0.71, "solar_day_h": 21.802, "tidally_locked": false, "lock_time_gyr": 43.0103, "t_eq_k": 313.6, "t_mean_k": 328.8}
```

Three new options:

- `--lock distance|physics`: the tidal lock rule. `distance` (default) is the old distance rule; `physics` compares the Gladman despin time with the system's age. `system.json` records it as `lock_rule`.
- `--companion` adds a second star, `random` or `q,a_au,e` (mass ratio, separation in AU, eccentricity). Planets orbit the primary only and stay inside the Holman and Wiegert (1999) stable limit.
- `--tab FILE` with `--sector-seed` and `--hex` reads that hex's row of a T5 tab file and pins the full star (class, subtype, luminosity) and the gas-giant count from its `Stars` and `PBG` columns.
- Since 1.4.0 `--sector-seed` with `--hex` keeps the star the sector rolled for that hex even without `--tab`. A sector made with `--size sector` or a non-default `--density` needs the same values as `--sector-size` and `--sector-density`.

```sh
python scripts/mpw.py gen system --seed 5 --star G --lock physics --companion 1,30,0.1 --out bin.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote bin.map: Quusa (G7 V), 5 planets, 0 moons in 0.02 s
```

`system.json` then holds `"companion": {"mass_sun": 1.0448, "mass_ratio": 1.0, "a_au": 30.0, "e": 0.1, "mu": 0.5, "stable_limit_au": 7.2213, ...}`: for two equal stars 30 AU apart on e = 0.1, planets stay inside 7.22 AU of the primary. `check bin.map` prints the same 13 bars, all PASS apart from the two OCR skips.

```sh
python scripts/mpw.py gen sector --seed 5 --out spin.map
python scripts/mpw.py gen system --sector-seed 5 --hex 0102 --tab spin.map/sector.tab --out pin.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote spin.map: Vovivio, 57 worlds, 90 routes (0 long) in 0.23 s
wrote pin.map: Saeha (G8 V), 8 planets, 14 moons in 0.05 s
```

Hex 0102 of that sector reads `G8 V` and PBG `512` in `sector.tab`, and the system matches it: G8 V. Before 1.4.0 only the class letter was pinned (G5 V), and without `--tab` the star came out M8 V. Now `gen system --sector-seed 5 --hex 0102 --out one.map` also gives `Saeha (G8 V)`.

A full-size, sparser sector:

```sh
python scripts/mpw.py gen sector --seed 5 --size sector --density 0.3 --out big.map
python scripts/mpw.py gen system --sector-seed 5 --sector-size sector --sector-density 0.3 --hex 0104 --out k5.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote k5.map: Hiare (K5 V), 5 planets, 4 moons in 0.08 s
```

Hex 0104 of `big.map/sector.tab` reads `K5 V`.

## sky

Since 0.25.0 `sky` draws a star chart from a CSV of real stars (`ra,dec,mag,name`, degrees and visual magnitude; `#` lines are comments). It is separate from the `star-chart` style, which is a decorative palette. Options: `--projection stereographic|sinusoidal`, `--orientation sky|globe` (sky: as seen from Earth, east on the left; globe: mirrored, as on a celestial globe), `--epoch` (stated on the chart, not converted), `--mag-limit` (faintest drawn), `--centre RA,DEC`, `--title`, and `--period YEAR` with `--uses` for the period lint of [Proof bars](Proof-Bars) (kind `sky`). It writes the SVG and a descriptor `NAME.sky.json` beside it, and runs its bars on the result.

The repository ships `scripts/data/sky-sample.csv`, 16 bright stars around Orion (typed from SIMBAD values, for demonstration only; 15 get a label here):

```sh
python scripts/mpw.py sky scripts/data/sky-sample.csv -o orion.svg
```

```text
wrote orion.svg
PASS: sky chart states area, orientation, projection, epoch, magnitude limit (all five stated)
PASS: magnitude legend: one entry per step, radii strictly decreasing in fixed steps (9 entries, ratios 1.30, 1.30, 1.30, 1.30, 1.30, 1.30, 1.30, 1.30)
PASS: labels: none overlap (15 labels, 0 overlapping pairs)
PASS: labels: none cut by the edge (0 cut)
```

`orion.sky.json` states the same five facts: `"sky_area": "RA 3.8h to 7.8h, Dec -18 to +46 deg"`, `"orientation": "sky"`, `"projection": "stereographic"`, `"epoch": "J2000"`, `"mag_limit": 6.0`. With `--period 1600` two more lines follow:

```text
PASS: period 1600 (sky): nothing younger than the year (4 conventions checked)
PASS: period 1600: warnings (WARN equatorial grid as the main grid (Flamsteed's atlas, 1729; earlier atlases exist); a chart plotted for epoch 2000.0 (Tirion, 1981))
```

```sh
python scripts/mpw.py render sol2.map -o sol2-scale.svg --view scale
```

```text
wrote sol2-scale.svg
```

### Per-place seeds (since 0.17.0)

`gen sector --systems` also writes a full system for every world in `systems/<hex>/`, each seeded from the sector seed and its hex (`place_seed(seed, "system", hex)`, blake2b, 8 bytes). `gen system --sector-seed S --hex H` makes that same system on its own, byte-identical, so a sector and any one of its systems can be rebuilt separately. From a real run on v0.17.0:

```sh
python scripts/mpw.py gen sector --seed 5 --systems --out spin.map
python scripts/mpw.py gen system --sector-seed 5 --hex 0102 --out one.map
diff -r spin.map/systems/0102 one.map
```

```text
wrote spin.map: Vovivio, 57 worlds, 90 routes (0 long) in 0.23 s
wrote one.map: Saeha (M8 V), 7 planets, 10 moons in 0.02 s
```

`spin.map/systems/` holds 57 folders, one per world, and `diff` prints nothing. Without `--systems` the sector folder is unchanged from 0.16.0.

## gen planet

An equirectangular texture of one of six kinds (`--kind rocky|ice|ocean|gas|moon|locked`), sampled from 3D noise on the sphere, so it has no seam and no pinch at the poles. `--width` is even and at least 512; the height is half.

```sh
python scripts/mpw.py gen planet --seed 5 --kind ocean --width 512 --out blue.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote blue.map: ocean planet texture 512x256, 0 craters in 0.72 s
```

`export --to sphere` checks the seam and poles and writes the texture with a note for three.js and Blender ([Export](Export#planet-texture)).

## gen deck

Ship (`--hull ship`) or station decks with a spine corridor, rooms, doors, an airlock and lifts that line up between decks. `--w` is the length and `--h` the beam, in 1.5 m squares; `--decks N`; `--pps` pixels per square in `map.svg`.

```sh
python scripts/mpw.py gen deck --seed 5 --hull ship --decks 2 --out ship.map
```

<!-- outputs: skip (the timing at the end differs per run) -->
```text
wrote ship.map: Botomabiom, 2 deck(s), 26 rooms in 0.02 s
```

```sh
python scripts/mpw.py check ship.map
```

```text
bar 1 PASS: deck: every room reached from the airlock (26 rooms on 2 deck(s), 0 unreached)
bar 2 PASS: deck: every floor square reached (759 of 759 reached)
bar 3 PASS: deck: every door joins two floors (26 doors, 0 bad)
bar 4 PASS: deck: airlock has an inner door and an outer door to space (outer at [18, 1] opens to space: True; inner door: True)
bar 5 PASS: deck: lifts line up on every deck (lift squares per deck: [1, 1])
bar 6 PASS: same seed gives byte-identical files (5 files identical)
bar 7 PASS: labels: none overlap (26 labels, 0 overlapping pairs)
bar 8 PASS: labels: none cut by the edge (0 cut)
bar 9 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

Decks are numbered from 1 in `path` and `export --deck`. `render --title` is unused on space maps and says so.
