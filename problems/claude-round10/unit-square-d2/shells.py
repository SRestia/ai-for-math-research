import sys, collections
from lattice import *
f, fld, D, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
Vd, I, J = load_units(f)
used = np.unique(np.concatenate([I, J]))
basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in used])
A = ambient_ball(FIELDS[fld], D, R); P = A[in_module(basis, A)]
n2 = fdot(P, P)                       # exact |x|^2 as field element over DEN^2
keys = [tuple(r) for r in n2.tolist()]
cnt = collections.Counter(keys)
sq = squares_by_type(P, Vd, I, J)
ksq = collections.Counter()
kq = np.array([hash(k) for k in keys])
same = (kq[sq[:, 0]] == kq[sq[:, 1]]) & (kq[sq[:, 0]] == kq[sq[:, 2]]) & (kq[sq[:, 0]] == kq[sq[:, 3]])
for p in sq[same][:, 0]: ksq[keys[p]] += 1
def show(k):
    v = np.array(k) / (DEN * DEN); return '+'.join('%g*s%d' % (x, i) for i, x in enumerate(v) if x) or '0'
rows = sorted(cnt, key=lambda k: -ksq[k] / cnt[k])[:12]
for k in rows:
    print('shell |x|^2=%s: pts %d, squares inside shell %d, ratio %.2f' % (show(k), cnt[k], ksq[k], ksq[k] / cnt[k]))
np.save('shell_data.npy', np.array([0]))
# test best few shells
for k in rows[:6]:
    if ksq[k] == 0: continue
    m = np.array([kk == k for kk in keys])
    run_window('%s shell |x|^2=%s' % (f, show(k)), P[m], Vd, I, J, tl=120, flips=20_000_000)
