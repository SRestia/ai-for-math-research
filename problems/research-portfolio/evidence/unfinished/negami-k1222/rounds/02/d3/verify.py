"""Checks for the restricted crossing equations. Run with Python -B."""

from collections import Counter, deque
from itertools import combinations, product


PARTS = ((1, 2), (3, 4), (5, 6))
ORDINARY = [e for e in combinations(range(1, 7), 2) if e not in PARTS]
BASE = [(0, a) for a in range(1, 7)] + ORDINARY


def lift(n, matching):
    return [((a, s), (b, matching[a, b][s]))
            for a, b in BASE for s in range(n)]


def allowed(e, f):
    common = {v[0] for v in e} & {v[0] for v in f}
    return not common or (common == {0} and e[0] != f[0])


def crossing(e, f):
    a, b = sorted(e)
    c, d = f
    return (a < c < b) != (a < d < b)


def path(edges, start, end):
    neighbors = {}
    for e in edges:
        a, b = e
        neighbors.setdefault(a, []).append((b, e))
        neighbors.setdefault(b, []).append((a, e))
    previous = {start: None}
    queue = deque([start])
    while queue:
        a = queue.popleft()
        if a == end:
            result = []
            while a != start:
                a, e = previous[a]
                result.append(e)
            return result
        for b, e in neighbors.get(a, []):
            if b not in previous:
                previous[b] = (a, e)
                queue.append(b)
    return None


def cycle_pair(edges, matching, s, ab, cd):
    a, b = sorted(ab)
    if (a, b) not in ORDINARY:
        return None
    orbit = set()
    t = s
    while t not in orbit:
        orbit.add(t)
        t = matching[a, b][t]
    first = [((a, t), (b, matching[a, b][t])) for t in orbit]
    first += [((0, t), (i, t)) for t in orbit for i in (a, b)]
    remaining = [e for e in edges if all(i not in (a, b)
                 and (i != 0 or t not in orbit) for i, t in e)]
    c, d = cd
    second = path(remaining, (c, s), (d, s))
    if second is None:
        return None
    return first, second + [((0, s), (i, s)) for i in (c, d)]


def splits(four):
    a, b, c, d = four
    return [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]


def certificate(edges, matching, s, four):
    pairs = Counter()
    for ab, cd in splits(four):
        cycles = (cycle_pair(edges, matching, s, ab, cd)
                  or cycle_pair(edges, matching, s, cd, ab))
        if cycles is None:
            return None
        for e, f in product(*cycles):
            pairs[tuple(sorted((e, f)))] += 1
    return [pair for pair, count in pairs.items() if count % 2]


def verify_rows(pairs):
    switches = Counter()
    rhs = 0
    for e, f in pairs:
        assert allowed(e, f)
        switches.update((e, v) for v in f)
        switches.update((f, v) for v in e)
        rhs ^= crossing(e, f)
    assert all(v % 2 == 0 for v in switches.values()) and rhs == 1


def particular_solution(edges):
    variables = {}
    basis = {}
    for e, f in combinations(edges, 2):
        if not allowed(e, f):
            continue
        row = int(crossing(e, f))
        for edge, partner in ((e, f), (f, e)):
            for v in partner:
                row ^= 1 << variables.setdefault((edge, v), len(variables) + 1)
        while row > 1 and row.bit_length() in basis:
            row ^= basis[row.bit_length()]
        assert row != 1, "expected a compatible deleted graph"
        if row:
            basis[row.bit_length()] = row
    bits = 1
    for length, row in sorted(basis.items()):
        if (row & bits).bit_count() % 2:
            bits |= 1 << (length - 1)
    return {key for key, bit in variables.items() if bits >> bit & 1}


