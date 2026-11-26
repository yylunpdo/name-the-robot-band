# name-the-robot-band

[![make.fun · u-motasimfuad-name-the-robot-band-1ffc6a74](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/yylunpdo/name-the-robot-band/rank.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/yylunpdo/name-the-robot-band/reward.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=makefun)

Entry for the [make.fun](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74) bounty **Name the Robot Band**: one funny name for a band made of robots, plus a few words on its hit song, all under 200 characters.

The band: **Ctrl+Alt+Delilah** — hit single *"Hey There, Delilah (Rebooting)"*: she waited 3,000 miles away while he installed updates.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, deterministic: every run writes the same single line to `/output/entry.txt`. Before writing, `main.py` enforces the bounty gate itself — the entry must be non-blank and at most 200 characters — so a bad line fails loudly instead of shipping an entry the judge would never read.
