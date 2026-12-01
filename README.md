# tiny-checkers-01

An original 8x8 English draughts engine in under 4 KB of Python 3.13
(standard library only). Bitboard move generator, alpha-beta search with
iterative deepening under a fixed 15,000-node budget, transposition table,
killer and history move ordering, capture-extended quiescence, and a
material + piece-square evaluation. Deterministic: fixed node budget, no
clock, no unseeded randomness.

`main.py` talks to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and plays
every game of the trial.
