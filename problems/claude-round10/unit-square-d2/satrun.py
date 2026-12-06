import sys, time
from pysat.solvers import Solver
from pysat.formula import CNF
f = CNF(from_file=sys.argv[1]); name = sys.argv[2] if len(sys.argv) > 2 else 'cadical153'
t = time.time(); s = Solver(name=name, bootstrap_with=f.clauses); r = s.solve()
print('SAT' if r else 'UNSAT', '%.2f' % (time.time() - t))
if r: open(sys.argv[1] + '.model', 'w').write(' '.join(map(str, s.get_model())))
