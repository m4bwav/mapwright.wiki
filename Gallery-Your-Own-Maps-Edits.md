[Back to your own maps](Gallery-Your-Own-Maps)

Worlds changed with `edit`, before and after. How it works: [Edit a world](Edit-A-World).

## A generated world

**Before.**

![A generated world](gallery/edit-before.jpg)

```sh
python scripts/mpw.py gen world --seed 3 --cells 12000 --out w
python scripts/mpw.py render w --style atlas -o edit-before.png
```

**After four edits.** The southern bay is filled, a range runs across the middle, there is a large island in the south-east with towns of its own, and a river turns west to Stoosk.

![The same world after four edits](gallery/edit-after.jpg)

```sh
python scripts/mpw.py edit w coast 420,430 --by 60 --reach 170 --out w2
python scripts/mpw.py edit w2 raise 210,170 330,250 430,240 --by 2600 --reach 50 --in-place
python scripts/mpw.py edit w2 land 820,820 900,900 --reach 45 --in-place
python scripts/mpw.py edit w2 river 325,330 250,320 170,330 170,400 --in-place
python scripts/mpw.py render w2 --style atlas -o edit-after.png
```

## An imported map

**Before.** The folder `mine` comes from [a finished picture](Gallery-Your-Own-Maps-Imports).

![An imported map](gallery/edit-import-before.jpg)

```sh
python scripts/mpw.py render mine --style fantasy -o edit-import-before.png
```

**After three edits.** There is a new island in the western gulf, a new range in the north-west, and the south-eastern coast is cut back. Four towns went under water. The other names and towns are where they were.

![The same imported map after three edits](gallery/edit-import-after.jpg)

```sh
python scripts/mpw.py edit mine land 150,560 290,540 --reach 50 --out mine2
python scripts/mpw.py edit mine2 raise 170,230 280,300 360,260 --by 2600 --reach 45 --in-place
python scripts/mpw.py edit mine2 coast 620,860 --by -70 --reach 200 --in-place
python scripts/mpw.py render mine2 --style fantasy -o edit-import-after.png
```
