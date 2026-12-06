import sys, time, random
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=rd(BASE+"FOUND_L.txt"); M=rd(BASE+"FOUND_M.txt")
A=[(i,j,L[i][j],M[i][j]) for i in range(N) for j in range(N)]
LINES=[[k for k in range(N*N) if A[k][d]==v] for d in range(4) for v in range(N)]
def cubes(depth):
    out=[]
    def rec(used,ch):
        if len(ch)==depth: out.append(list(ch)); return
        best=None;bc=99
        for ln in range(4*N):
            d,v=divmod(ln,N)
            if v in used[d]: continue
            av=[k for k in LINES[ln] if all(A[k][e] not in used[e] for e in range(4))]
            if len(av)<bc: bc=len(av);best=av
            if bc==0: return
        for k in best:
            for e in range(4): used[e].add(A[k][e])
            ch.append(k); rec(used,ch); ch.pop()
            for e in range(4): used[e].discard(A[k][e])
    rec([set(),set(),set(),set()],[]); return out
D=int(sys.argv[1]); C=cubes(D); print("cubes",len(C),flush=True)
pool=IDPool(); x=[pool.id(k) for k in range(N*N)]
cl=[]
for ln in LINES: cl+=CardEnc.equals(lits=[x[k] for k in ln],bound=1,vpool=pool,encoding=EncType.__dict__[sys.argv[2]]).clauses
random.seed(1); samp=random.sample(C,min(int(sys.argv[3]),len(C)))
with Solver(name="cadical195",bootstrap_with=cl) as s:
  for c in samp:
    t=time.time(); n=0
    while s.solve(assumptions=[x[k] for k in c]):
        m=s.get_model(); sol=[k for k in range(N*N) if m[x[k]-1]>0]
        s.add_clause([-x[k] for k in sol]); n+=1
    print(len(c), n, round(time.time()-t,2), flush=True)
