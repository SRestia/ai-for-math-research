# Gauge only (not the SAT route): MRV DFS node count + transversal count, numba.
import time, numpy as np, numba as nb
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=np.array(rd(BASE+"FOUND_L.txt")); M=np.array(rd(BASE+"FOUND_M.txt"))
# cells: index k=i*N+j ; attrs (row, col, L, M)
A=np.zeros((N*N,4),np.int64)
for i in range(N):
    for j in range(N): A[i*N+j]=(i,j,L[i,j],M[i,j])
# lines: 4*N lines, each list of 22 cells
LC=np.zeros((4*N,N),np.int64); fill=np.zeros(4*N,np.int64)
for k in range(N*N):
    for d in range(4):
        ln=d*N+A[k,d]; LC[ln,fill[ln]]=k; fill[ln]+=1
@nb.njit(cache=True)
def run(A,LC,N):
    used=np.zeros(4,np.int64)  # bitmasks per dimension
    stack_cells=np.zeros((N+1,N),np.int64); stack_n=np.zeros(N+1,np.int64); stack_p=np.zeros(N+1,np.int64)
    chosen=np.zeros(N,np.int64)
    nodes=0; sols=0
    depth=0
    # expand at depth
    expand=True
    while True:
        if expand:
            nodes+=1
            if depth==N:
                sols+=1; expand=False; depth-=1; 
                if depth<0: break
                # undo chosen[depth]
                k=chosen[depth]
                for d in range(4): used[d]^=(1<<A[k,d])
                continue
            best=-1; bestc=100
            for ln in range(4*N):
                d=ln//N; v=ln%N
                if used[d]>>v &1: continue
                c=0
                for t in range(N):
                    k=LC[ln,t]
                    ok=True
                    for e in range(4):
                        if used[e]>>A[k,e] &1: ok=False; break
                    if ok: c+=1
                if c<bestc:
                    bestc=c; best=ln
                    if c==0: break
            n=0
            if bestc>0:
                for t in range(N):
                    k=LC[best,t]; ok=True
                    for e in range(4):
                        if used[e]>>A[k,e] &1: ok=False; break
                    if ok: stack_cells[depth,n]=k; n+=1
            stack_n[depth]=n; stack_p[depth]=0
        # take next branch at depth
        if stack_p[depth]<stack_n[depth]:
            k=stack_cells[depth,stack_p[depth]]; stack_p[depth]+=1
            chosen[depth]=k
            for d in range(4): used[d]|=(1<<A[k,d])
            depth+=1; expand=True
        else:
            depth-=1
            if depth<0: break
            k=chosen[depth]
            for d in range(4): used[d]^=(1<<A[k,d])
            expand=False
    return nodes, sols
t=time.time(); print(run(A,LC,N), round(time.time()-t,1))
