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

## Plates drawn by hand

**The page with a conflict on it** (1.40.0). Five lines on a generated world. Line 3 is meant to close, but the plate on its left also reaches round the south, so it moves the wrong way and the number turns red.

![The page for plates: five lines, one of them marked red](gallery/plates-page.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py gen tectonic --parent old --out drawn --boundary "closing:640,40 650,200 580,330 530,560" --boundary "parting:30,480 300,520 490,600" --boundary "closing:530,580 420,680 350,800 300,930" --boundary "closing:330,890 480,880 640,910 780,850 880,740 980,700" --boundary "sliding:540,560 740,640 890,725"
python scripts/mpw.py serve old --plates --out drawn --open
```

**The same with line 3 drawn on to the south** (1.40.0). The southern sea is now a plate of its own. It goes under the land, volcanoes stand behind the trench, and every line is what it was meant to be.

![Five plates with trenches, volcanoes, a ridge and a sliding boundary](gallery/plates-drawn.jpg)

```sh
python scripts/mpw.py gen tectonic --parent old --out fixed --boundary "closing:640,40 650,200 580,330 530,560" --boundary "parting:30,480 300,520 490,600" --boundary "closing:530,580 420,680 350,800 300,980" --boundary "closing:330,890 480,880 640,910 780,850 880,740 980,700" --boundary "sliding:540,560 740,640 890,725"
python scripts/mpw.py render fixed -o fixed.png
```
