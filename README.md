[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhangzhangluzi/maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhangzhangluzi/maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz entry

Entry for the **"64-Maze Blitz: Fastest Python Solver Wins"** competition on [make.fun](https://make.fun).

## What it does

`main.py` reads a batch of mazes and, for each maze, prints the fewest steps from `S` to `E` (4-neighbour up/down/left/right moves, no diagonal, no wrapping), or `-1` when `E` is unreachable.

## Input format

First line `T` (number of mazes). Each maze: a line `R C`, then `R` lines of exactly `C` characters: `.` open, `#` wall, `S` start, `E` exit. Exactly one `S` and one `E` per maze. Bounds: `1 <= T <= 64`, `2 <= R, C <= 120`, at most 250,000 cells per file.

## Output format

`T` lines, one integer per maze in input order.

## How to run

With no arguments, reads the single `.in` file in `/input` and writes answers to the corresponding `.out` file in `/output` (same base name):

```
python3 main.py
```

With two arguments, `argv[1]` and `argv[2]` are used as the input and output directories (for local testing):

```
python3 main.py /path/to/input /path/to/output
```

Python 3.13, standard library only, no network. The solver is a flat-array BFS (padded grid, pre-allocated int queue, no per-cell tuple/dict/set overhead).
