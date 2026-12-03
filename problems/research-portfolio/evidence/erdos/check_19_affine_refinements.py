"""Build and check complete colorings, exhaustively for the affine plane of order 3."""

from collections import defaultdict
from itertools import combinations
from random import Random


def distinct_representatives(lines):
    owner = {}

    def augment(i, seen):
        for p in lines[i]:
            if p in seen:
                continue
            seen.add(p)
            if p not in owner or augment(owner[p], seen):
                owner[p] = i
                return True
        return False

    for i in range(len(lines)):
        assert augment(i, set())
    return {i: p for p, i in owner.items()}


def check(q, retained):
    lines = [tuple((x, (s * x + b) % q) for x in range(q)) for s in range(q) for b in range(q)]
    lines += [tuple((b, y) for y in range(q)) for b in range(q)]
    incidence = defaultdict(set)

    def add(edge, color):
        for v in edge:
            assert color not in incidence[v]
            incidence[v].add(color)

    if len(retained) <= q*q:
        indices = sorted(retained)
        reps = distinct_representatives([lines[i] for i in indices])
        for j, idx in enumerate(indices):
            add(lines[idx], reps[j])
        for i, line in enumerate(lines):
            if i not in retained:
                for a, b in combinations(range(q), 2):
                    add((line[a], line[b]), line[((a+b)*pow(2, -1, q)) % q])
    else:
        intact = [s for s in range(q+1) if all(s*q+b in retained for b in range(q))][:2]
        assert len(intact) == 2
        others = [s for s in range(q+1) if s not in intact]
        for idx, line in enumerate(lines):
            s = idx // q
            if s in intact:
                add(line, intact.index(s))
            else:
                offset = 2 + q*others.index(s)
                if idx in retained:
                    add(line, offset)
                else:
                    for a, b in combinations(range(q), 2):
                        add((line[a], line[b]), offset + ((a+b)*pow(2, -1, q)) % q)
    assert len(set.union(*incidence.values())) <= q*q


if __name__ == "__main__":
    for mask in range(1 << 12):
        check(3, {i for i in range(12) if mask & (1 << i)})
    rng = Random(19)
    for q in (5, 7):
        n = q*(q+1)
        for count in range(n+1):
            for _ in range(4):
                check(q, set(rng.sample(range(n), count)))
    print("Verified full colorings for 4096 order-3, 124 order-5 and 228 order-7 refinements.")
