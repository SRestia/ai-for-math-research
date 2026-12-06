# -*- coding: utf-8 -*-
"""Exact tools for monochromatic-unit-square search.

Points live in K^d, K = Q(sqrt2, sqrt3, sqrt5) (multiquadratic, basis sqrt(m), m | 30).
A coordinate is an integer vector of length 8 (numerators over the fixed denominator DEN).
Basis index bits: bit0 -> sqrt2, bit1 -> sqrt3, bit2 -> sqrt5.
All decisions (unit length, orthogonality, 4th vertex) are made in exact integer arithmetic;
floats are only used to pre-filter candidates.
"""
import itertools, math, sys, time
import numpy as np

PR = (2, 3, 5)
NB = 8
DEN = 24  # global denominator of coordinates

# structure constants: basis[i]*basis[j] = c * basis[i^j]
SC = np.zeros((NB, NB), dtype=np.int64)
for i in range(NB):
    for j in range(NB):
        c = 1
        for b, p in enumerate(PR):
            if (i >> b) & 1 and (j >> b) & 1:
                c *= p
        SC[i, j] = c
BASISVAL = np.array([math.sqrt(np.prod([p for b, p in enumerate(PR) if (i >> b) & 1])) for i in range(NB)])
XOR = np.array([[i ^ j for j in range(NB)] for i in range(NB)])


def fmul(a, b):
    """exact product of field elements given as int arrays (...,8); result numerators over DEN^2."""
    a = np.asarray(a, dtype=object) if False else np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    out = np.zeros(np.broadcast(a[..., 0], b[..., 0]).shape + (NB,), dtype=np.int64)
    for i in range(NB):
        ai = a[..., i]
        if not np.any(ai):
            continue
        for j in range(NB):
            bj = b[..., j]
            if not np.any(bj):
                continue
            out[..., i ^ j] += SC[i, j] * ai * bj
    return out


def fdot(u, v):
    """exact dot product of vectors (...,d,8) -> (...,8) numerators over DEN^2."""
    d = u.shape[-2]
    s = fmul(u[..., 0, :], v[..., 0, :])
    for k in range(1, d):
        s = s + fmul(u[..., k, :], v[..., k, :])
    return s


ONE2 = np.zeros(NB, dtype=np.int64); ONE2[0] = DEN * DEN  # "1" over DEN^2
ZERO = np.zeros(NB, dtype=np.int64)


def tofloat(P):
    return (P.astype(np.float64) @ BASISVAL) / DEN


def el(r=0, s2=0, s3=0, s6=0, s5=0, s10=0, s15=0, s30=0):
    """field element r + s2*sqrt2 + s3*sqrt3 + s6*sqrt6 + s5*sqrt5 + ... ; args may be Fractions."""
    from fractions import Fraction as F
    v = [r, s2, s3, s6, s5, s10, s15, s30]
    out = []
    for x in v:
        y = F(x) * DEN
        assert y.denominator == 1, ("denominator too small", x)
        out.append(int(y))
    return np.array(out, dtype=np.int64)


def vec(*coords):
    return np.stack([c if isinstance(c, np.ndarray) else el(c) for c in coords])


class PointSet:
    def __init__(self, P):
        """P: int array (N,d,8), numerators over DEN."""
        P = np.asarray(P, dtype=np.int64)
        # dedupe exactly
        keys = {}
        keep = []
        for i in range(P.shape[0]):
            k = P[i].tobytes()
            if k not in keys:
                keys[k] = len(keep)
                keep.append(i)
        self.P = P[keep]
        self.key = {self.P[i].tobytes(): i for i in range(self.P.shape[0])}
        self.F = tofloat(self.P)
        self.N = self.P.shape[0]
        self.d = self.P.shape[1]

    def unit_edges(self, tol=1e-7, chunk=400):
        """all pairs (i<j) at distance exactly 1 (float filter, exact confirm)."""
        F = self.F
        N = self.N
        I = []; J = []
        sq = (F * F).sum(1)
        for a in range(0, N, chunk):
            b = min(N, a + chunk)
            D2 = sq[a:b, None] + sq[None, :] - 2 * F[a:b] @ F.T
            ii, jj = np.nonzero(np.abs(D2 - 1.0) < tol)
            ii = ii + a
            m = ii < jj
            I.append(ii[m]); J.append(jj[m])
        I = np.concatenate(I) if I else np.zeros(0, int); J = np.concatenate(J) if J else np.zeros(0, int)
        if len(I):
            diff = self.P[I] - self.P[J]
            ok = np.all(fdot(diff, diff) == ONE2, axis=-1)
            I, J = I[ok], J[ok]
        return I, J

    def squares(self, tol=1e-7, verify=True):
        """All unit squares as sorted 4-tuples (cyclic order p,q,s,r stored separately)."""
        I, J = self.unit_edges(tol)
        self.nedges = len(I)
        adj = [[] for _ in range(self.N)]
        for i, j in zip(I.tolist(), J.tolist()):
            adj[i].append(j); adj[j].append(i)
        self.adj = adj
        F = self.F; P = self.P
        found = {}
        for p in range(self.N):
            nb = adj[p]
            if len(nb) < 2:
                continue
            nba = np.array(nb)
            V = F[nba] - F[p]
            G = V @ V.T
            a, b = np.nonzero(np.triu(np.abs(G) < tol, 1))
            for x, y in zip(a.tolist(), b.tolist()):
                q = nb[x]; r = nb[y]
                if q < p or r < p:
                    # a square is found from its smallest vertex only if the opposite vertex test passes;
                    # keep it simple: find from every corner, dedupe by sorted key
                    pass
                s = self.key.get((P[q] + P[r] - P[p]).tobytes())
                if s is None:
                    continue
                k = tuple(sorted((p, q, r, s)))
                if k not in found:
                    found[k] = (p, q, s, r)
        cyc = np.array(list(found.values()), dtype=np.int64).reshape(-1, 4)
        if verify and len(cyc):
            cyc = cyc[verify_squares(P, cyc)]
        self.sq = cyc
        return cyc


