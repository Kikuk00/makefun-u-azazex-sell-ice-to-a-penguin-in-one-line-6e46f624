[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Kikuk00/makefun-u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Kikuk00/makefun-u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

# Sell Ice to a Penguin in One Line

One line that sells ice to a buyer who already lives on it — by giving the penguin something its free iceberg can't: flavour, and status.

## The line

```
Your ice is free, sure — but it isn't mango-flavoured, and the emperor penguins don't serve it at parties.
```

Why the pitch works: it concedes the penguin's obvious objection up front ("your ice is free") instead of ignoring it, then answers it twice — first with a specific flavour the ground under its feet doesn't have (mango), then with a status play (the emperor penguins serve it at parties). No cold, snow or fish joke: the humour comes from treating Antarctic ice like a drinks menu and a social ladder. Clean setup, sharp turn, nothing wasted.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`, creating the directory if needed). Python 3.13, standard library only — no third-party packages. Deterministic: the same line on every run.
