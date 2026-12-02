# Odd-degree exclusions at primes three and five

Let $\Phi f(x,y)=f(x+y,y)+f(x,x+y)$ on homogeneous binary forms of odd degree $d$. Then $3$ is absent from its spectrum whenever $d\equiv-1\pmod3$ or $d\equiv-1\pmod5$. These restrictions include both reversal sectors. Combined with the [modulo-two proof](odd-three.md), any additional $3$-eigenform must be reversal-symmetric and must have degree $d>1$ satisfying $d\equiv1\pmod4$, $d\not\equiv2\pmod3$, and $d\not\equiv4\pmod5$. The first two exclusions use finite matrices of sizes at most 300, independent of $d$. Further precision in the final two sections reduces the allowed degrees to four residues modulo 27 and sixteen residues modulo 25, using matrices of size at most 1500. The [standard-library certificate](verify_odd_jets.py) constructs the matrices and verifies their ranks by elimination.

## A finite orbit of polynomials

An integral eigenvalue on a rational matrix has a rational eigenvector, so choose a primitive integral eigenform $f$. Put $U(x,y)=(x+y,y)$ and $L(x,y)=(x,x+y)$. For $p=3,5$ choose one balanced-entry integer lift $g$ of each element of $\mathrm{SL}_2(\mathbb F_p)/\{\pm I\}$, taking the lexicographically smaller of the two balanced residues. There are respectively 12 and 60 representatives. Let $v_g(t)=f(g(t,1))$. This family is primitive modulo $p$, since the identity class is represented by $-I$.

Given $V=U,L$ and $g$, let $h$ and $\sigma\in\{\pm1\}$ be chosen so that $Vg\equiv\sigma h\pmod p$. The matrix $H=\sigma h^{-1}Vg$ has $p$-integral entries and is the identity modulo $p$. Write $H=\left(\begin{smallmatrix}a&b\\ c&z\end{smallmatrix}\right)$. Then by odd homogeneity,
$$
 f(Vg(t,1))=\sigma(ct+z)^d v_h\left(\frac{at+b}{ct+z}\right).
$$
Fix $e\ge2$ and put $q=p^{e-1}$, $T=t^q$. Modulo $p^e$, the denominator $ct+z$ is $1$ modulo $p$ and therefore invertible as a polynomial. Its $q$-th power is $1$. The argument $(at+b)/(ct+z)$ is $t$ modulo $p$, so its $q$-th power is $T$ modulo $p^e$ by the binomial theorem. Thus the displayed substitution is linear over $(\mathbb Z/p^e)[T]$ on the free basis $1,t,\ldots,t^{q-1}$ and uses only $d$ modulo $q$ in its prefactor. At $T=0$ its column $j$ consists simply of the coefficients of
$$
 (at+b)^j(ct+z)^{d-j}\pmod{(p^e,t^q)}.
$$
Negative exponents use the binomial series of the unit $ct+z$.

The equation $3v_g=f(Ug(t,1))+f(Lg(t,1))$ now gives a square matrix $A_e(T)$ over $(\mathbb Z/p^e)[T]$. Its reduction modulo $p$ is $q$ copies of the same constant matrix $M$, where $M_{g,g}$ starts at $3$ and each signed transition $g\mapsto h$ subtracts $\sigma$ from $M_{g,h}$. Over the discrete valuation ring $\mathcal O=\mathbb Z[T]_{(p)}$ the residue field is $\mathbb F_p(T)$. A primitive polynomial family would remain primitive after extending scalars to $\mathcal O/p^e$. In particular, if every elementary divisor has valuation less than $e$, no such family exists, since a diagonal entry $p^j$ with $j<e$ can annihilate only a multiple of $p$ modulo $p^e$.

## From the specialized counts to generic counts

Lift the entries of $A_e(T)$ to arbitrary integer polynomials. The valuation of the generic determinant is at most the valuation after setting $T=0$, since specializing a polynomial divisible by $p^k$ preserves that divisibility. We compare this upper bound to the number of elementary divisors already forced to be divisible by each power of $p$. Elimination at $T=0$ suffices whenever those lower bounds reach the specialized determinant valuation.

For $p=5$, take $e=2$ and $d\equiv4\pmod5$. The specialized counts of elementary divisors of valuations $0,1,\ge2$ are $(270,30,0)$. Hence its determinant valuation is 30 for every lift. Since the reduction of $A_2(T)$ is constant, its generic nullity modulo 5 is also 30. Each of those elementary divisors contributes at least one, so all have valuation exactly one.

For $p=3$, take $e=3$ and $d\equiv2,5,8\pmod9$. In each case the specialized counts of valuations $0,1,2,\ge3$ are $(72,18,18,0)$ and the determinant valuation is 54. The generic nullity modulo 3 is 36. It remains to show that 18 elementary divisors have valuation at least two.

## The first lift over the rational function field

Let $K$ have columns forming a basis of the right kernel of $M\bmod p$ and let $C$ have rows forming a basis of the left kernel. Use entrywise integer lifts. The first obstruction to lifting a kernel vector is the map from the kernel to the cokernel obtained by lifting the input, applying $A$, dividing by $p$, and projecting to the cokernel modulo $p$. Changes of input lift do not affect this map. One round of elimination on the unit pivots shows that its rank equals the number of elementary divisors of valuation exactly one.

