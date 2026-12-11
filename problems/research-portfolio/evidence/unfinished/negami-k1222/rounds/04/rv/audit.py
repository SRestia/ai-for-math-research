"""Independent GF(2) audit. Standard library only, no project imports or file I/O."""
from collections import Counter
from itertools import combinations
from random import Random


COLOURS = tuple(range(1, 7))
PAIRS = list(combinations(COLOURS, 2))
SPOKES = [(0, a) for a in COLOURS]
RIM = [ab for ab in PAIRS if ab not in [(1, 2), (3, 4), (5, 6)]]
BASE = SPOKES + RIM


def reduce_row(row, pivots):
    while row > 1 and row.bit_length() in pivots:
        row ^= pivots[row.bit_length()]
    return row


def echelon(rows):
    # Bit zero is the right-hand side.
    pivots = {}
    for row in rows:
        row = reduce_row(row, pivots)
        if row == 1:
            return None
        if row:
            pivots[row.bit_length()] = row
    return pivots


def consistent(rows):
    return echelon(rows) is not None


def lifted(n, matchings):
    return [(a, b, a*n + t, b*n + s)
            for (a, b), perm in matchings.items() for t, s in enumerate(perm)]


def full_rows(n, edges):
    for (i, (a, b, u, v)), (j, (c, d, w, z)) in combinations(enumerate(edges), 2):
        type_a = a != c and a != d and b != c and b != d
        type_b = a == c == 0 and b != d and u != w
        if type_a or type_b:
            assert len({u, v, w, z}) == 4
            cross = (u < w < v) ^ (u < z < v)
            yield ((1 << (1 + i*7*n + w)) ^ (1 << (1 + i*7*n + z))
                   ^ (1 << (1 + j*7*n + u)) ^ (1 << (1 + j*7*n + v)) ^ cross)


def cycle_traces(n, edges, colours):
    """Trace each fundamental cycle of the actual induced lift on 0 and colours."""
    adjacency = [[] for _ in range(7*n)]
    for a, b, u, v in edges:
        if b in colours and (a == 0 or a in colours):
            spoke = 1 << (6*u + b-1) if a == 0 else 0
            adjacency[u].append((v, spoke))
            adjacency[v].append((u, spoke))
    path = [None] * len(adjacency)
    traces = set()
    for root in range(len(adjacency)):
        if path[root] is not None or not adjacency[root]:
            continue
        stack = [root]
        path[root] = 0
        while stack:
            u = stack.pop()
            for v, spoke in adjacency[u]:
                through = path[u] ^ spoke
                if path[v] is None:
                    path[v] = through
                    stack.append(v)
                else:
                    trace = path[v] ^ through
                    if trace:
                        traces.add(trace)
    return sorted(traces)


def tournament_rows(n, edges):
    g = {(t, a, b): (1 << (1 + 15*t + i)) ^ int(a > b)
         for i, (lo, hi) in enumerate(PAIRS) for a, b in [(lo, hi), (hi, lo)]
         for t in range(n)}
    for size in (2, 3):
        for first in combinations(COLOURS, size):
            if size == 3 and 1 not in first:
                continue
            second = tuple(a for a in COLOURS if a not in first)
            left = cycle_traces(n, edges, first)
            right = cycle_traces(n, edges, second)
            for p in left:
                for q in right:
                    row = 0
                    for t in range(n):
                        x, y = (p >> (6*t)) & 63, (q >> (6*t)) & 63
                        if x and y:
                            for a in first:
                                if x & (1 << (a-1)):
                                    for b in second:
                                        if y & (1 << (b-1)):
                                            row ^= g[t, a, b]
                    yield row


def verdict(n, matchings):
    edges = lifted(n, matchings)
    return (consistent(tournament_rows(n, edges)), consistent(full_rows(n, edges)))


def local_census():
    # N entries are stored once per unordered perfect matching on a 4-set.
    splits = [(x, y) for x, y in combinations(PAIRS, 2) if set(x).isdisjoint(y)]
    def masks(order):
        return sum(1 << i for i, (a, b) in enumerate(PAIRS) if order.index(a) < order.index(b))

    def signature(bits):
        return sum(((bits & mask).bit_count() % 2 ^ const) << j
                   for j, (mask, const) in enumerate(forms))

    from itertools import permutations
    forms = []
    for x, y in splits:
        cross = [(a, b) for a in x for b in y]
        forms.append((sum(1 << PAIRS.index(tuple(sorted(pair))) for pair in cross),
                      sum(a > b for a, b in cross) % 2))
    genuine = {signature(masks((1,) + order)) for order in permutations(COLOURS[1:])}
    tight_masks = [sum(1 << j for j, split in enumerate(splits) if ab in split)
                   for ab in PAIRS]
    profiles = Counter()
    structures = set()
    for bits in range(32768):
        sig = signature(bits)
        count = sum(sig & mask == 0 for mask in tight_masks)
        assert (count == 6) == (sig in genuine)
        structures.add(sig)
        profiles[count] += 1
    return len(structures), len(genuine), sorted(profiles.items())


