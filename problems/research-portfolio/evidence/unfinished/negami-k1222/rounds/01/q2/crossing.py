"""Crossing parity over GF(2) in normalized graph lifts. No external solver."""
import itertools
import random
from collections import Counter

K = [(0, i) for i in range(1, 7)] + [
    (i, j) for i, j in itertools.combinations(range(1, 7), 2)
    if (i - 1) // 2 != (j - 1) // 2
]


def lift(edges, perms, k):
    return [(u*k + s, v*k + p[s]) for (u, v), p in zip(edges, perms)
            for s in range(k)]


def icosahedron():
    # Poles 0,11. Upper and lower pentagons T_i=1+i and B_i=6+i.
    edges = set()
    for i in range(5):
        t, b = 1+i, 6+i
        for e in [(0,t), (11,b), (t,1+(i+1)%5), (b,6+(i+1)%5),
                  (t,b), (t,6+(i-1)%5)]:
            edges.add(tuple(sorted(e)))
    fibers = [(0,11)] + [(1+i,6+(i+2)%5) for i in range(5)]
    base = list(itertools.combinations(range(6),2))
    p = []
    for a,b in base:
        matching = [tuple(sorted((v,w))) in edges for v in fibers[a] for w in fibers[b]]
        assert matching in ([True,False,False,True], [False,True,True,False])
        p.append((0,1) if matching[0] else (1,0))
    cycle = [0,1,6,10,11,9,8,7,2,3,4,5]
    assert all(tuple(sorted((v,cycle[i-1]))) in edges for i,v in enumerate(cycle))
    colors = [next(i for i,f in enumerate(fibers) if v in f) for v in range(12)]
    return base, p, cycle, colors


def level(edges, perms, k):
    """First inconsistent prefix, or 4 if all four prefixes are consistent.
    0 independent base edges, 1 add apex contacts, 2 other distinct
    incident base edges, 3 coincident base edges. Always independent upstairs.
    """
    lifted = lift(edges, perms, k)
    n = (1 + max(max(e) for e in edges)) * k
    pivots = {}
    groups = [[] for _ in range(4)]
    for j, (a, b) in enumerate(lifted):
        for i, (c, d) in enumerate(lifted[:j]):
            if a == c or a == d or b == c or b == d:
                continue
            if i//k == j//k:
                t = 3
            else:
                common = set(edges[i//k]).intersection(edges[j//k])
                t = (1 if 0 in common else 2) if common else 0
            cross = int((a < c < b) != (a < d < b))
            # Bit zero carries the right hand side. Each switch moves
            # an edge across a vertex in the reference convex drawing.
            row = cross | (1 << (1+i*n+a)) | (1 << (1+i*n+b))
            row |= (1 << (1+j*n+c)) | (1 << (1+j*n+d))
            groups[t].append(row)
    for t, rows in enumerate(groups):
        for row in rows:
            while row > 1:
                bit = row.bit_length()
                if bit not in pivots:
                    pivots[bit] = row
                    break
                row ^= pivots[bit]
            if row == 1:
                return t
    return 4


def test():
    ident = (0, 1)
    swap = (1, 0)
    # K4 planar, K5 nonplanar. Canonical double cover of K4 is the cube.
    for n in (4, 5):
        base = list(itertools.combinations(range(n), 2))
        print(f"K{n} identity:", level(base, [(0,)]*len(base), 1))
    base = list(itertools.combinations(range(4), 2))
    print("cube over K4:", level(base, [swap]*len(base), 2))
    base, p, _, _ = icosahedron()
    print("icosahedron over K6:", level(base, p, 2))
    hist = Counter()
    first = {}
    for mask in range(1, 1 << 12):
        p = [ident]*6 + [swap if mask >> i & 1 else ident for i in range(12)]
        t = level(K, p, 2)
        hist[t] += 1
        first.setdefault(t, mask)
    print("K connected double lifts:", sorted(hist.items()), "first masks:", first)


def sample_larger():
    rng = random.Random(1222)
    for k, count in [(4, 64), (6, 32), (14, 4)]:
        hist = Counter()
        for trial in range(count):
            p = [tuple(range(k)) for _ in K]
            p[6] = tuple((s+1) % k for s in range(k))
            for i in range(7, len(K)):
                if trial == 0:
                    d = (87 >> (i-6)) & 1
                    p[i] = tuple((s+d) % k for s in range(k))
                else:
                    p[i] = rng.sample(range(k), k)
            hist[level(K, p, k)] += 1
        print(f"K connected {k}-lifts:", sorted(hist.items()))


def torus_perms(a, b, h):
    # u=(7,0), v=(-3,1) span the period lattice of i+3j mod 7.
    # Quotient by <a*u, h*u+b*v>. The representative for color c is (c,0).
    steps = {1:(1,0), 2:(-1,1), 3:(0,1), 4:(0,-1), 5:(1,-1), 6:(-1,0)}
    perms = []
    for c, d in K:
        dx, dy = steps[(d-c)%7]
        du, rem = divmod(c+dx-d+3*dy, 7)
        assert rem == 0
        p = []
        for s in range(a*b):
            x, y = s%a, s//a
            carry, ny = divmod(y+dy,b)
            p.append((x+du-h*carry)%a + a*ny)
        assert len(set(p)) == a*b
        perms.append(p)
    return perms


def test_tori():
    for k in (2,4,6,14):
        hist = Counter(level(K, torus_perms(a,k//a,h),k)
                       for a in range(1,k+1) if k%a == 0 for h in range(a))
        print(f"period sublattices, index {k}:", sorted(hist.items()))


if __name__ == "__main__":
    test()
    sample_larger()
    test_tori()
