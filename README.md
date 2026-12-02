# Tiny Checkers engine (4,085 bytes)

Bitboard alpha-beta negamax with iterative deepening to a fixed node
budget (10,000 nodes/iteration, never a clock), transposition table,
killer + history move ordering, quiescence through captures and
crowning moves. Deterministic: same position gives the same move.

Run: `python3 main.py` (talks to the env at `MAKEFUN_ENV_URL`).
Local trials vs the depth-7 house baseline: 3 wins / 3 draws / 0 losses.
