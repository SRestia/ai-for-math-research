import json
import re
import sys
from itertools import combinations


def require(test, message):
    if not test:
        raise ValueError(message)


def verify(doc):
    require(doc["schema"] == "negami-ab-1", "schema")
    k = doc["k"]
    require(type(k) is int and 1 <= k <= 24, "k outside this run")
    n = 7 * k
    missing = {(1, 2), (3, 4), (5, 6)}
    base = [pair for pair in combinations(range(7), 2) if pair not in missing]
    tables = doc["perms"]
    require(type(tables) is list and len(tables) == len(base), "tables")
    edges = []
    neighbors = [set() for _ in range(n)]
    for (u, v), p in zip(base, tables):
        require(type(p) is list and all(type(t) is int for t in p)
                and sorted(p) == list(range(k)), "permutation")
        for s, t in enumerate(p):
            a, b = u * k + s, v * k + t
            edges.append((a, b))
            neighbors[a].add(b)
            neighbors[b].add(a)
    for a, adj in enumerate(neighbors):
        u = a // k
        want = sorted(v for v in range(7) if v != u
                      and tuple(sorted((u, v))) not in missing)
        require(sorted(b // k for b in adj) == want, "local bijection")
    seen = {0}
    queue = [0]
    for a in queue:
        for b in neighbors[a] - seen:
            seen.add(b)
            queue.append(b)
    require(len(seen) == n, "disconnected")

    raw = doc["x_hex"]
    require(type(raw) is list and len(raw) == len(edges), "solution size")
    bits = []
    for (a, b), h in zip(edges, raw):
        require(type(h) is str and len(h) == (n + 3) // 4
                and re.fullmatch("[0-9a-fA-F]+", h), "hex format")
        value = int(h, 16)
        require(value < 1 << n and not (value & ((1 << a) | (1 << b))),
                "padding or endpoint")
        bits.append(value)

    A = B = 0
    for i, j in combinations(range(len(edges)), 2):
        a, b = edges[i]
        c, d = edges[j]
        if len({a, b, c, d}) != 4:
            continue
        common = {a // k, b // k} & {c // k, d // k}
        if not common:
            A += 1
        elif common == {0}:
            B += 1
        else:
            continue
        # Four sorted endpoints alternate precisely for the words ijij or jiji.
        order = [label for _, label in sorted(((a, i), (b, i), (c, j), (d, j)))]
        q = order[0] == order[2]
        lhs = ((bits[i] >> c) ^ (bits[i] >> d)
               ^ (bits[j] >> a) ^ (bits[j] >> b)) & 1
        require(lhs == q, f"failed pair {i},{j}")
    require((A, B) == (78 * k * k, 15 * k * (k - 1)), "row counts")
    return A, B


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print("verified A,B =", verify(json.load(f)))
