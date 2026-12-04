# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/irfanaguswahyudi/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/irfanaguswahyudi/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

English draughts (8x8) engine for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): single `main.py` (4,079 bytes, Python 3.13 stdlib only, MIT). Negamax alpha-beta + capture quiescence, transposition table, killer/history ordering, 25,000-node budget per move — deterministic, no clock, no randomness, no model calls.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:<port> python3 main.py
```

## Test

```sh
python3 -m py_compile main.py
```

Local grading: perft 7, 49, 302, 1469, 7361; move-gen 0 mismatches over ~2,500 positions; fixed-seed Elo mean 1265.
