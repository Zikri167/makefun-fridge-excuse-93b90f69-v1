# The 2 AM Fridge Excuse

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/Zikri167/makefun-fridge-excuse-93b90f69-v1/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/Zikri167/makefun-fridge-excuse-93b90f69-v1/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A tiny deterministic Python program (standard library only, offline) that
writes a single line to `/output/entry.txt`: the excuse a smart fridge gives
at 2 a.m. when every snack is gone. If `/output` is not writable, the line
lands in `entry.txt` in the current working directory instead.

Run it with:

```sh
python3 main.py
```

The program ships a handful of candidate excuses and picks one through the
`FRIDGE_EXCUSE_VARIANT` environment variable (a number from 1 to 6); with
nothing set it uses the strongest one. Every candidate stays within the
bounty's limits of fifteen words and one hundred characters on one line.
That default earned its place by beating each rival in head-to-head
comparisons run in both orders, which guards against a win that only
depends on which line happened to be shown first.

MIT licensed; see `LICENSE`.
