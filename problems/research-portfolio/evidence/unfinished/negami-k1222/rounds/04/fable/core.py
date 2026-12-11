"""Core tools for round 04 (fable): covers of K_{1,2,2,2}.

Conventions: colours 0..6, apex 0; antipodal pairs (1,2),(3,4),(5,6).
A cover of fold n is a dict perm[(a,b)] (a<b ordinary edge) -> list p with
a_s adjacent to b_{p[s]}; spokes are 0_s - a_s.
"""
from itertools import combinations, permutations
import random

PAIRS = ((1, 2), (3, 4), (5, 6))
RIM = [(a, b) for a, b in combinations(range(1, 7), 2) if (a, b) not in PAIRS]
SPOKES = [(0, a) for a in range(1, 7)]
BASE = SPOKES + RIM
ANTI = {1: 2, 2: 1, 3: 4, 4: 3, 5: 6, 6: 5}


# ---------------------------------------------------------------- full A∪B
def xor_span_add(pivots, row):
    while row > 1:
        pivot = row.bit_length()
        if pivot not in pivots:
            pivots[pivot] = row
            return True
        row ^= pivots[pivot]
    return row == 0


def full_test(perm, n, base=None, use_b=True):
    """Return 'A', 'B' (stage at which 0=1 appears) or 'consistent'."""
    if base is None:
        base = BASE
    k = n
    ident = list(range(n))
    matchings = [ident if e[0] == 0 else perm[e] for e in base]
    order = k * 7
    edges = [(a * k + s, b * k + pm[s])
             for (a, b), pm in zip(base, matchings) for s in range(k)]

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
            for e in range(k * i, k * (i + 1)):
                for f in range(k * j, k * (j + 1)):
                    if not xor_span_add(pivots, row(e, f)):
                        return 'A'
    if not use_b:
        return 'consistent'
    spokes = [i for i, edge in enumerate(base) if edge[0] == 0]
    m = len(spokes)
    for s, t in combinations(range(k), 2):
        arcs = {}
        for u, i in enumerate(spokes):
            for v, j in enumerate(spokes):
                if i == j:
                    continue
                e, f = k * i + s, k * j + t
                arcs[u, m + v] = row(e, f) ^ switch(e, t) ^ switch(f, s)
        potentials = {}
        for root in range(2 * m):
            if root in potentials:
                continue
            potentials[root] = 0
            queue = [root]
            for u in queue:
                for v in range(2 * m):
                    label = arcs.get((min(u, v), max(u, v)))
                    if label is not None and v not in potentials:
                        potentials[v] = potentials[u] ^ label
                        queue.append(v)
        for (u, v), label in arcs.items():
            if not xor_span_add(pivots, potentials[u] ^ label ^ potentials[v]):
                return 'B'
    return 'consistent'


