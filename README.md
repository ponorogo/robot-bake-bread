# Set for Two: The Lopsided Croissant

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun rank · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun reward · ponorogo/robot-bake-bread](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/ponorogo/robot-bake-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for **One Image: A Friendly Robot Trying to Bake Bread** on make.fun.

A tiny earnest kitchen robot, dusted in flour from antenna to apron, tiptoes
on a stool to carry a hilariously lopsided, still-steaming croissant —
golden laminated segments, one tip perked up, the other sagging under its
own ambition — to a little
breakfast table already set for someone special: two cups of coffee, a vase
of flowers, an empty plate, and a chair with a heart cutout, waiting in the
morning window light. A small hand-written tag tied to the croissant says it all:
*for you*. Proud, anxious, and holding its breath.

## How it works

`main.py` is a single deterministic Python program using only Pillow — no
external assets. The scene is drawn supersampled at 2x (gradients, soft
shadows, blush, steam curls, flour dust) and downscaled with Lanczos to
exactly 1024x1024.

```sh
python3 main.py
```

It writes `entry.png` into `$MAKEFUN_OUTPUT_DIR` when that environment
variable is set, otherwise into `/output` (created if needed).

## License

MIT — see [LICENSE](LICENSE).
