# Referee c2: checks of sections 1-3 of gpt_theory_1.md (arithmetic, forbidden monomials,
# spectrum parametrization, plus a sanity test of the local-lemma machinery on the 1-fold analogue).
from math import comb, ceil, floor
import itertools, random
q=11
for b in (31,32):
    D=12*b-266; T2=b*(b-1)-48*b+798; T=T2//2; k=b-24
    print("b",b,"D",D,"T",T,"sum e^2",T2+D,"outer",b-24,"inner",b-24+11,"k",k,"3D<sum e^2",3*D<T2+D)
    # forbidden monomials of S*G_P
    N=23+k; n=11+k
    forb=[A for A in range(N+1) if A//11+(N-A)//11<2]
    def coef(A):  # coefficient of X^A Y^{N-A} in (X^11Y - XY^11)*sum c_i X^i Y^{n-i}
        t=[]
        if 0<=A-11<=n: t.append("+c%d"%(A-11))
        if 0<=A-1<=n: t.append("-c%d"%(A-1))
        return "".join(t)
    print("  deg SG",N,"forbidden A",forb,[coef(A) for A in forb])
    # brute force: enumerate all small spectra y_0..y_k satisfying moments; compare with parametrization
    a=k
    print("  x2 lower bound with a=k:",133-D+ceil(T2/a))
# x2 upper by Cauchy
for b,se2 in ((31,346),(32,372)):
    D=12*b-266
    m=next(m for m in range(1,134) if D*D<=m*se2)
    print("b",b,"x2<=",133-m)
# 32 lower bound with y8<=1: sum e^2 -8D +7(133-y0) <= 7
print("32 x2>=",ceil((372-8*118+7*133-7)/7))
# parametrization check vs brute (small random)
def check_param(D,T,J):
    cnt=0
    for ys in itertools.product(range(4),repeat=J-2):
        yj={j:ys[j-3] for j in range(3,J+1)}
        y2=T-sum(comb(j,2)*yj[j] for j in yj)
        y1=D-2*T+sum(j*(j-2)*yj[j] for j in yj)
        y0=133-D+T-sum(comb(j-1,2)*yj[j] for j in yj)
        allv={0:y0,1:y1,2:y2,**yj}
        assert sum(allv.values())==133 and sum(j*v for j,v in allv.items())==D and sum(comb(j,2)*v for j,v in allv.items())==T
        cnt+=1
    return cnt
print("param identities ok",check_param(106,120,7),check_param(118,127,8))
# Sanity test of machinery on 1-fold analogue: projective triangle in PG(2,11).
p=11
def norm(v):
    for c in v:
        if c%p:
            inv=pow(c,p-2,p); return tuple(x*inv%p for x in v)
pts=sorted({norm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
# projective triangle: points (0,1,-s),(−s,0,1),(1,−s,0) for s nonzero squares
sq={x*x%p for x in range(1,p)}
tri=set()
for s in sq:
    tri.add(norm((0,1,(-s)%p))); tri.add(norm(((-s)%p,0,1))); tri.add(norm((1,(-s)%p,0)))
tri|={norm((1,0,0)),norm((0,1,0)),norm((0,0,1))}
lines=pts
def on(P,L): return sum(a*b for a,b in zip(P,L))%p==0
assert all(any(on(P,L) for P in tri) for L in lines), "not blocking"
print("projective triangle size",len(tri))
# polynomial arithmetic: binary forms as dict exponent_of_X -> coef, degree fixed
def mulform(f,g):
    h={}
    for i,a in f.items():
        for j,c in g.items():
            h[i+j]=(h.get(i+j,0)+a*c)%p
    return {i:c for i,c in h.items() if c}
def test_point(B,P,mult):
    # choose projective coordinates with P=(0:0:1): find matrix M with M*P = e3
    import random
    while True:
        Mx=[[random.randrange(p) for _ in range(3)] for _ in range(3)]
        # det
        d=(Mx[0][0]*(Mx[1][1]*Mx[2][2]-Mx[1][2]*Mx[2][1])-Mx[0][1]*(Mx[1][0]*Mx[2][2]-Mx[1][2]*Mx[2][0])+Mx[0][2]*(Mx[1][0]*Mx[2][1]-Mx[1][1]*Mx[2][0]))%p
        if d==0: continue
        img=norm(tuple(sum(Mx[i][j]*P[j] for j in range(3))%p for i in range(3)))
        if img==(0,0,1): break
    Bt=[norm(tuple(sum(Mx[i][j]*Q[j] for j in range(3))%p for i in range(3))) for Q in B]
    Pt=(0,0,1)
    # F^top = prod over Q != P of (q0 X + q1 Y); G = prod over lines through P of ell^{|M∩B|-mult}
    Ftop={0:1}
    for Q in Bt:
        if Q==Pt: continue
        Ftop=mulform(Ftop,{1:Q[0],0:Q[1]})
    deg=len(Bt)-1
    # forbidden in I^mult
    bad=[A for A,c in Ftop.items() if A//11+(deg-A)//11<mult]
    return bad,deg
random.seed(1)
for P in list(tri)[:6]:
    print(" 1-fold test P",P,"bad monomials",test_point(list(tri),P,1))
# negative control: replace one triangle point by a random other point (set no longer blocking)
random.seed(2)
tl=list(tri)
for trial in range(3):
    B=tl[:]; B[trial+3]=random.choice([x for x in pts if x not in tri])
    blocking=all(any(on(Q,L) for Q in B) for L in lines)
    print(" control blocking=",blocking,"bad",test_point(B,B[0],1)[0][:6])
