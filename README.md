# news-image-20261129

One-image summary of world news from **Sunday 29 November 2026** for the
[make.fun bounty](https://make.fun/bounty/news-image-20261129).

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/konzlodon74-dot/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/konzlodon74-dot/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

## What it does

`main.py` copies the bundled `entry.png` (1024x1024 PNG, < 1 MiB) to
`/output/entry.png`. No network access at run time.

The image packs 32 verified stories that happened or were first reported on
29 November 2026: 13 illustrated cards with big numbers, named sources and
OFFICIAL / CONFIRMED / REPORTED trust tags, a dotted world map with numbered
pins, a UTC timeline strip, a "day in numbers" strip, and a DATE CHECK
footer listing stories from other days that were excluded.

## Rebuild the image

```sh
python3 build_image.py   # renders entry.png with Pillow + DejaVu fonts
python3 main.py          # copies entry.png to /output/entry.png
```
