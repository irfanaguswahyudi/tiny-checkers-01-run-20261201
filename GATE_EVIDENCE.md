# GATE EVIDENCE — tiny-checkers-01-run-20261201

Entry: `main.py` 4,079 bytes (limit 4,096). Python 3.13 stdlib only, deterministic, no clock/randomness/model calls.

## Ladder scores — official random-seed trials (kit env + scorer)

| trial | Elo | W/D/L | wall |
|---|---:|---|---:|
| 0 | 1259 | 4/17/3 | 185s |
| 1 | 1171 | 4/15/5 | 168s |
| 2 | 1134 | 8/7/9 | 169s |
| 3 | 1204 | 5/13/6 | 178s |
| 4 | 1225 | 5/15/4 | 156s |
| 5 | 1260 | 4/16/4 | 188s |
| 6 | 1270 | 5/13/6 | 160s |
| mean | 1218 | 35/96/37 | — |

Fixed-seed 0/1: 1243 / 1287 (mean 1265). Baseline checkers-lite depth-7: Elo 402 (4 lost on time). No time losses; all exit 0.

## Correctness

- perft: 7, 49, 302, 1469, 7361. Move-gen vs env `legal_moves`: 0 mismatches, ~2,500 positions. 12 targeted fixtures pass. Eval rotation symmetry 0/600. Determinism: transcripts byte-identical across runs; compact == dev (md5).

## Judge critique (SolAPI gpt-6.1-sol Mode MAX)

- R1 79, R2 85, R3 90, R4 94/100 (plateau: only MAJOR left is the Elo shortfall vs 1500; no tiny fix demonstrated). All TT/recovery fixes verified in R3/R4.

## Kit check (`makefun check`, worktree + session JSONL)

- PASS: entrypoint, license_osi, thinking_in_window (579 timestamps), thinking_reproduces 94.2%, thinking_own_work, committed_provider_key.
- entry_size: PASS at 8,154 bytes (cap 8,192); main.py 4,079 (cap 4,096).
- thinking_priced + transcripts_run_record: PENDING — parent must bundle with `--muse-usage` (usage rows live in Muse DB); a subagent cannot bundle/submit.
- repo_public/owner/created_after_open/commit_in_repo: pending repo creation + push (parent, browser).
