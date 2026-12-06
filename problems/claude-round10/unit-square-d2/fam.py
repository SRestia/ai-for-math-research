# -*- coding: utf-8 -*-
import sys, time, subprocess, os
import numpy as np
from usq import *
from gens import *
LOG = 'families.log'
def log(s):
    print(s, flush=True)
    open(LOG, 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + s + '\n')

def run(name, P, tl=300, keep=True):
    t0 = time.time()
    ps = PointSet(P)
    sq = ps.squares()
    t1 = time.time()
    alive = core_prune(ps.N, sq) if len(sq) else np.zeros(0, bool)
    sqc = sq[alive] if len(sq) else sq
    used = np.unique(sqc) if len(sqc) else np.zeros(0, int)
    deg = np.bincount(sqc.ravel(), minlength=ps.N)[used] if len(sqc) else np.zeros(1)
    tag = name.replace(' ', '_').replace('/', '-')
    line = "%s: N=%d unit-edges=%d squares=%d | core pts=%d sq=%d (deg mean %.1f max %d) | enum %.1fs" % (
        name, ps.N, ps.nedges, len(sq), len(used), len(sqc), deg.mean(), deg.max(), t1 - t0)
    res = 'TRIV-SAT'
    if len(sqc):
        cnf = 'cnf/%s.cnf' % tag
        write_cnf(cnf, ps.N, sqc, fixed=(int(sqc[0][0]) + 1,))
        t2 = time.time()
        try:
            out = subprocess.run([sys.executable, 'satrun.py', cnf], capture_output=True, text=True, timeout=tl).stdout.split()
            res = out[0] if out else 'ERR'
        except subprocess.TimeoutExpired:
            res = 'TIMEOUT'
        line += " | cadical153 %s %.1fs" % (res, time.time() - t2)
        if res == 'UNSAT':
            np.save('cnf/%s.points.npy' % tag, ps.P); np.save('cnf/%s.squares.npy' % tag, sqc)
            line += "  <<<<<< UNSAT: files kept in cnf/%s.*" % tag
        elif not keep:
            os.remove(cnf)
    log(line)
    return ps, sqc, res

if __name__ == '__main__':
    fams = {
        'CUB': CUB, 'H3': H3, 'PERES': PERES, 'HEX30': HEX30, 'HHL14': HHL14, 'ICOSCUB': ICOS_CUB,
        'H3+ICOSCUB': lambda: uniq(list(H3()) + list(ICOS_CUB())),
        'PERES+HEX30': lambda: uniq(list(PERES()) + list(HEX30())),
        'OCT_PERES+HEX': lambda: orbit(uniq(list(PERES()) + list(HEX30())), CUB()),
    }
    name = sys.argv[1]; ks = [int(x) for x in sys.argv[2].split(',')]
    tl = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    U = fams[name]()
    log('--- family %s: %d generators' % (name, len(U)))
    for k in ks:
        run('%s radius %d' % (name, k), minkowski(U, k), tl=tl)
