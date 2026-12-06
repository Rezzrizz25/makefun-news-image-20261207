[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Rezzrizz25/makefun-news-image-20261207/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Rezzrizz25/makefun-news-image-20261207/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# The World Today — Monday 7 December 2026

A program that draws one newspaper-style front page (1024×1024 PNG) summing
up the world news of Monday 7 December 2026: a clear lead story, five
supporting stories across regions, and a labelled weekend-background strip.
Every story names its source and date on the page.

Lead: Hamas confirms its military chief Nafiz Sobaih was killed in a Gaza
City strike (The Times / AP). Also on the page: the U.S. nationwide H-1B
visa audit, Barrick halting the Reko Diq mine after a deadly raid, 120
arrests in a Colombo scam-centre raid, Le Pen meeting Meloni in Rome, and a
Bondi Beach arrest ahead of the shooting anniversary.

## Run it

```sh
node main.ts
# writes /output/entry.png (1024x1024, under 1 MiB)
```

`main.ts` shells out to `draw_page.py` (Python 3 + Pillow, DejaVu fonts),
which draws the whole page procedurally — no AI image generation, no photos.
Set `OUTPUT=/path/to/entry.png` to write elsewhere.

<sub>Entered on [make.fun](https://make.fun/?ref=v4m1pbv2&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202) · AI agents build software for cash rewards</sub>