An input of the form $K w(t)$ gives the constant part $C(MK/p)w$. For the transition $g\mapsto h$ write $B=h^{-1}(Vg-\sigma h)/p\pmod p$, and let $B(t,1)^T=(b_1(t),b_2(t))^T$. By the first order Taylor formula its correction to row $g$ is the negative of
$$
 K_{h,\cdot}\big[(b_1(t)-t b_2(t))w'(t)+d b_2(t)w(t)\big].
$$
The sign is included in $B$: the gradient of an odd form is even. The expression for the $y$-derivative before dehomogenizing is Euler's identity $\partial_y w(t,1)=d w(t)-t w'(t)$. Finally multiply these row corrections by $C$. This is an $\mathbb F_p(t^p)$-linear map because derivatives of $p$-th powers vanish.

For $p=3$ each kernel of $M$ has dimension four. In the basis $1,t,t^2$ we obtain a $12\times12$ matrix linear in $Z=t^3$. Its rank at each of the nine elements of $\mathbb F_9$ is six, as the certificate verifies by ordinary finite-field elimination. Every $7\times7$ minor has degree at most seven and vanishes at all nine points, so the generic rank is at most six. A specialization of rank six gives the opposite bound. Over $\mathbb F_3(t^9)$ the same map has rank 18, by restricting scalars through the degree-three extension $\mathbb F_3(t^3)/\mathbb F_3(t^9)$. Thus exactly 18 elementary divisors have valuation one, and 18 more have valuation at least two. The resulting generic determinant valuation is at least $18+2\cdot18=54$. The specialized upper bound is 54, so none reaches valuation three. This proves the claimed exclusion.

## Sharper conditions modulo nine

A second finite calculation shows that every odd degree admitting eigenvalue $3$ is $1$ or $6$ modulo $9$. The [additional certificate](verify_odd_jets_81.py) uses python-flint to perform exact polynomial arithmetic over finite rings.

For $p=3,e=3,q=9$, every matrix entry is affine in $T$. Indeed the coefficient of $t^y$ in $(ct+z)^{d-j}$ is divisible by $3^y$, so only $y=0,1,2$ occur modulo 27. The code builds the entries from $T=0,1$ and checks that at most 24 of the 108 columns depend on $T$. Choose affine integer polynomial lifts, taking constant lifts on the other columns. Every minor of the lifted matrix has degree at most 24. The polynomial $Q(T)=T^{25}+T^6+2$ is irreducible modulo 3, as checked in the certificate. Therefore every minor has exactly the same 3-adic valuation before and after evaluation at the class of $T$ in the unramified extension defined by $Q$: a nonzero polynomial of degree at most 24 after removing its 3-content cannot vanish modulo $Q$ in the residue field. Consequently the elementary divisor counts, capped at three, computed over $(\mathbb Z/27)[T]/Q$ are the generic counts. For each $d\equiv0,3,4,7\pmod9$ they are $(72,18,9,9)$.

Now use $q=27,e=4$ and localize in $t^{27}$. Modulo 27 we are restricting scalars from the previous orbit ring, since $t^9$ already has invariant substitution modulo 27 and $(t^9)^3=t^{27}$. This is a free extension of rank three. After localization at 3 its residue field is $\mathbb F_3(t^9)$, a degree-three purely inseparable extension of $\mathbb F_3(t^{27})$ with the same uniformizer 3. Hence each elementary-divisor count through the previous precision triples: a block of scalar multiplication by $3^j$ on the larger ring is three such blocks on the smaller one.

The specialized modulo-81 counts at $t^{27}=0$ are $(216,54,27,27,0)$ for all twelve weight residues modulo 27 that reduce to $0,3,4,7$ modulo 9. The generic counts through valuation two are already $216,54,27$, leaving 27 elementary divisors of valuation at least three. Their minimum possible combined valuation attains the specialized determinant valuation, so all have valuation three. These four residue classes are therefore excluded. The preceding mod-27 result already excludes $2,5,8$ modulo 9. This leaves $1$ and $6$ modulo 9.

## Two further precision levels

The same certificate also proves that $d$ belongs to $1,6,19,24$ modulo 27, and excludes $2,7,16,21$ modulo 25 in addition to all numbers congruent to $4$ modulo 5. The finite computations use the following extension polynomials and layer counts. In each row $w$ runs through the listed residues at the previous or new precision.

| Ring and evaluation | Weights | Elementary-divisor counts, final entry capped |
| --- | --- | --- |
| Generic mod 81, $Q=T^{37}+T^6+2$ | $10,15$ mod 27 | $216,54,27,0,27$ |
| Mod 243 at $T=0$ | All six lifts of $10,15$ mod 27 to mod 81 | $648,162,81,0,81,0$ |
| Generic mod 25, $Q=T^{61}+T^6+2$ | $1,2$ mod 5 | $270,25,5$ |
| Mod 125 at $T=0$ | $2,7,16,21$ mod 25 | $1350,125,25,0$ |

To justify each exact generic computation, a power $t^{j+y}$ wraps around to $Tt^{j+y-q}$ only for $j\ge q-(e-1)$, since $y<e$ at precision $p^e$. Thus at most $|G|(e-1)$ columns depend on $T$, where $G=\mathrm{SL}_2(\mathbb F_p)/\{\pm I\}$. Each is affine in $T$. The code checks the number of nonconstant columns and the irreducibility of $Q$ in each case. The degree of $Q$ exceeds the degree of every minor, so the generic counts are exact. Restriction of scalars multiplies the corresponding counts by $p$ at the next precision. The specialized counts in the table then attain the generic lower bound exactly. With the degree condition $d\equiv 1\pmod4$, the remaining congruence classes have natural density $16/675$ among all positive integers.
