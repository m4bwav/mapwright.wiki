[Back to your own maps](Gallery-Your-Own-Maps)

Work done by pointing at the map in a browser, on your own computer. How it works: [Import a map](Import-Maps#mark-the-picture-in-your-browser) and [Edit a world](Edit-A-World#draw-on-the-map).

## A picture marked and imported

**The page** (1.33.0). The legend, title, compass and scale bar are boxed, one town is named, and a line along the scale bar gives the size.

![The marking page over a map picture](gallery/marks-page.jpg)

```sh
python scripts/mpw.py gen world --seed 8 --cells 6000 --out w8
python scripts/mpw.py render w8 --style atlas -o shaded.png
python scripts/mpw.py serve shaded.png --out mine --open
```

**After Import.** Heights come from the light and shadow, so they are an estimate. The one town that was named kept its name. The rest of the names are new, because nobody typed them in.

![The imported world in the topographic style](gallery/marks-result.jpg)

`mine-marks.csv`, written by the page:

```csv
kind,x,y,name
town,528.2,496.9,Kujumshat
```

The command it ran:

```sh
python scripts/mpw.py import shaded.png mine-marks.csv --ignore 4.2,661.8,225.5,995.8 --ignore 4.2,6.3,171.2,50.1 --ignore 949.9,6.3,991.6,75.2 --ignore 864.3,945.7,995.8,993.7 --km 998.004 --shaded-relief --high-m 3000 --cells 16000 --out mine
python scripts/mpw.py render mine --style topographic -o mine.png
```

## Changes drawn on a map

**The page** (1.32.0). A range is drawn over the map and not yet applied. The pale band is its reach.

![The drawing page with a range on it](gallery/edit-page.jpg)

```sh
python scripts/mpw.py gen world --seed 11 --cells 6000 --out flat
python scripts/mpw.py serve flat --edit --out drawn --open
```

**After Apply.** The new range got a name, Tei. Three rivers changed, one is new, and a small lake is gone. The second command does the same without the page.

![The map with the new range](gallery/edit-page-after.jpg)

```sh
python scripts/mpw.py edit flat raise 350,340 372,295 385,245 418,200 432,150 --by 1500 --reach 60 --out drawn
python scripts/mpw.py render drawn -o drawn.png
```
