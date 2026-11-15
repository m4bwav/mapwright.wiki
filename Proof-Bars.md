mapwright states its accuracy as numbers and tests them. There are two kinds: the bars `check` runs on a generated map, and the bars the test suite holds for the format and geodesy code.

## The bars `check` runs

`python scripts/mpw.py check DIR` exits 1 if any bar fails. Run it before handing a map over.

| Bar | Passes when |
|---|---|
| 1 | every river runs downhill to the sea, or through a lake to it |
| 2 | no river splits outside a marked delta |
| 3 | each lake has at most one outlet |
| 4 | the same recipe gives byte-identical files |
| 5 | a child's coast is within 1 parent cell spacing of the parent's coast |
| 6 | parent rivers are in the child within 1 parent spacing |
| 7 | temperature falls toward the pole and the lee of mountains is drier (not judged with too few samples) |
| 8 | every settlement is on land and not in a lake |
| 9 | all settlements of one landmass are joined by roads |
| 10 | no road runs through sea or lake, and roads step cell to cell (there are no ferries) |
| 11 | names are unique and every named feature has one |
| 12 | the same seed gives byte-identical names.json and features.geojson |
| 13 | a child keeps the parent's settlements and roads within 1 parent plus 1 child spacing |
| 14 | no two labels overlap |
| 15 | no label is cut by the map edge |
| 16 | the labels read back by OCR |

Bars 5, 6 and 13 apply to child maps only. Bar 16 needs tesseract; without it the bar prints SKIP with the reason, which is not a pass. `--no-labels` skips 14 to 16 and `--no-regen` skips the regeneration bars.

From a real run:

```sh
python scripts/mpw.py check isles-south.map
```

```text
bar 1 PASS: every river runs downhill to the sea or through a lake to it (42 river cells, 0 failures)
bar 2 PASS: no river splits outside a marked delta (0 splits, 0 rivers that stop on land, 0 marked deltas)
bar 3 PASS: each lake has at most one outlet (3 lakes, max outlets 1)
bar 4 PASS: same recipe gives byte-identical files (all 8 files identical)
bar 5 PASS: child coast within 1 parent spacing of the parent coast (875 child coast segments, max 0.679, mean 0.177 parent spacings)
bar 6 PASS: parent rivers present in the child within 1 parent spacing (4 parent river points, max 0.128 parent spacings)
bar 7 PASS: climate: temperature falls poleward; lee of mountains drier (sea-level temp by 10-deg band 25.9/22.7; windward 0 vs leeward 32 cm/yr (too few samples, shadow not judged))
bar 8 PASS: every settlement on land and not in a lake (21 settlements, 0 in water)
bar 9 PASS: all settlements of one landmass connected by roads (3 landmasses with settlements, 0 split)
bar 10 PASS: roads never run through sea or lake cells (no ferries) and step cell to cell (27 roads, 758 road cells, 0 in water, 0 jumps)
bar 11 PASS: names unique and present for every named feature (37 names, 0 duplicates, 0 features unnamed, 0 feature names missing from names.json)
bar 12 PASS: same seed gives byte-identical names.json and features.geojson (identical)
bar 13 PASS: child keeps parent settlements and roads within 1 parent + 1 child spacing (8 parent settlements in window, 0 missing or renamed, max shift 1.42 km; 141 parent road points, max 1.43 km; tolerance 9.91 km)
bar 14 PASS: labels: none overlap (23 labels, 0 overlapping pairs)
bar 15 PASS: labels: none cut by the edge (0 cut)
bar 16 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

## The bars the tests hold

`python -m unittest discover -s tests` ran 61 tests on 2026-11-14, all passing.

- Format round trips (GeoJSON, GPX, KML) within 1e-7 degrees.
- Projection forward then inverse within 1e-9 degrees on a 10-degree grid.
- Equal-area projections (Mollweide, Lambert azimuthal, Equal Earth) keep area ratios within 1e-6.
- Distances match published values to 1 mm: Geoscience Australia's Flinders Peak to Buninyong (GRS80, 54972.271 m) and GeographicLib's Wellington to Salamanca (WGS84, 19959679.267 m).
- Robinson matches PROJ's own test rows within 0.1 mm.

A bar is never loosened without a new measurement written in the repository's TESTS.md.
