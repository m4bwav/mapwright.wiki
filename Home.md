mapwright is an agent plugin for maps of real places, fantasy worlds and science fiction settings. It reads, writes, finds and generates maps, and checks its own numbers against published values.

It is one skill for AI coding agents plus one script, `scripts/mpw.py`, that needs nothing but Python 3.9 or later. numpy, shapely, pyproj, GDAL and geographiclib are optional; Chrome or Edge is needed only for PNG and PDF export.

## What it does

- **Read**: what a GeoJSON, GPX, KML, KMZ, shapefile, dBASE, PNG heightmap, GeoPackage or MBTiles file holds.
- **Write**: convert between GeoJSON, GPX and KML; measure geodesic distance, area and scale; project points in six projections.
- **Generate**: invented worlds as recipe folders, with plates, erosion, rivers, lakes, climate, biomes, settlements, roads and names, and child maps that keep the parent's coast.
- **Render**: a recipe folder to SVG, PNG or PDF in six looks, with labels that never overlap.
- **Find**: not built yet. The skill names open sources and their licences instead.

## Pages

- [Getting started](Getting-Started): install, the first world, the first render.
- [Commands](Commands): every `mpw.py` command with real output.
- [Recipe format](Recipe-Format): the files in a generated world's folder.
- [Styles](Styles): the six looks.
- [Proof bars](Proof-Bars): the 16 checks `check` runs, and the numeric bars the tests hold.
- [FAQ](FAQ)

## Version

The wiki describes 0.2.0, which is on the main branch and not yet released. 0.1.0 had inspect, convert, measure, project and explain; 0.2.0 adds gen, zoom, check, names, render, label, legend, style, serve and sheet.
