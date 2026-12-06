# -*- coding: utf-8 -*-
"""Independent check (no import from usq.py): the 120 vertices of the unit-radius 600-cell in R^4
admit no 2-colouring without a monochromatic unit square.  Coordinates are (a + b*sqrt5)/4 stored as integer pairs (a,b)."""
import itertools, sys
from pysat.solvers import Solver
def mul(x, y): return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])     # value/16
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def dot(u, v):
    s = (0, 0)
    for a, b in zip(u, v): s = add(s, mul(a, b))
    return s                                                                          # value/16
Z = (0, 0)
V = set()
for i in range(4):
    for s in (4, -4):
        v = [Z] * 4; v[i] = (s, 0); V.add(tuple(v))
for sg in itertools.product((2, -2), repeat=4): V.add(tuple((s, 0) for s in sg))
base = [(1, 1), (2, 0), (-1, 1), (0, 0)]            # phi/2, 1/2, 1/(2phi), 0  (times 4)
def even(p): return sum(1 for i in range(4) for j in range(i) if p[j] > p[i]) % 2 == 0
for p in itertools.permutations(range(4)):
    if not even(p): continue
    for sg in itertools.product((1, -1), repeat=3):
        v = [None] * 4
        for k in range(4):
            s = sg[k] if k < 3 else 1
            v[p[k]] = (base[k][0] * s, base[k][1] * s)
        V.add(tuple(v))
V = sorted(V); n = len(V); idx = {v: i for i, v in enumerate(V)}
assert n == 120 and all(dot(v, v) == (16, 0) for v in V)
diff = lambda p, q: tuple(sub(a, b) for a, b in zip(p, q))
nb = [[j for j in range(n) if j != i and dot(diff(V[i], V[j]), diff(V[i], V[j])) == (16, 0)] for i in range(n)]
squares = set()
for p in range(n):
    for q, r in itertools.combinations(nb[p], 2):
        u = diff(V[q], V[p]); w = diff(V[r], V[p])
        if dot(u, w) != (0, 0): continue
        s = tuple(add(add(a, b), c) for a, b, c in zip(V[p], u, w))
        if s in idx: squares.add(tuple(sorted((p, q, r, idx[s]))))
# cross-check every square by its six exact squared distances {1,1,1,1,2,2}
for sq in squares:
    ds = sorted(dot(diff(V[a], V[b]), diff(V[a], V[b])) for a, b in itertools.combinations(sq, 2))
    assert ds == [(16, 0)] * 4 + [(32, 0)] * 2
print('600-cell: vertices', n, 'unit-distance pairs', sum(map(len, nb)) // 2, 'unit squares', len(squares))
def solve(keep, name):
    s = Solver(name=name)
    for sq in squares:
        if all(v in keep for v in sq):
            s.add_clause([v + 1 for v in sq]); s.add_clause([-v - 1 for v in sq])
    r = s.solve(); s.delete(); return r
for name in ('cadical153', 'glucose4', 'minisat22', 'lingeling'):
    print(' ', name, 'SAT' if solve(set(range(n)), name) else 'UNSAT')
with open('cnf/cell600.cnf', 'w') as f:
    f.write('p cnf %d %d\n' % (n, 2 * len(squares)))
    for sq in sorted(squares):
        f.write(' '.join(str(v + 1) for v in sq) + ' 0\n'); f.write(' '.join(str(-v - 1) for v in sq) + ' 0\n')
with open('cnf/cell600_points.txt', 'w') as f:
    f.write('# vertex i: four coordinates, each (a,b) meaning (a + b*sqrt5)/4\n')
    for i, v in enumerate(V): f.write('%d %s\n' % (i + 1, v))
# greedy vertex minimisation
keep = set(range(n))
for v in range(n):
    if not solve(keep - {v}, 'cadical153'): keep.discard(v)
m = sum(1 for sq in squares if all(v in keep for v in sq))
print('greedy vertex-minimal UNSAT subset: %d points, %d squares; recheck: %s' % (len(keep), m, 'SAT' if solve(keep, 'glucose4') else 'UNSAT'))
open('cnf/cell600_minimal_subset.txt', 'w').write(' '.join(str(v + 1) for v in sorted(keep)) + '\n')
