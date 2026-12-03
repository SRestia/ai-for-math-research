"""Nine surviving labelled isogeny-Selmer classes for the first positive outer triple."""
from itertools import product
from math import prod,isqrt
from fractions import Fraction

F=((2,1),(7,2),(13,1),(37,1),(59,2),(73,1),(103,1),(12589,2))
N=195531948127362286622


def run():
    assert all(not any(p%j==0 for j in range(2,isqrt(p)+1)) for p,e in F)
    assert N==prod(p**e for p,e in F)
    pairs=[(Fraction(a,d),Fraction(b,d)) for a,b,d in ((5,3,2),(8,1,3),(92,33,35))]
    assert all(a**3+b**3==19 for a,b in pairs)
    d,e,f=[a**3-b**3 for a,b in pairs];n0=abs(2*d*(1-(d/e)**2)/f)
    assert n0==Fraction(104083650125,126659842528)
    from math import gcd
    def cube_root(k):
        a,b=0,1
        while b**3<k:b*=2
        while b-a>1:
            m=(a+b)//2
            if m**3<k:a=m
            else:b=m
        assert b**3==k;return b
    sc=Fraction(cube_root((n0/N).numerator),cube_root((n0/N).denominator));print('inner scaling',sc)
    counts={};cub9=list(product((0,1,-1),repeat=3));cub9=[t for t in cub9 if t!=(0,0,0)]
    for slots in product(range(3),repeat=len(F)):
        ABC=[prod(p**e for (p,e),j in zip(F,slots)if j==i)for i in range(3)]
        if not any(sum(x*y for x,y in zip(ABC,t))%9==0 for t in cub9):continue
        for (p,e),i in zip(F,slots):
            if p%3!=1:continue
            b,c=ABC[(i+1)%3],ABC[(i+2)%3]
            if pow(-b*pow(c,-1,p)%p,(p-1)//3,p)!=1:break
        else:
            key=tuple(sorted(ABC));counts[key]=counts.get(key,0)+1
    assert counts=={(1,1,N):3,(73,2678,1000194114025813):6}
    print('surviving labelled classes',counts)

if __name__=='__main__':run()
