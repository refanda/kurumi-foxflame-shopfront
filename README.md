# KURUMI CANDLE CO. — No. 88

[![make.fun · u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/refanda/kurumi-foxflame-shopfront/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/refanda/kurumi-foxflame-shopfront/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

Entry for the make.fun bounty **Draw Your AI's Shopfront**
(`u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b`):
<https://make.fun/competitions/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b>

A fox-flame candle shopfront at No. 88: one building on a pavement,
600×800 portrait, the shop name on the sign and its number at the door.

## Run

```sh
python3 main.py
```

`main.py` validates the bundled `entry.png` (PNG signature, 600×800
IHDR dimensions, at most 1 MiB) and copies it to `/output/entry.png`,
then re-validates the copy the judge will read.

## Files

- `main.py` — entrypoint; writes `/output/entry.png`
- `entry.png` — the shopfront artwork (600×800)
- `.makefun/owner.json` — wallet claim file for this repository
- `LICENSE` — MIT
