"""Reproduce the parity checks with the Python standard library. Run with -B."""
from collections import Counter
from itertools import combinations, permutations, product


SPOKES = [(0, a) for a in range(1, 7)]
RIM = [(a, b) for a, b in combinations(range(1, 7), 2)
       if (a - 1) // 2 != (b - 1) // 2]
BASE = SPOKES + RIM


def xor_span_add(pivots, row):
    """The constant column is bit zero. Return False on the row 0=1."""
    while row > 1:
        pivot = row.bit_length()
        if pivot not in pivots:
            pivots[pivot] = row
            return True
        row ^= pivots[pivot]
    return row == 0


def test_lift(base, matchings, k):
    """A first; eliminate the apex switches from B using a spanning tree."""
    order = k * (1 + max(max(edge) for edge in base))
    edges = [(a*k+s, b*k+perm[s])
             for (a, b), perm in zip(base, matchings) for s in range(k)]

    def switch(e, v):
        return 1 << (1 + order * e + v)

    def row(e, f):
        a, b = edges[e]
        c, d = edges[f]
        return (int((a < c < b) != (a < d < b)) ^ switch(e, c) ^
                switch(e, d) ^ switch(f, a) ^ switch(f, b))

    pivots = {}
    for i, j in combinations(range(len(base)), 2):
        if set(base[i]).isdisjoint(base[j]):
            for e in range(k*i, k*(i+1)):
                for f in range(k*j, k*(j+1)):
                    if not xor_span_add(pivots, row(e, f)):
                        return 'A'
    spokes = [i for i, edge in enumerate(base) if edge[0] == 0]
    n = len(spokes)
    for s, t in combinations(range(k), 2):
        # The edge labels of the crown graph omit all twelve apex switches.
        arcs = {}
        for u, i in enumerate(spokes):
            for v, j in enumerate(spokes):
                if i == j:
                    continue
                e, f = k*i+s, k*j+t
                arcs[u, n+v] = row(e, f) ^ switch(e, t) ^ switch(f, s)
        potentials = {0: 0}
        queue = [0]
        for u in queue:
            for v in range(2*n):
                label = arcs.get((min(u, v), max(u, v)))
                if label is not None and v not in potentials:
                    potentials[v] = potentials[u] ^ label
                    queue.append(v)
        assert len(potentials) == 2*n
        for (u, v), label in arcs.items():
            if not xor_span_add(pivots, potentials[u] ^ label ^ potentials[v]):
                return 'B'
    return 'consistent'


def elementary(masks):
    k = 1 << len(masks)
    shifts = [0]*6 + [sum(((m >> i) & 1) << bit for bit, m in enumerate(masks))
                      for i in range(len(RIM))]
    return [tuple(s ^ shift for s in range(k)) for shift in shifts]


def color_permutations():
    for parts in permutations(range(3)):
        for flips in product(range(2), repeat=3):
            rename = [0] + [1 + 2*parts[i] + (j ^ flips[i])
                            for i in range(3) for j in range(2)]
            yield rename


def rim_automorphisms():
    for rename in color_permutations():
        yield [RIM.index(tuple(sorted((rename[a], rename[b])))) for a, b in RIM]


def cyclic_four():
    """Six low and six high voltage digits give small permutation lookup tables."""
    tables = []
    for rename in color_permutations():
        targets = [RIM.index(tuple(sorted((rename[a], rename[b])))) for a, b in RIM]
        signs = [1 if rename[a] < rename[b] else -1 for a, b in RIM]
        for generator in (1, -1):
            halves = []
            for offset in (0, 6):
                digit = [[((z*generator*signs[i]) % 4) << (2*targets[i])
                          for z in range(4)] for i in range(offset, offset+6)]
                halves.append([sum(digit[j][(w >> (2*j)) & 3] for j in range(6))
                               for w in range(4096)])
            tables.append(halves)
    odd_digits = 0x555555
    seen = bytearray(1 << 24)
    by_orbit, by_word = Counter(), Counter()
    for w in range(1 << 24):
        if not (w & odd_digits) or seen[w]:
            continue
        lo, hi = w & 4095, w >> 12
        orbit = {low[lo] | high[hi] for low, high in tables}
        for image in orbit:
            seen[image] = 1
        shifts = [0]*6 + [(w >> (2*i)) & 3 for i in range(12)]
        perms = [tuple((s+z) % 4 for s in range(4)) for z in shifts]
        stage = test_lift(BASE, perms, 4)
        by_orbit[stage] += 1
        by_word[stage] += len(orbit)
        if stage == 'consistent':
            print('consistent cyclic shifts:', shifts, flush=True)
    assert sum(by_word.values()) == 4**12 - 2**12
    print('ALL cyclic four orbits:', dict(by_orbit), 'normalized words:', dict(by_word))


def near_example():
    missing = {(1, 3), (1, 4), (3, 5)}
    twisted = {(2, 5), (2, 6), (4, 5), (4, 6)}
    base = [e for e in BASE if e not in missing]
    perms = [(1, 0) if e in twisted else (0, 1) for e in base]
    edges = [(2*a+s, 2*b+p[s]) for (a, b), p in zip(base, perms) for s in range(2)]
    branches = [[(4, 11), (4, 6, 12), (4, 13)],
                [(8, 11), (8, 0, 12), (8, 13)],
                [(9, 1, 11), (9, 12), (9, 10, 5, 7, 13)]]
    interiors = []
    for a, paths in zip((4, 8, 9), branches):
        for b, path in zip((11, 12, 13), paths):
            assert (path[0], path[-1]) == (a, b)
            assert all(tuple(sorted(e)) in edges for e in zip(path, path[1:]))
            interiors.extend(path[1:-1])
    assert len(set(interiors)) == len(interiors)
    assert set(interiors).isdisjoint({4, 8, 9, 11, 12, 13})
    pivots, rows = {}, []
    for e, f in combinations(range(len(edges)), 2):
        a, b = edges[e]
        c, d = edges[f]
        if len({a, b, c, d}) != 4:
            continue
        common = set(base[e//2]) & set(base[f//2])
        if common and common != {0}:
            continue
        row = int((a < c < b) != (a < d < b))
        for edge, vertex in [(e, c), (e, d), (f, a), (f, b)]:
            row ^= 1 << (1 + 14*edge + vertex)
        assert xor_span_add(pivots, row)
        rows.append(row)
    solution = 1
    for bit, row in sorted(pivots.items()):
        if (solution & row).bit_count() % 2:
            solution |= 1 << (bit-1)
    assert all((solution & row).bit_count() % 2 == 0 for row in rows)
    print('near example: rows, rank, masks:', len(rows), len(pivots),
          ' '.join(format((solution >> (1+14*e)) & 16383, 'x') for e in range(len(edges))))
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / '01' / 'q2'))
    import crossing
    for number in (1, 2):
        visited = set()
        counts = Counter()
        for deleted in combinations(range(12), number):
            if deleted in visited:
                continue
            visited.update(tuple(sorted(f[i] for i in deleted)) for f in rim_automorphisms())
            remaining = SPOKES + [e for i, e in enumerate(RIM) if i not in deleted]
            for word in range(1, 1 << (12 - number)):
                p = [(0, 1)]*6 + [(1, 0) if word >> i & 1 else (0, 1)
                                  for i in range(12-number)]
                counts[crossing.level(remaining, p, 2)] += 1
        assert counts[2] + counts[3] == 0
        print('one representative per deletion orbit, deleted', number, 'levels:', dict(counts))


def high_rank():
    """Necessary local kernel conditions on rooted subdivisions of K3,3."""
    edges = [(i, j) for i in range(3) for j in range(3, 6)]
    bases = {frozenset({0}): ()}
    for char in range(1, 16):
        for space, basis in list(bases.items()):
            if char not in space:
                bases.setdefault(space | frozenset(x ^ char for x in space), basis + (char,))
    allowed = []
    for space, basis in bases.items():
        k = len(space)
        z = [sum(((w >> i) & 1) << b for b, w in enumerate(basis)) for i in range(4)]
        perms = [tuple(s ^ g for s in range(k)) for g in (0, 0, 0, 0, z[0], z[1], 0, z[2], z[3])]
        if test_lift(edges, perms, k) == 'consistent':
            allowed.append({x for x in range(1, 16)
                            if all((x & w).bit_count() % 2 == 0 for w in basis)})
    minimal = [t for t in allowed if not any(u < t for u in allowed)]
    assert len(bases) == 67 and len(allowed) == 42 and all(len(t) == 1 for t in minimal)
    good_lines = sorted(set.union(*minimal))
    print('possible local kernels:', len(allowed), 'minimal lines:', good_lines)
    vertices = set(range(7))
    edge_bit = dict.fromkeys(SPOKES, 0)
    edge_bit.update({e: 1 << i for i, e in enumerate(RIM)})
    spaces = set()
    local_maps = set()
    for left_tail in combinations(range(1, 7), 2):
        left = (0,) + left_tail
        for right in combinations(sorted(vertices - set(left)), 3):
            mid, = vertices - set(left) - set(right)
            for via in [None, *product(range(3), repeat=2)]:
                paths = []
                for i, j in product(range(3), repeat=2):
                    a, b = left[i], right[j]
                    path = (a, mid, b) if (i, j) == via else (a, b)
                    bits = [edge_bit.get(tuple(sorted(e))) for e in zip(path, path[1:])]
                    if None in bits:
                        break
                    paths.append(sum(bits))
                if len(paths) < 9:
                    continue
                rectangles = []
                for i, j in product((1, 2), repeat=2):
                    rectangles.append(paths[0] ^ paths[3*i] ^ paths[j] ^ paths[3*i+j])
                vectors = [0]
                for rect in rectangles:
                    vectors += [x ^ rect for x in vectors]
                assert len(set(vectors)) == 16
                spaces.add(tuple(sorted(vectors[i] for i in good_lines)))
                local_maps.add(tuple(vectors))
    spaces = sorted(spaces)
    def hitting_space(span, dimension):
        missed = next((space for space in spaces if span.isdisjoint(space)), None)
        if missed is None:
            return sorted(span)
        if len(span) == 1 << dimension:
            return None
        for z in missed:
            result = hitting_space(span | {x ^ z for x in span}, dimension)
            if result is not None:
                return result
        return None

    print('rooted topological K3,3 necessary sets:', len(spaces))
    for dimension in range(1, 9):
        h = hitting_space({0}, dimension)
        print('kernel dimension at most', dimension, 'hitting subspace:', h, flush=True)
        if h is not None:
            break

    allowed_masks = {sum(1 << i for i in t) for t in allowed}
    exact_six = set()
    def sieve_six(span):
        missed = next((space for space in spaces if span.isdisjoint(space)), None)
        if missed is None:
            if all(sum(1 << i for i in range(1, 16) if v[i] in span) in allowed_masks
                   for v in local_maps):
                exact_six.add(frozenset(span))
        elif len(span) < 64:
            for z in missed:
                sieve_six(span | {x ^ z for x in span})
    sieve_six({0})
    print('rank six kernels passing all rooted K3,3 tests:', len(exact_six))
    # Use short rooted K5 subdivisions to test the surviving kernels.
    k5 = list(combinations(range(5), 2))
    k5_maps = set()
    for outer in combinations(range(1, 7), 4):
        branch = (0,) + outer
        centers = vertices - set(branch)
        missing = [(a, b) for a, b in k5 if (branch[a], branch[b]) not in edge_bit]
        for middle in permutations(centers, len(missing)):
            via = dict(zip(missing, middle))
            bits = {}
            for a, b in k5:
                u, v = branch[a], branch[b]
                if (a, b) in via:
                    m = via[a, b]
                    p, q = tuple(sorted((u, m))), tuple(sorted((m, v)))
                    if p not in edge_bit or q not in edge_bit:
                        break
                    bits[a, b] = edge_bit[p] ^ edge_bit[q]
                else:
                    bits[a, b] = edge_bit[u, v]
            if len(bits) == 10:
                vectors = [0]
                for a, b in k5[4:]:
                    delta = bits[0, a] ^ bits[a, b] ^ bits[0, b]
                    vectors += [x ^ delta for x in vectors]
                assert len(set(vectors)) == 64
                k5_maps.add(tuple(vectors))

    def quotient_shifts(local):
        reps = [0]
        cosets = dict.fromkeys(local, 0)
        for i in range(6):
            if (1 << i) not in cosets:
                reps += [x ^ (1 << i) for x in reps]
                cosets = {x ^ z: index for index, x in enumerate(reps) for z in local}
        assert len(cosets) == 64 and len(reps)*len(local) == 64
        return len(reps), [0]*4 + [cosets[1 << i] for i in range(6)]

    cache = {}
    survivors = 0
    for span in exact_six:
        kernels = {frozenset(i for i, x in enumerate(v) if x in span) for v in k5_maps}
        detected = False
        for local in sorted(kernels, key=lambda s: (-len(s), sorted(s))):
            if len(local) < 4:  # Restrict these short tests to degree at most sixteen.
                break
            if local not in cache:
                k, z = quotient_shifts(local)
                perms = [tuple(s ^ d for s in range(k)) for d in z]
                cache[local] = test_lift(k5, perms, k)
            if cache[local] != 'consistent':
                detected = True
                break
        survivors += not detected
    print('short K5 maps:', len(k5_maps), 'rank six kernels surviving:', survivors)


def experiment():
    # Use the original code only as an independent control.
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / '01' / 'q2'))
    import crossing
    assert BASE == crossing.K
    base, matchings, _, _ = crossing.icosahedron()
    print('icosahedron:', test_lift(base, matchings, 2))
    hard = set()
    counts = Counter()
    for m in range(1, 4096):
        stage = test_lift(BASE, elementary((m,)), 2)
        counts[stage] += 1
        if stage == 'B':
            hard.add(m)
    print('all connected double covers:', dict(counts))
    assert counts == {'A': 3507, 'B': 588}

    # A Klein-four lift up to change of deck basis gives three quotient masks.
    triples = {(a, b, a ^ b) for a in hard for b in hard if a < b < (a ^ b)
               and (a ^ b) in hard}
    transforms = [{m: sum(1 << perm[i] for i in range(12) if m >> i & 1)
                   for m in hard} for perm in rim_automorphisms()]
    print('three hard quotients, subspaces:', len(triples))
    by_orbit, by_triple, first = Counter(), Counter(), {}
    for triple in sorted(triples):
        if triple not in triples:
            continue
        orbit = {tuple(sorted(f[m] for m in triple)) for f in transforms}
        assert orbit <= triples
        triples -= orbit
        perms = elementary(triple[:2])
        stage = test_lift(BASE, perms, 4)
        raw = crossing.level(BASE, perms, 4)
        assert stage == ('A' if raw == 0 else 'B' if raw == 1 else 'consistent')
        by_orbit[stage] += 1
        by_triple[stage] += len(orbit)
        first.setdefault(stage, triple)
    print('orbits:', dict(by_orbit), 'subspaces:', dict(by_triple), 'first:', first)

    # All connected regular fourfolds with deck group (Z/2)^2.
    transforms = [[sum(1 << perm[i] for i in range(12) if m >> i & 1)
                   for m in range(4096)] for perm in rim_automorphisms()]
    seen = bytearray(1 << 24)
    by_orbit, by_triple = Counter(), Counter()
    for a in range(1, 4096):
        for b in range(a + 1, 4096):
            c = a ^ b
            if c <= b or seen[(a << 12) | b]:
                continue
            orbit = set()
            for f in transforms:
                x, y, _ = sorted((f[a], f[b], f[c]))
                orbit.add((x << 12) | y)
            for i in orbit:
                seen[i] = 1
            stage = test_lift(BASE, elementary((a, b)), 4)
            by_orbit[stage] += 1
            by_triple[stage] += len(orbit)
            if stage == 'consistent':
                print('consistent masks:', a, b, c, flush=True)
    assert sum(by_triple.values()) == 4095 * 4094 // 6
    print('ALL Klein four orbits:', dict(by_orbit), 'subspaces:', dict(by_triple))


if __name__ == '__main__':
    import sys
    if '--cyclic-four' in sys.argv:
        cyclic_four()
    elif '--near' in sys.argv:
        near_example()
    elif '--high-rank' in sys.argv:
        high_rank()
    else:
        experiment()
