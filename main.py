"""Minimum Spanning Tree Blitz: exact MST total weight, fast.

Reads one graph from the single file in /input (first line: n m;
then m lines of u v w, 0-based endpoints, integer weights) and
writes the exact total weight of a minimum spanning tree to the
matching file in /output, or -1 when the graph is not connected.

Method: Kruskal's algorithm over edges sorted by weight, with a
union-find that uses path halving and union by size. All parsing
is done in one pass over the raw bytes, and weights are Python
ints throughout, so totals past 2**63 stay exact.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight for the parsed token list."""
    n = data[0]
    m = data[1]
    nums = data[2:]
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(0, 3 * m, 3)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    target = n - 1
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            used += 1
            if used == target:
                break
    if used != target:
        return -1
    return total


def main():
    name = os.listdir(INPUT_DIR)[0]
    raw = open(os.path.join(INPUT_DIR, name), "rb").read()
    data = list(map(int, raw.split()))
    answer = solve(data)
    out_name = name[:-2] + "out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as handle:
        handle.write(str(answer))


if __name__ == "__main__":
    main()
