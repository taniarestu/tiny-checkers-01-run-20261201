# Tiny Checkers Engine

A checkers engine in one 4 KB Python file for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) bounty on make.fun.

[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/taniarestu/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/taniarestu/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## How it plays

`main.py` (Python 3.13 standard library only, no network beyond the game env) talks to the match environment and picks a move each turn with:

- bitboard move generation: compulsory captures, multi-jumps, crowning ends the move, kings move one diagonal step;
- alpha-beta search with a fixed node budget (never a clock), a transposition table, MVV-LVA capture ordering, and quiescence through all forced captures;
- evaluation from material (man 100, king 300), its own piece-square tables, and a king-versus-men endgame term;
- fastest-win preference, so won games end in as few plies as possible.

It never calls a model and never reads the wall clock, so a trial replays byte-identically.

## License

MIT — see [LICENSE](LICENSE).
