# Tiny checkers engine (variant C)

Compact bitboard negamax engine for 8x8 English draughts, in under 4 KB of
Python 3.13 stdlib-only code.

- Bitboards (Python ints); capture detection fused into move generation
- Negamax + alpha-beta, transposition table, PVS + late-move reductions
- Capture quiescence (search extends through forced captures)
- Iterative deepening to a fixed node budget (never a clock):
  12,000 nodes with 16+ pieces, 9,000 with 10-15, 6,000 with 9 or fewer
- Eval: material (man 100, king 130), piece-square tables, mobility,
  back-rank defence, trapped-man penalty, endgame trade bonus

`main.py` is the whole engine: it talks to the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and plays every game of the trial.
Deterministic: fixed node budgets, no wall clock, no randomness.
