# -*- coding: utf-8 -*-
"""generator (unit-vector) sets for R^3 families; everything exact."""
import itertools
from fractions import Fraction as F
import numpy as np
from usq import *
h = F(1, 2); q = F(1, 4)
def s2(c): return el(0, c)
def s3(c): return el(0, 0, c)
def s6(c): return el(0, 0, 0, c)
PHI2 = el(q, 0, 0, 0, q); IPH2 = el(-q, 0, 0, 0, q)

def fm(a, b):
    x = fmul(a, b); assert np.all(x % DEN == 0); return x // DEN

def uniq(V):
    return PointSet(np.array(V)).P

def signperm(v, perms='all', signs=True):
    """orbit of v (list of 3 field elements) under coordinate permutations and sign changes."""
    out = []
    ps = list(itertools.permutations(range(3))) if perms == 'all' else [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    for p in ps:
        for sg in itertools.product((1, -1), repeat=3):
            out.append(np.stack([v[p[k]] * sg[k] for k in range(3)]))
    return uniq(out)

def check_unit(V):
    assert np.all(fdot(V, V) == ONE2), "non-unit generator"
    return V

def CUB():   # 12 fcc vectors
    return check_unit(signperm([s2(h), s2(h), el(0)]))
def AX():    # 6
    return check_unit(signperm([el(1), el(0), el(0)]))
def H3():    # 30 icosidodecahedron
    return check_unit(uniq(list(AX()) + list(signperm([el(h), PHI2, IPH2], perms='cyc'))))
def PERES():  # 66 unit vectors of Peres' 33 directions
    V = list(AX()) + list(CUB())
    V += list(signperm([el(0), s3(F(1, 3)), s6(F(1, 3))]))   # (0,1,sqrt2)/sqrt3
    V += list(signperm([el(h), el(h), s2(h)]))               # (1,1,sqrt2)/2
    return check_unit(uniq(V))
def HEX30():  # axes + (0,1/2,sqrt3/2) type
    return check_unit(uniq(list(AX()) + list(signperm([el(0), el(h), s3(h)]))))
def HHL14():
    V = [vec(1, 0, 0), vec(0, 1, 0), vec(0, h, s3(h)), vec(0, -h, s3(h)), vec(0, 0, 1), vec(0, s3(-h), h), vec(0, s3(-h), -h)]
    return check_unit(uniq(V + [-v for v in V]))

def reflect(r, V):
    """reflect vectors V (N,3,8) in the plane orthogonal to unit r (3,8)."""
    d = fdot(V, np.broadcast_to(r, V.shape))            # over DEN^2
    out = np.zeros_like(V)
    for k in range(3):
        t = fmul(d, r[k][None, :])                       # over DEN^3
        assert np.all((2 * t) % (DEN * DEN) == 0)
        out[:, k, :] = V[:, k, :] - (2 * t) // (DEN * DEN)
    return out

def orbit(V, mirrors, rounds=20):
    cur = uniq(list(V))
    for _ in range(rounds):
        new = [cur] + [reflect(r, cur) for r in mirrors]
        nxt = uniq(list(np.concatenate(new)))
        if len(nxt) == len(cur): break
        cur = nxt
    return cur

def ICOS_CUB():   # orbit of fcc vectors under the full icosahedral group
    return check_unit(orbit(CUB(), H3()))

def unit_vectors_in(ps):
    """all distinct difference vectors of unit length in a PointSet (after squares()/unit_edges)."""
    I, J = ps.unit_edges()
    D = ps.P[I] - ps.P[J]
    return uniq(list(D) + list(-D))
