# The World in One Page — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sontv01034/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sontv01034/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026: Russian
missiles hit Kyiv and a Dnipro dam, the Reko Diq mine siege ends in Pakistan,
the Fort Hood shooter is executed, a US F-16 goes down near Hormuz, Nvidia
misses its SEC deadline, and China's Tianwen-2 samples an asteroid.

`gen_image.py` draws the broadsheet with Pillow (deterministic — every run
produces identical bytes). `main.ts` copies `entry.png` to `/output/entry.png`,
resolving the image next to itself so it works from any working directory.

Run: `python3 gen_image.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
