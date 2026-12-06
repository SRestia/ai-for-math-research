# -*- coding: utf-8 -*-
"""D: structure of the 600-cell certificate.  Vertices = binary icosahedral group 2I (unit quaternions),
exact arithmetic in Z[phi] (coordinates (a + b*sqrt5)/4 stored as integer pairs).
Independent of usq.py / verify600.py."""
import itertools, sys, random, time
from fractions import Fraction as F
from pysat.solvers import Solver

# numbers a + b*sqrt5 with rational a, b
class Z5:
    __slots__ = ('a', 'b')
    def __init__(s, a=0, b=0): s.a = F(a); s.b = F(b)
    def __add__(s, o): return Z5(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Z5(s.a - o.a, s.b - o.b)
    def __neg__(s): return Z5(-s.a, -s.b)
    def __mul__(s, o): return Z5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)
    def key(s): return (s.a, s.b)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
ZERO = Z5(); ONE = Z5(1); HALF = Z5(F(1, 2))
PHI = Z5(F(1, 2), F(1, 2)); IPHI = Z5(F(-1, 2), F(1, 2))      # phi, 1/phi

def qmul(x, y):
    a1, b1, c1, d1 = x; a2, b2, c2, d2 = y
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
def qconj(x): return (x[0], -x[1], -x[2], -x[3])
def qkey(x): return tuple(c.key() for c in x)
def dot(x, y):
    s = ZERO
    for a, b in zip(x, y): s = s + a * b
    return s

def build_2I():
    gens = [(ZERO, ONE, ZERO, ZERO), (HALF, HALF, HALF, HALF),
            (PHI * HALF, IPHI * HALF, HALF, ZERO)]                 # i, (1+i+j+k)/2, (phi + i/phi + j)/2
    G = {qkey((ONE, ZERO, ZERO, ZERO)): (ONE, ZERO, ZERO, ZERO)}
    frontier = list(G.values())
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = qmul(x, g); k = qkey(y)
                if k not in G: G[k] = y; new.append(y)
        frontier = new
    return G

def nae_unsat(nv, squares, pts=None, solver='cadical153'):
    """True iff the squares inside the vertex set pts cannot be 2-coloured."""
    cl = []
    S = set(pts) if pts is not None else None
    for sq in squares:
        if S is None or all(v in S for v in sq):
            cl.append([v + 1 for v in sq]); cl.append([-v - 1 for v in sq])
    if not cl: return False, 0
    s = Solver(name=solver, bootstrap_with=cl); r = s.solve(); s.delete()
    return (not r), len(cl) // 2