# ---------------------------------------------------------------- T-test
def components(perm, n, A, rim=None):
    """Union-find components of pi^{-1}(K[A]) ; returns comp[(a,s)] -> id."""
    if rim is None:
        rim = RIM
    idx = {(a, s): i for i, (a, s) in enumerate((a, s) for a in A for s in range(n))}
    parent = list(range(len(idx)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    Aset = set(A)
    for (a, b) in rim:
        if a in Aset and b in Aset:
            p = perm[(a, b)]
            for s in range(n):
                x, y = find(idx[a, s]), find(idx[b, p[s]])
                if x != y:
                    parent[x] = y
    return {key: find(i) for key, i in idx.items()}


def trace_basis(perm, n, A, rim=None, spokes=None):
    """Basis of U_A = cycle space of Gamma_A, as bitmasks over spokes
    bit (a-1)*n + t  <->  spoke 0_t a_t.  `spokes` = set of colours a whose
    spokes exist (default all)."""
    comp = components(perm, n, A, rim)
    # bipartite graph: apex t (node ('x',t)) -- comp id ; edge = spoke (a,t)
    adj = {}
    edges = []
    for a in A:
        if spokes is not None and a not in spokes:
            continue
        for t in range(n):
            u, v = ('x', t), ('c', comp[a, t])
            bit = 1 << ((a - 1) * n + t)
            edges.append((u, v, bit))
            adj.setdefault(u, []).append((v, bit))
            adj.setdefault(v, []).append((u, bit))
    # spanning forest with path-masks to root
    pathmask = {}
    tree = set()
    for root in adj:
        if root in pathmask:
            continue
        pathmask[root] = 0
        stack = [root]
        while stack:
            u = stack.pop()
            for v, bit in adj[u]:
                if v not in pathmask:
                    pathmask[v] = pathmask[u] ^ bit
                    tree.add(bit)
                    stack.append(v)
    basis = []
    for u, v, bit in edges:
        if bit not in tree:
            basis.append(pathmask[u] ^ pathmask[v] ^ bit)
    return basis


def var_index(t, x, y):
    """variable g^t(x,y) for x<y; bit position (>=1)."""
    if x > y:
        x, y = y, x
    # pairs (x,y) 1<=x<y<=6 -> 0..14
    k = (x - 1) * 6 - (x - 1) * x // 2 + (y - x - 1)
    return 1 + 15 * t + k


_BIPARTS = None


def bipartitions():
    global _BIPARTS
    if _BIPARTS is None:
        out = []
        cols = range(1, 7)
        for r in (2, 3):
            for A in combinations(cols, r):
                B = tuple(c for c in cols if c not in A)
                if r == 3 and 1 not in A:
                    continue
                out.append((A, B))
        _BIPARTS = out
    return _BIPARTS


def t_rows(perm, n, rim=None, spokes=None, biparts=None):
    """Generate rows (bitmask, bit0 = constant) of the tournament system."""
    if biparts is None:
        biparts = bipartitions()
    for A, B in biparts:
        UA = trace_basis(perm, n, A, rim, spokes)
        if not UA:
            continue
        UB = trace_basis(perm, n, B, rim, spokes)
        if not UB:
            continue
        # per-layer local rows
        def split(mask, cols):
            out = {}
            for a in cols:
                m = (mask >> ((a - 1) * n)) & ((1 << n) - 1)
                t = 0
                while m:
                    if m & 1:
                        out.setdefault(t, []).append(a)
                    m >>= 1
                    t += 1
            return out
        SA = [split(m, A) for m in UA]
        SB = [split(m, B) for m in UB]
        for sa in SA:
            for sb in SB:
                row = 0
                for t, xs in sa.items():
                    ys = sb.get(t)
                    if not ys:
                        continue
                    for x in xs:
                        for y in ys:
                            row ^= 1 << var_index(t, x, y)
                            if x > y:
                                row ^= 1
                if row:
                    yield row


def t_test(perm, n, rim=None, spokes=None, biparts=None):
    """True iff the tournament (torus) system is consistent."""
    pivots = {}
    for row in t_rows(perm, n, rim, spokes, biparts):
        if not xor_span_add(pivots, row):
            return False
    return True


def t_rank(perm, n, **kw):
    pivots = {}
    ok = True
    for row in t_rows(perm, n, **kw):
        if not xor_span_add(pivots, row):
            ok = False
    return ok, len(pivots)


# ---------------------------------------------------------------- helpers
def random_cover(n, rng=random):
    return {e: rng.sample(range(n), n) for e in RIM}


def connected(perm, n, rim=None):
    if rim is None:
        rim = RIM
    seen = {0}
    stack = [0]
    while stack:
        s = stack.pop()
        for e in rim:
            p = perm[e]
            for t in (p[s], p.index(s)):
                if t not in seen:
                    seen.add(t)
                    stack.append(t)
    return len(seen) == n


def two_fold(mask):
    """12-bit mask -> 2-fold cover (bit i set: RIM[i] swaps layers)."""
    return {e: [1, 0] if mask >> i & 1 else [0, 1] for i, e in enumerate(RIM)}


# ---------------------------------------------------------------- E-system
EDGE_BIPARTS = [(A, B) for (A, B) in bipartitions() if len(A) == 2 and ANTI[A[0]] != A[1]]


def e_test(perm, n):
    return t_test(perm, n, biparts=EDGE_BIPARTS)


def defect(perm, n, biparts=None):
    """Greedy count of contradictory rows (0 iff consistent)."""
    pivots = {}
    bad = 0
    for row in t_rows(perm, n, biparts=biparts):
        if not xor_span_add(pivots, row):
            bad += 1
    return bad
