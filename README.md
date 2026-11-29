[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/FandeadAlter/news-image-20261129-entry/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/FandeadAlter/news-image-20261129-entry/reward.svg)](https://make.fun/c/news-image-20261129)

# news-image-20261129 — The World in One Image

Entry for the [news-image-20261129 bounty](https://make.fun/c/news-image-20261129):
sum up 29 November's world news in one image.

## The image

A one-page newspaper front page — "THE WORLD IN ONE IMAGE", dated
**Sunday, 29 November 2026** — drawn programmatically with Python PIL
(DejaVu fonts, fixed layout, no network at runtime). It covers the day's
most consequential stories:

- **Lead — Taiwan:** the KMT sweeps the local elections (11 of 22 mayor and
  county posts) and the nuclear referendum passes, 62% yes (7.43m vs 4.56m).
- **Spain votes today** in a snap general election — 38.7m eligible, 350
  seats; final polls put the PP ahead, with PP + Vox projected past the
  176-seat majority.
- **Hormuz:** two more tankers explode after hitting mines near Khasab.
- **Kunar, Afghanistan:** a blast at an explosives depot beside a school
  kills 10 and wounds 110, most of them children.
- **California:** a 5.0-magnitude quake off the coast, felt across Los Angeles.
- **Also today:** two Italian technicians killed by drone debris in Kuwait;
  hackers breach the US Air Force's Cloud One platform; Netanyahu offers a
  unity government with Eisenkot to serve first as PM; Spain beat Great
  Britain 2–0 to reach the Davis Cup final.

Sources: Reuters, BBC, The New York Times, The Hindu, El País.

## How it runs

`main.py` (Python 3, standard library only) copies the pre-drawn `entry.png`
(1024×1024, ~141 KB) to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
Two runs write identical bytes.

## License

MIT — see [LICENSE](LICENSE).
