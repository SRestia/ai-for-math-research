# -*- coding: utf-8 -*-
"""D2 (named subsets of the 600-cell): unions of conjugacy classes of 2I; unions of some of the 25 inscribed 24-cells;
complements of 16-cells / 24-cells; 24-cell colourings up to symmetry."""
import itertools, random, time
from p2_c600 import *
log = open('p2_c600.log', 'a', encoding='utf-8')
def say(*a):
    line = ' '.join(str(x) for x in a); print(line, flush=True); log.write(line + '\n'); log.flush()
G = build_2I(); keys = list(G.keys()); idx = {k: i for i, k in enumerate(keys)}; E = [G[k] for k in keys]; n = 120
mul = [[idx[qkey(qmul(E[i], E[j]))] for j in range(n)] for i in range(n)]
inv = [idx[qkey(qconj(E[i]))] for i in range(n)]
e0 = idx[qkey((ONE, ZERO, ZERO, ZERO))]
C6 = [i for i in range(n) if E[i][0] == HALF]; C4 = [i for i in range(n) if E[i][0] == ZERO]
sqs = set()
for a in C6:
    for b in C6:
        if a < b:
            c = tuple(E[a][t] + E[b][t] - E[e0][t] for t in range(4))
            if qkey(c) in idx and idx[qkey(c)] in C4:
                for x in range(n): sqs.add(tuple(sorted((x, mul[x][a], mul[x][b], mul[x][idx[qkey(c)]]))))
sqs = sorted(sqs); assert len(sqs) == 1800
# conjugacy classes
classes = []; seen = set()
for i in range(n):
    if i in seen: continue
    cl = frozenset(mul[mul[g][i]][inv[g]] for g in range(n)); classes.append(cl); seen |= cl
say('conjugacy classes sizes:', sorted(len(c) for c in classes))
res = []
for k in range(1, len(classes) + 1):
    for comb in itertools.combinations(range(len(classes)), k):
        pts = set().union(*[classes[i] for i in comb])
        un, m = nae_unsat(n, sqs, pts)
        if un: res.append((len(pts), m, tuple(sorted(len(classes[i]) for i in comb))))
res.sort(); say('unions of conjugacy classes that are uncolourable: %d; smallest: %s' % (len(res), res[:5]))
# the 25 24-cells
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
    for j in range(i): subs.add(gen([i, j]))
T24 = [H for H in subs if len(H) == 24]; Q8 = [H for H in subs if len(H) == 8]
blocks = sorted(set(frozenset(mul[x][h] for h in H) for H in T24 for x in range(n)), key=sorted)
c16 = sorted(set(frozenset(mul[x][h] for h in H) for H in Q8 for x in range(n)), key=sorted)
say('24-cells:', len(blocks), ' 16-cells:', len(c16))
random.seed(3); best = None
for trial in range(40):
    order = list(range(25)); random.shuffle(order); keep = list(order)
    for b in order:
        test = [t for t in keep if t != b]
        if test and nae_unsat(n, sqs, set().union(*[blocks[i] for i in test]))[0]: keep = test
    pts = set().union(*[blocks[i] for i in keep])
    if best is None or (len(keep), len(pts)) < best[:2]: best = (len(keep), len(pts), nae_unsat(n, sqs, pts)[1])
say('union of 24-cells (from the 25), greedy-minimal over 40 orders: fewest 24-cells = %d (covering %d points, %d squares inside)' % best)
# restrict the constraint set instead of the point set: squares of only some of the 25 24-cells
insq = [[s for s in sqs if all(v in B for v in s)] for B in blocks]
best = None
for trial in range(40):
    order = list(range(25)); random.shuffle(order); keep = list(order)
    for b in order:
        test = [t for t in keep if t != b]
        if test and nae_unsat(n, [s for i in test for s in insq[i]])[0]: keep = test
    if best is None or len(keep) < best[0]: best = (len(keep), len(set(v for i in keep for s in insq[i] for v in s)), 72 * len(keep))
say('using only the squares of k of the 25 24-cells: fewest k found = %d (%d points, %d squares)' % best)
un, m = nae_unsat(n, sqs, set(range(n)) - set(c16[0])); say('complement of one 16-cell (112 points): squares', m, 'UNSAT' if un else 'SAT')
un, m = nae_unsat(n, sqs, set(range(n)) - set(blocks[0])); say('complement of one 24-cell (96 points, snub 24-cell): squares', m, 'UNSAT' if un else 'SAT')
anti = idx[qkey(tuple(-c for c in E[e0]))]
half = set(i for i in range(n) if (E[i][0].a, E[i][0].b) > (0, 0) or (E[i][0] == ZERO))
say('points with Re >= 0 (%d points):' % len(half), 'UNSAT' if nae_unsat(n, sqs, half)[0] else 'SAT')
