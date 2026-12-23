mapwright is an agent plugin for maps of real places, fantasy worlds and science fiction settings. It reads, writes, finds and generates maps, exports them to game engines, tabletops and print, and checks its own numbers against published values.

It is one skill for AI coding agents plus one script, `scripts/mpw.py`, that needs nothing but Python 3.9 or later. numpy, shapely, pyproj, GDAL, geographiclib, Pillow and tesseract are optional; Chrome or Edge is needed only for PNG and PDF output; `aistyle` needs your own ComfyUI server.

## What it does

- **Read**: what a GeoJSON, GPX, KML, KMZ, shapefile, dBASE, PNG heightmap, GeoPackage or MBTiles file holds; what a map picture shows, and its georeference from control points; a picture traced back to GeoJSON.
- **Write**: convert between GeoJSON, GPX and KML; measure geodesic distance, area and scale; move a point, a whole map picture or a vector file between seven projections (1.13.0).
- **Find**: open maps and data for a place, time or subject, each with its licence and credit line, and one polite download at a time.
- **Generate**: worlds and child regions; cities, dungeons and battle maps; star sectors, systems, planet textures and ship decks; game maps (run maps, room-grid floors, platformer levels, WFC tiles, skirmish arenas, metro diagrams, mazes, realms, Metroidvania worlds). Each is a recipe folder that regenerates byte for byte from its seed.
- **Route**: cheapest paths, Dijkstra fields, travel times by Tobler's hiking function, chokepoints and fairness of starts.
- **Export**: Unity, Unreal, Godot and Roblox heightmaps, Tiled maps, Universal VTT, a terrain mesh, print PDF and PNG with bleed, a planet sphere texture, a T5 sector file.
- **Render**: a recipe to SVG, PNG or PDF in nine looks (Koppen climate among them), with labels that never overlap; optionally repainted by an AI model that keeps the coast.

## Pages

- [Gallery](Gallery): 131 maps made with mapwright, each with its command.
- [Import a map](Import-Maps): turn a picture, heightmap, GeoJSON or Azgaar map into a world folder, or a Watabou export into a dungeon, city or village.
- [Draw on your map](Draw-On-Your-Map): mountains, hills and trees over a map picture, and numbered hexes at a real scale over any map (1.11.0), and one hex opened into small ones (1.12.0).
- [Edit a world](Edit-A-World): move a coast, raise a range or turn a river, and keep the rest (1.15.0).
- [Geologic maps](Geologic-Maps): bedrock maps, cross-sections, block diagrams and plate tectonic maps (1.5.0); plates fitted to an imported map (1.14.0) or drawn by hand (1.40.0); plates run forward in time (1.41.0).
- [Getting started](Getting-Started): install, the first world, the first render.
- [Commands](Commands): every `mpw.py` verb, with real output for the ones not covered below.
- [Command list](Command-List): every command of `mpw.py` 1.44.1 with its options, from the tool's own help.
- [Generate worlds](Generate-Worlds), [Generate places](Generate-Places), [Generate space](Generate-Space), [Generate game maps](Generate-Game-Maps): the `gen` kinds.
- [Site maps](Site-Maps): aerial, topo and contour sheets of a piece of land from your own lot outlines.
- [Export](Export): every export target with its read-back bars.
- [Paths and travel](Paths-and-Travel): `path`, `travel`, `check --chokepoints`, `check --fair`.
- [Recipe format](Recipe-Format): the files in a recipe folder.
- [Styles](Styles): the six looks and the AI looks.
- [Proof bars](Proof-Bars): what `check` and the exports prove, and the numeric bars the tests hold.
- [Versions and upgrading](Versions-and-Upgrading): every release and what changed for you.
- [FAQ](FAQ)

## Version

The wiki describes the v1.4.0 release (2026-12-13). 1.0.0 (2026-12-07) was the first stable release. Releases since 0.26.0 are listed in Versions and upgrading; the pages for individual commands were last checked against 0.25.0. See [Versions and upgrading](Versions-and-Upgrading).
