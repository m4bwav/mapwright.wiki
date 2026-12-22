[Back to Commands](Commands)

# Reading maps and finding sources

Reading map pictures, tracing them, naming places and finding open data. Every output was printed by a real run (see [Commands](Commands)).

## read

What a map picture shows: size, colour classes, dominant colours, the colours of its legend, text when tesseract is installed, and a georeference only from control points you give. Anything it cannot know is `"status": "not sure"` with the reason, never a guess. Options: `--gcp px,py,lon,lat` (three or more, pixel from the top-left corner), `--units deg|m`, `--world` (write a world file from the fit), `--legend x0,y0,x1,y1` (pixels around the legend, when it is not found or the picture is a poor JPEG), `--prompt` (a checklist for an agent's own vision), `--answers FILE` (check those answers against the picture).

```sh
python scripts/mpw.py read tests/fixtures/heights.png --gcp 0,0,500000,4200000 --gcp 16,0,500160,4200000 --gcp 0,12,500000,4199880 --units m
```

The georeference part of the JSON it prints, with the coefficient list joined onto one line:

<!-- outputs: skip (an excerpt of the JSON, coefficient list joined by hand; the full answer is in the verify output) -->
```text
 "georeference": {
  "method": "affine",
  "coefficients": [10.0, 0.0, 500000.0, 0.0, -10.0, 4200000.0],
  "units": "m",
  "gcps": 3,
  "rms_m": 0.0,
  "max_m": 0.0,
  "note": "3 points fit an affine exactly: residuals are zero by construction and prove nothing. Add a 4th.",
  "metres_per_pixel_at_centre": 10.0
 },
```

**The legend** (1.27.0). Four or more swatches of one size, in a column or a row, are listed with their colour and place. `for_import` is ready for `import --biome-colours`, once you fill in each name shown as `?`. See [Import a map](Import-Maps#the-colours-of-a-legend).

Without tesseract the text, printed scale and names fields say so:

```text
  "reason": "tesseract is not on PATH, so no text was read; names, legend labels and printed scale are not sure. Install Tesseract, or use `read --prompt` and your own vision."
```

## trace

A colour class (`water`, `vegetation`, `relief`, `light`, `ink`, `grey`, `other`) or one colour (`--colour #rrggbb --tol N`) to GeoJSON polygons with holes, or centre lines with `--mode lines`, simplified by Douglas-Peucker (`--epsilon`, pixels). Coordinates are pixels unless `--gcp` or `--world auto` georeferences them. `--clean N` runs a majority filter first; `--fill-holes N` fills small holes such as label halos over the sea.

```sh
python scripts/mpw.py render isles.map -o isles-atlas.png --style atlas
python scripts/mpw.py trace isles-atlas.png --class water --min-area 50 -o water.geojson
```

```text
{"source": "isles-atlas.png", "width": 1000, "height": 1000, "mode": "polygons", "class": "water", "epsilon_px": 1.0, "coordinates": "pixel", "mask_share": 0.5373, "features": 34, "out": "water.geojson"}
```

```sh
python scripts/mpw.py inspect water.geojson
```

```text
format          GeoJSON
features        34
geometry_types  {"Polygon": 34}
extent          [1, 1, 999, 999]
crs             WGS84 lon/lat (RFC 7946)
properties      ["area_px", "class", "holes"]
```

`inspect` reports the RFC 7946 default for any GeoJSON; this file is in pixels, as `trace` said. Tracing an `ink-and-parchment` PNG for `water` finds nothing, since that look paints the sea in parchment tones: trace an `atlas` or `topographic` render.

## names

Names from a sound pattern. `names DIR` prints a world's names; with `--style` or `--pattern` it renames the world (zoom its children again after).

```sh
python scripts/mpw.py names --list
```

```text
desert    long vowels, sh/kh/q (C=b d h j k m n q r s sh t z kh; V=a i u aa; S=CV CVF CV)
harsh     clustered stops, closed syllables (C=k g d t r z kr gr dr th b; V=a o u i; S=CVF CV CVF CCVF)
isle      no codas, small inventory (C=h k l m n p w; V=a e i o u; S=CV V CV)
latinate  open syllables, -a/-um/-is feel (C=b c d f l m n p r s t v qu; V=a e i o u ia io; S=CV CV CVF V)
nordic    short, consonant final (C=b d f g h k l m n r s t v sk st; V=a e i o u y aa ei; S=CVF CV CVF)
soft      flowing, vowel rich (C=l m n r s v th h f y w; V=a e i o u ae ei ia; S=CV CVF V CV)
```

```sh
python scripts/mpw.py names --sample 6 --style desert --seed 3
```

```text
Qabur
Raami
Ribud
Saashi
Khijish
Hunhi
```

A custom pattern: C consonants, V vowels, F finals, S syllable shapes, N syllables per name.

```sh
python scripts/mpw.py names --sample 4 --pattern 'C=k t r s;V=a o i;F=n r;S=CV CVF;N=2-3' --seed 1
```

```text
Rakosir
Sitoror
Kansiron
Karto
```

## find

Maps and data for a place, a time or a subject from a catalogue of 25 open sources, each with its licence and credit line. Offline by default; `--online` also asks Nominatim, Wikimedia Commons and the Library of Congress (not run for this wiki). `--list` prints the catalogue.

```sh
python scripts/mpw.py find "Iceland elevation"
```

```text
query: Iceland elevation  (kinds: subject, place)
- [copernicus-dem] Copernicus DEM GLO-30/90
    https://registry.opendata.aws/copernicus-dem/
    licence: Copernicus WorldDEM licence (free, notice + no-liability)
    credit: © DLR e.V. 2010-2014 and © Airbus 2014-2018, provided under COPERNICUS by the European Union and ESA
- [lola] Moon LOLA
    https://pds-geosciences.wustl.edu/missions/lro/lola.htm
    licence: public domain
    credit: NASA/GSFC/LOLA Science Team
```

The answer goes on with Mars MOLA, OpenTopography (`key: missing: set OPENTOPOGRAPHY_API_KEY`), SRTM, USGS 3DEP, geoBoundaries and GeoNames. The catalogue matches words, not places: "elevation" brings in the Moon and Mars too.

## fetch

Downloads one file politely: a generic `mapwright/<version>` User-Agent, a per-source rate limit kept on disk, a cache (`MAPWRIGHT_CACHE`, default `~/.cache/mapwright`), a 200 MB cap (`--max-mb`), and refusals for the never-scrape list and whole-planet sets. It writes `sources.json` and `CREDITS.txt` beside the file. A host not in the catalogue needs `--licence` and `--credit`. On a host that many share, such as GitHub, the address decides whose file it is (1.42.0), so a repository that is not in the catalogue needs them too. API keys come from the environment and never reach the cache name or the credit files. Not run for this wiki (it makes a request).

```sh
python scripts/mpw.py fetch URL -o data --licence "CC BY 4.0" --credit "Example credit"
```
