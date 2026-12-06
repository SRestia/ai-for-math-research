# -*- coding: utf-8 -*-
"""D2: the 72-point subset (elements of 2I with real part in {+-1, +-1/2, 0} = union of the five 24-cells through the
identity) and point-minimal uncolourable subsets inside it (randomised greedy deletion)."""
import random, time, itertools
from p2_c600 import *
log = open('p2_c600.log', 'a', encoding='utf-8')
def say(*a):
    line = ' '.join(str(x) for x in a); print(line, flush=True); log.write(line + '\n'); log.flush()
G = build_2I(); keys = list(G.keys()); idx = {k: i for i, k in enumerate(keys)}; E = [G[k] for k in keys]; n = 120
mul = [[idx[qkey(qmul(E[i], E[j]))] for j in range(n)] for i in range(n)]
e0 = idx[qkey((ONE, ZERO, ZERO, ZERO))]
C6 = [i for i in range(n) if E[i][0] == HALF]; C4 = [i for i in range(n) if E[i][0] == ZERO]
sqs = set()
for a in C6:
    for b in C6:
        if a < b:
            c = tuple(E[a][t] + E[b][t] - E[e0][t] for t in range(4))
            if qkey(c) in idx and idx[qkey(c)] in C4:
                for x in range(n): sqs.add(tuple(sorted((x, mul[x][a], mul[x][b], mul[x][idx[qkey(c)]]))))
sqs = sorted(sqs)
S72 = [i for i in range(n) if E[i][0].b == 0]            # real part rational: +-1, +-1/2, 0
sq72 = [s for s in sqs if all(v in S72 for v in s)]
say('72-point set: %d points, %d squares; real parts %s' % (len(S72), len(sq72), sorted(set(str(E[i][0].a) for i in S72))))
for name in ('cadical153', 'glucose4', 'minisat22', 'lingeling'):
    say('  solver %s: %s' % (name, 'UNSAT' if nae_unsat(n, sqs, S72, solver=name)[0] else 'SAT'))
# write CNF for external proof checking
remap = {v: i + 1 for i, v in enumerate(S72)}
with open('cnf/p2_cell600_72.cnf', 'w') as g:
    g.write('p cnf %d %d\n' % (72, 2 * len(sq72)))
    for s in sq72:
        g.write(' '.join(str(remap[v]) for v in s) + ' 0\n'); g.write(' '.join(str(-remap[v]) for v in s) + ' 0\n')
open('cnf/p2_cell600_72_points.txt', 'w').write('\n'.join(' '.join('(%s+%s*sqrt5)' % c.key() for c in E[v]) for v in S72) + '\n')
random.seed(7); best = None; t0 = time.time(); trials = 0; sizes = {}
while time.time() - t0 < 240:
    trials += 1
    start = set(S72) if trials % 2 else set(range(n))
    order = list(start); random.shuffle(order); keep = set(start)
    for v in order:
        if nae_unsat(n, sqs, keep - {v})[0]: keep.discard(v)
    sizes[len(keep)] = sizes.get(len(keep), 0) + 1
    if best is None or len(keep) < len(best): best = set(keep)
say('randomised greedy point deletion (%d runs, alternately from the 72 set and from all 120): sizes found %s; smallest %d points, %d squares' % (
    trials, dict(sorted(sizes.items())), len(best), nae_unsat(n, sqs, best)[1]))
open('cnf/p2_cell600_small_subset.txt', 'w').write('\n'.join(' '.join('(%s+%s*sqrt5)' % c.key() for c in E[v]) for v in sorted(best)) + '\n')
