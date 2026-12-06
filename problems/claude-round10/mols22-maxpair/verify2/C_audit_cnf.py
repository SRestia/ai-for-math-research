#!/usr/bin/env python3
"""Role C: independent audit of the exact-cover CNF encoding.
Usage: python C_audit_cnf.py <dir containing FOUND_L.txt FOUND_M.txt FOUND_common_transversals.txt cert/FOUND_cover.cnf.gz>
Written from scratch; does not use any pre-existing program in the project.
"""
import sys, gzip, hashlib, itertools, collections

D = sys.argv[1].rstrip('/')
N = 22

def read_sq(p):
    rows = [list(map(int, l.split())) for l in open(p) if l.strip()]
    assert len(rows) == N and all(len(r) == N for r in rows), p
    return rows

L = read_sq(D + '/FOUND_L.txt')
M = read_sq(D + '/FOUND_M.txt')
full = set(range(N))
# Latin + orthogonal
lat = all(set(L[r]) == full and set(M[r]) == full for r in range(N)) and \
      all({L[r][c] for r in range(N)} == full and {M[r][c] for r in range(N)} == full for c in range(N))
orth = len({(L[r][c], M[r][c]) for r in range(N) for c in range(N)}) == N * N
print('L,M Latin:', lat, ' orthogonal:', orth)

raw = open(D + '/FOUND_common_transversals.txt', 'rb').read()
print('transversal list sha256:', hashlib.sha256(raw).hexdigest())
T = [tuple(map(int, l.split())) for l in raw.decode().splitlines() if l.strip()]
print('transversal lines:', len(T))

def valid(t, interp):
    # interp 'rc': t[r] = column in row r ; 'cr': t[c] = row in column c
    if len(t) != N or set(t) != full:
        return False
    cells = [(r, t[r]) for r in range(N)] if interp == 'rc' else [(t[c], c) for c in range(N)]
    return {L[r][c] for r, c in cells} == full and {M[r][c] for r, c in cells} == full

for interp in ('rc', 'cr'):
    print(f'interp {interp}: valid common transversals = {sum(valid(t, interp) for t in T)} / {len(T)}')
INTERP = 'rc'
assert all(valid(t, INTERP) for t in T)
print('distinct:', len(set(T)), ' sorted lexicographically:', T == sorted(T))

cell_id = lambda r, c: r * N + c
cells_of = [[cell_id(r, t[r]) for r in range(N)] for t in T]
mask = [sum(1 << x for x in cs) for cs in cells_of]
V = len(T)

# --- expected clause families (variable v <-> list line v, 1-based)
cover = collections.defaultdict(list)
for v, cs in enumerate(cells_of, 1):
    for x in cs:
        cover[x].append(v)
exp_cover = {tuple(sorted(cover[x])) for x in range(N * N)}
assert all(len(cover[x]) > 0 for x in range(N * N))
print('cells:', len(cover), ' per-cell count min/max:', min(map(len, cover.values())), max(map(len, cover.values())))
assert len(exp_cover) == N * N, 'two cells have identical transversal sets'
exp_bin = set()
for i in range(V):
    mi = mask[i]
    for j in range(i + 1, V):
        if mi & mask[j]:
            exp_bin.add((-(j + 1), -(i + 1)))  # sorted tuple of literals
print('expected: cover clauses', len(exp_cover), ' binary exclusions', len(exp_bin), ' total', len(exp_cover) + len(exp_bin))

# --- parse CNF
hdr = None
got_cover, got_bin, other = [], [], []
with gzip.open(D + '/cert/FOUND_cover.cnf.gz', 'rt') as f:
    buf = []
    for line in f:
        s = line.strip()
        if not s or s[0] == 'c':
            continue
        if s[0] == 'p':
            hdr = s.split(); continue
        for tok in s.split():
            x = int(tok)
            if x == 0:
                cl = buf; buf = []
                if all(l > 0 for l in cl):
                    got_cover.append(tuple(sorted(cl)))
                elif len(cl) == 2 and all(l < 0 for l in cl):
                    got_bin.append(tuple(sorted(cl)))
                else:
                    other.append(tuple(cl))
            else:
                buf.append(x)
    assert not buf, 'trailing unterminated clause'
print('header:', hdr)
nv, nc = int(hdr[2]), int(hdr[3])
tot = len(got_cover) + len(got_bin) + len(other)
print('parsed clauses:', tot, ' cover-like(all positive):', len(got_cover), ' neg-binary:', len(got_bin), ' other:', len(other))
lits = {abs(l) for cl in got_cover + got_bin for l in cl}
print('vars used min/max/count:', min(lits), max(lits), len(lits), ' header vars:', nv)
# duplicates / literal repeats inside clauses
print('dup cover clauses:', len(got_cover) - len(set(got_cover)), ' dup binary:', len(got_bin) - len(set(got_bin)))
print('repeated literal in a cover clause:', sum(len(c) != len(set(c)) for c in got_cover),
      ' tautology/self binary:', sum(c[0] == c[1] for c in got_bin))
sc, sb = set(got_cover), set(got_bin)
print('cover: missing', len(exp_cover - sc), ' extra', len(sc - exp_cover))
print('binary: missing', len(exp_bin - sb), ' extra', len(sb - exp_bin))
# cover clause order check: is clause k the cell k in row-major order?
order_ok = all(got_cover[k] == tuple(sorted(cover[k])) for k in range(min(len(got_cover), N * N)))
print('cover clause k == cell (k//22, k%22) row-major:', order_ok)

ok = (lat and orth and len(T) == 3196 and len(set(T)) == 3196 and nv == V == 3196 and nc == tot
      and not other and sc == exp_cover and sb == exp_bin
      and len(got_cover) == len(sc) and len(got_bin) == len(sb))
print('AUDIT RESULT:', 'PASS' if ok else 'FAIL')
