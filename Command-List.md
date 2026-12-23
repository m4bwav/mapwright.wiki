<!-- wikiwright commands: written from the tool's own help. Run the command again instead of editing. -->

Every command of `mpw.py` 1.45.0, printed from the tool's own help.

| command | what it does |
|---|---|
| [`doctor`](#doctor) | check Python, browser and optional extras |
| [`explain`](#explain) | explain a cartography term (`explain list`) |
| [`inspect`](#inspect) | what a map file holds |
| [`convert`](#convert) | convert between GeoJSON, GPX and KML (reads SHP, KMZ) |
| [`measure`](#measure) | geodesic distance, ellipsoid area, map scale |
| [`project`](#project) | move one point, a whole map picture or a vector file between projections |
| [`read`](#read) | what a map picture shows: size, colour classes, the colours of its legend, text (OCR), georeference from GCPs |
| [`edit`](#edit) | change the ground, the coast or a river of a world folder, then rerun water, climate, towns and roads and say what changed |
| [`remake`](#remake) | make a folder again from its recipe, so a region, realm map or plate map follows an edited world |
| [`import`](#import) | turn a map made elsewhere (picture, heightmap, GeoJSON, Azgaar .map or JSON) into a world recipe folder, or a Watabou JSON export into a dungeon or city |
| [`trace`](#trace) | map picture to GeoJSON polygons or centre lines by colour class or colour |
| [`gen`](#gen) | generate a world or a child region as a recipe folder |
| [`export`](#export) | recipe to game, tabletop, 3D and print files: engine heightmaps, Tiled maps, Universal VTT, a terrain mesh, a sphere PNG, a T5 file, PDF and PNG at a paper size |
| [`zoom`](#zoom) | same as `gen region --parent DIR` |
| [`check`](#check) | run the proof bars on a recipe folder (world, region, city, dungeon, battle, sector, system, planet, deck) |
| [`lint`](#lint) | design warnings on a recipe's optional room plan or sandbox.json: entrances, danger by distance, level routes, empty share, terrain, five- room roles, tavern layout, landmarks, treasure escape distance |
| [`grow`](#grow) | room plan grown transition-first from one map edge: a transition, then the area beyond; a trick on every N-th transition; --lair caps empty areas. Lint reads it |
| [`path`](#path) | cheapest route (A\*) or a Dijkstra field on a dungeon, battle, deck, world or region recipe; writes path.json, path.geojson and path.svg (or field.json and field.svg) |
| [`travel`](#travel) | travel-time map on a world or region with Tobler's hiking function; writes travel.json and travel.svg |
| [`find`](#find) | maps and data for a place, time or subject, each with licence and credit |
| [`fetch`](#fetch) | download one file politely and cached; writes sources.json and CREDITS.txt |
| [`names`](#names) | place names from a sound pattern: sample, list styles, or rename a world |
| [`sky`](#sky) | sky chart from a ra,dec,mag,name CSV (degrees): stereographic or sinusoidal, equatorial grid, magnitude legend, the five statements; prints its bars |
| [`render`](#render) | recipe folder to a print map (.svg, or .png/.pdf via headless Chrome or Edge), or a map picture with drawn mountains, hills and trees |
| [`relief`](#relief) | shaded relief map of a real place from open elevation tiles (Terrain Tiles): tints, multi-direction hillshade, contours, labels from a CSV, scale bar, credit |
| [`site`](#site) | site map: parcels or other GeoJSON polygons outlined over an aerial photo (--base aerial) or a topographic sheet with contours and elevation key (--base topo); --views all writes the aerial, topo and aerial-with- contours sheets in one run |
| [`label`](#label) | place labels with collision avoidance and run the label bars |
| [`legend`](#legend) | the legend entries for the symbols on this map |
| [`style`](#style) | list the named looks or show one |
| [`serve`](#serve) | pan/zoom page of the rendered map on 127.0.0.1 only, or a page to draw on: changes to a world with --edit, plate boundaries with --plates, or marks on a picture before its import |
| [`sheet`](#sheet) | several styles or seeds side by side in one SVG/PNG/PDF |
| [`aistyle`](#aistyle) | optional AI style pass on a ComfyUI server: the unlabelled render is the init image, labels and furniture are set in code after, the coast is measured |

## doctor

Check Python, browser and optional extras

<details><summary>Usage and options</summary>

```text
usage: mpw.py doctor [-h] [--json] [--host HOST]

options:
  -h, --help   show this help message and exit
  --json
  --host HOST  ComfyUI server to probe for aistyle (default: MAPWRIGHT_COMFYUI; unset = not
               probed)
```

</details>

## explain

Explain a cartography term (`explain list`)

<details><summary>Usage and options</summary>

```text
usage: mpw.py explain [-h] term

positional arguments:
  term

options:
  -h, --help  show this help message and exit
```

</details>

## inspect

What a map file holds

<details><summary>Usage and options</summary>

```text
usage: mpw.py inspect [-h] [--json] file

positional arguments:
  file

options:
  -h, --help  show this help message and exit
  --json
```

</details>

## convert

Convert between GeoJSON, GPX and KML (reads SHP, KMZ)

<details><summary>Usage and options</summary>

```text
usage: mpw.py convert [-h] input output

positional arguments:
  input
  output

options:
  -h, --help  show this help message and exit
```

</details>

## measure

Geodesic distance, ellipsoid area, map scale

<details><summary>Usage and options</summary>

```text
usage: mpw.py measure [-h] {distance,area,compact,scale} ...

positional arguments:
  {distance,area,compact,scale}
    distance            distance and bearing: LAT1 LON1 LAT2 LON2
    area                area of the polygons in a file
    compact             shape compactness per polygon: Polsby-Popper, convex-hull ratio, parts
    scale               1:N conversions

options:
  -h, --help            show this help message and exit
```

</details>

## project

Move one point, a whole map picture or a vector file between projections

<details><summary>Usage and options</summary>

```text
usage: mpw.py project [-h] [--inverse] [--radius RADIUS] [--lon0 LON0] [--lat0 LAT0] [--lat1 LAT1]
                      [--lat2 LAT2] [-o OUT] [--from PROJ] [--to PROJ] [--bounds W,S,E,N]
                      [--gcp PX,PY,LON,LAT] [--center LON,LAT] [--back]
                      [--sample {smooth,nearest}] [--width WIDTH] [--max-mp MAX_MP] [--step DEG]
                      [--list] [--json]
                      [name] [x] [y]

positional arguments:
  name                  a projection for one point, or a picture or vector file
  x                     lon (forward) or x (inverse)
  y                     lat (forward) or y (inverse)

options:
  -h, --help            show this help message and exit
  --inverse
  --radius RADIUS       sphere radius: 1 for a point, 6371008.8 m for a file
  --lon0 LON0
  --lat0 LAT0
  --lat1 LAT1           eqdc: first standard parallel (20)
  --lat2 LAT2           eqdc: second standard parallel (60)
  -o, --out OUT         file: where to write the result
  --from PROJ           file: its projection, such as equirectangular or
                        eqdc:lon0=15,lat0=50,lat1=40,lat2=60 (vector files start as lonlat)
  --to PROJ             file: projection to write; settings left out are chosen and printed
  --bounds W,S,E,N      picture: its edges in degrees (default: the whole world)
  --gcp PX,PY,LON,LAT   picture: a point of known place; 3 or more
  --center LON,LAT      file: middle of the new map
  --back                file: undo a run, from the notes beside its output
  --sample {smooth,nearest}
                        picture: cubic, or the nearest pixel (exact both ways)
  --width WIDTH         picture: output width in pixels (default: no source pixel is skipped)
  --max-mp MAX_MP       picture: largest output in megapixels (40)
  --step DEG            vector: add points so no step is longer than this
  --list
  --json
```

</details>

## read

What a map picture shows: size, colour classes, the colours of its legend, text (OCR), georeference from GCPs

<details><summary>Usage and options</summary>

```text
usage: mpw.py read [-h] [--gcp GCP] [--units {deg,m}] [--world] [--legend X0,Y0,X1,Y1]
                   [--towns FILE.csv] [--ignore X0,Y0,X1,Y1] [--prompt] [--answers ANSWERS]
                   image

positional arguments:
  image

options:
  -h, --help            show this help message and exit
  --gcp GCP             px,py,lon,lat (pixel from top-left corner); 3 or more fit an affine
  --units {deg,m}       GCP map units: degrees or metres
  --world               write a world file beside the image from the GCP fit
  --legend X0,Y0,X1,Y1  pixels around the legend, when it is not found or the picture is a poor
                        JPEG; the colours of its swatches are listed
  --towns FILE.csv      find the dots of towns and list them for `import`, with a picture of
                        numbered close-ups beside it to read the names from
  --ignore X0,Y0,X1,Y1  --towns: a box in pixels to skip, such as a legend (repeat for more)
  --prompt              print the checklist for an agent's own vision to fill in
  --answers ANSWERS     JSON answers from --prompt to check against the picture
```

</details>

## edit

Change the ground, the coast or a river of a world folder, then rerun water, climate, towns and roads and say what changed

<details><summary>Usage and options</summary>

```text
usage: mpw.py edit [-h] [--by BY] [--reach REACH] [--fill] [--lakes] [--keep-rivers] [--out OUT]
                   [--in-place] [--json]
                   dir {raise,lower,land,sea,coast,river,undo,list} [POINT ...]

positional arguments:
  dir                   world recipe folder, generated or imported
  {raise,lower,land,sea,coast,river,undo,list}
                        raise or lower ground; make land or sea; move a coast; reroute or add a
                        river; take the last edit off; list the edits
  POINT                 x,y in map units (0 to 1000, y down), or the name of a place on the map,
                        or one GeoJSON file drawn over the world's features.geojson; two or more
                        make a line. undo: how many edits (default 1)

options:
  -h, --help            show this help message and exit
  --by BY               raise, lower: metres at the crest. coast: map units, plus is out to sea,
                        minus is inland
  --reach REACH         map units on each side of the points (default: raise and lower 60, coast
                        80, land and sea 30)
  --fill                the points are an outline, filled
  --lakes               raise, lower: let water stand in the hollows this makes
  --keep-rivers         raise: rivers keep their beds and cut through
  --out OUT             folder for the edited world
  --in-place            write over the folder itself (undo still works)
  --json
```

</details>

## remake

Make a folder again from its recipe, so a region, realm map or plate map follows an edited world

<details><summary>Usage and options</summary>

```text
usage: mpw.py remake [-h] [--parent PARENT] dir

positional arguments:
  dir              recipe folder

options:
  -h, --help       show this help message and exit
  --parent PARENT  make it from this folder instead of the one it came from
```

</details>

## import

Turn a map made elsewhere (picture, heightmap, GeoJSON, Azgaar .map or JSON) into a world recipe folder, or a Watabou JSON export into a dungeon or city

<details><summary>Usage and options</summary>

```text
usage: mpw.py import [-h] --out OUT [--seed SEED] [--cells CELLS] [--title TITLE] [--km KM]
                     [--lat-top LAT_TOP] [--lat-bottom LAT_BOTTOM] [--sea-value SEA_VALUE]
                     [--high-m HIGH_M] [--sea-colour SEA_COLOUR] [--land-colour LAND_COLOUR]
                     [--outline] [--sea-at X,Y] [--gap PX] [--tol TOL] [--river-px RIVER_PX]
                     [--min-px MIN_PX] [--mountain-colour MOUNTAIN_COLOUR]
                     [--border-colour BORDER_COLOUR] [--river-colour RIVER_COLOUR]
                     [--shaded-relief [{nw,ne,sw,se}]] [--height-colours #RRGGBB=M,...]
                     [--biome-colours #RRGGBB=BIOME,...] [--height-bands] [--no-find-mountains]
                     [--mountain-box X0,Y0,X1,Y1] [--ignore X0,Y0,X1,Y1] [--pps PPS]
                     [--polygons {land,water}] [--bbox BBOX] [--gcp GCP] [--units {deg,m}]
                     [--max-places MAX_PLACES] [--plates PLATES] [--raster RASTER] [--json]
                     inputs [inputs ...]

positional arguments:
  inputs                the first sets the frame; later ones add layers it lacks

options:
  -h, --help            show this help message and exit
  --out OUT
  --seed SEED           for what is filled in or computed: mesh, names, plates
  --cells CELLS
  --title TITLE         default: the file name, or the name in the save
  --km KM               real width of the map in km (default: the georeference or the save, else
                        1000 for the longer side)
  --lat-top LAT_TOP     latitude at the top edge (default: the georeference, else 60)
  --lat-bottom LAT_BOTTOM
                        latitude at the bottom edge (default: the georeference, else 0)
  --sea-value SEA_VALUE
                        heightmap: the grey value at sea level
  --high-m HIGH_M       heightmap: metres above the sea of the highest value, or of the highest
                        ground with --shaded-relief (default 3000)
  --sea-colour SEA_COLOUR
                        picture: #rrggbb of the sea (default: any blue)
  --land-colour LAND_COLOUR
                        picture: #rrggbb of the land; everything else is water
  --outline             picture: the coast is a drawn line, and sea and land have the same colour,
                        as in ink on paper
  --sea-at X,Y          with --outline: a pixel in the sea or a lake; name every one (default:
                        what touches the picture's edge)
  --gap PX              with --outline: close gaps in the coast line up to this wide (default:
                        found)
  --tol TOL             RGB distance for the two colours
  --river-px RIVER_PX   picture: water up to twice this wide is a river
  --min-px MIN_PX       picture: drop islands and lakes under this many pixels
  --mountain-colour MOUNTAIN_COLOUR
                        picture: #rrggbb the mountains are drawn in, to estimate heights
  --border-colour BORDER_COLOUR
                        picture: #rrggbb of the lines between realms, solid or dashed
  --river-colour RIVER_COLOUR
                        picture: #rrggbb the rivers are drawn in, when they are thin lines or not
                        blue; a closed line is a lake
  --shaded-relief [{nw,ne,sw,se}]
                        picture: estimate heights from its light and shadow; the light comes from
                        the upper left unless you name another corner
  --height-colours #RRGGBB=M,...
                        picture: heights in metres by colour, as in its legend
  --biome-colours #RRGGBB=BIOME,...
                        picture: biomes by colour, as in its legend
  --height-bands        each of those colours is a flat band that starts at its height
  --no-find-mountains   picture: do not look for mountain symbols by their shape
  --mountain-box X0,Y0,X1,Y1
                        picture: pixel box that holds mountains (repeatable)
  --ignore X0,Y0,X1,Y1  picture: a box in pixels to skip, such as a legend or title (repeat for
                        more)
  --pps PPS             Watabou dungeon: pixels per square of map.png (default 70)
  --polygons {land,water}
                        GeoJSON: what a plain polygon is
  --bbox BBOX           GeoJSON: W,S,E,N of the map (default: the data plus 5 percent)
  --gcp GCP             picture or heightmap: px,py,lon,lat (3 or more)
  --units {deg,m}       units of the georeference (default: read from its size)
  --max-places MAX_PLACES
                        most settlements to keep, largest first
  --plates PLATES       plates for gen tectonic (from the seed, not the land)
  --raster RASTER       heights.png width in pixels
  --json
```

</details>

## trace

Map picture to GeoJSON polygons or centre lines by colour class or colour

<details><summary>Usage and options</summary>

```text
usage: mpw.py trace [-h] [--class {water,vegetation,relief,light,ink,grey,other}]
                    [--colour COLOUR] [--tol TOL] [--mode {polygons,lines}] [--epsilon EPSILON]
                    [--min-area MIN_AREA] [--min-length MIN_LENGTH] [--fill-holes FILL_HOLES]
                    [--clean CLEAN] [--gcp GCP] [--units {deg,m}] [--world WORLD] [-o OUT]
                    image

positional arguments:
  image

options:
  -h, --help            show this help message and exit
  --class {water,vegetation,relief,light,ink,grey,other}
  --colour COLOUR       #rrggbb to trace instead of a class
  --tol TOL             RGB distance for --colour
  --mode {polygons,lines}
  --epsilon EPSILON     Douglas-Peucker tolerance, pixels
  --min-area MIN_AREA   drop rings smaller than this, pixels
  --min-length MIN_LENGTH
                        drop lines shorter than this, pixels
  --fill-holes FILL_HOLES
                        fill holes smaller than this, pixels (label halos over the sea)
  --clean CLEAN         3x3 majority filter passes before tracing
  --gcp GCP             px,py,lon,lat; output georeferenced by an affine fit
  --units {deg,m}
  --world WORLD         world file to georeference with ('auto' looks beside the image)
  -o, --out OUT         write GeoJSON here (default stdout)
```

</details>

## gen

Generate a world or a child region as a recipe folder

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen [-h]
                  {world,region,city,dungeon,battle,sector,system,planet,deck,hexcrawl,nodemap,roomgrid,platformer,wfc,skirmish,metro,maze,realms,metroidvania,geology,tectonic,drift} ...

positional arguments:
  {world,region,city,dungeon,battle,sector,system,planet,deck,hexcrawl,nodemap,roomgrid,platformer,wfc,skirmish,metro,maze,realms,metroidvania,geology,tectonic,drift}
    world               new world: plates, erosion, rivers, lakes, climate, biomes
    region              child map of a window of a parent world
    city                seeded city: streets, blocks, lots, wall and gates, districts, names
    dungeon             seeded dungeon on a square grid: BSP rooms, cellular caves or a cyclic
                        lock-and-key graph; doors, lights, entrance and goal
    battle              gridded battle map (square or hex): ruins, rocks, trees, torches
    sector              hex subsector or sector: worlds, T5 tab file, connected routes; --real for
                        near stars
    system              star, planets on stable orbits, moons; schematic and to-scale diagrams
    planet              equirectangular sphere texture with no seam or pole pinch
    deck                ship or station deck plan: rooms, doors, airlock, lifts, all reachable
    hexcrawl            fantasy wilderness hex map: terrain features lettered A-Z, about a third
                        of hexes keyed, hazards and top predators per terrain, landmark sight;
                        writes sandbox.json
    nodemap             run map: floors of rooms joined by non-crossing paths to a boss, room
                        types by odds and rules
    roomgrid            room-grid floor: rooms grown on a grid from the middle, boss on the
                        farthest dead end, treasure, shop and a secret room
    platformer          side-view level: a grid of rooms with a guaranteed drop-down route from
                        entrance to exit
    wfc                 terrain tile map by wave function collapse: every neighbour pair allowed,
                        restarts counted
    skirmish            fair strategy map for 2 or 4 players: rotational symmetry, resources in
                        distance rings, carved connections
    metro               octilinear metro diagram: lines at 45-degree angles, interchanges, named
                        stations
    maze                maze: backtracker, wilson, prim or kruskal, optional braiding, with the
                        solution
    realms              political realms on a world: capitals from its settlements grow over land
                        by travel cost
    metroidvania        metroidvania world map: areas behind ability gates (dash, double jump,
                        swim, grapple, bomb, key), proven completable with no softlock
    geology             bedrock geologic map: folded, faulted layers cut by the land surface,
                        strike and dip, pluton, alluvium; cross-section A-A', stratigraphic
                        column, block diagram and block.obj for 3D
    tectonic            plate tectonic map of a world: plates, convergent, divergent and transform
                        boundaries, subduction teeth, arc volcanoes, plate motion
    drift               plates run in time: a new world made by its plates, the map you have some
                        million years on, or with --back its lands put together again as the one
                        continent they may have come from

options:
  -h, --help            show this help message and exit
```

</details>

## export

Recipe to game, tabletop, 3D and print files: engine heightmaps, Tiled maps, Universal VTT, a terrain mesh, a sphere PNG, a T5 file, PDF and PNG at a paper size

<details><summary>Usage and options</summary>

```text
usage: mpw.py export [-h] -o OUT
                     [--to {uvtt,png,sphere,t5,unity,unreal,godot,roblox,tiled,mesh,print,nav,player}]
                     [--nav] [--agent AGENT] [--size SIZE] [--flip] [--bits {8,16}] [--tile TILE]
                     [--encoding {csv,base64}] [--csv] [--deck DECK] [--pps PPS]
                     [--exaggeration EXAGGERATION] [--base BASE] [--print-mm PRINT_MM]
                     [--flat-sea] [--paper PAPER] [--landscape] [--dpi DPI] [--bleed BLEED]
                     [--no-marks] [--margin MARGIN] [--fit {contain,cover}] [--style STYLE]
                     [--json]
                     dir

positional arguments:
  dir

options:
  -h, --help            show this help message and exit
  -o, --out OUT         output file; the extension picks the target when --to is absent (.dd2vtt
                        .tmj .raw .r16 .obj .pdf .tab, .png for a planet or hex map)
  --to {uvtt,png,sphere,t5,unity,unreal,godot,roblox,tiled,mesh,print,nav,player}
                        player: a dungeon copy for players (-o is a folder): secret doors walled,
                        the floor behind them filled, secret and treasure marks dropped
  --nav                 same as --to nav: walkable squares merged into rectangles with portals,
                        JSON for a game engine (dungeon, square battle)
  --agent AGENT         nav: body width in squares (default 1); walkable squares are eroded so
                        each rect square is a top-left anchor where the whole body fits
  --size SIZE           heightmap or mesh samples on a side (unity 2^n+1, unreal 1009 and kin)
  --flip                unity: write the south row first
  --bits {8,16}         roblox heightmap depth (default 8)
  --tile TILE           tiled: tile size in px (default 32)
  --encoding {csv,base64}
                        tiled: layer data as numbers or base64 + zlib
  --csv                 tiled: also write each tile layer as a .csv
  --deck DECK           uvtt: one deck of a deck plan (default every deck)
  --pps PPS             uvtt for a deck: pixels per square (default 50 or the recipe's if larger)
  --exaggeration EXAGGERATION
                        mesh: vertical exaggeration (default 1)
  --base BASE           mesh: close it with a base this thick under the lowest point
  --print-mm PRINT_MM   mesh: a print tile this many mm on its longer side (base 2 mm)
  --flat-sea            mesh: flatten everything below sea level
  --paper PAPER         print: A0..A5, Letter, Legal, Tabloid or WxH in mm (default A4)
  --landscape
  --dpi DPI             print: PNG resolution (default 300)
  --bleed BLEED         print: bleed in mm on every edge, with crop marks
  --no-marks            print: no crop marks
  --margin MARGIN       print: margin in mm inside the trim (default 10)
  --fit {contain,cover}
                        print: whole map inside the margin, or map over the bleed
  --style STYLE         print and png: the look to draw
  --json
```

</details>

## zoom

Same as `gen region --parent DIR`

<details><summary>Usage and options</summary>

```text
usage: mpw.py zoom [-h] [--window WINDOW] [--cells CELLS] [--detail DETAIL] [--raster RASTER]
                   --out OUT [--json]
                   dir

positional arguments:
  dir

options:
  -h, --help       show this help message and exit
  --window WINDOW
  --cells CELLS
  --detail DETAIL
  --raster RASTER
  --out OUT
  --json
```

</details>

## check

Run the proof bars on a recipe folder (world, region, city, dungeon, battle, sector, system, planet, deck)

<details><summary>Usage and options</summary>

```text
usage: mpw.py check [-h] [--range {bsp,cave,cyclic,blocks}] [--seeds SEEDS] [--w W] [--h H]
                    [--no-regen] [--no-labels] [--style STYLE] [--no-aistyle] [--period PERIOD]
                    [--period-kind {map,chart,mappa,sky}] [--uses USES] [--tmj TMJ]
                    [--chokepoints] [--fair] [--starts STARTS] [--resources RESOURCES] [--json]
                    [dir]

positional arguments:
  dir                   recipe folder (with --range: where range.json and range.svg go)

options:
  -h, --help            show this help message and exit
  --range {bsp,cave,cyclic,blocks}
                        expressive range of gen dungeon --method over many seeds
  --seeds SEEDS         --range: number of seeds (default 500)
  --w W                 --range: width in squares
  --h H                 --range: height in squares
  --no-regen            skip the byte-identical regeneration bar
  --no-labels           skip the label bars (overlap, edge, OCR)
  --style STYLE         style the label bars render with
  --no-aistyle          skip the bars on styled pictures (*.aistyle.json) in the folder
  --period PERIOD       period lint: fail every convention on the map younger than YEAR (first-use
                        tables, book dates; a style may carry a 'period' year)
  --period-kind {map,chart,mappa,sky}
                        --period: land map, sea chart, mappa mundi or sky chart (their rules
                        differ)
  --uses USES           --period: more conventions the map carries, comma separated (e.g.
                        mercator,land-contours,dot-map,greenwich)
  --tmj TMJ             grid recipes: rerun the Tiled bars on this exported .tmj (cells, draw,
                        tile names)
  --chokepoints         grid recipes: cells whose loss cuts the map, what each cuts off, the
                        minimum cut entrance to goal; writes chokepoints.json
  --fair                grid recipes: per-start distances to resources and first-reach areas;
                        writes fair.json
  --starts STARTS       --fair: starts as X,Y;X,Y (default: entrance and the cell farthest from
                        it)
  --resources RESOURCES
                        --fair: resources as X,Y;X,Y (default: lights, else room centres)
  --json
```

</details>

## lint

Design warnings on a recipe's optional room plan or sandbox.json: entrances, danger by distance, level routes, empty share, terrain, five- room roles, tavern layout, landmarks, treasure escape distance

<details><summary>Usage and options</summary>

```text
usage: mpw.py lint [-h] [--landmarks LANDMARKS] [--strict] [--json] dir

positional arguments:
  dir                   recipe folder

options:
  -h, --help            show this help message and exit
  --landmarks LANDMARKS
                        more landmark names that must be on the map, comma separated
  --strict              exit 1 when there is any warning
  --json
```

</details>

## grow

Room plan grown transition-first from one map edge: a transition, then the area beyond; a trick on every N-th transition; --lair caps empty areas. Lint reads it

<details><summary>Usage and options</summary>

```text
usage: mpw.py grow [-h] --seed SEED --out OUT [--transitions TRANSITIONS]
                   [--trick-every TRICK_EVERY] [--lair] [--edge {north,south,east,west}]
                   [--stronghold STRONGHOLD] [--facade-only]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --out OUT             folder for recipe.json (kind plan)
  --transitions TRANSITIONS
                        transitions to place, 1 to 60 (default 8)
  --trick-every TRICK_EVERY
                        every N-th transition carries a trick (default 3)
  --lair                lair mode: at most 15% of areas empty
  --edge {north,south,east,west}
  --stronghold STRONGHOLD
                        instead: a stronghold plan; footprint shape rolled, rooms and storeys from
                        this style (tower, hall-keep, shell-keep, courtyard, concentric, manor),
                        day and night shifts, break values on doors and windows
  --facade-only         with --stronghold: outside and gate only
```

</details>

## path

Cheapest route (A\*) or a Dijkstra field on a dungeon, battle, deck, world or region recipe; writes path.json, path.geojson and path.svg (or field.json and field.svg)

<details><summary>Usage and options</summary>

```text
usage: mpw.py path [-h] [--from SRC] [--to TO] [--field] [--moves {4,8}] [--ignore-locks] [--jps]
                   [--agent AGENT] [--out OUT] [--json]
                   dir

positional arguments:
  dir

options:
  -h, --help      show this help message and exit
  --from SRC      start: X,Y squares or hexes, DECK,X,Y on decks, map km on worlds
  --to TO         goal (repeat for several goals with --field)
  --field         cost to the nearest goal from every cell, with a flow step
  --moves {4,8}   square grids: 4- or 8-way moves
  --ignore-locks  cyclic dungeons: treat every locked door as open (default: fetch each key before
                  its lock)
  --jps           jump point search on 8-way square grids (same cost as A*)
  --agent AGENT   square grids: body width in squares (default 1); --from and --to name the body's
                  top-left square, which must have room for the whole body
  --out OUT       folder for the output files (default: the recipe folder)
  --json
```

</details>

## travel

Travel-time map on a world or region with Tobler's hiking function; writes travel.json and travel.svg

<details><summary>Usage and options</summary>

```text
usage: mpw.py travel [-h] --from SRC [--to TO] [--mode {walk,offpath,horse}] [--band BAND]
                     [--out OUT] [--json]
                     dir

positional arguments:
  dir

options:
  -h, --help            show this help message and exit
  --from SRC            start in map units X,Y (km, unless an import states a scale)
  --to TO               also report the fastest route to X,Y
  --mode {walk,offpath,horse}
  --band BAND           isochrone band width in hours (default 6)
  --out OUT             folder for the output files (default: the recipe folder)
  --json
```

</details>

## find

Maps and data for a place, time or subject, each with licence and credit

<details><summary>Usage and options</summary>

```text
usage: mpw.py find [-h] [--online] [--list] [--limit LIMIT] [--cache CACHE] [--json] [query ...]

positional arguments:
  query

options:
  -h, --help     show this help message and exit
  --online       also ask Nominatim, Wikimedia Commons and the Library of Congress
  --list         print the source catalogue
  --limit LIMIT
  --cache CACHE  cache folder (default MAPWRIGHT_CACHE or ~/.cache/mapwright)
  --json
```

</details>

## fetch

Download one file politely and cached; writes sources.json and CREDITS.txt

<details><summary>Usage and options</summary>

```text
usage: mpw.py fetch [-h] -o OUT [--source SOURCE] [--name NAME] [--licence LICENCE]
                    [--credit CREDIT] [--max-mb MAX_MB] [--cache CACHE]
                    url

positional arguments:
  url

options:
  -h, --help         show this help message and exit
  -o, --out OUT      folder the file, sources.json and CREDITS.txt go in
  --source SOURCE    catalogue id when the host alone does not say
  --name NAME        file name to save as
  --licence LICENCE  licence, required for a host not in the catalogue
  --credit CREDIT    credit line, required for a host not in the catalogue
  --max-mb MAX_MB    size cap; bigger downloads are refused
  --cache CACHE      cache folder (default MAPWRIGHT_CACHE or ~/.cache/mapwright)
```

</details>

## names

Place names from a sound pattern: sample, list styles, or rename a world

<details><summary>Usage and options</summary>

```text
usage: mpw.py names [-h] [--sample SAMPLE] [--style STYLE] [--pattern PATTERN] [--seed SEED]
                    [--list] [--json]
                    [dir]

positional arguments:
  dir                world recipe folder: print its names, or rename with --style/--pattern

options:
  -h, --help         show this help message and exit
  --sample SAMPLE    how many names to print without a folder
  --style STYLE      built-in style (see --list)
  --pattern PATTERN  custom 'C=p t k;V=a i u;F=n;S=CV CVF;N=2-3'
  --seed SEED
  --list             list the built-in styles
  --json
```

</details>

## sky

Sky chart from a ra,dec,mag,name CSV (degrees): stereographic or sinusoidal, equatorial grid, magnitude legend, the five statements; prints its bars

<details><summary>Usage and options</summary>

```text
usage: mpw.py sky [-h] [-o OUT] [--projection {stereographic,sinusoidal}]
                  [--orientation {sky,globe}] [--epoch EPOCH] [--mag-limit MAG_LIMIT]
                  [--centre CENTRE] [--title TITLE] [--period PERIOD] [--uses USES] [--json]
                  csv

positional arguments:
  csv

options:
  -h, --help            show this help message and exit
  -o, --out OUT         SVG out; the descriptor goes beside it as NAME.sky.json
  --projection {stereographic,sinusoidal}
  --orientation {sky,globe}
                        sky: as seen from Earth (east left, north up); globe: mirrored, as on a
                        celestial globe
  --epoch EPOCH         epoch of the input coordinates (stated, not converted)
  --mag-limit MAG_LIMIT
                        faintest magnitude drawn
  --centre CENTRE       chart centre RA,DEC in degrees (default: middle of the stars)
  --title TITLE
  --period PERIOD       period lint the chart against YEAR (kind sky)
  --uses USES           --period: more conventions, e.g. bayer-letters,iau-boundaries,stick-
                        figures
  --json
```

</details>

## render

Recipe folder to a print map (.svg, or .png/.pdf via headless Chrome or Edge), or a map picture with drawn mountains, hills and trees

<details><summary>Usage and options</summary>

```text
usage: mpw.py render [-h] [--mountains AREA] [--hills AREA] [--forest AREA] [--symbols-from DIR]
                     [--layer] [--symbol-size SYMBOL_SIZE] [--ink INK] [--ignore X0,Y0,X1,Y1]
                     [--avoid #RRGGBB] [--cover] [--tol TOL] [--seed SEED] [--hexes SIZE]
                     [--hex-point] [--hex-origin X,Y] [--hex-table FILE] [--km KM] [--gcp GCP]
                     [--units {deg,m}] -o OUT [--title TITLE]
                     [--view {schematic,scale,log,texture,globe}] [--realms DIR] [--currents]
                     [--peaks SHAPE[,SHAPE]] [--gyres] [--grid GRID] [--gazetteer GAZETTEER]
                     [--style STYLE] [--json] [--font FONT]
                     dir

positional arguments:
  dir                   recipe folder, or a map picture to draw symbols on

options:
  -h, --help            show this help message and exit
  --mountains AREA      picture: where to draw mountains: a colour #rrggbb, a box x0,y0,x1,y1 in
                        pixels or a GeoJSON file of outlines from `trace` (repeatable)
  --hills AREA          picture: where to draw hills: a colour #rrggbb, a box x0,y0,x1,y1 in
                        pixels or a GeoJSON file of outlines from `trace` (repeatable)
  --forest AREA         picture: where to draw forest: a colour #rrggbb, a box x0,y0,x1,y1 in
                        pixels or a GeoJSON file of outlines from `trace` (repeatable)
  --symbols-from DIR    picture: take the mountains, hills and forests from the world folder
                        `import` made of this picture; an area named above beats it
  --layer               picture: only the symbols, on a clear ground
  --symbol-size SYMBOL_SIZE
                        picture: symbol size, 0.3 to 5 (default 1)
  --ink INK             picture: #rrggbb of the pen (default dark brown)
  --ignore X0,Y0,X1,Y1  picture: pixel box to keep free of symbols
  --avoid #RRGGBB       picture: colour of roads or borders to keep free of symbols (ink and water
                        always are)
  --cover               picture: draw over lettering, lines and water too
  --tol TOL             picture: RGB distance for a colour
  --seed SEED           picture: another arrangement of the symbols
  --hexes SIZE          numbered hex grid over a picture, world, region or city: distance between
                        neighbouring middles, such as 10km, 6mi, 500m or 40px
  --hex-point           hexes stand on a point instead of a flat side
  --hex-origin X,Y      middle of hex 0101, in pixels of the picture or of the 1000 px wide
                        drawing of a recipe
  --hex-table FILE      also write a CSV of the hexes: middle, and land, height and places on a
                        world
  --km KM               picture: its real width in km, for --hexes
  --gcp GCP             picture: px,py,lon,lat control point, for --hexes (three or more)
  --units {deg,m}       picture: units of the georeference (default: from its size)
  -o, --out OUT
  --title TITLE
  --view {schematic,scale,log,texture,globe}
                        system: schematic (default, log distance axis and data table), scale (top
                        view, orbits to scale with an inner-system inset) or log (top view, log
                        radius); planet: texture (default) or globe (lit orthographic globe with
                        atmosphere rim)
  --realms DIR          world or region: draw the borders and names of a `gen realms` folder
  --currents            world or region: draw the ocean currents climate model 2 applies (warm
                        red, cold blue arrows)
  --peaks SHAPE[,SHAPE]
                        outline of the mountains in the fantasy style and over a picture: pointed,
                        notched, twin, rounded, spire (all five in turn by default) or hump
  --gyres               world: draw ocean currents worked out from the winds and the coast (gyres,
                        strong western boundary currents); a few seconds
  --grid GRID           world or region: letter-number index grid this many columns across
  --gazetteer GAZETTEER
                        world or region: also write a CSV index (name, kind, grid ref; grid of
                        --grid columns, default 8)
  --style STYLE         named look (`style --list`)
  --json
  --font FONT           TTF whose hmtx widths measure the labels (default: shipped wide table)
```

</details>

## relief

Shaded relief map of a real place from open elevation tiles (Terrain Tiles): tints, multi-direction hillshade, contours, labels from a CSV, scale bar, credit

<details><summary>Usage and options</summary>

```text
usage: mpw.py relief [-h] --bbox BBOX -o OUT [--look LOOK] [--places PLACES] [--title TITLE]
                     [--width WIDTH] [--zoom ZOOM] [--rivers | --no-rivers] [--ne-scale {10m,50m}]
                     [--coast | --no-coast] [--graticule GRATICULE] [--frame]
                     [--subtitle SUBTITLE] [--contour CONTOUR] [--exaggerate EXAGGERATE]
                     [--sea-level SEA_LEVEL] [--no-lakes] [--cache CACHE] [--json]

options:
  -h, --help            show this help message and exit
  --bbox BBOX           W,S,E,N in degrees
  -o, --out OUT
  --look LOOK           relief, desert, swiss, contour, antique, night
  --places PLACES       CSV name,lat,lon[,kind]; kind city, town, peak, water or region
  --title TITLE
  --width WIDTH         map width in px (default 2000)
  --zoom ZOOM           tile zoom (default: picked from --width)
  --rivers, --no-rivers
                        Natural Earth rivers, lakes and coast as vector lines (default on; cached
                        in --cache)
  --ne-scale {10m,50m}  Natural Earth scale (default 10m)
  --coast, --no-coast   thin Natural Earth coastline when --rivers is on (default on)
  --graticule GRATICULE
                        graticule every DEG degrees (default off)
  --frame               paper margin, neat line and a title cartouche
  --subtitle SUBTITLE   cartouche subtitle with --frame (default: Shaded relief, Web Mercator)
  --contour CONTOUR     contour step in metres (contour and night looks pick one)
  --exaggerate EXAGGERATE
                        vertical exaggeration for the hillshade (default: from the relief)
  --sea-level SEA_LEVEL
                        heights at or below this are drawn as water
  --no-lakes            do not draw dead-flat areas as lakes
  --cache CACHE         tile cache folder
  --json
```

</details>

## site

Site map: parcels or other GeoJSON polygons outlined over an aerial photo (--base aerial) or a topographic sheet with contours and elevation key (--base topo); --views all writes the aerial, topo and aerial-with- contours sheets in one run

<details><summary>Usage and options</summary>

```text
usage: mpw.py site [-h] --geojson GEOJSON -o OUT [--base {aerial,topo}] [--views VIEWS]
                   [--imagery {esri,usgs}] [--contours | --no-contours] [--interval INTERVAL]
                   [--outlines OUTLINES] [--bbox BBOX] [--title TITLE] [--subtitle SUBTITLE]
                   [--width WIDTH] [--cache CACHE] [--json]

options:
  -h, --help            show this help message and exit
  --geojson GEOJSON     Polygon/MultiPolygon features; properties label, role, color
  -o, --out OUT         with --views, the name each sheet's tag is added to: lots.png gives lots-
                        aerial.png, lots-topo.png, lots-aerial-contours.png
  --base {aerial,topo}  one sheet: aerial (default) or topo
  --views VIEWS         several sheets on one frame from one run: all, or a comma list of aerial,
                        topo, aerial-contours
  --imagery {esri,usgs}
                        aerial source (default esri)
  --contours, --no-contours
                        contour lines (default on for topo, off for aerial)
  --interval INTERVAL   contour interval in feet (default picked from the relief)
  --outlines OUTLINES   where the outlines came from, for the credit line (default "county parcel
                        GIS")
  --bbox BBOX           W,S,E,N (default: the polygons plus a margin)
  --title TITLE
  --subtitle SUBTITLE
  --width WIDTH
  --cache CACHE
  --json
```

</details>

## label

Place labels with collision avoidance and run the label bars

<details><summary>Usage and options</summary>

```text
usage: mpw.py label [-h] [--style STYLE] [--json] [--font FONT] dir

positional arguments:
  dir

options:
  -h, --help     show this help message and exit
  --style STYLE  named look (`style --list`)
  --json
  --font FONT    TTF whose hmtx widths measure the labels (default: shipped wide table)
```

</details>

## legend

The legend entries for the symbols on this map

<details><summary>Usage and options</summary>

```text
usage: mpw.py legend [-h] [-o OUT] [--style STYLE] [--json] dir

positional arguments:
  dir

options:
  -h, --help     show this help message and exit
  -o, --out OUT  write the legend alone (.svg/.png/.pdf)
  --style STYLE  named look (`style --list`)
  --json
```

</details>

## style

List the named looks or show one

<details><summary>Usage and options</summary>

```text
usage: mpw.py style [-h] [--list] [name]

positional arguments:
  name

options:
  -h, --help  show this help message and exit
  --list
```

</details>

## serve

Pan/zoom page of the rendered map on 127.0.0.1 only, or a page to draw on: changes to a world with --edit, plate boundaries with --plates, or marks on a picture before its import

<details><summary>Usage and options</summary>

```text
usage: mpw.py serve [-h] [--edit] [--out OUT] [--plates] [--in-place] [--open] [--style STYLE]
                    [--port PORT]
                    dir

positional arguments:
  dir            recipe folder, or a picture to mark and import into --out

options:
  -h, --help     show this help message and exit
  --edit         world: draw ranges, coasts and rivers on the map; each runs as an `edit`
  --out OUT      folder for the edited or the imported world; the first one stays as it is
  --plates       world: draw plate boundaries on the map; each change runs `gen tectonic` into
                 --out
  --in-place     --edit: change the folder itself (undo still works)
  --open         open the page in your browser
  --style STYLE
  --port PORT
```

</details>

## sheet

Several styles or seeds side by side in one SVG/PNG/PDF

<details><summary>Usage and options</summary>

```text
usage: mpw.py sheet [-h] -o OUT [--styles STYLES] [--seeds SEEDS] [--cols COLS] dir

positional arguments:
  dir

options:
  -h, --help       show this help message and exit
  -o, --out OUT
  --styles STYLES  comma list (default: all styles)
  --seeds SEEDS    comma list of seeds: regenerate the world per seed (first --styles entry)
  --cols COLS
```

</details>

## aistyle

Optional AI style pass on a ComfyUI server: the unlabelled render is the init image, labels and furniture are set in code after, the coast is measured

<details><summary>Usage and options</summary>

```text
usage: mpw.py aistyle [-h] [--look LOOK] [--list] [--denoise DENOISE] [--seed SEED] [--host HOST]
                      [-o OUT] [--dry-run] [--measure PNG] [--workflow WORKFLOW]
                      [--control {none,canny,depth}] [--strength STRENGTH] [--model MODEL]
                      [--clip CLIP] [--vae VAE] [--size SIZE] [--style STYLE] [--font FONT]
                      [--title TITLE] [--timeout TIMEOUT] [--no-measure] [--json]
                      [dir]

positional arguments:
  dir                   world or region recipe folder

options:
  -h, --help            show this help message and exit
  --look LOOK           named look (`aistyle --list`)
  --list                list the looks
  --denoise DENOISE     how far the model may repaint, 0-1 (default 0.45, the measured ceiling:
                        above it the coast drifts)
  --seed SEED
  --host HOST           ComfyUI server URL (default: the MAPWRIGHT_COMFYUI environment variable)
  -o, --out OUT         .png, .svg or .pdf (default: RECIPE/aistyle-LOOK.png); the control
                        picture, workflow, raw styled picture and sidecar go beside it
  --dry-run             write the control PNG and the workflow JSON; contact no server
  --measure PNG         only measure an unlabelled picture of this map against the recipe
  --workflow WORKFLOW   workflow template JSON (default: scripts/data/aistyle-zimage-turbo.json)
  --control {none,canny,depth}
                        ControlNet hint drawn from the geometry: canny (coast lines) or depth
                        (heights); uses scripts/data/aistyle-zimage-cnet.json unless --workflow is
                        given (default none)
  --strength STRENGTH   ControlNet strength with --control (default 0.9)
  --model MODEL         diffusion model file name on the server (overrides the template)
  --clip CLIP           text encoder file name on the server
  --vae VAE             VAE file name on the server
  --size SIZE           long side sent to the model, px (default: the template's, 1024)
  --style STYLE         code style under the look (default: the look's own)
  --font FONT           TTF whose hmtx widths measure the labels
  --title TITLE
  --timeout TIMEOUT     seconds to wait for the server
  --no-measure          skip the overlap measurement
  --json
```

</details>

## measure distance

Distance and bearing: LAT1 LON1 LAT2 LON2

<details><summary>Usage and options</summary>

```text
usage: mpw.py measure distance [-h] [--ellipsoid {GRS80,WGS84,clarke1866}] [--json]
                               lat1 lon1 lat2 lon2

positional arguments:
  lat1
  lon1
  lat2
  lon2

options:
  -h, --help            show this help message and exit
  --ellipsoid {GRS80,WGS84,clarke1866}
  --json
```

</details>

## measure area

Area of the polygons in a file

<details><summary>Usage and options</summary>

```text
usage: mpw.py measure area [-h] [--ellipsoid {GRS80,WGS84,clarke1866}] [--json] file

positional arguments:
  file

options:
  -h, --help            show this help message and exit
  --ellipsoid {GRS80,WGS84,clarke1866}
  --json
```

</details>

## measure compact

Shape compactness per polygon: Polsby-Popper, convex-hull ratio, parts

<details><summary>Usage and options</summary>

```text
usage: mpw.py measure compact [-h] [--planar] [--ellipsoid {GRS80,WGS84,clarke1866}] [--json] file

positional arguments:
  file

options:
  -h, --help            show this help message and exit
  --planar              coordinates are already projected (metres), not lon/lat
  --ellipsoid {GRS80,WGS84,clarke1866}
  --json
```

</details>

## measure scale

1:N conversions

<details><summary>Usage and options</summary>

```text
usage: mpw.py measure scale [-h] [--map MAP] [--ground GROUND]
                            [--ellipsoid {GRS80,WGS84,clarke1866}] [--json]
                            scale

positional arguments:
  scale                 e.g. 1:50000

options:
  -h, --help            show this help message and exit
  --map MAP             length on the map, e.g. 2cm
  --ground GROUND       length on the ground, e.g. 3km
  --ellipsoid {GRS80,WGS84,clarke1866}
  --json
```

</details>

## gen world

New world: plates, erosion, rivers, lakes, climate, biomes

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen world [-h] --seed SEED [--cells CELLS] [--plates PLATES] [--erosion EROSION]
                        [--lat-top LAT_TOP] [--lat-bottom LAT_BOTTOM]
                        [--hook {archipelago,desert,arctic,forest,mountain,ocean,steppe,swamp}]
                        [--survey-report PCT] [--hadley HADLEY] [--ferrel FERREL]
                        [--climate-model {1,2}] --out OUT [--style STYLE] [--pattern PATTERN]
                        [--raster RASTER] [--json]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --cells CELLS
  --plates PLATES       tectonic plates (default 12, or the --hook preset)
  --erosion EROSION     stream-power steps (10-20)
  --lat-top LAT_TOP     latitude at the north edge (default 60, or the --hook preset)
  --lat-bottom LAT_BOTTOM
                        latitude at the south edge (default 0, or the --hook preset)
  --hook {archipelago,desert,arctic,forest,mountain,ocean,steppe,swamp}
                        world hook preset: sea level, plate count and latitude band
  --survey-report PCT   also write survey_player.json (PCT% of land surveyed, a few wrong readings
                        marked certain) and survey_gm.json (the truth)
  --hadley HADLEY       Hadley cell edge, degrees (trade winds inside)
  --ferrel FERREL       Ferrel cell edge, degrees (westerlies inside)
  --climate-model {1,2}
                        2: currents, marine west coasts, continentality, snowline, Koppen; 1: the
                        pre-0.x sweep
  --out OUT
  --style STYLE         name sound pattern (`names --list`); default: picked from the seed
  --pattern PATTERN     custom sound pattern 'C=..;V=..;F=..;S=CV CVF;N=2-3'
  --raster RASTER       heights.png width in pixels
  --json
```

</details>

## gen region

Child map of a window of a parent world

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen region [-h] --parent PARENT [--window WINDOW] [--chunk CHUNK]
                         [--chunk-km CHUNK_KM] [--cells CELLS] [--detail DETAIL]
                         [--upwind {sea,land,parent}] --out OUT [--prospects] [--raster RASTER]
                         [--json]

options:
  -h, --help            show this help message and exit
  --parent PARENT
  --window WINDOW       x0,y0,x1,y1 in map units of the parent, 0 to 1000 along its longer side, y
                        down; default: the coast-richest quarter tile
  --chunk CHUNK         COL,ROW: that chunk of the parent as the window, with its own per-place
                        seed so it regenerates alone (instead of --window)
  --chunk-km CHUNK_KM   with --chunk: chunk width in km (default 250)
  --cells CELLS
  --detail DETAIL       detail noise amplitude (height units)
  --upwind {sea,land,parent}
                        what lies upwind of the window edge (default: sea, or the parent's
                        setting)
  --out OUT
  --prospects           also write prospects.json: per-cell fuel and ore prospects, depleted near
                        settlements
  --raster RASTER       heights.png width in pixels
  --json
```

</details>

## gen city

Seeded city: streets, blocks, lots, wall and gates, districts, names

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen city [-h] --seed SEED [--bands BANDS] [--wall WALL] [--no-walls]
                       [--spokes SPOKES] [--ring-m RING_M] [--lot-m2 LOT_M2] [--parent PARENT]
                       [--settlement SETTLEMENT] [--sea SEA] [--river RIVER] --out OUT
                       [--style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}]
                       [--name-style NAME_STYLE] [--json]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --bands BANDS         rings of blocks around the market
  --wall WALL           ring the wall stands on (1..bands-1)
  --no-walls
  --spokes SPOKES       gate roads from the market (default 5-7 by seed)
  --ring-m RING_M       metres between rings
  --lot-m2 LOT_M2       target lot area inside the wall
  --parent PARENT       world recipe folder: the city takes a settlement's name, coast and river
  --settlement SETTLEMENT
                        settlement id in the parent (default: the top-scored one)
  --sea SEA             direction of the sea in radians (0 east, pi/2 south)
  --river RIVER         direction a river runs through the city, radians
  --out OUT
  --style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
  --json
```

</details>

## gen dungeon

Seeded dungeon on a square grid: BSP rooms, cellular caves or a cyclic lock-and-key graph; doors, lights, entrance and goal

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen dungeon [-h] --seed SEED [--method {bsp,cave,cyclic,blocks}] [--deck]
                          [--fill FILL] [--passes PASSES] [--birth BIRTH] [--survival SURVIVAL]
                          [--radius {1,2}] [--border BORDER]
                          [--cave-type {solution,lava,sea,canyon,crevice,talus,glacial}]
                          [--chambers CHAMBERS] [--rock ROCK] [--above ABOVE]
                          [--water-table WATER_TABLE] [--heat HEAT] [--humidity HUMIDITY]
                          [--built] [--branches BRANCHES] [--corridor CORRIDOR] [--w W] [--h H]
                          [--pps PPS] --out OUT
                          [--style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}]
                          [--name-style NAME_STYLE] [--json]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --method {bsp,cave,cyclic,blocks}
  --deck                lay room cards door to door from a seeded shuffled deck (method deck);
                        grid.json deck holds the draws, a depth-first walk with a wander check on
                        every re-entry, ending at the start
  --fill FILL           cave: share of squares that start as wall (default 0.45)
  --passes PASSES       cave: smoothing passes (default 5)
  --birth BIRTH         cave: floor turns to wall at this many wall neighbours (default 5)
  --survival SURVIVAL   cave: wall stays wall at this many wall neighbours (default 4)
  --radius {1,2}        cave: neighbourhood radius, 1 = 8 cells, 2 = 24
  --border BORDER       cave: solid border in squares (default 1)
  --cave-type {solution,lava,sea,canyon,crevice,talus,glacial}
                        cave: draw this natural cave type's shape and tag its passages (grid.json
                        cave)
  --chambers CHAMBERS   with --cave-type: open this many round chambers, 0 to 12, spread over the
                        cave (default 5 for solution, lava and sea, else 0)
  --rock ROCK           cave geography: limestone, basalt, sandstone, granite, shale or ice
  --above ABOVE         cave geography: what lies above (open, soil, forest, mountain, lake, sea,
                        city, ruins)
  --water-table WATER_TABLE
                        cave geography: share of the floor below water, 0 to 1
  --heat HEAT           cave geography: cold, temperate, hot or volcanic
  --humidity HUMIDITY   cave geography: dry, damp or wet
  --built               cave geography: dug, not natural (worked stone)
  --branches BRANCHES   cyclic: dead-end side branches, 0 to 8 (treasure, secret doors; never a
                        key). Default none
  --corridor CORRIDOR   bsp, cyclic, blocks: corridor width in squares, 1 to 3; above 1 the
                        openings are open gaps, so a body of that size reaches every room (cyclic
                        locks and one-way doors become gates across the whole gap). Default 1
  --w W                 width in squares
  --h H                 height in squares
  --pps PPS             pixels per square (whole number)
  --out OUT
  --style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
  --json
```

</details>

## gen battle

Gridded battle map (square or hex): ruins, rocks, trees, torches

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen battle [-h] --seed SEED [--grid {square,hex}] [--w W] [--h H] [--pps PPS]
                         [--density {sparse,normal,dense}]
                         [--biome {temperate,boreal,tundra,desert,swamp}] [--road] [--rules RULES]
                         --out OUT
                         [--style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}]
                         [--name-style NAME_STYLE] [--json]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --grid {square,hex}
  --w W                 width in squares or hexes
  --h H                 height in squares or hex rows
  --pps PPS             pixels per square (hex: hex width, even)
  --density {sparse,normal,dense}
                        share of squares holding a feature: sparse = the pre-0.11 map (about 0.13
                        square, 0.07 hex), normal 0.22, dense 0.32
  --biome {temperate,boreal,tundra,desert,swamp}
                        ground terrain cut from a seeded noise field into bands, plus the biome's
                        scatter rules (count per 10k cells, min spacing, edge margin, avoided
                        terrain); --density then scales counts by 0.6, 1 or 1.4
  --road                square grid: a dirt road two squares wide crosses the map west to east;
                        trees on it are cleared
  --rules RULES         JSON file of scatter rules replacing the biome's (a list, or an object
                        with a scatter list); implies --biome temperate when no biome is given
  --out OUT
  --style {ink-and-parchment,blueprint,old-school,vellum,battlemat,fantasy}
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
  --json
```

</details>

## gen sector

Hex subsector or sector: worlds, T5 tab file, connected routes; --real for near stars

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen sector [-h] [--seed SEED] [--size {subsector,sector}] [--density DENSITY]
                         [--jump JUMP] [--real] [--radius-pc RADIUS_PC] [--systems]
                         [--hazards HAZARDS] --out OUT [--json] [--name-style NAME_STYLE]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --size {subsector,sector}
                        8x10 or 32x40 hexes
  --density DENSITY     share of hexes with a world
  --jump JUMP           jump range: hexes, or parsecs with --real
  --real                bundled near stars (scripts/data/near-stars.csv) by parallax
  --radius-pc RADIUS_PC
                        with --real: stars within this distance
  --systems             also write systems/<hex>/ per world from per-place seeds
  --hazards HAZARDS     1-20 hazard zones on empty hexes: prohibited centre, danger ring, warning
                        ring; routes avoid danger and prohibited where they can
  --out OUT
  --json
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
```

</details>

## gen system

Star, planets on stable orbits, moons; schematic and to-scale diagrams

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen system [-h] [--seed SEED] [--sector-seed SECTOR_SEED] [--hex HEX]
                         [--sector-size {subsector,sector}] [--sector-density SECTOR_DENSITY]
                         [--star {M,K,G,F}] [--planets PLANETS] [--lock {distance,physics}]
                         [--companion [COMPANION]] [--tab TAB] --out OUT [--json]
                         [--name-style NAME_STYLE]

options:
  -h, --help            show this help message and exit
  --seed SEED           system seed; or use --sector-seed with --hex
  --sector-seed SECTOR_SEED
                        with --hex: the system at that hex of this sector's seed
  --hex HEX             with --sector-seed: four-digit hex such as 0118
  --sector-size {subsector,sector}
                        with --sector-seed: the size that sector was made at (its star comes from
                        it)
  --sector-density SECTOR_DENSITY
                        with --sector-seed: the density that sector was made at
  --star {M,K,G,F}
  --planets PLANETS
  --lock {distance,physics}
                        tidal lock: distance rule (default) or the Gladman despin time against
                        system age
  --companion [COMPANION]
                        add a companion star: random, or q,a_au,e; planets stay inside the Holman-
                        Wiegert limit
  --tab TAB             with --sector-seed and --hex: T5 tab file whose row pins star class and
                        gas giants
  --out OUT
  --json
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
```

</details>

## gen planet

Equirectangular sphere texture with no seam or pole pinch

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen planet [-h] --seed SEED [--kind {rocky,ice,ocean,gas,moon,locked}]
                         [--width WIDTH] [--clouds] --out OUT [--json]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --kind {rocky,ice,ocean,gas,moon,locked}
  --width WIDTH         texture width (even, 512+); height is half
  --clouds              add a cloud layer (not on gas giants, whose bands are cloud)
  --out OUT
  --json
```

</details>

## gen deck

Ship or station deck plan: rooms, doors, airlock, lifts, all reachable

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen deck [-h] --seed SEED [--hull {ship,station}] [--w W] [--h H] [--decks DECKS]
                       [--pps PPS] --out OUT [--json] [--name-style NAME_STYLE]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --hull {ship,station}
  --w W                 length in 1.5 m squares
  --h H                 beam in 1.5 m squares
  --decks DECKS
  --pps PPS             pixels per square in map.svg
  --out OUT
  --json
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
```

</details>

## gen hexcrawl

Fantasy wilderness hex map: terrain features lettered A-Z, about a third of hexes keyed, hazards and top predators per terrain, landmark sight; writes sandbox.json

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen hexcrawl [-h] [--seed SEED] [--cols COLS] [--rows ROWS] [--keyed KEYED]
                           [--miles MILES] [--anchors-only] [--risk-rings] [--parent DIR]
                           [--hex CCRR] [--ratio RATIO] [--hex-size SIZE] [--hex-point]
                           [--hex-origin X,Y] --out OUT [--json] [--name-style NAME_STYLE]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --cols COLS           hex columns (6-60)
  --rows ROWS           hex rows (6-60)
  --keyed KEYED         share of land hexes keyed (0.05-0.9)
  --miles MILES         miles per hex, printed on the map
  --anchors-only        large hexes: key one anchor site per feature plus landmarks, marked detail
                        on arrival
  --risk-rings          risk tier 0-3 per hex in rings around villages
  --parent DIR          sub-hex map: the larger map, a hexcrawl, world or region folder
  --hex CCRR            sub-hex map: number of the parent's hex to detail, such as 0307
  --ratio RATIO         sub-hex map: small hexes across the large one (2-12)
  --hex-size SIZE       world or region parent: size of its hexes, as in render --hexes
  --hex-point           world or region parent: its hexes stand on a point
  --hex-origin X,Y      world or region parent: as in render --hex-origin
  --out OUT
  --json
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
```

</details>

## gen nodemap

Run map: floors of rooms joined by non-crossing paths to a boss, room types by odds and rules

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen nodemap [-h] [--seed SEED] --out OUT [--json] [--floors FLOORS] [--width WIDTH]
                          [--paths PATHS] [--easy]

options:
  -h, --help       show this help message and exit
  --seed SEED
  --out OUT
  --json
  --floors FLOORS
  --width WIDTH
  --paths PATHS
  --easy           fewer elites (53/8 monster/elite odds)
```

</details>

## gen roomgrid

Room-grid floor: rooms grown on a grid from the middle, boss on the farthest dead end, treasure, shop and a secret room

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen roomgrid [-h] [--seed SEED] --out OUT [--json] [--level LEVEL] [--cols COLS]
                           [--rows ROWS]

options:
  -h, --help     show this help message and exit
  --seed SEED
  --out OUT
  --json
  --level LEVEL
  --cols COLS
  --rows ROWS
```

</details>

## gen platformer

Side-view level: a grid of rooms with a guaranteed drop-down route from entrance to exit

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen platformer [-h] [--seed SEED] --out OUT [--json] [--cols COLS] [--rows ROWS]

options:
  -h, --help   show this help message and exit
  --seed SEED
  --out OUT
  --json
  --cols COLS
  --rows ROWS
```

</details>

## gen wfc

Terrain tile map by wave function collapse: every neighbour pair allowed, restarts counted

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen wfc [-h] [--seed SEED] --out OUT [--json] [--w W] [--h H] [--island]
                      [--clump CLUMP] [--share SHARE]

options:
  -h, --help     show this help message and exit
  --seed SEED
  --out OUT
  --json
  --w W
  --h H
  --island       pre-fill the border with deep water
  --clump CLUMP  weight boost per settled neighbour of the same tile (0 = plain WFC noise)
  --share SHARE  draw this map's own terrain mix and pre-collapse N random cells by it (about
                 cells / 48, e.g. 32 at 48 x 32; 0 = off, the default)
```

</details>

## gen skirmish

Fair strategy map for 2 or 4 players: rotational symmetry, resources in distance rings, carved connections

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen skirmish [-h] [--seed SEED] --out OUT [--json] [--size SIZE] [--players PLAYERS]

options:
  -h, --help         show this help message and exit
  --seed SEED
  --out OUT
  --json
  --size SIZE
  --players PLAYERS
```

</details>

## gen metro

Octilinear metro diagram: lines at 45-degree angles, interchanges, named stations

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen metro [-h] [--seed SEED] --out OUT [--json] [--lines LINES] [--grid GRID]
                        [--name-style NAME_STYLE]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --out OUT
  --json
  --lines LINES
  --grid GRID
  --name-style NAME_STYLE
                        name sound pattern (`names --list`)
```

</details>

## gen maze

Maze: backtracker, wilson, prim or kruskal, optional braiding, with the solution

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen maze [-h] [--seed SEED] --out OUT [--json] [--w W] [--h H]
                       [--algo {backtracker,wilson,prim,kruskal}] [--braid BRAID]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --out OUT
  --json
  --w W
  --h H
  --algo {backtracker,wilson,prim,kruskal}
  --braid BRAID         share of dead ends opened into loops (0-1)
```

</details>

## gen realms

Political realms on a world: capitals from its settlements grow over land by travel cost

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen realms [-h] [--seed SEED] --out OUT [--json] --parent PARENT [--count COUNT]
                         [--capitals CAPITALS]

options:
  -h, --help           show this help message and exit
  --seed SEED
  --out OUT
  --json
  --parent PARENT      world or region recipe folder
  --count COUNT        realms, 2 to 12 (default 6; an imported map with borders keeps its own)
  --capitals CAPITALS  towns to start from, by name: "First;Second;Third"
```

</details>

## gen metroidvania

Metroidvania world map: areas behind ability gates (dash, double jump, swim, grapple, bomb, key), proven completable with no softlock

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen metroidvania [-h] [--seed SEED] --out OUT [--json] [--cols COLS] [--rows ROWS]
                               [--abilities ABILITIES] [--loops LOOPS]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --out OUT
  --json
  --cols COLS
  --rows ROWS
  --abilities ABILITIES
                        2-6 gate types, one area each
  --loops LOOPS         share of extra doors: loops, shortcuts, one-way drops
```

</details>

## gen geology

Bedrock geologic map: folded, faulted layers cut by the land surface, strike and dip, pluton, alluvium; cross-section A-A', stratigraphic column, block diagram and block.obj for 3D

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen geology [-h] [--seed SEED] --out OUT [--json] [--w W] [--h H] [--cell CELL]
                          [--units UNITS] [--vex VEX] [--no-fold] [--no-fault] [--no-pluton]

options:
  -h, --help     show this help message and exit
  --seed SEED
  --out OUT
  --json
  --w W
  --h H
  --cell CELL    metres per cell
  --units UNITS  3-10 sedimentary units
  --vex VEX      vertical exaggeration of section and block
  --no-fold
  --no-fault
  --no-pluton
```

</details>

## gen tectonic

Plate tectonic map of a world: plates, convergent, divergent and transform boundaries, subduction teeth, arc volcanoes, plate motion

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen tectonic [-h] [--seed SEED] --out OUT [--json] --parent PARENT
                           [--fit | --no-fit] [--boundary LINE] [--lines FILE.geojson]
                           [--plates PLATES]

options:
  -h, --help            show this help message and exit
  --seed SEED
  --out OUT
  --json
  --parent PARENT       world recipe folder, generated or imported
  --fit, --no-fit       fit plates to the land as drawn (the default on an imported map); --no-fit
                        draws plates from the world's seed; a world from `gen drift` shows the
                        plates of its run
  --boundary LINE       draw the plates yourself: a boundary as 'KIND:X,Y X,Y ...' in map units,
                        repeatable; KIND is closing, parting or sliding (without one the land
                        decides). Loose ends are carried on until they meet a line or the edge
  --lines FILE.geojson  the same from a GeoJSON of lines or rings, in the metres of
                        features.geojson; the property kind as above
  --plates PLATES       with --fit: how many plates, 2 to 14 (default: as many as the land gives
                        signs of)
```

</details>

## gen drift

Plates run in time: a new world made by its plates, the map you have some million years on, or with --back its lands put together again as the one continent they may have come from

<details><summary>Usage and options</summary>

```text
usage: mpw.py gen drift [-h] [--parent PARENT] --out OUT [--seed SEED] [--back] [--guess GUESS]
                        [--beside A+B] [--cut 'X,Y X,Y ...'] [--no-beyond] [--myr MYR]
                        [--speed SPEED] [--cells CELLS] [--lat-top LAT_TOP]
                        [--lat-bottom LAT_BOTTOM] [--raster RASTER] [--style STYLE]
                        [--pattern PATTERN] [--json]

options:
  -h, --help            show this help message and exit
  --parent PARENT       a world, or a plate map of one from `gen tectonic`; without it a new world
  --out OUT
  --seed SEED           new world: its seed (default 1); a map: for the plates fitted to it and
                        the finish (default: the map's)
  --back                work back from --parent: close its seas so that coasts which face each
                        other lie side by side. A guess, and only one of many
  --guess GUESS         with --back: 2 for the next best way to put the lands together, with some
                        land clearly elsewhere, and so on up to 5
  --beside A+B          with --back: two places that lay side by side, each the name of a town on
                        the map or x,y in map units. Repeatable, or several with ; between them;
                        two pairs settle how one land lay to another
  --cut 'X,Y X,Y ...'   with --back: a line along which a land comes apart, so that a part of it
                        moves on its own, or through a strait, so that an island does; points in
                        map units, repeatable or several with ; between them
  --no-beyond           with --back: a land that runs off the map ends at its frame; without it
                        the lands of a region are completed beyond the frame, as they may go on
  --myr MYR             million years to run (default 50); with --back how long ago the lands
                        parted (default: as --speed says)
  --speed SPEED         cm a year of the fastest plate, at most 15 (default 5); with --back of two
                        lands that part (default 4)
  --cells CELLS         new world: cells (default 16000)
  --lat-top LAT_TOP     new world: latitude at the north edge (default 60)
  --lat-bottom LAT_BOTTOM
                        new world: latitude at the south edge (default 0); the two set how many km
                        the map is across
  --raster RASTER       new world: heights.png width in pixels (default 512)
  --style STYLE         new world: name sound pattern (`names --list`)
  --pattern PATTERN     new world: custom sound pattern 'C=..;V=..;F=..;S=CV CVF;N=2-3'
  --json
```

</details>
