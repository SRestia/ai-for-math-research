# probe: timing of SAT enumeration with pairwise AMO + cube on row 0 (assumption)
import sys, time
sys.path.insert(0, '.')
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=rd(BASE+"FOUND_L.txt"); M=rd(BASE+"FOUND_M.txt")
enc=EncType.__dict__[sys.argv[1]]; solver=sys.argv[2]; c0=int(sys.argv[3])
pool=IDPool(); x=[[pool.id((i,j)) for j in range(N)] for i in range(N)]
G=[[x[i][j] for j in range(N)] for i in range(N)]+[[x[i][j] for i in range(N)] for j in range(N)]
G+=[[x[i][j] for i in range(N) for j in range(N) if L[i][j]==s] for s in range(N)]
G+=[[x[i][j] for i in range(N) for j in range(N) if M[i][j]==s] for s in range(N)]
cl=[]
for g in G: cl+=CardEnc.equals(lits=g,bound=1,vpool=pool,encoding=enc).clauses
t=time.time(); n=0
with Solver(name=solver,bootstrap_with=cl) as s:
    while s.solve(assumptions=[x[0][c0]]):
        m=set(l for l in s.get_model() if l>0)
        cols=[next(j for j in range(N) if x[i][j] in m) for i in range(N)]
        s.add_clause([-x[i][cols[i]] for i in range(N)]); n+=1
        if n%1==0: print(n, round(time.time()-t,1), flush=True)
print("done", c0, n, round(time.time()-t,1))