def fingerprint(edges, solution, ab, z):
    skeleton = [e for e in edges if all(a not in ab for a, s in e)]
    neighbors = {}
    values = {}
    for e in skeleton:
        u, v = sorted(e)
        values[e] = (u < z < v) ^ ((e, z) in solution)
        neighbors.setdefault(u, []).append((v, e))
        neighbors.setdefault(v, []).append((u, e))
    potential = {}
    for root in neighbors:
        if root in potential:
            continue
        potential[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v, e in neighbors[u]:
                if v not in potential:
                    potential[v] = potential[u] ^ values[e]
                    queue.append(v)
    return tuple(values[e] ^ potential[e[0]] ^ potential[e[1]] for e in skeleton)


def check_completion():
    swapped = {(1, 4), (1, 6), (2, 3), (2, 5), (2, 6), (4, 5)}
    matching = {e: [1, 0] if e in swapped else [0, 1] for e in BASE}
    edges = [e for e in lift(2, matching) if (e[0][0], e[1][0]) != (1, 3)]
    solution = particular_solution(edges)
    for ab, expected in [((1, 3), False), ((1, 4), True)]:
        a, b = ab
        left, right = ([fingerprint(edges, solution, ab, (i, s)) for s in range(2)]
                       for i in ab)
        assert (Counter(left) == Counter(right)) == expected
        if expected:
            assert all(left[s] == right[matching[ab][s]] for s in range(2))
        print(f"K-13, edge {a}{b}: equal signature multisets = {expected}")


def patch_obstruction(k, offsets, *, only_a=False):
    # Octahedron copies are indexed by t = s - offset[a].
    # Keep all vertices whose apex-star layer lies in range(k).
    edges = [((a, s), (b, s + (offsets[b] - offsets[a] if a else 0)))
             for a, b in BASE for s in range(k)
             if not a or 0 <= s + offsets[b] - offsets[a] < k]
    basis = {}
    row_pairs = []
    width = 7 * k
    for (i, e), (j, f) in combinations(enumerate(edges), 2):
        if not allowed(e, f):
            continue
        if only_a and {v[0] for v in e} & {v[0] for v in f}:
            continue
        used = 1 << len(row_pairs)
        row_pairs.append((e, f))
        row = int(crossing(e, f))
        for ei, partner in ((i, f), (j, e)):
            for a, s in partner:
                row ^= 1 << (1 + ei * width + a * k + s)
        while row > 1:
            pivot = row.bit_length()
            if pivot not in basis:
                basis[pivot] = (row, used)
                break
            old_row, old_used = basis[pivot]
            row ^= old_row
            used ^= old_used
        if row == 1:
            rows = [pair for i, pair in enumerate(row_pairs) if used >> i & 1]
            verify_rows(rows)
            return rows
    return None


def main():
    check_completion()
    n = 18
    identity = list(range(n))
    shift = identity[1:] + [0]
    matching = {e: identity if e[0] == 0 else shift for e in BASE}
    matching[1, 5] = [1, 0] + identity[2:]
    edges = lift(n, matching)
    rows = certificate(edges, matching, 0, (5, 1, 2, 3))
    assert rows
    verify_rows(rows)
    print(f"S_{n} example: {len(rows)} rows, zero boundary, odd RHS")

    n = 16
    offsets = (0, 0, 2, 1, 3, 4, 5)
    matching = {e: [(s + (offsets[e[1]] - offsets[e[0]] if e[0] else 0))
                    % n for s in range(n)] for e in BASE}
    edges = lift(n, matching)
    assert all(certificate(edges, matching, 0, four) is None
               for four in combinations(range(1, 7), 4))
    print("C_16 offset example: no triangle certificate at layer 0")
    for k in range(1, 13):
        rows = patch_obstruction(k, offsets)
        if rows:
            print(f"Offset example: {len(rows)} verified odd-certificate rows in {k} layers")
            rows_a = patch_obstruction(k, offsets, only_a=True)
            assert rows_a
            print(f"Same patch, only A: {len(rows_a)} verified rows")
            break
    else:
        print("Offset example: no patch obstruction through 12 layers")


if __name__ == "__main__":
    main()
