import sys, collections
from lattice import *
f, fld, D = 'units_Q2_4.npy', 'Q2', 4
R0, R1 = float(sys.argv[1]), float(sys.argv[2]); flips = int(float(sys.argv[3]))
Vd, I, J = load_units(f)
used = np.unique(np.concatenate([I, J]))
basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in used])
A = ambient_ball(FIELDS[fld], D, R1); P = A[in_module(basis, A)]
q = qval(P.reshape(-1, NB)).reshape(len(P), 3).sum(1)
n2 = [tuple(r) for r in fdot(P, P).tolist()]
inner = q <= R0 + 1e-9
classes = collections.Counter(k for k, i in zip(n2, inner) if not i)
def show(k):
    v = np.array(k) / (DEN * DEN); return '%g%+g*sqrt2' % (v[0], v[1])
log('--- shell classes between Q<=%.3f (%d pts) and Q<=%.3f: %s' % (R0, inner.sum(), R1, {show(k): c for k, c in classes.items()}))
keys = np.array([hash(k) for k in n2])
# each class alone on top of the inner ball
for k, c in sorted(classes.items(), key=lambda kv: kv[1]):
    m = inner | (keys == hash(k))
    res, Pu, E, col = run_window('Q2_4 ball%.3f + class %s' % (R0, show(k)), P[m], Vd, I, J, tl=0, flips=flips, save=False)
