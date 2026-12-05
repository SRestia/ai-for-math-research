"""Verify every saved pair of cycles from graph6; standard library only."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def edge(u, v):
    return min(u, v), max(u, v)


def decode_graph6(code):
    data = [ord(c) - 63 for c in code]
    if not data or not all(0 <= x < 64 for x in data) or not 1 <= data[0] <= 62:
        raise ValueError("Expected short graph6")
    n = data[0]
    pairs = [(u, v) for v in range(n) for u in range(v)]
    bits = [(x >> i) & 1 for x in data[1:] for i in range(5, -1, -1)]
    if len(bits) != (len(pairs) + 5) // 6 * 6 or any(bits[len(pairs):]):
        raise ValueError("Invalid graph6 payload")
    return n, {e for e, bit in zip(pairs, bits) if bit}


def verify(record):
    n, edges = decode_graph6(record["g6"])
    if Counter(v for e in edges for v in e) != {i: 3 for i in range(n)}:
        raise ValueError("Base is not cubic")
    if record["name"].startswith("plantri-"):
        adj = [set() for v in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        for banned in combinations(range(n), 2):
            allowed = set(range(n)).difference(banned)
            stack = [min(allowed)]
            seen = set(stack)
            while stack:
                new = (adj[stack.pop()] & allowed) - seen
                seen.update(new)
                stack.extend(new)
            if seen != allowed:
                raise ValueError("Base is not 3-connected")
    prism = edges | {(u+n, v+n) for u, v in edges} | {(v, v+n) for v in range(n)}
    cycles = record["cycles"]
    if not isinstance(cycles, list) or len(cycles) != 2:
        raise ValueError("Expected two explicit cycles")
    used = Counter()
    for cycle in cycles:
        if (len(cycle) != 2*n or any(type(v) is not int for v in cycle)
                or set(cycle) != set(range(2*n))):
            raise ValueError("Cycle does not visit every vertex exactly once")
        used.update(edge(u, v) for u, v in zip(cycle, cycle[1:] + cycle[:1]))
    if used != Counter(prism):
        raise ValueError("Cycles do not partition prism edges")
    return n


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificates", type=Path)
    args = parser.parse_args()
    counts, controls, seen = Counter(), [], set()
    for line in args.certificates.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        n = verify(row)
        if row["name"].startswith("plantri-"):
            if row["g6"] in seen:
                raise ValueError("Duplicate encoded input")
            seen.add(row["g6"])
            counts[n] += 1
        else:
            controls.append(row["name"])
    print(f"verified={sum(counts.values())} orders={dict(sorted(counts.items()))}")
    print(f"positive controls={controls}")


if __name__ == "__main__":
    main()
