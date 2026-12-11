"""Minimum spanning tree weight solver.

Reads the single graph file in the input directory and writes the total
weight of a minimum spanning tree (or -1 when the graph is disconnected)
to the matching file in the output directory.

Algorithm: Kruskal's algorithm.  All edges are sorted by weight and added
one by one whenever they join two different components, tracked with a
disjoint-set union structure (union by size, path halving).  The scan
stops as soon as the tree has n-1 edges.

Parsing is the dominant cost at this size, so the whole file is read as
bytes and every integer is converted in one C-level ``map(int, ...)``
pass over ``bytes.split()`` instead of line-by-line Python parsing.
Weights are kept as Python integers throughout, so totals far beyond
2**63 stay exact.

The input/output directories default to /input and /output and can be
overridden with the MST_INPUT_DIR / MST_OUTPUT_DIR environment variables
(used only for local testing).
"""

import os


def solve() -> None:
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")

    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]

    if n == 1:
        answer = 0
    else:
        # Edge fields are interleaved u, v, w after the two header
        # numbers; strided slices split them into parallel lists and
        # zip rebuilds (w, u, v) triples that sort by weight first.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            # Path halving: point every node at its grandparent.
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            ru = find(u)
            rv = find(v)
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

        answer = total if taken == need else -1

    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    solve()
