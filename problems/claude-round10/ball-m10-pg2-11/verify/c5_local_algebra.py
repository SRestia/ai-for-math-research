# c5: check the explicit algebra in sec 9 bullets
P=11
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%P
    return r
def ev(c,z): return sum(x*pow(z,i,P) for i,x in enumerate(c))%P  # c[i]=coeff Z^i
# (5,5,1,1,1): (Z^2-1)^5 (Z^3+aZ^2+bZ+c)
base=[1]
for _ in range(5): base=mul(base,[P-1,0,1])
sols=[(a,b,c) for a in range(P) for b in range(P) for c in range(P) if all(mul(base,[c,b,a,1])[k]==0 for k in (8,9,10))]
print("(5,5,1,1,1) cubic coeffs (a,b,c):",sols, "roots of Z^3+2Z:",[z for z in range(P) if ev([0,2,0,1],z)==0])
# (5,2^4): Q=Z^4+Z^3+8Z^2+3Z+9
Q=[9,3,8,1,1]; E=mul([0]*5+[1],mul(Q,Q))
print("(5,2^4) a=1: missing coeffs",[E[k] for k in (8,9,10)],"roots of Q:",[z for z in range(P) if ev(Q,z)==0])
sq={x*x%P for x in range(1,P)}; print("2 is square?",2 in sq, "squares",sorted(sq))
# (4,4,3,1,1)
base=[1]
for _ in range(4): base=mul(base,[P-1,0,1])
for tau in (0,2,3,4,5):
    res=[]
    for a in range(P):
        for b in range(P):
            q=[(-a)%P,(4*b-6)%P,4*a%P,b,a,1]
            E=mul(base,q); assert E[8]==E[9]==E[10]==0
            d1=[(i*q[i])%P for i in range(1,6)]; d2=[(i*d1[i])%P for i in range(1,5)]
            if ev(q,tau)==ev(d1,tau)==ev(d2,tau)==0: res.append((a,b,[z for z in range(P) if ev(q,z)==0]))
    print("tau",tau,res)
