# A complete three-descent on the first six-by-six cube-square candidate

For the three presentations (5,3)/2, (8,1)/3 and (92,33)/35 of the common positive cube sum 19, the [order-six diagonal construction](fixed-fiber-existence-and-construction.md) calls for a point of infinite order on the Fermat cubic of cube-free parameter

```
n=195531948127362286622=2·7²·13·37·59²·73·103·12589².
```

The full 3-Selmer group of its elliptic curve E over Q has order three. Its full 3-primary Selmer group consequently has Z₃-corank one. This computation uses only rational arithmetic, local Tamagawa numbers, and an enumeration of 6561 finite classes. No analytic rank computation or number-field class group bound enters it.

## The two isogenies

Write A for y²+ny=x³, given in short coordinates by Y²=X³+16n². The change of variables is X=4x, Y=8y+4n. The point T=(0,0) in the first model generates a rational group of order three. Its Vélu isogeny φ maps to E given by Y²=X³−432n². Denote the dual by ψ. Then \(A{[\phi]}(\mathbf Q)\) has order three and \(E{[\psi]}(\mathbf Q)\) is trivial. In fact \(E{[3]}(\mathbf Q)\) is trivial. The 3-division polynomial requires X=0 or X³=1728n². The first yields a negative square and the second is impossible by the prime valuations of n.

The divisor of the function y on A is 3(T)−3(O). The ψ-isogeny Kummer map is represented by y up to inversion, with the usual extension at these marked points. For a class c in Q×/Q×³ its associated cubic is c²u³+cnw³−v³=0. This follows by writing y=cu³/w³ and y+n=c⁻¹v³/w³ in the identity y(y+n)=x³. The local solubility of this projective cubic is the defining test for the ψ-Selmer class. A prime outside n dividing c to order one or two gives three different valuations modulo three for its terms, excluding a local point.

For pᵉ exactly dividing n put h=vₚ(c) mod 3. In the three coefficients above the exponents modulo three are (2h,h+e,0). If h=0, after scaling the one occurrence of e is in the second position. When h=e the first and second exponents equal 2e, and a common scaling leaves just the third exponent e. When h=−e just the first exponent is e. Absorb cubes in the variables, and absorb signs in their signs. Thus c corresponds bijectively to a labelled partition of the eight entire prime powers into three pairwise coprime positive coefficients a,b,d, with abd=n and cubic au³+bv³+dw³=0.

At any prime p dividing a, the other two coordinates v,w of a primitive p-adic solution must be units. Otherwise the a-term has unique lowest valuation. Therefore −b/d must be a cube residue modulo p. Impose this for every label and every p≡1 modulo 3. At 3 every primitive solution must also yield a nonzero ternary tuple of cube residues modulo 9, each in {−1,0,1}. These necessary tests leave just three permutations of (1,1,n) and six permutations of (73,2678,1000194114025813). Hence #Sel^ψ(E)≤9. The [standard-library verifier](boyer_six_three_selmer.py) checks all 3⁸ classes, the outer cube equations and the rational twist scaling.

## The Selmer ratio

In the short equations the normalized Vélu map has differential scaling one. For both curves the local minimal change from the displayed short coordinates has scaling factor two at 2 and one at every other prime. Thus the quotient of minimal differential scalings for φ is one. Both real groups are connected and the real kernel has order three. The archimedean ratio is 1/3. Tate's algorithm gives

| Prime | 2 | 3 | 7 | 13 | 37 | 59 | 73 | 103 | 12589 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cₚ(A) | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| cₚ(E) | 1 | 2 | 3 | 3 | 3 | 1 | 3 | 3 | 3 |

Every other prime has good reduction. The global isogeny Selmer ratio formula includes the global kernel quotient 3. Consequently

```
#Sel^φ(A) / #Sel^ψ(E) = 3 · (1/3) · 1458/13122 = 1/9.
```

The upper bound nine and the trivial class in Sel^φ(A) force #Sel^ψ(E)=9 and #Sel^φ(A)=1. In the isogeny exact sequence the image of \(A{[\phi]}(\mathbf Q)\) inside Sel^ψ(E) has size three because \(E{[3]}(\mathbf Q)\)=0. The quotient injects into Sel³(E) and the remaining quotient injects into Sel^φ(A). This proves #Sel³(E)=3. A convenient reference for the global ratio and its local factors is [Bhargava, Klagsbrun, Lemke Oliver and Shnidman, §2](https://arxiv.org/abs/1904.00116).

As \(E{[3]}(\mathbf Q)\)=0, the group Sel³(E) identifies with the subgroup killed by three in Sel₃∞(E). The finite quotient by the divisible part has even 3-rank by the Cassels–Tate pairing. Thus corank₃ Sel₃∞(E)=1. Alternatively, the upper bound is one, and the proven 3-parity theorem gives odd corank from root number −1.

The use of the rank-one converse and the point-to-square map is detailed in the [fixed-fiber argument](fixed-fiber-existence-and-construction.md).

```
python boyer_six_three_selmer.py
# PARI/GP
n=195531948127362286622;
A=ellinit([0,0,0,0,16*n^2]); E=ellinit([0,0,0,0,-432*n^2]);
ellminimalmodel(A,&a); ellminimalmodel(E,&b); [a,b]
[ellglobalred(A)[3],ellglobalred(E)[3],ellrootno(E)]
vector(9,i,my(p=[2,3,7,13,37,59,73,103,12589][i]);[p,elllocalred(A,p)[4],elllocalred(E,p)[4]])
```
