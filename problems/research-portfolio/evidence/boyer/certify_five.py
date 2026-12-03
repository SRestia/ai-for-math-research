"""A rational contraction certificate for a positive algebraic 5-by-5 square."""
import sympy as sp


center_numerators = [
    1336088758103,985182593194,672000000000,1036963229206,436503556492,
    642353862893,448225080097,935000000000,1170154151610,1271005042396,
    900000072879,1122000000000,1099454522069,369625816207,975657725841,
    459000000000,631330463704,1321807274531,926999181611,1127601217150,
    1129295443121,1280000000000,438476340396,962995758362,655970595116,
]
fixed={2,7,11,15,21}


def verify():
    c=[sp.Rational(x,10**12)for x in center_numerators]; free=[j for j in range(25)if j not in fixed]
    rows=[tuple(range(5*i,5*i+5)) for i in range(5)];cols=list(zip(*rows));lines=rows+cols[:-1]+[(0,6,12,18,24),(4,8,12,16,20)]
    adds=[sum(c[j] for j in l)for l in lines];prods=[sp.prod(c[j] for j in l)for l in lines]
    F=sp.Matrix([s-adds[0]for s in adds[1:]]+[p-prods[0]for p in prods[1:]])
    J=sp.Matrix([[int(j in l)-int(j in lines[0])for j in free]for l in lines[1:]]+
                [[((p if j in l else 0)-(prods[0]if j in lines[0]else 0))/c[j]for j in free]for l,p in zip(lines[1:],prods[1:])]);
    A=J.inv(); error=max(abs(z)for z in A*F);norm=max(sum(abs(v)for v in A.row(i))for i in range(20))
    gap=min(b-a for a,b in zip(sorted(c),sorted(c)[1:]));radius=sp.Rational(1,10**8)
    assert min(c)-radius>0 and max(c)+radius<2 and gap>2*radius
    assert error<sp.Rational(1,10**11) and norm<1000
    # Each line product of five entries has 20 nonzero ordered second derivatives, each at most 2^3.
    # Our equations are differences of two products, hence an infinity-norm Jacobian Lipschitz bound of 320.
    lipschitz=norm*320*radius
    assert lipschitz<sp.Rational(1,100) and error+lipschitz*radius<radius
    print('exact inequalities verified; approximate diagnostics',float(error),float(norm),float(lipschitz),float(gap))


if __name__=='__main__':verify()
