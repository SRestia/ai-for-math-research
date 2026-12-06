# -*- coding: utf-8 -*-
"""All unit vectors of the module (1/D) Z[sqrt(m): m in basis]^3, K totally real multiquadratic.
Then slab-colouring feasibility for the full set of orthogonal unit pairs of that module."""
import sys, time, itertools, math
import numpy as np
import usq
from usq import *
from slab import *

def conj_signs(bits):
    """sign pattern on the 8 basis elements for the conjugation flipping the primes in 'bits'."""
    return np.array([(-1) ** bin(i & bits).count('1') for i in range(NB)])

def elements(basis_idx, D):
    """all x = (sum a_i sqrt(m_i))/D with every conjugate in [-1,1]. returns int array (n,8) over DEN."""
    assert DEN % D == 0
    sc = DEN // D
    k = len(basis_idx)
    vals = BASISVAL[basis_idx]
    rng = [range(-int(D / v), int(D / v) + 1) for v in vals]   # |a_i sqrt(m_i)| <= D follows from averaging conjugates
    grids = np.array(list(itertools.product(*rng)), dtype=np.int64)
    X = np.zeros((len(grids), NB), dtype=np.int64)
    X[:, basis_idx] = grids * sc
    ok = np.ones(len(X), bool)
    for bits in range(8):
        f = (X * conj_signs(bits)) @ BASISVAL / DEN
        ok &= np.abs(f) <= 1 + 1e-9
    return X[ok]

def unit_vectors(basis_idx, D):
    X = elements(basis_idx, D)
    sqs = fmul(X, X)                              # over DEN^2
    d = {}
    for i in range(len(X)):
        d.setdefault(sqs[i].tobytes(), []).append(i)
    out = []
    n = len(X)
    for i in range(n):
        r = ONE2[None, :] - sqs[i][None, :] - sqs[i:]      # 1 - x^2 - y^2 for y index >= i
        for j in range(len(r)):
            lst = d.get(r[j].tobytes())
            if lst:
                for kk in lst:
                    if kk >= i + j:
                        out.append((i, i + j, kk))
    # all coordinate permutations (signs are already inside X since X is closed under negation)
    vecs = set()
    for (a, b, c) in out:
        for p in itertools.permutations((a, b, c)):
            vecs.add(p)
    V = np.array([[X[a], X[b], X[c]] for a, b, c in sorted(vecs)], dtype=np.int64)
    assert np.all(fdot(V, V) == ONE2)
    return V

def orth_pairs(V):
    """directions (mod sign) and orthogonal pairs, exact."""
    def canon_mask(V):
        flat = V.reshape(len(V), -1)
        first = np.array([row[np.nonzero(row)[0][0]] for row in flat])
        return first > 0
    Vd = V[canon_mask(V)]
    Fd = tofloat(Vd)
    G = Fd @ Fd.T
    I, J = np.nonzero(np.triu(np.abs(G) < 1e-9, 1))
    ok = np.all(fdot(Vd[I], Vd[J]) == ZERO, axis=-1)
    return Vd, I[ok], J[ok]

def analyse_units(name, Vd, I, J, Ns=(2, 4, 3, 6, 8, 12, 5, 10, 16, 24), restarts=40, log='slab.log'):
    used = np.unique(np.concatenate([I, J])) if len(I) else np.zeros(0, int)
    remap = -np.ones(len(Vd), int); remap[used] = np.arange(len(used))
    rows = [Vd[u].reshape(-1).tolist() for u in used]
    line = '%s: directions=%d (in orth pairs: %d) orth pairs=%d' % (name, len(Vd), len(used), len(I))
    if not len(I):
        print(line); return None, None
    basis = hnf_basis(rows)
    C = np.array([coords(basis, r) for r in rows], dtype=np.int64)
    PA, PB = remap[I], remap[J]
    line += ' rank=%d ;' % C.shape[1]
    found = None
    for N in Ns:
        v, t = slab_search(C, PA, PB, N=N, restarts=restarts)
        line += ' N=%d:%s' % (N, 'OK' if v == 0 else 'viol%d' % v)
        if v == 0:
            found = (N, t); break
    line += ' => ' + ('slab colouring exists (Z/%d)' % found[0] if found else 'NO SLAB COLOURING FOUND (search only)')
    print(line, flush=True)
    if log: open(log, 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
    return found, (C, PA, PB, used)

FIELDS = {'Q': [0], 'Q2': [0, 1], 'Q3': [0, 2], 'Q5': [0, 4], 'Q6': [0, 3], 'Q23': [0, 1, 2, 3], 'Q25': [0, 1, 4, 5], 'Q35': [0, 2, 4, 6],
          'Q10': [0, 5], 'Q15': [0, 6], 'Q235': list(range(8))}
if __name__ == '__main__':
    fld = sys.argv[1]; D = int(sys.argv[2])
    t0 = time.time()
    V = unit_vectors(FIELDS[fld], D)
    Vd, I, J = orth_pairs(V)
    print('%s D=%d: unit vectors=%d, enum %.1fs' % (fld, D, len(V), time.time() - t0), flush=True)
    np.save('units_%s_%d.npy' % (fld, D), Vd)
    analyse_units('%s D=%d' % (fld, D), Vd, I, J)
