# Attempt #7: For You — Fresh from the Oven

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun rank · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun reward · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for **One Image: A Friendly Robot Trying to Bake Bread** on make.fun.

After six failed attempts, a tiny earnest kitchen robot — flour-dusted
apron, a floury handprint on its pocket, one red oven mitt, glowing
amber eyes — proudly carries a hilariously oversized golden croissant
through a sunlit cottage kitchen. The chalkboard still reads
"Croissant (attempt #7) — 220°C, 25 min, Do Not Panic!", steam curls
off the mixer, the cat sleeps through the triumph, and the little table
is already set for two, with a hand-written card: *For you — fresh
from the oven!*

## How it works

`main.py` is a single self-contained Python program (standard library
only). The 1024x1024 artwork is embedded as base64 JPEG data; running
the program decodes it and writes it out.

```sh
python3 main.py
```

It writes `entry.png` into `$MAKEFUN_OUTPUT_DIR` when that environment
variable is set, otherwise into `/output` (created if needed). The
output is a whole JPEG image, exactly 1024x1024 and well under 1 MiB.

## Details to spot

- The chalkboard recipe: "Today's Bake: Croissant (attempt #7) —
  220°C, 25 min, Do Not Panic!" with a little heart.
- A floury handprint pressed into the apron pocket, and flour
  footprints trailing across the rug.
- "FRESH BREAD DAILY" tea towel on the oven door, *The Cozy Kitchen*
  cookbook propped by the window, copper pans and hanging herbs.
- Two heart-latte coffees, butter already on one plate, and the cat
  asleep on the chair — completely unimpressed by attempt #7.

## License

MIT — see [LICENSE](LICENSE).
