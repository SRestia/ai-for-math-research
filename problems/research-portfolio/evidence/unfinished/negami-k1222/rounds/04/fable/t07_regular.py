"""Exhaustive DFS over regular covers with a given deck group (order 8 or other):
voltages on the 12 ordinary edges; prune with the T-test on the sub-cover of the
edges assigned so far (T-consistency is inherited by sub-covers, so pruning is sound).
Counts survivors per depth.  No connectivity assumption (all voltage words)."""
import sys, time, itertools
from core import *

def group_table(name):
    if name.startswith('C') and 'x' not in name:
        n = int(name[1:])
        els = list(range(n)); mul = lambda a, b: (a + b) % n
    elif name == 'C4xC2':
        els = [(a, b) for a in range(4) for b in range(2)]
        mul = lambda x, y: ((x[0] + y[0]) % 4, (x[1] + y[1]) % 2)
    elif name == 'C2xC2xC2':
        els = list(range(8)); mul = lambda a, b: a ^ b
    elif name == 'C2xC2':
        els = list(range(4)); mul = lambda a, b: a ^ b
    elif name == 'C4xC4':
        els = [(a, b) for a in range(4) for b in range(4)]
        mul = lambda x, y: ((x[0] + y[0]) % 4, (x[1] + y[1]) % 4)
    elif name == 'C8xC2':
        els = [(a, b) for a in range(8) for b in range(2)]
        mul = lambda x, y: ((x[0] + y[0]) % 8, (x[1] + y[1]) % 2)
    elif name.startswith('D'):   # dihedral of order 2m : (r^i s^j)
        m = int(name[1:])
        els = [(i, j) for i in range(m) for j in range(2)]
        mul = lambda x, y: ((x[0] + (y[0] if x[1] == 0 else -y[0])) % m, (x[1] + y[1]) % 2)
    elif name == 'Q8':
        # quaternion units as (sign, idx) idx in 0..3 for 1,i,j,k
        tab = {(0, 0): (0, 0), (0, 1): (0, 1), (0, 2): (0, 2), (0, 3): (0, 3),
               (1, 0): (0, 1), (1, 1): (1, 0), (1, 2): (0, 3), (1, 3): (1, 2),
               (2, 0): (0, 2), (2, 1): (1, 3), (2, 2): (1, 0), (2, 3): (0, 1),
               (3, 0): (0, 3), (3, 1): (0, 2), (3, 2): (1, 1), (3, 3): (1, 0)}
        els = [(s, i) for s in range(2) for i in range(4)]
        def mul(x, y):
            s, i = tab[x[1], y[1]]
            return ((x[0] + y[0] + s) % 2, i)
    else:
        raise ValueError(name)
    idx = {e: i for i, e in enumerate(els)}
    n = len(els)
    return n, [[idx[mul(els[g], els[v])] for g in range(n)] for v in range(n)]  # right mult by v

ORDER = [(1, 3), (2, 5), (1, 5), (2, 3), (3, 5), (1, 4), (2, 4), (4, 5), (1, 6), (2, 6), (3, 6), (4, 6)]

def main():
    name = sys.argv[1]
    n, rmul = group_table(name)
    counts = [0] * 13
    tests = [0]
    survivors = []
    t0 = time.time()

    def rec(depth, perm):
        counts[depth] += 1
        if depth == 3:
            print("progress", counts[3], "/", n ** 3, round(time.time() - t0), "s", flush=True)
        if depth == 12:
            survivors.append({e: p[:] for e, p in perm.items()})
            return
        e = ORDER[depth]
        for v in range(n):
            perm[e] = rmul[v]
            rim = ORDER[:depth + 1]
            ok = True
            if depth >= 6:
                tests[0] += 1
                ok = t_test(perm, n, rim=rim)
            if ok:
                rec(depth + 1, perm)
            del perm[e]
    rec(0, {})
    print(name, "order", n, "nodes per depth:", counts, "T-tests:", tests[0],
          "survivors:", len(survivors), "time", round(time.time() - t0, 1), flush=True)
    import json
    full = {}
    for s in survivors:
        r = full_test(s, n)
        full[r] = full.get(r, 0) + 1
    print(name, "full A∪B verdicts on T-survivors:", full, flush=True)
    with open('reg_%s_survivors.json' % name, 'w') as fh:
        json.dump([{('%d%d' % e): p for e, p in s.items()} for s in survivors], fh)

main()