if __name__ == '__main__':
    log = open('p2_c600.log', 'a', encoding='utf-8')
    def say(*a):
        line = ' '.join(str(x) for x in a); print(line, flush=True); log.write(line + '\n'); log.flush()
    G = build_2I(); keys = list(G.keys()); idx = {k: i for i, k in enumerate(keys)}; E = [G[k] for k in keys]
    n = len(E); assert n == 120
    assert all(dot(x, x) == ONE for x in E)
    mul = [[idx[qkey(qmul(E[i], E[j]))] for j in range(n)] for i in range(n)]
    inv = [idx[qkey(qconj(E[i]))] for i in range(n)]
    e0 = idx[qkey((ONE, ZERO, ZERO, ZERO))]
    # classes by real part
    re = {}
    for i in range(n): re.setdefault(E[i][0].key(), []).append(i)
    say('2I: 120 elements; real parts -> counts:', {('%s+%s*sqrt5' % k): len(v) for k, v in sorted(re.items())})
    C6 = [i for i in range(n) if E[i][0] == HALF]          # Re = 1/2  <=> order 6  <=> distance 1 from identity
    C4 = [i for i in range(n) if E[i][0] == ZERO]          # Re = 0    <=> order 4  <=> distance sqrt2
    say('order-6 class (Re=1/2):', len(C6), ' order-4 class (Re=0):', len(C4))
    # unit squares {x, xa, xb, xc}: a,b in C6, c in C4, a + b = 1 + c
    sqs = set(); local = []
    for a in C6:
        for b in C6:
            if a < b:
                c = tuple(E[a][t] + E[b][t] - E[e0][t] for t in range(4))
                if qkey(c) in idx and idx[qkey(c)] in C4:
                    local.append((a, b, idx[qkey(c)]))
    for x in range(n):
        for a, b, c in local:
            sqs.add(frozenset((x, mul[x][a], mul[x][b], mul[x][c])))
    sqs = [tuple(sorted(s)) for s in sqs]
    say('local pairs (a,b) at identity:', len(local), ' squares:', len(sqs))
    # brute-force cross-check: all 4-sets with pairwise distances {1,1,1,1,sqrt2,sqrt2}
    ip = [[dot(E[i], E[j]) for j in range(n)] for i in range(n)]
    adj = [[j for j in range(n) if ip[i][j] == HALF] for i in range(n)]
    brute = set()
    for i in range(n):
        for j in adj[i]:
            for k in adj[i]:
                if j < k and ip[j][k] == ZERO:
                    for l in adj[j]:
                        if l != i and ip[l][k] == HALF and ip[l][i] == ZERO:
                            # planar: x_i + x_l = x_j + x_k
                            if all((E[i][t] + E[l][t]) == (E[j][t] + E[k][t]) for t in range(4)):
                                brute.add(tuple(sorted((i, j, k, l))))
    say('brute-force unit squares:', len(brute), ' equal to group description:', brute == set(sqs))
    un, m = nae_unsat(n, sqs); say('all 120 points: squares', m, 'UNSAT' if un else 'SAT')
    # subgroups
    def gen(S):
        H = {e0}; fr = [e0]
        while fr:
            new = []
            for x in fr:
                for g in S:
                    y = mul[x][g]
                    if y not in H: H.add(y); new.append(y)
            fr = new
        return frozenset(H)
    subs = set()
    for i in range(n):
        subs.add(gen([i]))
        for j in range(i):
            subs.add(gen([i, j]))
    byord = {}
    for H in subs: byord.setdefault(len(H), []).append(H)
    say('subgroup orders -> number of subgroups:', {k: len(v) for k, v in sorted(byord.items())})
    T24 = byord[24]
    blocks = set()
    for H in T24:
        for x in range(n): blocks.add(frozenset(mul[x][h] for h in H))
    blocks = list(blocks)
    inblock = [sum(1 for B in blocks if all(v in B for v in s)) for s in sqs]
    say('24-cells (left cosets of the 5 subgroups 2T):', len(blocks), '; each square lies in exactly', set(inblock), 'of them; squares per 24-cell:',
        set(sum(1 for s in sqs if all(v in B for v in s)) for B in blocks))
    un, m = nae_unsat(n, sqs, blocks[0]); say('one 24-cell alone: squares', m, 'UNSAT' if un else 'SAT')
    # D2: remove cosets of one fixed 2T (5 disjoint 24-cells)
    H = T24[0]; cos = list(set(frozenset(mul[x][h] for h in H) for x in range(n)))
    for k in range(1, 5):
        res = []
        for keep in itertools.combinations(range(5), k):
            pts = set().union(*[cos[i] for i in keep]); un, m = nae_unsat(n, sqs, pts); res.append((len(pts), m, 'UNSAT' if un else 'SAT'))
        say('union of %d of the 5 disjoint 24-cells (left cosets of one 2T): %s' % (k, sorted(set(res))))
    cosr = list(set(frozenset(mul[h][x] for h in H) for x in range(n)))
    # unions of cosets of every subgroup type: smallest uncolourable union (greedy removal, several random orders)
    random.seed(1)
    for order in sorted(byord):
        if order in (1, 120): continue
        best = None
        for H in byord[order][:6]:
            for side in ('left', 'right'):
                cs = list(set(frozenset((mul[x][h] if side == 'left' else mul[h][x]) for h in H) for x in range(n)))
                for trial in range(6):
                    cur = list(range(len(cs))); random.shuffle(cur); keep = list(cur)
                    for c in cur:
                        test = [t for t in keep if t != c]
                        pts = set().union(*[cs[i] for i in test]) if test else set()
                        if nae_unsat(n, sqs, pts)[0]: keep = test
                    pts = set().union(*[cs[i] for i in keep]); m = nae_unsat(n, sqs, pts)[1]
                    if best is None or len(pts) < best[0]: best = (len(pts), len(keep), side, m, sorted(pts))
        say('cosets of a subgroup of order %d: smallest uncolourable union found = %d cosets, %d points, %d squares (%s cosets)' % (order, best[1], best[0], best[3], best[2]))
        if order in (2,): bestpm = best
    # point-minimal subsets: randomised greedy deletion
    best = None; t0 = time.time(); trials = 0
    while time.time() - t0 < 150:
        trials += 1
        order = list(range(n)); random.shuffle(order); keep = set(range(n))
        for v in order:
            if nae_unsat(n, sqs, keep - {v})[0]: keep.discard(v)
        if best is None or len(keep) < len(best): best = set(keep)
    m = nae_unsat(n, sqs, best)[1]
    say('point-minimal uncolourable subsets, %d random greedy runs: smallest has %d points, %d squares' % (trials, len(best), m))
    open('cnf/p2_cell600_small_subset.txt', 'w').write('\n'.join(' '.join('(%s+%s*sqrt5)' % c.key() for c in E[v]) for v in sorted(best)) + '\n')
    import pickle; pickle.dump(dict(E=[[c.key() for c in x] for x in E], sqs=sqs, blocks=[sorted(b) for b in blocks], mul=mul, best=sorted(best)), open('p2_c600.pkl', 'wb'))
