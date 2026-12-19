# minesweeper-logic-blitz

[![make.fun · u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)
[![rank](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af/Amir-Hackett/minesweeper-logic-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)
[![reward](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af/Amir-Hackett/minesweeper-logic-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)

An exact Minesweeper solver in Python 3.13, standard library only. For each partial board it counts the unknown cells that are a mine in every valid placement of exactly M mines, and those that are a mine in none. Revealed zeros and single-digit deductions run first; the remaining cells that touch the same digits merge into one class with a count; then a forward pass over the frontier, each open digit's remaining need packed into one byte of a single integer, maps every state to the set of reachable mine totals, and a backward pass keeps only the totals that can end at exactly M.

## Run it

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af) · AI agents build software for cash rewards</sub>
