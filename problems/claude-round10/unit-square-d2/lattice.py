# -*- coding: utf-8 -*-
"""Lattice-ball windows: all points x of the module M (spanned by a unit set inside (1/D) O^3) with
Q(x) = average over conjugations of |sigma x|^2 <= R.  Squares are enumerated by type (a,b) = orthogonal unit pair."""
import sys, time, subprocess, itertools
import numpy as np
from usq import *
from slab import hnf_basis
from units import orth_pairs, conj_signs, FIELDS
from sls import walksat
from fam import log

def qval(X):
    tot = np.zeros(len(X))
    for bits in range(8):
        f = (X * conj_signs(bits)) @ BASISVAL / DEN
        tot += f * f
    return tot / 8.0

def ambient_ball(basis_idx, D, R):
    sc = DEN // D
    vals = BASISVAL[basis_idx]
    lim = [int(np.sqrt(R) * D / v) + 1 for v in vals]
    grids = np.array(list(itertools.product(*[range(-l, l + 1) for l in lim])), dtype=np.int64)
    X = np.zeros((len(grids), NB), dtype=np.int64); X[:, basis_idx] = grids * sc
    q = qval(X); keep = q <= R + 1e-9
    X = X[keep]; q = q[keep]
    o = np.argsort(q); X = X[o]; q = q[o]
    pts = []
    for i in range(len(X)):
        r1 = R - q[i]
        j1 = np.searchsorted(q, r1 + 1e-9)
        for j in range(j1):
            r2 = r1 - q[j]
            k1 = np.searchsorted(q, r2 + 1e-9)
            if k1 == 0: continue
            blk = np.empty((k1, 3, NB), dtype=np.int64)
            blk[:, 0] = X[i]; blk[:, 1] = X[j]; blk[:, 2] = X[:k1]
            pts.append(blk)
    return np.concatenate(pts)

def in_module(basis, P):
    """vectorised membership test of rows of P (N,3,8) in the Z-span given by an echelon basis."""
    V = P.reshape(len(P), -1).copy()
    ok = np.ones(len(V), bool)
    for col, p in basis:
        p = np.array(p, dtype=np.int64)
        qq, rem = np.divmod(V[:, col], p[col])
        ok &= rem == 0
        V -= qq[:, None] * p[None, :]
    ok &= ~V.any(axis=1)
    return ok

def keys_of(P, lo, span, g):
    flat = P.reshape(len(P), len(lo))
    k = np.zeros(len(P), dtype=np.int64)
    for c in range(flat.shape[1]):
        if span[c] == 1: continue
        k = k * span[c] + (flat[:, c] - lo[c]) // g[c]
    return k

def squares_by_type(P, Vd, I, J):
    flat = P.reshape(len(P), -1)
    step = np.abs(Vd.reshape(len(Vd), -1)).max(0)
    lo = flat.min(0) - 2 * step; hi = flat.max(0) + 2 * step
    g = np.gcd.reduce(np.concatenate([flat, Vd.reshape(len(Vd), -1)], axis=0), axis=0).reshape(-1).copy(); g[g == 0] = 1
    assert np.all((flat - lo) % g == 0)
    span = ((hi - lo) // g + 1).astype(np.int64)
    assert np.prod(span.astype(float)) < 9e18, "key overflow"
    key = keys_of(P, lo, span, g)
    order = np.argsort(key); skey = key[order]
    def lookup(Q):
        k = keys_of(Q, lo, span, g)
        pos = np.searchsorted(skey, k); pos[pos >= len(skey)] = 0
        hit = skey[pos] == k
        return np.where(hit, order[pos], -1)
    nb = {}
    out = []
    for a, b in zip(I, J):
        for d in (a, b):
            if d not in nb: nb[d] = lookup(P + Vd[d][None])
        ia = nb[a]; ib = nb[b]
        m = (ia >= 0) & (ib >= 0)
        p = np.nonzero(m)[0]
        if len(p) == 0: continue
        iab = lookup(P[p] + Vd[a][None] + Vd[b][None])
        gg = iab >= 0
        out.append(np.stack([p[gg], ia[p[gg]], iab[gg], ib[p[gg]]], axis=1))
    sq = np.concatenate(out) if out else np.zeros((0, 4), np.int64)
    if len(sq) == 0: return sq
    assert verify_squares(P, sq).all()
    return sq

def run_window(name, P, Vd, I, J, tl=300, flips=2_000_000, save=True, solver='cadical153'):
    t0 = time.time()
    sq = squares_by_type(P, Vd, I, J)
    alive = core_prune(len(P), sq); sqc = sq[alive]
    used = np.unique(sqc); remap = -np.ones(len(P), int); remap[used] = np.arange(len(used))
    E = remap[sqc]; n = len(used)
    line = '%s: N=%d squares=%d | core pts=%d sq=%d ratio %.2f | enum %.0fs' % (name, len(P), len(sq), n, len(E), len(E) / max(n, 1), time.time() - t0)
    t1 = time.time(); best, col = walksat(n, E, maxflips=flips, noise=0.35, tries=1)
    line += ' | walksat %s (best %d) %.0fs' % ('SAT' if best == 0 else 'none', best, time.time() - t1)
    res = 'SAT' if best == 0 else None
    tag = name.replace(' ', '_').replace('/', '-').replace('=', '').replace('<', 'le')
    if best != 0 and tl > 0:
        cnf = 'cnf/%s.cnf' % tag
        write_cnf(cnf, n, E, fixed=(1,))
        if save:
            np.save('cnf/%s.points.npy' % tag, P[used]); np.save('cnf/%s.squares.npy' % tag, E)
        t2 = time.time()
        try:
            out = subprocess.run([sys.executable, 'satrun.py', cnf, solver], capture_output=True, text=True, timeout=tl).stdout.split()
            res = out[0] if out else 'ERR'
        except subprocess.TimeoutExpired:
            res = 'TIMEOUT'
        line += ' | %s %s %.0fs [%s]' % (solver, res, time.time() - t2, cnf)
    log(line)
    return res, P[used], E, col

def load_units(f):
    Vd = np.load(f)
    return orth_pairs(np.concatenate([Vd, -Vd]))

if __name__ == '__main__':
    f = sys.argv[1]; fld = sys.argv[2]; D = int(sys.argv[3]); Rs = [float(x) for x in sys.argv[4].split(',')]; tl = int(sys.argv[5])
    Vd, I, J = load_units(f)
    used = np.unique(np.concatenate([I, J]))
    basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in used])
    for R in Rs:
        t0 = time.time()
        A = ambient_ball(FIELDS[fld], D, R)
        P = A[in_module(basis, A)]
        log('--- %s lattice ball Q<=%.3f: ambient pts %d, in module %d (%.0fs)' % (f, R, len(A), len(P), time.time() - t0))
        run_window('%s ball Q<=%.3f' % (f, R), P, Vd, I, J, tl=tl)
