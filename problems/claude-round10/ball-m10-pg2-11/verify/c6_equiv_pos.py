# c6: positive-instance equivalence test of model (8), generalized size N and upper bound
import random, runpy
g = runpy.run_path('c6_sec10_11.py', run_name='lib') if False else None
import itertools
p=11; F=range(p)
def norm(v):
    v=[x%p for x in v]
    for x in v:
        if x:
            i=pow(x,p-2,p); return tuple(y*i%p for y in v)
pts=sorted({norm(v) for v in itertools.product(F,repeat=3) if any(v)})
lp={l:frozenset(P for P in pts if sum(a*c for a,c in zip(P,l))%p==0) for l in pts}
L=norm((1,0,0)); M=norm((0,1,0)); P0=(0,0,1)
Up=lambda u:norm((0,1,u)); Vp=lambda v:norm((1,0,v)); Xp=lambda l,z:norm((1,l,z))
def direct(B,N,t,s,c,ub):
    if len(B)!=N or len(B&lp[L])!=t or len(B&lp[M])!=s or (P0 in B)!=bool(c): return False
    return all(2<=len(B&lp[l])<=ub for l in pts if l not in (L,M))
def model(B,N,t,s,c,ub):
    U={u for u in F if Up(u) in B}; V={v for v in F if Vp(v) in B}
    x={(l,z):int(Xp(l,z) in B) for l in range(1,p) for z in F}
    if int(P0 in B)!=c or len(U)!=t-c or len(V)!=s-c or sum(x.values())!=N-t-s+c: return False
    if any(not(2<=c+sum(x[l,z] for z in F)<=ub) for l in range(1,p)): return False
    return all(2<=(u in U)+(v in V)+sum(x[l,(u*l+v)%p] for l in range(1,p))<=ub for u in F for v in F)
random.seed(7); pos=0; tot=0
for trial in range(4000):
    N=random.choice([45,55,65,75])
    B=set(random.sample(pts,N))
    t=len(B&lp[L]); s=len(B&lp[M]); c=int(P0 in B)
    for ub in (12, max(len(B&lp[l]) for l in pts if l not in (L,M)), random.randint(5,12)):
        a=direct(B,N,t,s,c,ub); b2=model(B,N,t,s,c,ub)
        assert a==b2; tot+=1; pos+=a
# also 33-point triangle (three sides) placed with L, M two sides
tri=lp[L]|lp[M]|lp[norm((0,0,1))]
t=len(tri&lp[L]); s=len(tri&lp[M]); c=int(P0 in tri)
print('triangle', len(tri), t, s, c, direct(tri,33,t,s,c,12), model(tri,33,t,s,c,12))
print('trials',tot,'positives',pos)
