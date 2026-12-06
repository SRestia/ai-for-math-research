import sys
from fam import *
f = sys.argv[1]; ks = [int(x) for x in sys.argv[2].split(',')]; tl = int(sys.argv[3])
Vd = np.load(f); U = np.concatenate([Vd, -Vd])
log('--- family %s: %d generators' % (f, len(U)))
for k in ks:
    run('%s radius %d' % (f, k), minkowski(U, k), tl=tl)
