mapwright is not on a package registry. Releases are tags and GitHub releases on [m4bwav/mapwright](https://github.com/m4bwav/mapwright/releases); to upgrade, pull the repository (or reinstall the plugin) and check out the tag. Details per release are in the [CHANGELOG](https://github.com/m4bwav/mapwright/blob/main/CHANGELOG.md).

## Releases

| Version | Tagged | Adds |
|---|---|---|
| 1.45.0 | 2026-12-23 | `gen drift --back` on a map of a region completes the lands that run off the map, so whole continents lie together there too; what is made up is drawn paler, and `--no-beyond` leaves it away ([Put the lands back together](Geologic-Maps#put-the-lands-back-together)) |
| 1.44.0 | 2026-12-22 | `gen drift --back` on a map of the whole world moves the lands on the globe, so every continent comes back in full; `--beside` and `--cut` tell it what you know; `import` brings open data of the whole world in as 360 by 180 degrees ([Put the lands back together](Geologic-Maps#put-the-lands-back-together)) |
| 1.43.0 | 2026-12-22 | Azgaar maps keep their lakes and the names of lakes and rivers; their cells as GeoJSON bring heights; villages from Watabou's generator; bridges in imported cities. Import a map again to get its lakes; older folders stay as they are ([What you can give it](Import-Maps#what-you-can-give-it)) |
| 1.42.0 | 2026-12-22 | `gen drift --back`: the lands of a map laid together as the one continent they may have come from, with a strip of how they came apart; `fetch` no longer credits a file to another project on the same host ([Put the lands back together](Geologic-Maps#put-the-lands-back-together)) |
| 1.41.0 | 2026-12-22 | `gen drift`: worlds made by moving plates, and maps run some million years on, with a strip of stages and the reason for every range ([Run the plates forward](Geologic-Maps#run-the-plates-forward)) |
| 1.40.0 | 2026-12-22 | draw plate boundaries yourself: `serve WORLD --plates`, or `gen tectonic --boundary` and `--lines` ([Draw the plates yourself](Geologic-Maps#draw-the-plates-yourself)) |
| 1.39.0 | 2026-12-22 | `read PICTURE --towns` finds the dots of towns and draws close-ups to read their names from; a "Find the towns" button on the marking page; towns in a list may have no name ([Names from a picture](Import-Maps#names-from-a-picture)) |
| 1.38.1 | 2026-12-22 | a shorter skill description, so every agent loads it |
| 1.38.0 | 2026-12-22 | `import` finds hills drawn as arcs and shapes the land by them; `--outline` no longer loses part of the sea behind a boxed legend ([Heights from a flat drawing](Import-Maps#heights-from-a-flat-drawing)) |
| 1.37.0 | 2026-12-22 | `import --river-colour` reads rivers and lakes drawn as lines ([Maps drawn in lines](Import-Maps#maps-drawn-in-lines)) |
| 1.36.0 | 2026-12-22 | `import --outline` reads maps drawn in lines, where sea and land have the same colour ([Maps drawn in lines](Import-Maps#maps-drawn-in-lines)) |
| 1.35.0 | 2026-12-22 | Azgaar saves keep their rivers, states and biomes without extra exports, and `import` reads the full JSON export ([Import a map](Import-Maps#what-you-can-give-it)) |
| 1.34.0 | 2026-12-22 | `import` no longer reads lettering, frames and page margins as land. Import a picture again for a cleaner coast; older folders stay as they are ([Import a map](Import-Maps#what-to-know)) |
| 1.33.0 | 2026-12-22 | `serve PICTURE --out NEW` opens a page to mark a picture and import it ([Import a map](Import-Maps#mark-the-picture-in-your-browser)) |
| 1.32.0 | 2026-12-22 | `serve WORLD --edit` opens a page to draw changes on ([Edit a world](Edit-A-World#draw-on-the-map)) |
| 1.31.0 | 2026-12-22 | `render PICTURE --symbols-from DIR` places mountains, hills and trees by an imported map ([Draw on your map](Draw-On-Your-Map#without-pointing)) |
| 1.30.0 | 2026-12-22 | `import PICTURE --shaded-relief` estimates heights from light and shadow ([Import a map](Import-Maps#heights-from-shaded-relief)) |
| 1.29.0 | 2026-12-22 | mountains drawn as round humps are found on import, and `render --peaks` picks the outline ([Import a map](Import-Maps)) |
| 1.28.0 | 2026-12-22 | realms grow from their names on a map without borders ([Import a map](Import-Maps#realms-by-name)) |
| 1.27.0 | 2026-12-22 | `read` lists the colours of a legend, ready for `import` ([Import a map](Import-Maps#the-colours-of-a-legend)) |
| 1.26.0 | 2026-12-22 | `import PICTURE --biome-colours` keeps painted biomes ([Import a map](Import-Maps#biomes-from-a-painted-map)) |
| 1.25.0 | 2026-12-22 | `import PICTURE --height-colours` reads heights from a map in height tints ([Import a map](Import-Maps#heights-from-a-tinted-map)) |
| 1.24.0 | 2026-12-22 | `render WORLD --gyres` draws ocean gyres from the winds and the coast ([Generate worlds](Generate-Worlds)) |
| 1.23.0 | 2026-12-22 | `import map.png places.csv` keeps the towns, realms and names a picture shows ([Import a map](Import-Maps#names-from-a-picture)) |
| 1.22.0 | 2026-12-22 | `import PICTURE --border-colour` reads realm borders off a picture ([Import a map](Import-Maps#borders-and-capitals)) |
| 1.21.0 | 2026-12-22 | `render WORLD --realms DIR` draws realm borders and names on the map ([Generate game maps](Generate-Game-Maps)) |
| 1.20.0 | 2026-12-22 | Countries in GeoJSON and states in an Azgaar save keep their borders and capitals; `gen realms --capitals` ([Import a map](Import-Maps)) |
| 1.19.0 | 2026-12-22 | `import` finds drawn mountain peaks on a picture by their shape and raises the land under them ([Import a map](Import-Maps)) |
| 1.18.0 | 2026-12-22 | `remake DIR`: a region, realm map or plate map follows its edited world ([Edit a world](Edit-A-World)) |
| 1.17.0 | 2026-12-22 | `edit WORLD ACTION plan.geojson`: shapes drawn in a GIS ([Edit a world](Edit-A-World)) |
| 1.16.0 | 2026-12-22 | `project` moves 16-bit heightmaps; `render PICTURE --avoid COLOUR` keeps roads clear of symbols |
| 1.15.0 | 2026-12-22 | `edit WORLD raise, lower, land, sea, coast or river`: change a world and keep the rest, with undo; `check` no longer fails on `--hook` worlds ([Edit a world](Edit-A-World)) |
| 1.14.0 | 2026-12-21 | `gen tectonic` on an imported map fits plates to its land; `--fit`, `--plates N` ([Geologic maps](Geologic-Maps)) |
| 1.13.0 | 2026-12-21 | `project MAP --from A --to B`: a whole picture or vector file in another projection, and back; the equidistant conic ([Commands](Commands-Files-and-measuring)) |
| 1.12.0 | 2026-12-21 | `gen hexcrawl --parent DIR --hex 0807 --ratio 6`: one hex of a hexcrawl, world or region in small hexes ([Draw on your map](Draw-On-Your-Map)) |
| 1.11.0 | 2026-12-21 | `render MAP --hexes 10km`: a numbered hex grid at a real scale over a picture, world, region or city ([Draw on your map](Draw-On-Your-Map)) |
| 1.10.0 | 2026-12-21 | `render PICTURE` draws mountains, hills and trees over a map picture ([Draw on your map](Draw-On-Your-Map)) |
| 1.9.0 | 2026-12-21 | `import` estimates heights for a flat drawing; mark mountains with `--mountain-colour`, `--mountain-box` or GeoJSON. Drawn lakes beside the sea or a second river are kept ([Import a map](Import-Maps)) |
| 1.8.0 | 2026-12-21 | `import --km` states the real width of a map; `gen realms` draws the true coast ([Import a map](Import-Maps)) |
| 1.7.0 | 2026-12-21 | `import` reads One Page Dungeon and Medieval Fantasy City Generator exports ([Import a map](Import-Maps)) |
| 1.6.1 | 2026-12-21 | `import --ignore`: skip a legend, title or scale box on a picture |
| 1.6.0 | 2026-12-21 | `import`: a picture, heightmap, GeoJSON or Azgaar `.map` as a world folder ([Import a map](Import-Maps)); `trace --mode lines` keeps slanting lines in one piece |
| 1.5.0 | 2026-12-14 | `gen geology` and `gen tectonic` ([Geologic maps](Geologic-Maps)) |
| 1.4.0 | 2026-12-13 | `gen metroidvania`; metro station labels placed without overlap; seasonal rain in climate model 2 and `render --style koppen`; `gen system --sector-seed --hex` keeps the sector's star, with `--sector-size` and `--sector-density`; `sky` places all 16 sample labels. Koppen classes of existing model 2 worlds change (rain totals do not) |
| 1.3.0 | 2026-12-13 | Eight map types: `gen nodemap`, `roomgrid`, `platformer`, `wfc`, `skirmish`, `metro`, `maze`, `realms` ([Generate game maps](Generate-Game-Maps)) |
| 1.2.1 | 2026-12-11 | `site`: a lot with its own `color` keeps that colour on every edge, also on an edge it shares |
| 1.2.0 | 2026-12-11 | `site --views all`: aerial, topo and aerial-with-contours sheets from one run; `site --outlines`; `--style limned`; fantasy map details (fields, tree species, poplar avenues, arced region names, peak outlines) ([Site maps](Site-Maps)) |
| 1.0.0 | 2026-12-07 | First stable release: no new commands; command names, flags, recipe formats and proof bars are settled for 1.x |
| 0.44.0 | 2026-12-06 | `site`: parcels or any polygons over aerial photos (Esri or USGS) and topo sheets with contours and an elevation key |
| 0.43.0 | 2026-12-06 | Showpiece looks: `fantasy` style for worlds, regions and cities; `old-school`, `vellum` and `battlemat`; cave chambers and lava glow; system, sector, deck and globe redesigns ([Styles](Styles), [Gallery](Gallery)) |
| 0.42.0 | 2026-12-06 | `relief --bbox W,S,E,N`: hillshaded maps of real places from open elevation tiles; `MAPWRIGHT_PNG_SCALE` |
| 0.41.0 | 2026-12-03 | Tiled draw bars and tile-name order bars; `check DIR --tmj X.tmj` ([Export](Export)) |
| 0.40.0 | 2026-11-28 | `gen dungeon --deck`: 20 room cards laid door to door into a map, with wander checks and a walk that must end at the start |
| 0.39.0 | 2026-11-28 | `lint` families `forks` and `lair-charge`; `gen world --hook` and `--survey-report`; `gen region --prospects` |
| 0.38.0 | 2026-11-27 | `grow --stronghold` (with `--facade-only`); `lint` families `traps` and `base`; lair home hazards; `gen hexcrawl --anchors-only --risk-rings` |
| 0.37.0 | 2026-11-27 | `gen dungeon --method cave --cave-type` with geography flags; `lint` family `signal`; new `grow` command; city districts gain `people`, `quarter` and `shops` |
| 0.36.0 | 2026-11-26 | `gen hexcrawl`: a wilderness hex sandbox with a `sandbox.json` kit that `lint` checks |
| 0.35.0 | 2026-11-26 | `lint` families `hostile`, `doom`, `questions`, `omens`, `portals` and `cue`: hostile bases, doom tracks, open questions, omens, one-way portals and threat cues (questions are report lines, not warnings) |
| 0.34.0 | 2026-11-26 | `lint` family `locks`: softlocks, one key room, tolls, wandering keys, decoys |
| 0.33.0 | 2026-11-26 | `lint` families `layers`, `terrain` and `lair`: plane layers, special terrain trade-offs, lairs |
| 0.32.0 | 2026-11-26 | `lint` family `supply`: supply lines over weighted hexes, nested hex scales |
| 0.31.0 | 2026-11-26 | `lint` warns on routes with no trade-off, hub links with no cue, district neighbours |
| 0.30.0 | 2026-11-26 | `lint` warns on a dead-end climax, flat levels, hookless empty rooms, faction ecology |
| 0.29.0 | 2026-11-26 | `lint` command for room plans (layout, five-room roles, tavern, landmarks, escape) |
| 0.28.0 | 2026-11-21 | battle biomes with noise-band ground and scatter rules |
| 0.27.0 | 2026-11-17 | site-word names, current arrows, index grid, player dungeon, sector hazards |
| 0.26.0 | 2026-11-17 | measure compact, WFC failure notes, tactile selection rules |
| 0.25.0 | 2026-11-16 | climate model 2 for new worlds (currents, marine west coasts, continentality, snowline, Koppen; four new `check` bars) ([Generate worlds](Generate-Worlds#climate-model-2-since-0250)); `sky` star charts from real stars; `gen system` years, days, tilt, lock, temperatures and eccentricity with `--lock physics`, `--companion`, `--tab` ([Generate space](Generate-Space#sky)) |
| 0.24.0 | 2026-11-16 | `aistyle --control canny\|depth --strength S` ([Commands](Commands-Drawing#aistyle)) |
| 0.23.0 | 2026-11-16 | `gen dungeon --method blocks --corridor N` ([Generate places](Generate-Places#wide-corridors-since-0210)) |
| 0.22.0 | 2026-11-16 | `gen dungeon --method cyclic --corridor N` ([Generate places](Generate-Places#wide-corridors-since-0210)) |
| 0.21.0 | 2026-11-16 | `gen dungeon --corridor N`: corridors N squares wide for wide bodies ([Generate places](Generate-Places#wide-corridors-since-0210)) |
| 0.20.0 | 2026-11-16 | `path --agent N`: routes for a body N squares wide ([Paths and travel](Paths-and-Travel#agent-size-since-0200)) |
| 0.19.0 | 2026-11-16 | `export --nav --agent N`: walkable squares eroded for a body N squares wide ([Export](Export#agent-size-since-0190)) |
| 0.18.0 | 2026-11-16 | `gen region --chunk COL,ROW [--chunk-km 250]`: one chunk of a world with its own stable seed ([Generate worlds](Generate-Worlds#region-chunks-since-0180)) |
| 0.17.0 | 2026-11-16 | Per-place seeds: `gen sector --systems` writes `systems/<hex>/` per world; `gen system --sector-seed S --hex H` makes one alone, byte-identical ([Generate space](Generate-Space#per-place-seeds-since-0170)) |
| 0.16.0 | 2026-11-16 | The ink-and-parchment style carries `period=1600`, so `check --style ink-and-parchment` runs the period lint unasked ([Proof bars](Proof-Bars#period-lint-since-0150)) |
| 0.15.0 | 2026-11-16 | `check --period YEAR` with `--period-kind` and `--uses`: a period lint that fails conventions younger than the year ([Proof bars](Proof-Bars#period-lint-since-0150)) |
| 0.14.0 | 2026-11-16 | ports ranked by harbour quality (shelter, depth, river mouth, size); at most a quarter of settlements become ports, and `check` bar 14 also fails over that cap ([Proof bars](Proof-Bars)) |
| 0.13.0 | 2026-11-16 | `gen dungeon --method blocks` (exit-matched block grid, two new `check` bars); a settlement is a port only when it touches open sea, with a new `check` bar 14 ([Generate places](Generate-Places), [Proof bars](Proof-Bars)) |
| 0.12.0 | 2026-11-16 | battle maps put the title above the grid and the legend below it, so no square is hidden; `legend` works on battle maps; `--branches` treasure always inside its room; all-land zoom windows get rivers ([Generate places](Generate-Places), [Generate worlds](Generate-Worlds)) |
| 0.11.0 | 2026-11-16 | `path` honours locks and keys (`--ignore-locks`), `path --jps`, `export --nav`, `gen battle --density` and a legend of what is on the map, `gen dungeon --branches` ([Paths and travel](Paths-and-Travel), [Generate places](Generate-Places)) |
| 0.10.3 | 2026-11-16 | `--version`, `doctor` and `tool_version` print the real version again |
| 0.10.2 | 2026-11-16 | skill description and evals only; no script changes |
| 0.10.1 | 2026-11-15 | `render --title` on city, dungeon and battle maps; the space byte-identical bar ignores extra files in the folder |
| 0.10.0 | 2026-11-15 | `path`, `path --field`, `travel`, `check --chokepoints`, `check --fair` ([Paths and travel](Paths-and-Travel)) |
| 0.9.0 | 2026-11-15 | dungeon entrance and goal, cave flags, `--method cyclic`, `check --range`; geoBoundaries licences per file |
| 0.8.0 | 2026-11-15 | `aistyle` ([Commands](Commands-Drawing#aistyle)) |
| 0.7.0 | 2026-11-15 | `export` to engines, Tiled, mesh and print ([Export](Export)) |
| 0.6.0 | 2026-11-15 | `gen sector`, `gen system`, `gen planet`, `gen deck` ([Generate space](Generate-Space)) |
| 0.5.0 | 2026-11-15 | `gen city`, `gen dungeon`, `gen battle`, Universal VTT ([Generate places](Generate-Places)) |
| 0.4.0 | 2026-11-15 | `find`, `fetch` |
| 0.3.0 | not tagged | `read`, `trace` |
| 0.2.0 | not tagged | `gen world`, `gen region`, `zoom`, `check`, `names`, `render`, `label`, `legend`, `style`, `serve`, `sheet` |
| 0.1.0 | not tagged | `doctor`, `explain`, `inspect`, `convert`, `measure`, `project` |


## From 0.44.0 to 1.0.0

Nothing changes apart from the version line of `--version` and `doctor` and `tool_version` in new recipes. From 1.0.0 on, a change to a command name, a flag or a recipe format in a 1.x release gets its own section on this page.

## `--version` says 0.10.0

Fixed in 0.10.3. The v0.10.1 and v0.10.2 tags print 0.10.0 from `--version` and `doctor`, and write 0.10.0 as `tool_version` in new recipes: the `VERSION` constant in `scripts/mpw.py` was not bumped. `plugin.json` says 0.10.2. Use the tag, not `--version`, to tell those three apart.

## From 0.24.0 to 0.25.0

New world and region recipes use climate model 2, so the same seed gives different output from 0.24.0. On seed 7, `gen world` now writes 92 roads (94 before), and its zoomed child has 19 settlements, 22 roads and 35 names (21, 27 and 37 before). Renders, traces, exports and paths made from such a world change with it.

- `check` on a model 2 world or region prints 21 bars: four climate bars at 15 to 18, the label bars move from 15 to 17 to 19 to 21, and period lint bars from 18 and 19 to 22 and 23. Scripts that read bars by number need the new numbers.
- Recipes made before 0.25.0 have no climate block in `params` and regenerate exactly as before, with the old 17 bars.
- To keep 0.24.0 output for a new world, pass `--climate-model 1`: on seed 7 it gave the same files as 0.24.0 apart from `tool_version`.
- `gen system` adds fields to `system.json` and two bars (no crossing orbits, Kepler's third law), so system `check` prints 13 bars instead of 11; the planets and their orbits are unchanged for a seed.
- `style --list` describes `star-chart` as a decorative star field; real star charts are the new `sky` command.

## From 0.23.0 to 0.24.0

Nothing changes unless you pass `aistyle --control`.

## From 0.22.0 to 0.23.0

Nothing changes unless you pass `--corridor` above 1 with `--method blocks`.

## From 0.21.0 to 0.22.0

Nothing changes unless you pass `--corridor` above 1 with `--method cyclic`.

## From 0.20.0 to 0.21.0

Nothing changes unless you pass `gen dungeon --corridor N` with N above 1; such maps have no doors.

## From 0.19.0 to 0.20.0

Nothing changes unless you pass `path --agent N` with N above 1.

## From 0.18.0 to 0.19.0

Nothing changes unless you pass `--agent`; `--agent 0` is refused.

## From 0.17.0 to 0.18.0

Nothing changes unless you pass `--chunk`: `--window` regions give the same files.

## From 0.16.0 to 0.17.0

Nothing changes unless you pass `--systems` or `--sector-seed`: old sector and system seeds give the same files. `--seed` and `--sector-seed` on `gen system` are alternatives; `--hex` is a four-digit hex such as 0118.

## From 0.15.0 to 0.16.0

`check --style ink-and-parchment` now adds the period bar. A recipe in that style that uses a convention younger than 1600 (Mollweide, Robinson, elevation tints) fails where it passed on 0.15.0; check it with another style or change the projection. Other styles are unaffected.

## From 0.14.0 to 0.15.0

Nothing changes unless you pass `--period`: every example in this wiki printed the same on v0.15.0 apart from the version lines and timings.

## From 0.13.0 to 0.14.0

Every example in this wiki printed the same on v0.14.0 apart from the version lines, timings and bar 14 of the world `check` output:

- Fewer ports: open-coast settlements are ranked by harbour quality and only the best quarter (rounded up) become ports. Over 24 test worlds the port share fell from 0.889 to 0.261. The `isles-south.map` example now has 6 ports, not 16.
- `check` bar 14 also fails when ports exceed the cap; its text adds "at most 25% of settlements". Bar numbers are unchanged.

## From 0.12.0 to 0.13.0

Every example in this wiki printed the same on v0.13.0 apart from the version lines, timings and the world `check` output:

- `check` on a world or region has a new bar 14, every port touches open sea, so the label bars move from 14, 15, 16 to 15, 16, 17 and `check` prints 17 bars. Scripts that read bars by number need the new numbers.
- Ports: open sea is now the sea flooded in from the map border (a `zoom` window takes it from its parent). A town on a lake or an enclosed sea pocket is no longer a port. On seed 7 every other file is byte-identical to 0.12.0.
- `gen dungeon --method blocks` is new; `bsp`, `cave` and `cyclic` output is unchanged.

## From 0.11.0 to 0.12.0

Every example in this wiki printed the same on v0.12.0 apart from the version lines and timings. Two outputs change on purpose:

- A `zoom` window with no sea in it (an all-land grandchild) now drains to the border cells where the parent's rivers leave, so it gets rivers and passes bar 1. Worlds and windows that hold sea are byte-identical to 0.11.0 (seeds 1 to 8 checked).
- Battle map pictures are taller: the title and legend moved out of the grid into bands above and below it. The recipe and the grid are unchanged.

## From 0.10.x to 0.11.0

Two defaults changed; everything else in the wiki's examples printed the same on v0.11.0 (only the version lines, three new `explain` terms and timings differ):

- `path` on a cyclic dungeon now fetches each key before its lock, so the route can be much longer. On `keep.map` (seed 3) from the entrance 10,32 to the goal 17,17 it is 123 steps where 0.10 gave 21; `--ignore-locks` gives the old route.
- `gen battle` defaults to `--density normal`, more features than before, so a seed's battle map differs from 0.10. `--density sparse` is the old map: `gen battle --seed 2 --grid square --density sparse` prints the same 48 wall runs as 0.10's default, where the new default prints 52.

`gen dungeon --method cyclic` without `--branches` is byte-identical to 0.10.

## From 0.2.0 to 0.10.2

Nothing a 0.2.0 user ran has changed its output. The wiki's 0.2.0 examples, run again on v0.10.2 on 2026-11-16 and compared with the output saved on 2026-11-14, differ only in:

- the version line of `--version` and `doctor`;
- four new `doctor` lines (`pillow`, `tesseract`, `export`, `aistyle`);
- five new `explain` terms (`bleed`, `crop-marks`, `heightmap`, `tmj`, `uvtt`);
- timings.

`gen world --seed 7` still gives 15876 cells, 48 rivers, 22 lakes, 81 settlements, 94 roads and 162 names, and `check` on its zoomed child still prints the same 16 bars.

## Dungeons made before 0.9.0

0.9.0 gave every new dungeon an entrance-to-goal layout. Recipes without `params.goal` (0.7.0 and older) are rebuilt the old way, so they still regenerate byte for byte. The repository keeps two such recipes as fixtures; on v0.10.2 both pass `check`, including the byte-identical bar, and skip the goal bars:

```sh
python scripts/mpw.py check tests/fixtures/dungeon-070-bsp
```

```text
bar 1 PASS: dungeon: every floor square reachable from the entrance (163 of 163 passable squares reached)
bar 2 PASS: dungeon: every room reached, none overlap (2 rooms, 0 unreached, 0 overlapping pairs)
bar 3 PASS: dungeon: every door reached and joins two floors (2 doors, 0 bad)
bar 4 PASS: dungeon: walls closed (every wall end meets another) (12 wall runs, 0 loose ends)
bar 5 PASS: dungeon: grid on whole pixels (map.png 192x128 = 24x16 squares x 8 px)
bar 6 PASS: uvtt: loads, pixels_per_grid a whole number (ppg 8, 12 walls, 2 portals, 2 lights)
bar 7 PASS: uvtt: walls inside the image (12 walls, 0 points outside 24x16)
bar 8 PASS: uvtt: every door ends on a wall (0 door ends off a wall)
bar 9 PASS: uvtt: image matches the grid (192x128 px for 24x16 squares at 8)
bar 10 PASS: uvtt: colours alpha first, doors closed, no wall over a door (0 colours not ffRRGGBB, 0 portals not closed, 0 doors under a wall)
bar 11 PASS: same seed gives byte-identical files (7 files identical)
bar 12 PASS: labels: none overlap (2 labels, 0 overlapping pairs)
bar 13 PASS: labels: none cut by the edge (0 cut)
bar 14 SKIP: labels: read back by OCR (skipped: tesseract not found (install it to run this bar))
```

## Space folders with renders in them

Before 0.10.1 a render saved inside a sector, system, planet or deck folder failed that folder's byte-identical bar. Since 0.10.1 the bar compares only the files `gen` writes.

## Child regions made before 0.2.0's relative paths

A child stores its parent's path relative to itself. Absolute paths written by older versions still read.
