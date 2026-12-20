[Back to the gallery](Gallery)

Outlines over an aerial photo or a topographic sheet, at lot scale. The lots here are invented; they are not real property lines. The photos are public-domain USGS imagery, which is soft at this scale. How to make your own: [Site maps](Site-Maps).

## Aerial

What is on the ground now. One run with `--views all` made this sheet and the next two on the same frame.

![Aerial site map](gallery/site-aerial.jpg)

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site.png --views all --imagery usgs --title "Example site" --subtitle "Invented lots" --outlines "invented lots"
```

## Topo

Elevation tint, hillshade, contours labelled in feet and an elevation key.

![Topographic site map](gallery/site-topo.jpg)

The same `--views all` run as the Aerial sheet above:

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site.png --views all --imagery usgs --title "Example site" --subtitle "Invented lots" --outlines "invented lots"
```

## Aerial with contours

The photo with the contour lines on it: slope read against what is on the ground.

![Aerial site map with contours](gallery/site-aerial-contours.jpg)

The same `--views all` run as the Aerial sheet above:

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site.png --views all --imagery usgs --title "Example site" --subtitle "Invented lots" --outlines "invented lots"
```

## Assemblage

Several lots, a colour each, from a `color` property on every feature. The file is [site-colours.geojson](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/places/site-colours.geojson).

![Assemblage map](gallery/site-assemblage.jpg)

```
mpw.py site --geojson site-colours.geojson -o site-assemblage.png --base aerial --imagery usgs --title "Assemblage" --subtitle "Invented lots, a colour per owner" --outlines "invented lots"
```

## Neighbourhood

The same lots in a wider frame, neighbours in thin lines.

![Neighbourhood map](gallery/site-neighbourhood.jpg)

```
mpw.py site --geojson scripts/data/site-sample.geojson -o site-neighbourhood.png --base aerial --imagery usgs --bbox=-105.2181,39.7726,-105.1979,39.7886 --title "Neighbourhood" --subtitle "Invented lots" --outlines "invented lots"
```

## Setting

Where the site sits: shaded relief of the wider area with named places, from [site-places.csv](https://raw.githubusercontent.com/wiki/m4bwav/mapwright/gallery/places/site-places.csv).

![Setting map](gallery/site-setting.jpg)

```
mpw.py relief --bbox=-105.302,39.708,-105.114,39.853 --look relief --places site-places.csv --title "Setting" -o site-setting.png
```
