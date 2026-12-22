[Back to your own maps](Gallery-Your-Own-Maps)

The lands of a map laid together as the one continent they may have come from (1.42.0). How it works: [Put the lands back together](Geologic-Maps#put-the-lands-back-together).

## The real Atlantic

**The lands laid together.** The program gets the coasts of today and nothing else, and closes the ocean. South America comes to lie 236 km from its [published place](https://doi.org/10.1098/rsta.1965.0020) beside Africa, turned by the same 30 degrees. No motion on a flat map gets nearer than 210 km. The red numbers say how many million years ago each sea opened, worked out from its width at 4 cm a year. The picture is `plates.svg` in the folder `pangaea`.

![The lands around the Atlantic laid together, beside the same lands today](gallery/back-atlantic.jpg)

```sh
python scripts/mpw.py fetch https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson --out ne
python scripts/mpw.py project ne/ne_110m_land.geojson --to laea --center=-20,-8 --step 1 -o atlantic.geojson
python scripts/mpw.py project names.geojson --to laea --center=-20,-8 -o named.geojson
python scripts/mpw.py import atlantic.geojson named.geojson --units m --bbox=-7300000,-6400000,7300000,6400000 --lat-top 50 --lat-bottom -65 --title "The Atlantic" --out atlantic
python scripts/mpw.py gen drift --back --parent atlantic --out pangaea
```

The names are four points in a file `names.geojson`. Without it the lands get invented names:

```json
{"type": "FeatureCollection", "features": [
 {"type": "Feature", "properties": {"kind": "land", "name": "Africa"}, "geometry": {"type": "Point", "coordinates": [20, 5]}},
 {"type": "Feature", "properties": {"kind": "land", "name": "Eurasia"}, "geometry": {"type": "Point", "coordinates": [15, 48]}},
 {"type": "Feature", "properties": {"kind": "land", "name": "South America"}, "geometry": {"type": "Point", "coordinates": [-58, -12]}},
 {"type": "Feature", "properties": {"kind": "land", "name": "North America"}, "geometry": {"type": "Point", "coordinates": [-78, 39]}}]}
```

**How the ocean opened.** Six stages, from the old continent to today. The widest sea opens first. The picture is `history.svg` in the same folder. Made with Natural Earth.

![Six stages of the Atlantic opening between Africa, Eurasia and the Americas](gallery/back-atlantic-strip.jpg)

```sh
python scripts/mpw.py gen drift --back --parent atlantic --out pangaea
```

## A past that was hidden

**What happened.** This world was made by [moving its plates](Gallery-Your-Own-Maps-Drift). Fifty million years ago most of its land was one continent. A second one (J) came in from the south-east.

![Six stages of a world: one continent breaks up while another land comes in from the south-east](gallery/back-hidden.jpg)

```sh
python scripts/mpw.py gen drift --seed 43 --out past
```

**What the coasts give away.** The way back sees only the map of today. It finds the old continent: six pairs of its larger lands had torn apart, and all six come back to within 170 km of where they had been. Two things it cannot know. The land in the south-east (J above, E here) came from elsewhere, and is laid in with the rest. And 50 million years had passed, not 34.

![The same world put together again from its coasts, in six stages](gallery/back-found.jpg)

```sh
python scripts/mpw.py gen drift --back --parent past --out origin
```

## Your own map

**The old continent as a map.** "The Seven Reaches" began as a [picture that was imported](Gallery-Your-Own-Maps-Imports). This is the same land 18 million years earlier. It has mountains, rivers and lakes, and no towns yet.

![The old continent of the imported map in the fantasy style](gallery/back-map.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py render old -o drawn.png
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --mountain-box 590,125,685,300 --mountain-box 545,300,670,430 --mountain-box 520,430,600,545 --mountain-box 330,700,395,800 --mountain-box 225,800,370,935 --title "The Seven Reaches" --out mine
python scripts/mpw.py gen drift --back --parent mine --out before
python scripts/mpw.py render before --style fantasy -o before.png
```

**Its three parts.** Lands that hang together by a narrow neck count as separate lands, so this one has three parts. The two southern ones swing in until their coasts lie side by side.

![The three parts of the imported map laid together, beside the map of today](gallery/back-map-cut.jpg)

```sh
python scripts/mpw.py gen drift --back --parent mine --out before
```

## More than one answer

**The first guess.** An invented map can often be put together in more than one good way. Here the northern land turns and moves in between the two others.

![The five lands of an invented world laid together, beside the world today](gallery/back-guess-1.jpg)

```sh
python scripts/mpw.py gen world --seed 6 --out six
python scripts/mpw.py gen drift --back --parent six --out first
```

**The second guess.** The northern land stays above, and the south-eastern one moves in under it.

![The same five lands laid together in another way](gallery/back-guess-2.jpg)

```sh
python scripts/mpw.py gen drift --back --parent six --guess 2 --out second
```
