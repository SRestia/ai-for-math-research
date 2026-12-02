"""Further mod-81 certificate. Install python-flint to run this check."""
from flint import fmpz_mod_poly_ctx
from verify_odd_jets import jet_at, elementary_layers


def generic_layers(p, exponent, weight, extension_degree):
    base = jet_at(p,exponent,weight,0)
    one = jet_at(p,exponent,weight,1)
    size = len(base)
    varcols = [j for j in range(size) if any((one[i][j]-base[i][j]) % (p**exponent)
                                               for i in range(size))]
    assert len(varcols) < extension_degree
    field = fmpz_mod_poly_ctx(p)
    F = field.gen()**extension_degree + field.gen()**6 + 2
    assert F.is_irreducible()
    modulus = p**exponent
    ring = fmpz_mod_poly_ctx(modulus)
    t = ring.gen()
    poly = t**extension_degree+t**6+2
    A = [[ring([u,v-u]) for u,v in zip(r,s)] for r,s in zip(base,one)]
    k=0
    counts=[]
    def red(x):
        return field([int(z)%p for z in x.coeffs()])
    for step in range(exponent):
        old=k
        while k<size:
            entry = next(((i,j) for i in range(k,size) for j in range(k,size)
                          if A[i][j] and red(A[i][j])),None)
            if entry is None:
                break
            i,j=entry
            A[k],A[i]=A[i],A[k]
            if k!=j:
                for row in A:
                    row[k],row[j]=row[j],row[k]
            u=A[k][k]
            inv=ring([int(c) for c in red(u).inverse_mod(F).coeffs()])
            for _ in range(exponent.bit_length()):
                inv=(inv*(2-u*inv))%poly
            assert (inv*u)%poly==1
            pivotrow=A[k]
            nonzero=[j for j in range(k+1,size) if pivotrow[j]]
            for i in range(k+1,size):
                if A[i][k]:
                    c=(A[i][k]*inv)%poly
                    for j in nonzero:
                        A[i][j]-=(c*pivotrow[j])%poly
            k+=1
        counts.append(k-old)
        if step+1<exponent:
            modulus//=p
            ring=fmpz_mod_poly_ctx(modulus)
            t=ring.gen();poly=t**extension_degree+t**6+2
            for i in range(k,size):
                for j in range(k,size):
                    co=[int(v) for v in A[i][j].coeffs()]
                    assert all(v%p==0 for v in co)
                    A[i][j]=ring([v//p for v in co])
    return counts+[size-k]


if __name__=='__main__':
    for w in [0,3,4,7]:
        result=generic_layers(3,3,w,25)
        assert result==[72,18,9,9]
        print('generic mod 27',w,result,flush=True)
    for w in range(27):
        if w%9 not in [0,3,4,7]:
            continue
        result=elementary_layers(jet_at(3,4,w),3,4)
        assert result==[216,54,27,27,0]
        print('at T=0 mod 81',w,result,flush=True)

    for w in [10,15]:
        result=generic_layers(3,4,w,37)
        assert result==[216,54,27,0,27]
        print('generic mod 81',w,result,flush=True)
    for w in range(81):
        if w%27 not in [10,15]:
            continue
        result=elementary_layers(jet_at(3,5,w),3,5)
        assert result==[648,162,81,0,81,0]
        print('at T=0 mod 243',w,result,flush=True)

    for w in [1,2]:
        result=generic_layers(5,2,w,61)
        assert result==[270,25,5]
        print('generic mod 25',w,result,flush=True)
    for w in [2,7,16,21]:
        result=elementary_layers(jet_at(5,3,w),5,3)
        assert result==[1350,125,25,0]
        print('at T=0 mod 125',w,result,flush=True)
