[Back to your own maps](Gallery-Your-Own-Maps)

The lands of a map laid together as the one continent they may have come from (1.42.0). On a map of the whole world they move on the globe, so every continent comes back in full (1.44.0). On a map of a region a land that runs off the map is completed beyond its edge (1.45.0). How it works: [Put the lands back together](Geologic-Maps#put-the-lands-back-together).

## The whole Earth

**The old continent, 200 million years ago.** The program gets three things: the coasts of today, ten pairs of places that once lay side by side (the white dots), and two lines that say where India and Arabia ran into Asia. From these it lays out the continent that atlases call Pangaea. On average the ground lies 430 km from its [published place](https://doi.org/10.1016/j.earscirev.2012.03.002). The red numbers say how many million years ago each sea opened, worked out from its width. The picture is `plates.svg` in the folder `pangaea`.

![The continents of the Earth laid together as one, beside the globe of today](gallery/back-earth.jpg)

```sh
python scripts/mpw.py fetch https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson --out ne
python scripts/mpw.py import ne/ne_110m_land.geojson names.geojson --title "The Earth" --cells 40000 --out earth
python scripts/mpw.py gen drift --back --parent earth --out pangaea --myr 200 --cut "684.7,181.9 687.5,172.2 694.4,158.3 705.6,154.2 722.2,166.7 744.4,173.6 761.1,172.8 761.1,183.3 755.6,191.7; 600,148.6 611.1,144.4 625,151.4 638.9,163.9 643,168" --beside "Agadir+Halifax; Dakar+Hatteras; North Cape+Danmarkshavn; Bergen+Tasiilaq; Douala+Recife; Maputo+Neumayer; Nacala+Syowa; Albany+Casey; Colombo+Molodyozhnaya; Chittagong+Mirny"
```

The names of the lands and places are points in a file `names.geojson`:

```json
{"type": "FeatureCollection", "features": [
{"type": "Feature", "properties": {"kind": "land", "name": "Africa"}, "geometry": {"type": "Point", "coordinates": [20, 5]}},
{"type": "Feature", "properties": {"kind": "land", "name": "Eurasia"}, "geometry": {"type": "Point", "coordinates": [90, 55]}},
{"type": "Feature", "properties": {"kind": "land", "name": "South America"}, "geometry": {"type": "Point", "coordinates": [-58, -12]}},
{"type": "Feature", "properties": {"kind": "land", "name": "North America"}, "geometry": {"type": "Point", "coordinates": [-100, 45]}},
{"type": "Feature", "properties": {"kind": "land", "name": "Antarctica"}, "geometry": {"type": "Point", "coordinates": [60, -78]}},
{"type": "Feature", "properties": {"kind": "land", "name": "Australia"}, "geometry": {"type": "Point", "coordinates": [134, -25]}},
{"type": "Feature", "properties": {"kind": "land", "name": "India"}, "geometry": {"type": "Point", "coordinates": [78, 22]}},
{"type": "Feature", "properties": {"kind": "land", "name": "Arabia"}, "geometry": {"type": "Point", "coordinates": [46, 23]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Agadir"}, "geometry": {"type": "Point", "coordinates": [-9.6, 30.4]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Halifax"}, "geometry": {"type": "Point", "coordinates": [-63.6, 44.6]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Dakar"}, "geometry": {"type": "Point", "coordinates": [-17.4, 14.7]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Hatteras"}, "geometry": {"type": "Point", "coordinates": [-75.5, 35.2]}},
{"type": "Feature", "properties": {"kind": "town", "name": "North Cape"}, "geometry": {"type": "Point", "coordinates": [25.8, 71.0]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Danmarkshavn"}, "geometry": {"type": "Point", "coordinates": [-18.7, 76.8]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Bergen"}, "geometry": {"type": "Point", "coordinates": [5.3, 60.4]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Tasiilaq"}, "geometry": {"type": "Point", "coordinates": [-37.6, 65.6]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Douala"}, "geometry": {"type": "Point", "coordinates": [9.7, 4.0]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Recife"}, "geometry": {"type": "Point", "coordinates": [-34.9, -8.1]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Maputo"}, "geometry": {"type": "Point", "coordinates": [32.6, -26.0]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Neumayer"}, "geometry": {"type": "Point", "coordinates": [-8.3, -70.7]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Casey"}, "geometry": {"type": "Point", "coordinates": [110.5, -66.3]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Albany"}, "geometry": {"type": "Point", "coordinates": [117.9, -35.0]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Colombo"}, "geometry": {"type": "Point", "coordinates": [79.9, 6.9]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Molodyozhnaya"}, "geometry": {"type": "Point", "coordinates": [45.9, -67.7]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Nacala"}, "geometry": {"type": "Point", "coordinates": [40.7, -14.5]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Syowa"}, "geometry": {"type": "Point", "coordinates": [39.6, -69.0]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Chittagong"}, "geometry": {"type": "Point", "coordinates": [91.8, 22.3]}},
{"type": "Feature", "properties": {"kind": "town", "name": "Mirny"}, "geometry": {"type": "Point", "coordinates": [93.0, -66.5]}}]}
```

**How it came apart.** Six stages, from the old continent to today. The picture is `history.svg` in the same folder. Made with Natural Earth.

![Six stages of the continents of the Earth coming apart, 200 million years ago to today](gallery/back-earth-strip.jpg)

```sh
python scripts/mpw.py gen drift --back --parent earth --out pangaea --myr 200 --cut "684.7,181.9 687.5,172.2 694.4,158.3 705.6,154.2 722.2,166.7 744.4,173.6 761.1,172.8 761.1,183.3 755.6,191.7; 600,148.6 611.1,144.4 625,151.4 638.9,163.9 643,168" --beside "Agadir+Halifax; Dakar+Hatteras; North Cape+Danmarkshavn; Bergen+Tasiilaq; Douala+Recife; Maputo+Neumayer; Nacala+Syowa; Albany+Casey; Colombo+Molodyozhnaya; Chittagong+Mirny"
```

Without the pairs and lines the coasts alone put only South America right, 520 km from its published place. The other lands go where their coasts happen to fit. So name what you know.

## An invented planet

**Four lands of an ocean world.** Nothing is known here but the coasts. They were made of noise and have no common past, so they fit less well than real ones. The island in the north-east lies far from any land and is left out.

![The four lands of an invented planet laid together, beside the globe of today](gallery/back-planet.jpg)

```sh
python scripts/mpw.py gen planet --seed 14 --kind ocean --out globe
python scripts/mpw.py import globe/texture.png --lat-top 90 --lat-bottom -90 --land-colour "#877d28" --tol 97 --min-px 300 --title "The Ocean World" --out ocean
python scripts/mpw.py gen drift --back --parent ocean --out first
```

## The Atlantic

**A map that shows only parts of its continents.** The dashed line is the edge of the map. North America and Eurasia run off it, and so does the land north of Panama. The program lays the lands together by the coasts that the map shows. Then it completes them, and what it made up is drawn paler: 41 percent of the land here. South America comes to lie 236 km from its [published place](https://doi.org/10.1098/rsta.1965.0020) beside Africa. The picture is `plates.svg` in the folder `old-atlantic`.

![The whole continents around the Atlantic laid together, with the parts beyond the edge of the map in paler colours, beside the same lands today](gallery/back-atlantic.jpg)

```sh
python scripts/mpw.py fetch https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson --out ne
python scripts/mpw.py project ne/ne_110m_land.geojson --to laea --center=-20,-8 --step 1 -o atlantic.geojson
python scripts/mpw.py project four.geojson --to laea --center=-20,-8 -o named.geojson
python scripts/mpw.py import atlantic.geojson named.geojson --units m --bbox=-7300000,-6400000,7300000,6400000 --lat-top 50 --lat-bottom -65 --title "The Atlantic" --out atlantic
python scripts/mpw.py gen drift --back --parent atlantic --out old-atlantic
```

The names of the lands are four points in a file `four.geojson`. Without it the lands get invented names:

```json
{"type": "FeatureCollection", "features": [
{"type": "Feature", "properties": {"kind": "land", "name": "Africa"}, "geometry": {"type": "Point", "coordinates": [20, 5]}},
{"type": "Feature", "properties": {"kind": "land", "name": "Eurasia"}, "geometry": {"type": "Point", "coordinates": [15, 48]}},
{"type": "Feature", "properties": {"kind": "land", "name": "South America"}, "geometry": {"type": "Point", "coordinates": [-58, -12]}},
{"type": "Feature", "properties": {"kind": "land", "name": "North America"}, "geometry": {"type": "Point", "coordinates": [-78, 39]}}]}
```

**How the ocean opened.** Six stages, from the old continent to today. The picture is `history.svg` in the same folder. Made with Natural Earth.

![Six stages of the Atlantic opening between whole continents, 136 million years ago to today](gallery/back-atlantic-strip.jpg)

```sh
python scripts/mpw.py gen drift --back --parent atlantic --out old-atlantic
```

The real Eurasia and North America go on in another way. For the true outlines use a map of the whole world, as at the top of this page.

## A window on a larger world

**Four lands around a sea.** This map is a region cut out of a larger world, and all four lands run off it. Una and Raewaethhu lay side by side for 2,350 km, and their coasts are 30 km off on average. Beyond the edge the program does not know the larger world, so it makes up the rest: 27 percent of the land here.

![Four lands of an invented region laid together, with the parts beyond the edge of the map in paler colours, beside the same lands today](gallery/back-region.jpg)

```sh
python scripts/mpw.py gen drift --seed 3 --out past
python scripts/mpw.py gen region --parent past --window 135,75,855,645 --raster 900 --out part
python scripts/mpw.py import part/heights.png --sea-value 10000 --high-m 4000 --km 4800 --lat-top 55 --lat-bottom 21 --title "The Middle Sea" --out sea
python scripts/mpw.py gen drift --back --parent sea --out before
```

**The old continent as a map.** One land, 33 million years ago, with the northern range that goes on past the edge of the first map. Another `--seed` for `gen drift --back` gives other coasts beyond the edge.

![The old continent of the region in the fantasy style, with mountains, rivers and lakes](gallery/back-region-map.jpg)

```sh
python scripts/mpw.py render before --style fantasy --title "Aeluvo" -o before.png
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
