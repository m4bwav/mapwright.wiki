## Does it need any packages?

No. Python 3.9 or later is enough. numpy, shapely, pyproj, GDAL and geographiclib are used when present and reported by `doctor`. PNG and PDF output need Chrome or Edge; without one, render to `.svg`.

## Why does `measure distance` take latitude first?

It follows the order people write coordinates in. GeoJSON and KML store longitude first, and Leaflet takes latitude first. Test with a point whose swap lands in the sea.

## Can I measure area in Web Mercator?

No. Web Mercator inflates area toward the poles and stops at about 85.0511 degrees. `measure area` works on the ellipsoid.

## The file has no CRS. What does `inspect` assume?

Nothing. It prints `not stated`. A world file never carries a CRS.

## Why were some labels dropped?

A label with no free spot is dropped and listed by `label`, never squeezed in or allowed to overlap. Fewer settlements per area, a bigger render or a narrower font (`--font`) leave more room.

## Bar 16 says SKIP. Did it pass?

No. SKIP means tesseract is not installed, so the OCR read-back did not run.

## Can islands share a road network?

Not yet. There are no ferries, so each landmass gets its own roads.

## Is `serve` safe to run?

It binds to 127.0.0.1 only and serves the rendered page of one folder.

## Can it fetch real data, like OpenStreetMap?

Not in 0.2.0. The skill names the open source and its licence instead (OpenStreetMap via Overpass, Natural Earth, public elevation), and you fetch it.

## Can it map my codebase or draw a choropleth?

No. Code maps are evergreen-map's job and data-driven maps such as choropleths are chartwright's; mapwright can supply the boundaries as GeoJSON.
