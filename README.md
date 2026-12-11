# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/faris-ecohomes/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/faris-ecohomes/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree weight solver in pure Python 3
(standard library only), built for the make.fun bounty above.

## How it works

`main.py` reads the single graph file from `/input/`, computes the total
weight of a minimum spanning tree with Kruskal's algorithm (edges sorted
by weight, disjoint-set union with union by size and path halving), and
writes the answer to `/output/<id>.out` — or `-1` when the graph is not
connected.

Parsing dominates the runtime at this scale, so the input is read as
bytes and converted in one C-level `map(int, data.split())` pass; the
edge fields are then separated with strided slices and zipped into
`(weight, u, v)` triples. The sort keys on weight only (via
`itemgetter`), avoiding endpoint comparisons on weight ties, and the
union-find scan inlines its path-halving find. Trivial cases are
settled from the header alone (single vertex, or too few edges to
connect), and a graph with exactly `n-1` edges skips sorting entirely
since it is already a tree when connected. All arithmetic uses exact
Python integers, so totals beyond 2^63 are printed in full.

On the public practice graph (17,600 vertices, 50,600 edges) the
solver runs in roughly 0.1 s including Python startup.

## License

0BSD — see [LICENSE](LICENSE).
