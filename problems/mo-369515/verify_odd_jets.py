"""Finite orbit and Taylor certificates for excluding the Stern eigenvalue 3.

Python 3.8+, standard library only. Coordinates of matrices are row major.
"""
from itertools import product
from math import comb


def signed_steps(p):
    half = p // 2
    values = range(-half, half + 1)
    group = sorted(g for g in product(values, repeat=4)
                   if (g[0]*g[3] - g[1]*g[2]) % p == 1
                   and g < tuple(-u for u in g))
    index = {g: i for i, g in enumerate(group)}
    steps = []
    for a, b, c, d in group:
        row = []
        for raw in [(a+c, b+d, c, d), (a, b, a+c, b+d)]:
            reduced = tuple((u+half) % p-half for u in raw)
            sign = 1 if reduced in index else -1
            g = tuple(sign*u for u in reduced)
            row.append((index[g], sign, g, raw))
        steps.append(row)
    return steps


def base_matrix(steps):
    n = len(steps)
    a = [[3*int(i == j) for j in range(n)] for i in range(n)]
    for i, row in enumerate(steps):
        for j, sign, _, _ in row:
            a[i][j] -= sign
    return a


def null_basis(a, p):
    a = [[v % p for v in row] for row in a]
    n = len(a[0])
    pivots = []
    for j in range(n):
        r = len(pivots)
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][j], -1, p)
        a[r] = [v*inv % p for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                c = a[i][j]
                a[i] = [(v-c*w) % p for v, w in zip(a[i], a[r])]
        pivots.append(j)
    basis = []
    for j in range(n):
        if j in pivots:
            continue
        v = [0]*n
        v[j] = 1
        for i, pi in enumerate(pivots):
            v[pi] = -a[i][j] % p
        basis.append(v)
    return basis


def jet_at(p, exponent, weight, parameter=0):
    """Matrix of the truncated orbit action at t^q=parameter over Z/p^exponent."""
    q, modulus = p**(exponent-1), p**exponent
    steps = signed_steps(p)
    size = len(steps)*q
    mat = [[3*int(i == j) for j in range(size)] for i in range(size)]
    for i, row in enumerate(steps):
        for j, sign, (u,v,w,z), (s,t,r,l) in row:
            factor = sign * pow((u*z-v*w) % modulus, -1, modulus)
            a,b,c,d = [factor*h % modulus for h in
                       (z*s-v*r, z*t-v*l, u*r-w*s, u*l-w*t)]
            assert (a%p,b%p,c%p,d%p) == (1,0,0,1)
            for k in range(q):
                power = weight-k
                choose = 1
                for y in range(exponent):
                    cy = choose * pow(c,y,modulus)*pow(d,power-y,modulus) % modulus
                    if cy:
                        for x in range(k+1):
                            cx = comb(k,x)*pow(a,x,modulus)*pow(b,k-x,modulus)
                            position = x+y
                            value = cx*cy*pow(parameter,position//q,modulus)
                            mat[i*q+position%q][j*q+k] -= sign*(value % modulus)
                    choose = choose*(power-y)//(y+1)
    return [[v % modulus for v in row] for row in mat]


def elementary_layers(mat, p, exponent):
    """Counts invariant factors of each valuation 0,...,exponent (last capped)."""
    a = [row[:] for row in mat]
    modulus, n, start = p**exponent, len(a), 0
    layers = []
    for _ in range(exponent):
        old = start
        while start < n:
            pivot = next(((i,j) for i in range(start,n) for j in range(start,n)
                          if a[i][j] % p), None)
            if pivot is None:
                break
            pi,pj = pivot
            a[start],a[pi] = a[pi],a[start]
            if pj != start:
                for row in a:
                    row[start],row[pj] = row[pj],row[start]
            pr = a[start]
            inv = pow(pr[start],-1,modulus)
            for i in range(start+1,n):
                coeff = -a[i][start]*inv % modulus
                if coeff:
                    a[i][start+1:] = [(v+coeff*w)%modulus
                                      for v,w in zip(a[i][start+1:],pr[start+1:])]
            start += 1
        layers.append(start-old)
        for i in range(start,n):
            a[i][start:] = [v//p for v in a[i][start:]]
        modulus //= p
    return layers+[n-start]


def first_obstruction(p, weight):
    """Returns coefficient matrices A,B of the first obstruction A+T*B."""
    steps = signed_steps(p)
    m = base_matrix(steps)
    K = null_basis(m,p)
    C = null_basis(list(zip(*m)),p)
    h = len(K)
    assert len(C) == h
    # The repeated kernel vectors for the monomials t^j account for the
    # diagonal blocks of the order-p obstruction.
    const = [[0]*(p*h) for _ in range(p*h)]
    linear = [[0]*(p*h) for _ in range(p*h)]
    for alpha,covec in enumerate(C):
        for beta,kvec in enumerate(K):
            P,ders = 0,[0]*4
            for i,row in enumerate(steps):
                lift = 3*kvec[i]-sum(sg*kvec[g] for g,sg,_,_ in row)
                assert lift % p == 0
                P += covec[i]*(lift//p)
                for g,sg,(a,b,c,d),raw in row:
                    u,v,w,z = [(x-sg*y)//p for x,y in zip(raw,(a,b,c,d))]
                    H = [d*u-b*w,d*v-b*z,a*w-c*u,a*z-c*v]
                    for n,coef in enumerate(H):
                        ders[n] += covec[i]*kvec[g]*coef
            a,b,c,d = ders
            for j in range(p):
                for power,coef in ((j,P-j*a-(weight-j)*d),
                                   (j-1,-j*b),(j+1,-(weight-j)*c)):
                    if power >= 0:
                        out = linear if power >= p else const
                        out[(power%p)*h+alpha][j*h+beta] += coef
    return const,linear


def rank_at_f9(a,b,t):
    # Encode x+y*i as x+3*y, with i^2=-1 over F_3.
    def add(x,y):
        return (x%3+y%3)%3 + 3*((x//3+y//3)%3)
    def mul(x,y):
        return (x%3*(y%3)-(x//3)*(y//3))%3 + 3*((x%3*(y//3)+(x//3)*(y%3))%3)
    m = [[add(i%3,mul(j%3,t)) for i,j in zip(r,s)] for r,s in zip(a,b)]
    k = 0
    for j in range(len(m[0])):
        t = next((i for i in range(k,len(m)) if m[i][j]),None)
        if t is None:
            continue
        m[k],m[t] = m[t],m[k]
        inv = next(x for x in range(1,9) if mul(x,m[k][j])==1)
        for i in range(k+1,len(m)):
            c = mul(2,mul(inv,m[i][j]))
            m[i] = [add(x,mul(c,y)) for x,y in zip(m[i],m[k])]
        k += 1
    return k


if __name__ == '__main__':
    a,b = first_obstruction(3,2)
    ranks = [rank_at_f9(a,b,t) for t in range(9)]
    assert len(a)==12 and ranks==[6]*9
    print('F_9 ranks of the 12 x 12 first obstruction:',ranks)
    for p,e,weights,expected in [(5,2,[4],[270,30,0]),
                                 (3,3,[2,5,8],[72,18,18,0])]:
        for w in weights:
            layers = elementary_layers(jet_at(p,e,w),p,e)
            assert layers == expected
            print(p,e,w,layers)
