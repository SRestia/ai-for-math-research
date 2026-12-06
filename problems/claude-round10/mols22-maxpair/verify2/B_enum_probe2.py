import sys, time
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=rd(BASE+"FOUND_L.txt"); M=rd(BASE+"FOUND_M.txt")
enc=EncType.__dict__[sys.argv[1]]; solver=sys.argv[2]
pool=IDPool(); x=[[pool.id((i,j)) for j in range(N)] for i in range(N)]
G=[[x[i][j] for j in range(N)] for i in range(N)]+[[x[i][j] for i in range(N)] for j in range(N)]
G+=[[x[i][j] for i in range(N) for j in range(N) if L[i][j]==s] for s in range(N)]
G+=[[x[i][j] for i in range(N) for j in range(N) if M[i][j]==s] for s in range(N)]
cl=[]
for g in G: cl+=CardEnc.equals(lits=g,bound=1,vpool=pool,encoding=enc).clauses
T=time.time(); tot=0
with Solver(name=solver,bootstrap_with=cl) as s:
  for c1 in range(N):
    t=time.time(); n=0
    while s.solve(assumptions=[x[0][0],x[1][c1]]):
        m=set(l for l in s.get_model() if l>0)
        cols=[next(j for j in range(N) if x[i][j] in m) for i in range(N)]
        s.add_clause([-x[i][cols[i]] for i in range(N)]); n+=1
    tot+=n; print(c1, n, round(time.time()-t,1), flush=True)
print("total", tot, round(time.time()-T,1))