def verify_squares(P, cyc):
    """exact check: cyc rows (p,q,s,r) with |q-p|=|r-p|=1, (q-p).(r-p)=0, s=q+r-p, 4 distinct points."""
    p, q, s, r = (P[cyc[:, k]] for k in range(4))
    u = q - p; v = r - p
    ok = np.all(fdot(u, u) == ONE2, axis=-1) & np.all(fdot(v, v) == ONE2, axis=-1)
    ok &= np.all(fdot(u, v) == ZERO, axis=-1)
    ok &= np.all((s == q + r - p).reshape(len(cyc), -1), axis=1)
    return ok


def write_cnf(path, n, squares, fixed=()):
    with open(path, 'w') as f:
        f.write("p cnf %d %d\n" % (n, 2 * len(squares) + len(fixed)))
        for l in fixed:
            f.write("%d 0\n" % l)
        for sqr in squares:
            a, b, c, d = (int(x) + 1 for x in sqr)
            f.write("%d %d %d %d 0\n" % (a, b, c, d))
            f.write("%d %d %d %d 0\n" % (-a, -b, -c, -d))


def solve(n, squares, fixed=(1,), solver='cadical153', time_limit=None, extra=()):
    """returns (status, model or None, seconds). status True=SAT, False=UNSAT, None=timeout."""
    from pysat.solvers import Solver
    import threading
    cl = [[int(l)] for l in fixed] + [list(c) for c in extra]
    for sqr in squares:
        a, b, c, d = (int(x) + 1 for x in sqr)
        cl.append([a, b, c, d]); cl.append([-a, -b, -c, -d])
    t0 = time.time()
    s = Solver(name=solver, bootstrap_with=cl)
    if time_limit and solver != 'cadical153':
        timer = threading.Timer(time_limit, lambda: s.interrupt())
        timer.start()
        r = s.solve_limited(expect_interrupt=True)
        timer.cancel()
    else:
        r = s.solve()
    m = s.get_model() if r else None
    s.delete()
    return r, m, time.time() - t0


def core_prune(n, squares):
    """iteratively drop points in <1 square... returns mask of squares all of whose vertices have degree>=2.
    (A vertex lying in only one square can always be recoloured, so such squares never matter.)"""
    sq = np.asarray(squares)
    alive = np.ones(len(sq), bool)
    while True:
        deg = np.bincount(sq[alive].ravel(), minlength=n)
        bad = (deg[sq] < 2).any(1) & alive
        if not bad.any():
            return alive
        alive &= ~bad


def minkowski(U, k, origin=None):
    """all sums of at most k vectors from U (int array (m,d,8))."""
    d = U.shape[1]
    cur = {np.zeros((d, NB), dtype=np.int64).tobytes()}
    allp = set(cur)
    for _ in range(k):
        arr = np.array([np.frombuffer(b, dtype=np.int64).reshape(d, NB) for b in cur])
        nxt = (arr[:, None] + U[None]).reshape(-1, d, NB)
        new = set(x.tobytes() for x in nxt) - allp
        allp |= new
        cur = new
    return np.array([np.frombuffer(b, dtype=np.int64).reshape(d, NB) for b in sorted(allp)])


def rot_apply(R, P):
    """R: (d,d,8) exact matrix with entries over DEN; P: (N,d,8) over DEN -> (N,d,8) over DEN (asserts divisibility)."""
    d = R.shape[0]
    out = np.zeros_like(P)
    for i in range(d):
        acc = np.zeros((P.shape[0], NB), dtype=np.int64)
        for j in range(d):
            acc += fmul(R[i, j][None, :], P[:, j, :])
        assert np.all(acc % DEN == 0), "DEN too small for rotation"
        out[:, i, :] = acc // DEN
    return out


def report(name, ps, t0=None, do_solve=True, solver='cadical153', log=None, time_limit=None):
    t1 = time.time()
    sq = ps.squares()
    t2 = time.time()
    alive = core_prune(ps.N, sq) if len(sq) else np.zeros(0, bool)
    sqc = sq[alive] if len(sq) else sq
    nv = len(np.unique(sqc)) if len(sqc) else 0
    line = "%s: N=%d edges=%d squares=%d | 2-core: pts=%d squares=%d | enum %.1fs" % (
        name, ps.N, ps.nedges, len(sq), nv, len(sqc), t2 - t1)
    res = None; model = None
    if do_solve and len(sqc):
        res, model, ts = solve(ps.N, sqc, fixed=(int(sqc[0][0]) + 1,), solver=solver, time_limit=time_limit)
        line += " | %s %s %.1fs" % (solver, {True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], ts)
    elif do_solve:
        res = True
        line += " | trivially SAT"
    print(line, flush=True)
    if log:
        with open(log, 'a', encoding='utf-8') as f:
            f.write(time.strftime('%H:%M:%S ') + line + "\n")
    return res, model, sqc
