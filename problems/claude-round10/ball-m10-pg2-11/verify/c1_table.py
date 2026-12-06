# c1_table.py -- independent full enumeration of local types (sec 5 of gpt_theory_1.md)
# No WLOG: every placement of positive multiplicities u_s on positions s in F_11.
# E(Z) = prod_s (Z-s)^{u_s}, deg E = 11+r. Condition: [Z^8]=[Z^9]=[Z^10]=0 (b=31, k=7).
from itertools import combinations
from collections import defaultdict
p = 11

def compositions(n, w, cap):
    if w == 0:
        if n == 0:
            yield ()
        return
    for a in range(1, min(cap, n - (w - 1)) + 1):
        for t in compositions(n - a, w - 1, cap):
            yield (a,) + t

def polymul_full(roots_mult):
    # full coefficient list, index = power of Z
    c = [1]
    for s, m in roots_mult:
        for _ in range(m):
            nc = [0] * (len(c) + 1)
            for i, x in enumerate(c):
                nc[i + 1] = (nc[i + 1] + x) % p
                nc[i] = (nc[i] - s * x) % p
            c = nc
    return c

def enumerate_types(r, cap, wset, missing):
    deg = 11 + r
    found = defaultdict(int)
    placements = []
    for w in wset:
        for pos in combinations(range(p), w):
            for comp in compositions(deg, w, cap):
                rm = list(zip(pos, comp))
                c = polymul_full(rm)
                if all(c[j] == 0 for j in missing):
                    typ = tuple(sorted(comp, reverse=True))
                    found[typ] += 1
                    placements.append(rm)
    return found, placements

if __name__ == '__main__':
    claimed = {
        0: {(6,1,1,1,1,1):30, (5,2,2,1,1):24, (3,3,2,2,1):16, (3,3,1,1,1,1,1):12, (2,2,2,2,2,1):10, (3,2,2,1,1,1,1):10},
        1: {(6,2,1,1,1,1):31, (6,1,1,1,1,1,1):29, (4,3,2,2,1):21, (3,2,2,2,2,1):13, (2,2,2,2,2,2):11, (2,2,2,2,2,1,1):9},
        2: {(5,5,1,1,1):38, (4,4,3,1,1):28, (5,2,2,2,2):26, (5,3,1,1,1,1,1):24, (4,3,2,2,1,1):20, (3,3,3,1,1,1,1):16, (3,3,2,2,1,1,1):14, (3,2,2,2,2,1,1):12},
    }
    import pickle
    allp = {}
    for r in range(3):
        found, pl = enumerate_types(r, 7 - r, (5, 6, 7), (8, 9, 10))
        allp[r] = pl
        tab = {t: sum(x*x for x in t) - (11 + 2*r) for t in found}
        print('r=%d: %d placements, %d types' % (r, len(pl), len(tab)))
        for t in sorted(tab, key=lambda t: -tab[t]):
            print('   ', t, 'K=', tab[t], 'placements=', found[t])
        print('   matches claimed table:', tab == claimed[r])
    # wider sanity: no restriction on number of parts, cap 10 (line has <=12 pts)
    for r in range(3):
        found, _ = enumerate_types(r, 10, range(1, 12), (8, 9, 10))
        print('r=%d unrestricted (parts<=10, any #parts):' % r, sorted(found, key=lambda t:(-max(t), t)))
    with open(__file__.replace('c1_table.py', 'c1_table_placements.pkl'), 'wb') as f:
        pickle.dump(allp, f)
