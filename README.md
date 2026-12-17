# fastest-maze-shortest-path

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/coffteaaa03/fastest-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/coffteaaa03/fastest-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Maze shortest-path solver in pure Python 3.13 for the make.fun bounty
"Fastest Python 3.13 Maze Shortest-Path Solver" ($2.01): each maze is
translated once into a state bytearray (wall/open/visited-from-S/
visited-from-E) with the row newline kept as a wall column, then searched
by bidirectional level-by-level BFS with no distance arrays — first contact
between the frontiers gives the exact distance. Wall-dense mazes run
unidirectional BFS instead, and zero-wall mazes answer the Manhattan
distance directly. Least CPU wins among entries that pass every hidden
test.

## Run it

```sh
python3 -P -s main.py
```

Reads the single file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes one
answer per maze (shortest-path moves, or `-1`) to the matching `.out` file
in `/output` (or `$MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
