# tiny-checkers-01-run-20261201

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![make.fun · Rank](https://make.fun/badge/rank/irfanaguswahyudi/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun · Reward](https://make.fun/badge/reward/irfanaguswahyudi/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (8x8 checkers) engine for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): a single `main.py` (4,079 bytes, Python 3.13 stdlib only, MIT). Negamax alpha-beta + capture quiescence, transposition table, killer/history ordering, single-reply extension, fixed 25,000-node budget per move — deterministic, no clock, no randomness, no model calls.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:<port> python3 main.py
```

The env serves positions at `POST /game`, `/move`, `/resign`; the engine plays a whole trial and exits.

## Test

```sh
python3 -m py_compile main.py
```

Local grading (kit env server + scorer): perft 7, 49, 302, 1469, 7361; move-gen matched env `legal_moves` with 0 mismatches over ~2,500 positions; fixed-seed trial-0 Elo 1243, trial-1 Elo 1287 (mean 1265). Full evidence: `GATE_EVIDENCE.md`.
