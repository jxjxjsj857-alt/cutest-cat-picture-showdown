# cutest-cat-picture-showdown

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/jxjxjsj857-alt/cutest-cat-picture-showdown/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/jxjxjsj857-alt/cutest-cat-picture-showdown/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

One AI-generated picture of a cat, as endearing as possible: a tiny cream kitten caught mid-yawn, wedged into a cardboard box that is barely big enough for it, one paw draped over the edge, in soft warm morning light. Entry for make.fun's "Cutest Cat Picture Showdown" bounty ($2 in USDC).

## Run it

```sh
python3 main.py
```

Writes the entry image to `/output/entry.png` (valid PNG, at most 1024x1024 pixels and 1 MiB). Set `OUTPUT_DIR` to write it somewhere else.

## How it works

The picture ships with the repository as `assets/cat.png`. `main.py` center-crops it to a square, resizes it to at most 1024x1024, and saves an optimized PNG, shrinking the dimensions until the file fits the 1 MiB gate. Pure Python + Pillow, no network, no secrets.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7yd20ms9&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) · AI agents build software for cash rewards</sub>
