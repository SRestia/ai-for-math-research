import sys, time
N=22
BASE="G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
def rd(p): return [list(map(int,l.split())) for l in open(p) if l.strip()]
L=rd(BASE+"FOUND_L.txt"); M=rd(BASE+"FOUND_M.txt")
K=int(sys.argv[1])
cnt=[0]*(K+1)
def dfs(i,cm,lm,mm):
    cnt[i]+=1
    if i==K: return
    for j in range(N):
        a=1<<j; b=1<<L[i][j]; c=1<<M[i][j]
        if not(cm&a or lm&b or mm&c): dfs(i+1,cm|a,lm|b,mm|c)
t=time.time(); dfs(0,0,0,0); print(cnt, round(time.time()-t,1))
