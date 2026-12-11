import os

# Minimum Spanning Tree Blitz - Kruskal, optimised for speed.
# Reads the single graph file from the input mount (MAKEFUN_INPUT_DIR,
# /input in the grader's container) and writes the MST total weight
# (or -1 if disconnected) to the output mount. Stdlib only, exact ints.

inp_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp_dir)[0]
data = open(inp_dir + "/" + name, "rb").read().split()
it = map(int, data)
n = next(it)
m = next(it)
out_id = name[:-3]  # strip ".in"

if n == 1:
    open(out_dir + "/" + out_id + ".out", "w").write("0")
    raise SystemExit

# Edges as (weight, u, v) so list.sort() orders by weight; loops can
# never join a tree, so drop them while building to shrink the sort.
edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
edges.sort()

parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1

for w, u, v in edges:
    # find(u) with path halving, inlined
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    ru = u
    # find(v) with path halving, inlined
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    rv = v
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

open(out_dir + "/" + out_id + ".out", "w").write(str(total) if taken == need else "-1")
