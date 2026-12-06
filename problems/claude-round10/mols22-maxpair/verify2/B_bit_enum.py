# Independent (non-SAT) enumeration of common transversals: bitset MRV DFS in numba.
# Cells k=i*22+j as 484-bit sets in 8 uint64 words. Choosing cell k removes every cell sharing
# row, column, L-symbol or M-symbol with k. Branch on the uncovered line (row/col/Lsym/Msym)
# with the fewest available cells; a line with 0 available cells => dead end.
# usage: python B_bit_enum.py <part> <nparts> [maxbranches]
import sys, time, numpy as np, numba as nb
N=22; W=8
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
OUT=BASE+"verify2/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=np.array(rd(BASE+"FOUND_L.txt")); M=np.array(rd(BASE+"FOUND_M.txt"))
attr=[(k//N, k%N, L[k//N,k%N], M[k//N,k%N]) for k in range(N*N)]
LINEM=np.zeros((4*N,W),np.uint64); KILL=np.zeros((N*N,W),np.uint64); CL=np.zeros((N*N,4),np.int64)
def setb(arr,k): arr[k>>6]|=np.uint64(1)<<np.uint64(k&63)
for k in range(N*N):
    for d in range(4):
        setb(LINEM[d*N+attr[k][d]],k); CL[k,d]=d*N+attr[k][d]
for k in range(N*N):
    for k2 in range(N*N):
        if any(attr[k][d]==attr[k2][d] for d in range(4)): setb(KILL[k],k2)
@nb.njit(inline='always')
def pc(x):
    x = x - ((x >> np.uint64(1)) & np.uint64(0x5555555555555555))
    x = (x & np.uint64(0x3333333333333333)) + ((x >> np.uint64(2)) & np.uint64(0x3333333333333333))
    x = (x + (x >> np.uint64(4))) & np.uint64(0x0F0F0F0F0F0F0F0F)
    return (x * np.uint64(0x0101010101010101)) >> np.uint64(56)
@nb.njit(cache=True)
def run(LINEM,KILL,CL,N,k0,out):
    W=8
    av=np.zeros((N+1,W),np.uint64); lused=np.zeros(4*N,np.int64)
    for w in range(W):
        for ln in range(4*N): av[0,w]|=LINEM[ln,w]
    stack_cells=np.zeros((N+1,N),np.int64); stack_n=np.zeros(N+1,np.int64); stack_p=np.zeros(N+1,np.int64)
    chosen=np.zeros(N,np.int64)
    # depth 0: fixed choice k0
    chosen[0]=k0
    for w in range(W): av[1,w]=av[0,w]&~KILL[k0,w]
    for d in range(4): lused[CL[k0,d]]=1
    nodes=0; sols=0; depth=1; expand=True
    while True:
        if expand:
            nodes+=1
            if depth==N:
                for t in range(N): out[sols,t]=chosen[t]
                sols+=1
                expand=False
                depth-=1
                k=chosen[depth]
                for d in range(4): lused[CL[k,d]]=0
                continue
            best=-1; bestc=100
            for ln in range(4*N):
                if lused[ln]: continue
                c=0
                for w in range(W): c+=pc(av[depth,w]&LINEM[ln,w])
                if c<bestc:
                    bestc=c; best=ln
                    if c<=1: break
            n=0
            if bestc>0:
                for w in range(W):
                    x=av[depth,w]&LINEM[best,w]
                    while x:
                        b=0
                        y=x
                        while (y&np.uint64(1))==0:
                            y>>=np.uint64(1); b+=1
                        stack_cells[depth,n]=w*64+b; n+=1
                        x&=x-np.uint64(1)
            stack_n[depth]=n; stack_p[depth]=0
        if stack_p[depth]<stack_n[depth]:
            k=stack_cells[depth,stack_p[depth]]; stack_p[depth]+=1
            chosen[depth]=k
            for w in range(W): av[depth+1,w]=av[depth,w]&~KILL[k,w]
            for d in range(4): lused[CL[k,d]]=1
            depth+=1; expand=True
        else:
            depth-=1
            if depth<1: break
            k=chosen[depth]
            for d in range(4): lused[CL[k,d]]=0
            expand=False
    return nodes, sols
part=int(sys.argv[1]); np_=int(sys.argv[2])
js=[j for j in range(N) if j%np_==part]
if len(sys.argv)>3: js=js[:int(sys.argv[3])]
out=np.zeros((200000,N),np.int64)
f=open(OUT+f"B_bit_part{part}of{np_}.txt","w")
T=time.time()
for j in js:
    t=time.time(); nodes,s=run(LINEM,KILL,CL,N,j,out)   # cell (0,j) has index j
    for r in range(s):
        cols=[0]*N
        for k in out[r]: cols[k//N]=k%N
        assert sorted(cols)==list(range(N))
        assert sorted(L[i,cols[i]] for i in range(N))==list(range(N))
        assert sorted(M[i,cols[i]] for i in range(N))==list(range(N))
        f.write(",".join(map(str,cols))+"\n")
    f.flush()
    print(f"row0col {j}: sols {s} nodes {nodes} time {time.time()-t:.1f}s total {time.time()-T:.1f}s",flush=True)
f.close()
