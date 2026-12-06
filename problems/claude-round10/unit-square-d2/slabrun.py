import sys
from fam import *
from slab import *
name = sys.argv[1]; k = int(sys.argv[2])
fams = {'CUB': CUB, 'H3': H3, 'PERES': PERES, 'HEX30': HEX30, 'HHL14': HHL14, 'ICOSCUB': ICOS_CUB,
        'H3+ICOSCUB': lambda: uniq(list(H3()) + list(ICOS_CUB())),
        'PERES+HEX30': lambda: uniq(list(PERES()) + list(HEX30()))}
U = fams[name]()
ps = PointSet(minkowski(U, k)); sq = ps.squares()
found, (units, C, PA, PB) = analyse('%s radius %d' % (name, k), ps, sq, log='slab.log')
if found:
    N, t = found
    colour, mono = apply_slab(ps, sq, units, C, t, N)
    print('   slab colouring t =', t.tolist(), 'mod', N, '; mono squares under it:', mono, 'of', len(sq))
    open('slab.log', 'a').write('   t=%s mod %d ; mono squares=%d of %d\n' % (t.tolist(), N, mono, len(sq)))
