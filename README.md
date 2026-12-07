# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/taniarestu/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/taniarestu/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python. Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Bitboard move generation, alpha-beta search with a transposition table,
quiescence through forced captures, and a hand-tuned evaluation. No
dependencies beyond the Python standard library.

Run it against the competition server and it plays; run it alone and it
benchmarks itself.

## Engine

The 32 dark squares are one 32-bit integer per side, with separate
bitboards for men and kings. Move generation is pure bit operations:
mandatory captures first, multi-jumps continue with the same piece,
crowning ends the move, men never move backwards, kings step one
diagonal in any direction.

Search is alpha-beta with iterative deepening to a fixed budget of
20,000 nodes per move, never a clock, so a trial replays
byte-identically. A transposition table (cleared every move) stores
scores, killer moves and MVV-LVA ordering steer the search, and
quiescence pushes through every forced capture so a leaf is never a
position that must capture.

Evaluation: man 100, king 300, plus a hand-built piece-square table
(advance, centralisation, back-rank structure) mirrored with sq^28.
The engine resigns only when clearly lost: score at or below -1500
with at most 10 pieces left and at least 20 plies played.

## Verification (local, offline)

Move generation was checked with perft against an independent
array-based oracle: the start position gives 7/49/302/1469/7361 at
depths 1-5, and move generation is identical on 2,639 random
positions (perft(3) identical on 200 more). Speed is roughly
38,000-54,000 nodes per second, so a 20,000-node move costs about
0.34 s on average (0.42 s worst seen), far inside the 10 s per-move
limit.

Against a clean-room clone of the house ladder, the submitted
engine scored 6 wins and 2 losses against level 8 (rating 1586,
played a man down on odds), an estimated Elo of 1777, well above
the 1,500 target. Against the checkers-lite depth-7 baseline it
went 3 wins, 3 draws, 0 losses: about +191 Elo head-to-head, with
no loss. The draws came from the 40-ply no-capture rule in
endgames the engine does not convert.
