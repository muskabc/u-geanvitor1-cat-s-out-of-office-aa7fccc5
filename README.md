# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/muskabc/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/muskabc/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

An entry for the make.fun bounty "Cat's Out-of-Office": one short, funny
line — the out-of-office email auto-reply a cat sets up while its owner is
away on vacation.

The program writes a single line to `/output/entry.txt`. The cat, having
promoted itself to acting manager in its human's absence, uses the
auto-reply to announce its first policy decisions. `main.py` keeps the
draft pool it was chosen from, with the notes on why each rival draft was
cut, so the writing process is part of the repo.

## Run

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local test without
touching `/output`, point `ENTRY_OUTPUT` somewhere writable:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
