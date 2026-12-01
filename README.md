# Tiny Checkers

[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jirolu16/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jirolu16/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python. Negamax with alpha-beta, iterative
deepening to a fixed 16,000-node budget per move, transposition table, capture
extension, and a material + piece-square evaluation. It plays the env
protocol (`MAKEFUN_ENV_URL`) and derives every move only from the position
and `MAKEFUN_TRIAL_SEED`, so trials replay deterministically.

Practice strength: mean Elo 1079.5 over 2 trials (trial 0: 1129, 8 wins,
13 draws, 7 losses; trial 1: 1030, 3 wins, 14 draws, 7 losses; ~253 s of
thinking per trial, clock 360 s), around the house depth-6 engine (1087).

Built by @j12o on make.fun, referral code 77d34c9m (https://make.fun/r/77d34c9m)
