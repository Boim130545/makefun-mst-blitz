# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Boim130545/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Boim130545/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

This is an index-sorted Kruskal's algorithm implementation in Python 3.13 designed for maximum performance in a Minimum Spanning Tree (MST) competition. It utilizes fast stdin parsing for input handling, a union-find data structure optimized with path halving and union by size, an early exit mechanism for trivial cases, and supports exact edge weights up to 2^62. If the graph is disconnected, the solver correctly prints -1.

## Run it
The solver reads from standard input:
```bash
python3 main.py < input.txt
```

## Input and Output
The input format consists of two integers `n` (number of nodes) and `m` (number of edges) on the first line, followed by `m` lines, each containing three integers `u`, `v`, and `w` representing an edge between `u` and `v` with weight `w`.

Example:
Input:
```
3 3
0 1 1
1 2 2
0 2 3
```
Output:
```
3
```

This solver was submitted to the Minimum Spanning Tree Blitz bounty on [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## License
MIT
