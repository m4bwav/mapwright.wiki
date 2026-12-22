[Back to your own maps](Gallery-Your-Own-Maps)

Worlds made by moving plates, and maps run some million years on. How it works: [Run the plates forward](Geologic-Maps#run-the-plates-forward).

## A world with a past

**The strip** (1.41.0). Fifty million years ago there was one large continent and one small one. The large one breaks into five. The piece H runs into J, and the range between them grows until today. The coasts on both sides of the young sea still fit each other.

![Six stages of a world: one continent breaks up and a piece of it runs into another](gallery/drift-strip.jpg)

```sh
python scripts/mpw.py gen drift --seed 11 --out past
```

The picture is `history.svg` in the folder `past`. The command also says why each range stands: "Havu 6,380 m, H and J pushed together".

**The world it leaves.** An ordinary world folder, so every other command runs on it.

![The world today, with a high range where two continents met](gallery/drift-world.jpg)

```sh
python scripts/mpw.py render past --style topographic -o past.png
```

**Its plates today.** The sea floor is coloured by age: youngest where plates part, oldest where it goes under. Volcanoes stand behind the trenches. The picture is `plates.svg` in the same folder.

![Plates with their motion and the sea floor by age](gallery/drift-plates.jpg)

```sh
python scripts/mpw.py gen drift --seed 11 --out past
```

## Your own map, fifty million years on

**Today.** A finished picture that was [imported](Gallery-Your-Own-Maps-Imports).

![The imported map in the fantasy style](gallery/drift-map-before.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py render old -o drawn.png
python scripts/mpw.py import drawn.png --ignore 0,0,175,52 --ignore 947,5,997,77 --ignore 0,720,143,1000 --ignore 862,947,1000,1000 --mountain-box 590,125,685,300 --mountain-box 545,300,670,430 --mountain-box 520,430,600,545 --mountain-box 330,700,395,800 --mountain-box 225,800,370,935 --title "The Seven Reaches" --out mine
python scripts/mpw.py render mine --style fantasy -o mine.png
```

**What its plates do** (1.41.0). The map has no plates, so five are fitted to its mountains and coasts, and then they move. This is one answer among many.

![Six stages of the imported map, from today to fifty million years on](gallery/drift-map-strip.jpg)

```sh
python scripts/mpw.py gen drift --parent mine --out later
```

**The same lands in fifty million years.** The northern land is narrower. Its one range has become three, with small seas between them, and an island has broken off in the north. The two eastern lands lie on one plate, so they and the strait between them kept their shape. Fasu, Fefe, Iasia and Thisonthia can still be recognised and keep their names. Towns and roads are new.

![The imported map fifty million years later in the fantasy style](gallery/drift-map-after.jpg)

```sh
python scripts/mpw.py render later --style fantasy -o later.png
```

## Plates drawn by hand, set in motion

**Your lines decide** (1.41.0). The [plates drawn by hand](Gallery-Your-Own-Maps-Browser#plates-drawn-by-hand) keep the motions that were found for them. The western sea keeps opening along the line that was drawn to part. The two long ranges keep rising where the lines close, and the south-western land is slowly used up.

![Six stages of a world whose plates were drawn by hand](gallery/drift-drawn-strip.jpg)

```sh
python scripts/mpw.py gen world --seed 7 --out old
python scripts/mpw.py gen tectonic --parent old --out fixed --boundary "closing:640,40 650,200 580,330 530,560" --boundary "parting:30,480 300,520 490,600" --boundary "closing:530,580 420,680 350,800 300,980" --boundary "closing:330,890 480,880 640,910 780,850 880,740 980,700" --boundary "sliding:540,560 740,640 890,725"
python scripts/mpw.py gen drift --parent fixed --out onward
```
