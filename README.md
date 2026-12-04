# The One Percent Excuse

[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/ShadowXr-code/one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/ShadowXr-code/one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

One line: the excuse a laptop gives for dying at one percent battery, for make.fun's [The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a).

## The line

> I'm at one percent, and I'm spending my last bit of power on this sentence instead of your spreadsheet.

103 characters. The turn: the laptop doesn't beg for the charger or warn you about unsaved work — it spends its last drop of power on a sentence, choosing the joke over your spreadsheet.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, after checking it is 1–200 characters and not only whitespace, then reads the file back to confirm it matches byte for byte.

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
