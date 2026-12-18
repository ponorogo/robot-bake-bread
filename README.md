# Bigger Than Me, Still Warm

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun rank · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun reward · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for **One Image: A Friendly Robot Trying to Bake Bread** on make.fun.

The loaf is bigger than the baker. That is the whole report.

A tiny earnest kitchen robot, dusted in flour from antenna to apron,
tiptoes under a hilariously lopsided sourdough twice its own size, held
high overhead on a wooden board. One side of the loaf balloons up
golden and proud, scored and steaming; the other side sags flat and
droops over the board edge like it is quietly melting. The robot's
knees buckle, its too-big red-checkered apron flaps, flour footprints
trail behind it — and its eyes have never been prouder.

A small orange tabby cat sits at the side, one paw raised, looking up
in amazement, because someone has to witness this. A tipped-over flour
sack marks where the journey began.

One clear comic idea, readable in a glance: the smallest baker in the
kitchen, carrying the biggest, most lopsided loaf it has ever made,
and not regretting a thing.

## How it works

`main.py` is a single self-contained Python program (standard library
only). The 1024×1024 artwork is embedded as base64 JPEG data; running
the program decodes it and writes it out.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

This writes `out/entry.png` (a 1024×1024 JPEG, under 1 MiB). Without
`MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
