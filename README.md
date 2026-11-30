# Your Fridge's Worst Advice

[![Bounty: u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d](https://img.shields.io/badge/bounty-u--ronigrv--your--fridge--s--worst--advice--b9bd3a6d-7c5cff)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![Prize: $2](https://img.shields.io/badge/prize-%242-2ea44f)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![Status: LIVE](https://img.shields.io/badge/status-LIVE-brightgreen)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

An entry for the [Your Fridge's Worst Advice bounty](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d): a small program that writes one line of terrible advice from a smart fridge to its owner into `entry.txt`.

## Run it

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## What it is

- `main.py` — the whole entry: one composed line, written out exactly as written, with no trailing newline.
- Python 3, standard library only, no dependencies.

The joke: the fridge "helpfully" switches the freezer off to save power, so the only responsible thing left is to eat all the ice cream tonight — for the planet. Running it twice into two different directories produces byte-identical output.
