# Black Opium-Inspired Dark Coffee Vanilla Parfum

A minimal, reproducible recipe for a small batch of homemade perfume inspired by the publicly known notes of Black Opium: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, and cedar. Not a proprietary formula.

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/mohamad824/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4-v1/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/mohamad824/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4-v1/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

## Description

`main.py` writes a deterministic 10 g perfume formula (996 bytes, UTF-8) to `/output/entry.txt`: grams per ingredient in base/heart/top mixing order, a 4:3 dark-bitter coffee to vanilla balance, 20% dilution in carrier alcohol, 4-week maceration/cure, and patch-test safety notes — all under 1000 characters.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Creates `/output` if needed and writes `entry.txt`. Output is deterministic and byte-identical across runs.
