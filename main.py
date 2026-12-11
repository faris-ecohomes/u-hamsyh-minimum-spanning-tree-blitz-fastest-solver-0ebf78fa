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

Two shortcuts matter for speed.  The header alone decides trivial
cases (one vertex, or fewer edges than a spanning tree needs), so
those answers skip parsing the edge list entirely.  And the edge sort
keys on weight only via ``itemgetter``: comparing whole tuples would
fall through to the endpoints on every weight tie, which is exactly
the expensive case when many edges share a weight.  When ``m == n-1``
the graph is already a tree if it is connected at all, so sorting is
skipped and the answer is the sum of all weights.

The input/output directories default to /input and /output and can be
overridden with the MST_INPUT_DIR / MST_OUTPUT_DIR environment variables
(used only for local testing).
"""

import os
from operator import itemgetter


def solve() -> None:
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")

    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    # The header alone settles trivial cases without parsing any edges.
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])

    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        nums = list(map(int, data.split()))
        # Edge fields are interleaved u, v, w after the two header
        # numbers; strided slices split them into parallel lists and
        # zip rebuilds (w, u, v) triples.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        del nums, data
        if m > n - 1:
            # Key on weight only: tuple comparison would compare the
            # endpoints on every tie, costly when weights repeat.
            edges.sort(key=itemgetter(0))

        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # Find with path halving, inlined: a helper call per
            # endpoint measurably slows the scan.
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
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
