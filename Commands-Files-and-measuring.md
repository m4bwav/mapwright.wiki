[Back to Commands](Commands)

# Files and measuring

Reading, converting and measuring map files. Every output was printed by a real run (see [Commands](Commands)).

## inspect

What a map file holds: GeoJSON, GPX, KML, KMZ, shapefiles, dBASE, PNG (with a `.pgw` world file), GeoPackage, MBTiles. The CRS is reported only when the file states it.

```sh
python scripts/mpw.py inspect tests/fixtures/track.gpx
```

```text
format          GPX 1.1
features        2
geometry_types  {"Point": 1, "LineString": 1}
extent          [-122.3492774, 47.5951518, -122.3316393, 47.6205063]
crs             WGS84 (by schema)
properties      ["gpx", "name"]
points          4
```

```sh
python scripts/mpw.py inspect tests/fixtures/heights.png
```

```text
format          PNG
width           16
height          12
bit_depth       16
colour          greyscale
interlaced      False
note            16-bit greyscale: likely a heightmap
value_range     [0, 18300]
world_file      heights.pgw
pixel_size      [10.0, -10.0]
rotation        [0.0, 0.0]
extent          [500000.0, 4199880.0, 500160.0, 4200000.0]
crs             not stated (world files carry no CRS)
```

A world file holds the centre of the top-left pixel, so the extent is half a pixel wider than the naive sum.

```sh
python scripts/mpw.py inspect tests/fixtures/square.geojson --json
```

```text
{
  "format": "GeoJSON",
  "features": 1,
  "geometry_types": {
    "Polygon": 1
  },
  "extent": [
    0,
    0,
    1,
    1
  ],
  "crs": "WGS84 lon/lat (RFC 7946)",
  "properties": [
    "name"
  ]
}
```

## convert

Between GeoJSON, GPX and KML; shapefiles and KMZ are read. GPX holds points and lines only, so polygons are skipped with a count. Ring order is fixed on the way.

```sh
python scripts/mpw.py convert tests/fixtures/track.gpx track.geojson
```

```text
wrote track.geojson: 2 features
```

```sh
python scripts/mpw.py convert tests/fixtures/route.geojson route.kml
```

```text
wrote route.kml: 4 features
```

```sh
python scripts/mpw.py inspect route.kml
```

```text
format          KML
features        4
geometry_types  {"Point": 1, "LineString": 2, "GeometryCollection": 1}
extent          [-0.1275862, 48.856614, 13.404954, 52.5200066]
crs             WGS84 (by spec)
properties      ["desc", "gpx", "name"]
```

## measure

### distance

Latitude first. Vincenty on WGS84 by default; `--ellipsoid GRS80` or `clarke1866`.

```sh
python scripts/mpw.py measure distance -41.32 174.81 40.96 -5.50
```

```text
distance  19959679.267 m (19959.679 km)
bearing   161.067670 deg (initial)
final     18.825195 deg
method    Vincenty (WGS84)
```

```sh
python scripts/mpw.py measure distance -37.95103342 144.42486789 -37.65282114 143.92649553 --ellipsoid GRS80
```

```text
distance  54972.271 m (54.972 km)
bearing   306.868159 deg (initial)
final     307.173631 deg
method    Vincenty (GRS80)
```

The second is Geoscience Australia's worked Vincenty example, Flinders Peak to Buninyong; their published distance is 54972.271 m. The first is GeographicLib's Wellington to Salamanca example (19959679.267 m).

### area

Polygon area on the ellipsoid, holes subtracted.

```sh
python scripts/mpw.py measure area tests/fixtures/square.geojson
```

```text
area  9231319412.4 m2 (9231.319412 km2)
method ellipsoid (WGS84) via authalic latitude; edges straight in cylindrical equal-area
```

### scale

```sh
python scripts/mpw.py measure scale 1:50000 --map 2cm
```

```text
2cm on the map = 1000 m = 1 km on the ground at 1:50000
```

```sh
python scripts/mpw.py measure scale 1:25000 --ground 3km
```

```text
3km on the ground = 12 cm on the map at 1:25000
```

## project

One point forward, or back with `--inverse`. Options: `--lon0`, `--lat0`, `--radius`.

```sh
python scripts/mpw.py project --list
```

```text
webmercator      EPSG:3857 spherical Mercator on R = 6378137 m (metres; conformal)
equirectangular  plate carree (lat0 = standard parallel; R units)
mollweide        Mollweide, equal-area (R units)
laea             Lambert azimuthal equal-area centred on lon0, lat0 (sphere, R units)
robinson         Robinson, PROJ cubic-spline table (compromise; R units)
equalearth       Equal Earth, equal-area (R units)
```

```sh
python scripts/mpw.py project mollweide 100 45
```

```text
x=1.266361139  y=0.8372734721
```

```sh
python scripts/mpw.py project webmercator 174.78 -41.29
```

```text
x=19456420.6  y=-5055211.16
```

```sh
python scripts/mpw.py project webmercator 19456639.5 -5057944.4 --inverse
```

```text
lon=174.7819664  lat=-41.30844609
```

Mollweide and the other R-unit projections print on the unit sphere unless `--radius` is given.
