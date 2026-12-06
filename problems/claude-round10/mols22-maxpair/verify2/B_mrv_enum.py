# Independent (non-SAT) cross-enumeration of common transversals with MRV DFS in numba.
# usage: python B_mrv_enum.py <part> <nparts>  -> processes row-0 branches j with j % nparts == part
import sys, time, numpy as np, numba as nb
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
OUT=BASE+"verify2/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=np.array(rd(BASE+"FOUND_L.txt")); M=np.array(rd(BASE+"FOUND_M.txt"))
A=np.zeros((N*N,4),np.int64)
for i in range(N):
    for j in range(N): A[i*N+j]=(i,j,L[i,j],M[i,j])
LC=np.zeros((4*N,N),np.int64); fill=np.zeros(4*N,np.int64)
for k in range(N*N):
    for d in range(4):
        ln=d*N+A[k,d]; LC[ln,fill[ln]]=k; fill[ln]+=1
@nb.njit(cache=True)
def run(A,LC,N,k0,out):
    used=np.zeros(4,np.int64)
    stack_cells=np.zeros((N+1,N),np.int64); stack_n=np.zeros(N+1,np.int64); stack_p=np.zeros(N+1,np.int64)
    chosen=np.zeros(N,np.int64)
    for d in range(4): used[d]|=(1<<A[k0,d])
    chosen[0]=k0
    nodes=0; sols=0; depth=1; expand=True
    while True:
        if expand:
            nodes+=1
            if depth==N:
                for t in range(N): out[sols,t]=chosen[t]
                sols+=1
                depth-=1
                if depth<1: break
                k=chosen[depth]
                for d in range(4): used[d]^=(1<<A[k,d])
                expand=False
                continue
            best=-1; bestc=100
            for ln in range(4*N):
                d=ln//N; v=ln%N
                if (used[d]>>v)&1: continue
                c=0
                for t in range(N):
                    k=LC[ln,t]
                    if ((used[0]>>A[k,0])|(used[1]>>A[k,1])|(used[2]>>A[k,2])|(used[3]>>A[k,3]))&1==0: c+=1
                if c<bestc:
                    bestc=c; best=ln
                    if c<=1: break
            n=0
            if bestc>0:
                for t in range(N):
                    k=LC[best,t]
                    if ((used[0]>>A[k,0])|(used[1]>>A[k,1])|(used[2]>>A[k,2])|(used[3]>>A[k,3]))&1==0:
                        stack_cells[depth,n]=k; n+=1
            stack_n[depth]=n; stack_p[depth]=0
        if stack_p[depth]<stack_n[depth]:
            k=stack_cells[depth,stack_p[depth]]; stack_p[depth]+=1
            chosen[depth]=k
            for d in range(4): used[d]|=(1<<A[k,d])
            depth+=1; expand=True
        else:
            depth-=1
            if depth<1: break
            k=chosen[depth]
            for d in range(4): used[d]^=(1<<A[k,d])
            expand=False
    return nodes, sols
part=int(sys.argv[1]); np_=int(sys.argv[2])
js=[j for j in range(N) if j%np_==part]
if len(sys.argv)>3: js=js[:int(sys.argv[3])]
out=np.zeros((200000,N),np.int64)
f=open(OUT+f"B_mrv_part{part}of{np_}.txt","w")
T=time.time()
for j in js:
    t=time.time(); nodes,s=run(A,LC,N,j,out)
    for r in range(s):
        cols=[0]*N
        for k in out[r]: cols[k//N]=k%N
        f.write(",".join(map(str,cols))+"\n")
    f.flush()
    print(f"row0col {j}: sols {s} nodes {nodes} time {time.time()-t:.1f}s total {time.time()-T:.1f}s",flush=True)
f.close()
