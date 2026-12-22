[Back to your own maps](Gallery-Your-Own-Maps)

Maps saved by other programs, imported with everything their files hold. How it works: [Import a map](Import-Maps).

## A world from Azgaar's Fantasy Map Generator

**The kingdoms of Matia** (1.35.0). Coast, heights, rivers, towns, kingdoms and their borders come from the file. The roads and the names of the islands are new. Compare it with [the original](https://azgaar.github.io/Fantasy-Map-Generator/?seed=123456789&width=1200&height=800), which opens in [Azgaar's Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator).

![An Azgaar map with its kingdoms in the fantasy style](gallery/azgaar-fantasy.jpg)

Open the original, choose Export, then Full under "Export to JSON", and save the file as `matia.json`.

```sh
python scripts/mpw.py import matia.json --out matia
python scripts/mpw.py gen realms --parent matia --out realms
python scripts/mpw.py render matia --style fantasy --realms realms -o matia-fantasy.png
```

**Its heights.** The same folder in the topographic style.

![The same Azgaar map with its heights](gallery/azgaar-heights.jpg)

```sh
python scripts/mpw.py render matia --style topographic -o matia-heights.png
```

**A world from a save** (1.43.0). Cortia with its twenty kingdoms, its lakes and rivers and their names. The `.map` file is one of the generator's own test files, under the MIT licence.

![The world Cortia from a saved map, with its kingdoms](gallery/import-save.jpg)

```sh
python scripts/mpw.py fetch https://raw.githubusercontent.com/Azgaar/Fantasy-Map-Generator/01954d3ed05dbdb5cb8cfaf3298dff9e9ef1bf05/tests/fixtures/1.139.4.map -o saves --licence MIT --credit "Azgaar's Fantasy Map Generator"
python scripts/mpw.py import saves/1.139.4.map --out cortia
python scripts/mpw.py gen realms --parent cortia --out cortia-realms
python scripts/mpw.py render cortia --style fantasy --realms cortia-realms -o import-save.png
```

## Exports of Watabou's generators

**A coastal city** from [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator). [This city](https://watabou.github.io/city-generator/?size=15&seed=12345), exported as JSON.

![Imported city](gallery/import-city.jpg)

```sh
python scripts/mpw.py import brightwood.json --out city
python scripts/mpw.py render city --style fantasy -o import-city.png
```

**A village on a river** (1.43.0) from [Village Generator](https://watabou.github.io/village-generator/). [Hervey's Crossing](https://watabou.github.io/village-generator/?seed=77&tags=river,palisade), exported as JSON. The fence of stakes, its gatehouses, the fields and the woods come from the file. The bridge is worked out from the road and the river.

![Imported village with a palisade and a bridge](gallery/import-village.jpg)

```sh
python scripts/mpw.py import hervey_s_crossing.json --out hervey
python scripts/mpw.py render hervey --style fantasy -o import-village.png
```

**A dungeon** from [One Page Dungeon](https://watabou.itch.io/one-page-dungeon): [crypt_of_keverr.json](https://github.com/rendall/one-page-dungeon-navigator/blob/master/static/dungeons/crypt_of_keverr.json).

![Imported dungeon](gallery/import-dungeon.jpg)

```sh
python scripts/mpw.py import crypt_of_keverr.json --out crypt
python scripts/mpw.py render crypt -o import-dungeon.png
```

**Its player copy**, without the secret doors and the notes.

![Player copy](gallery/import-dungeon-players.jpg)

```sh
python scripts/mpw.py export crypt --to player -o crypt-players
python scripts/mpw.py render crypt-players -o import-dungeon-players.png
```