def controls():
    identity = list(range(4))
    # Fable's R1, with rim permutations in lexicographic order.
    digits = '1203 3120 0312 1302 3021 0213 2130 2031 0123 0132 2310 2301'
    r1 = {**dict.fromkeys(SPOKES, identity),
          **{e: list(map(int, word)) for e, word in zip(RIM, digits.split())}}
    assert verdict(4, r1) == (True, False)
    fixed_at_zero = [e for e in RIM if r1[e][0] == 0]
    print("R1 T+,AB-; fixed rim edges at 0:", fixed_at_zero)
    leak = {e: ([1, 0] if e in [(2, 5), (2, 6), (4, 5), (4, 6)] else [0, 1])
            for e in BASE if e not in [(1, 3), (1, 4), (3, 5)]}
    assert verdict(2, leak) == (True, True)
    print("Three-deletion leak T+,AB+")
    digits6 = '120453 421305 031452 150342 510324 021345 531024 432015 102345 013245 513042 453012'
    ex6 = {**dict.fromkeys(SPOKES, list(range(6))),
           **{e: list(map(int, word)) for e, word in zip(RIM, digits6.split())}}
    edges = lifted(6, ex6)
    basis = echelon(tournament_rows(6, edges))
    assert basis is not None and len(basis) == 54
    assert not consistent(full_rows(6, edges))
    for t in range(6):
        tight = 0
        for a, b in PAIRS:
            values = []
            for c, d in combinations([x for x in COLOURS if x not in (a, b)], 2):
                row = 0
                for x in (a, b):
                    for y in (c, d):
                        i = PAIRS.index(tuple(sorted((x, y))))
                        row ^= (1 << (1 + 15*t + i)) ^ int(x > y)
                forced = reduce_row(row, basis)
                assert forced in (0, 1)
                values.append(forced)
            tight += not any(values)
        assert tight == 6
    print("EX6 rank 54/90; every N fixed; six tight pairs per layer; AB-")


def connected_after(edges, vertices, removed=()):
    keep = set(range(vertices)).difference(removed)
    neighbours = {v: [] for v in keep}
    for _, _, u, v in edges:
        if u in keep and v in keep:
            neighbours[u].append(v)
            neighbours[v].append(u)
    todo = [next(iter(keep))]
    seen = set(todo)
    while todo:
        for v in neighbours[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return len(seen) == len(keep)


def double_covers():
    for missing in (None, (1, 3), (0, 1)):
        rim = [e for e in RIM if e != missing]
        counts = Counter()
        for mask in range(1, 1 << len(rim)):
            matchings = {e: [0, 1] for e in SPOKES if e != missing}
            matchings.update({e: ([1, 0] if mask & (1 << i) else [0, 1])
                              for i, e in enumerate(rim)})
            edges = lifted(2, matchings)
            connected = connected_after(edges, 14)
            t_ok = consistent(tournament_rows(2, edges))
            ab_ok = consistent(full_rows(2, edges)) if missing else None
            if t_ok:
                assert all(connected_after(edges, 14, cut)
                           for cut in combinations(range(14), 2))
            counts[connected, t_ok, ab_ok] += 1
        print("double", missing, "(connected,T,AB)", sorted(counts.items()), flush=True)


def sample():
    rng = Random(20261211)
    total = Counter()
    connected_count = 0
    for n in range(2, 9):
        counts = Counter()
        for deleted in (0, 1, 3, 5, 7, 9):
            for _ in range(10):
                absent = rng.sample(BASE, deleted)
                matchings = {e: (list(range(n)) if e in SPOKES else rng.sample(range(n), n))
                             for e in BASE if e not in absent}
                result = verdict(n, matchings)
                connected_count += connected_after(lifted(n, matchings), 7*n)
                counts[result] += 1
                if result == (False, True):
                    print("IMPLICATION FAILURE", n, matchings, flush=True)
        total.update(counts)
        print("fold", n, sorted(counts.items()), flush=True)
    print("overall (T, AB)", sorted(total.items()))
    print("connected random lifts", connected_count)
    assert sum(total.values()) == 420 and not total[False, True]


if __name__ == "__main__":
    controls()
    print("local census", local_census(), flush=True)
    sample()
    double_covers()
