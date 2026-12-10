#!/usr/bin/env python3
"""Shortest Path Blitz: least total weight from s to t for each query."""
import os
import sys
from heapq import heappush, heappop

INF = float("inf")


def solve(n, adj, queries):
    # cache of already answered (s, t) pairs, and per-source target groups
    cache = {}
    by_src = {}
    out = [None] * len(queries)
    for i, (s, t) in enumerate(queries):
        if s == t:
            out[i] = 0
            continue
        key = (s, t)
        if key in cache:
            out[i] = cache[key]
            continue
        by_src.setdefault(s, []).append((t, i))

    for s, wants in by_src.items():
        # distinct targets still needed
        pending = {}
        for t, i in wants:
            pending.setdefault(t, []).append(i)
        remaining = len(pending)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        pop = heappop
        push = heappush
        while heap and remaining:
            d, u = pop(heap)
            if d > dist[u]:
                continue
            idxs = pending.pop(u, None)
            if idxs is not None:
                remaining -= 1
                for i in idxs:
                    out[i] = d
                cache[(s, u)] = d
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        if remaining:
            for t in pending:
                cache[(s, t)] = -1
            for t, i in wants:
                if out[i] is None:
                    out[i] = -1
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    n = int(data[0])
    m = int(data[1])
    q = int(data[2])
    p = 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(data[p]); v = int(data[p + 1]); w = int(data[p + 2])
        p += 3
        adj[u].append((v, w))
    # collapse parallel edges to their lightest weight
    for u in range(n):
        lst = adj[u]
        if len(lst) > 1:
            best = {}
            for v, w in lst:
                if v not in best or w < best[v]:
                    best[v] = w
            adj[u] = list(best.items())
    queries = []
    for _ in range(q):
        queries.append((int(data[p]), int(data[p + 1])))
        p += 2
    answers = solve(n, adj, queries)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(map(str, answers)) + "\n").encode())


if __name__ == "__main__":
    main()
