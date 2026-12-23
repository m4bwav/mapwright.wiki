All commands are `python scripts/mpw.py <command>` from the repository root. Every output below was printed by the v0.11.0 release on 2026-11-16. `--json` on most commands prints the same facts as JSON.
## The verbs

The verbs are documented on three sub-pages: [Files and measuring](Commands-Files-and-measuring), [Reading maps and finding sources](Commands-Reading-and-sources) and [Drawing](Commands-Drawing). `doctor` and `explain` stay below.

| Verb | Does | Page |
|---|---|---|
| `doctor` | Python, browser and optional extras | here |
| `explain` | a cartography term | here |
| `inspect`, `convert` | read and convert map files | [Files and measuring](Commands-Files-and-measuring) |
| `measure`, `project` | geodesic distance, area, scale; one point through a projection | [Files and measuring](Commands-Files-and-measuring) |
| `import` | a map made elsewhere as a world folder | [Import a map](Import-Maps) |
| `read`, `trace` | what a map picture shows; picture to GeoJSON | [Reading maps and finding sources](Commands-Reading-and-sources) |
| `gen world`, `gen region`, `zoom` | invented worlds and child regions | [Generate worlds](Generate-Worlds) |
| `gen city`, `gen dungeon`, `gen battle` | towns, dungeons, battle maps | [Generate places](Generate-Places) |
| `gen sector`, `gen system`, `gen planet`, `gen deck` | star maps, systems, planet textures, ship decks | [Generate space](Generate-Space) |
| `gen nodemap`, `roomgrid`, `platformer`, `wfc`, `skirmish`, `metro`, `maze`, `realms`, `metroidvania` | game layouts and diagrams | [Generate game maps](Generate-Game-Maps) |
| `edit`, `remake` | change the ground, the coast or a river of a world and keep the rest; make the maps cut from it follow | [Edit a world](Edit-A-World) |
| `gen drift` | a world made by its plates moving, or a map some million years on, with the story of its ranges | [Run the plates forward](Geologic-Maps#run-the-plates-forward) |
| `gen drift --back` | the lands of a map laid together as the one continent they may have come from, on the globe if the map shows a whole world, completed beyond the edge if it shows a region, and how they came apart | [Put the lands back together](Geologic-Maps#put-the-lands-back-together) |
| `gen geology`, `gen tectonic` | bedrock maps, sections, block diagrams, plate tectonic maps, plates fitted to an imported map or drawn by hand | [Geologic maps](Geologic-Maps) |
| `check` | the proof bars, plus `--chokepoints`, `--fair` and `--range` | [Proof bars](Proof-Bars), [Paths and travel](Paths-and-Travel) |
| `export` | engines, Tiled, Universal VTT, mesh, print, sphere, T5 | [Export](Export) |
| `path`, `travel` | cheapest route, Dijkstra field, travel time | [Paths and travel](Paths-and-Travel) |
| `find`, `fetch` | open sources with licence and credit; one polite download | [Reading maps and finding sources](Commands-Reading-and-sources) |
| `names` | place names from a sound pattern | [Reading maps and finding sources](Commands-Reading-and-sources) |
| `render`, `label`, `legend`, `style`, `sheet`, `serve` | drawing a recipe | [Drawing](Commands-Drawing), [Styles](Styles) |
| `relief` | a shaded relief map of a real place | [Drawing](Commands-Drawing), [Gallery](Gallery) |
| `aistyle` | optional AI repaint on your ComfyUI server | [Drawing](Commands-Drawing) |
| `sky` | a star chart from a CSV of real stars (since 0.25.0) | [Generate space](Generate-Space#sky) |

## doctor

Python, a headless browser and the optional extras. Output is per machine; see [Getting started](Getting-Started).

## explain

Plain definitions of projections, symbols and methods.

```sh
python scripts/mpw.py explain web-mercator
```

```text
web-mercator: EPSG:3857. Spherical Mercator on the WGS84 radius used by web tiles. Conformal, area grows as sec^2(lat); cut at about 85.0511 deg. Never use it for area.
More: references/projections.md
```

```sh
python scripts/mpw.py explain list
```

```text
authalic-sphere
bleed
contour
crop-marks
equal-earth
equirectangular
geodesic
geojson
hachures
heightmap
hillshade
jump-point-search
keys-and-locks
laea
mercator
mollweide
nav-export
priority-flood
rhumb-line
robinson
scale
tissot
tmj
utm
uvtt
voronoi
web-mercator
world-file
```

An unknown term exits 1 and names the files to search:

```sh
python scripts/mpw.py explain no-such-term
```

```text
Not in the built-in glossary: 'no-such-term'. Try `mpw.py explain list`, or search references/sources-and-terms.md and references/projections.md.
[exit 1]
```
