# Boyer 4b: an existence proof using a stated rank-one converse, and the remaining numerical construction

**Archive update, 4 December 2026.** The sponsor's homepage reports that enigma 4b was solved in October 2026 and that details will follow. The notice gives neither the solver nor the method. The argument below was developed independently and uses Theorem 1.1 of Kriz's preprint. It awaits external review and provides no numerical square. The project has stopped the point searches and retired 4b as a bounty candidate. If an impossibility proof appears, compare both arguments against the same statement, starting with the point-to-square construction and the descent. [Sponsor's homepage notice](http://www.multimagie.com/Init.htm)

Boyer originally offered €500 for 36 distinct positive integer cubes with identical sums in the six rows, six columns and two main diagonals of a square, or a proof of impossibility. The construction here yields infinitely many such squares **using Theorem 1.1 of Daniel Kriz's preprint as a theorem**. The finite Selmer calculation and the passage from a point to a square can be checked independently of that preprint. An explicit rational point and an evaluated square are still missing. [Sponsor's statement in Plus Mathematics](https://plus.maths.org/content/win-money-magic-squares) · [Sponsor's enigma](http://www.multimagie.com/English/Enigmas.htm)

## A concrete elliptic curve

Take $(a_0,d_0)=(315,525)$, $(a_1,d_1)=(560,70)$ and $(a_2,d_2)=(552,198)$. All three have cube sum $U=175959000$. Put $\delta_i=a_i^3-d_i^3$ and $\rho=-\delta_0/\delta_1=189/292$. Define

$$
N=-\frac{2\delta_0(1-\rho^2)}{\delta_2}
=\frac{104083650125}{126659842528},\qquad
D=N(216883292/35)^3=195531948127362286622.
$$

The nonsingular Fermat cubic $X^3+Y^3=D$ with origin at rational infinity is isomorphic to $E:v^2=u^3-432D^2$. The full 3-Selmer group of $E/\mathbb Q$ has order three. Indeed the two 3-isogenous curves have Tamagawa products 13122 and 1458; their isogeny Selmer ratio is $1/9$. The dual isogeny Selmer group has at most nine elements by testing all $3^8$ labelled assignments of prime powers of $D$ to three coefficients. The two groups must therefore have orders 1 and 9. The rational 3-kernel of the other curve contributes three to the latter; the original curve has trivial rational 3-torsion. The isogeny exact sequence gives the assertion. The nondivisible finite part of the 3-primary Selmer group has even 3-rank by the Cassels–Tate pairing. It follows that the $3^\infty$-Selmer corank is exactly one. [Full calculation, local factors, scripts and proof](boyer-six-three-selmer.md)

Over $K=\mathbb{Q}(\sqrt{-3})$, the automorphism $(u,v)\mapsto(\zeta_3u,v)$ exhibits the full maximal order $\mathbb Z[\zeta_3]$ of complex multiplication. The only ramified rational prime of $K$ is 3. These are precisely the field and prime hypotheses of Kriz's Theorem 1.1, with $3^\infty$-Selmer corank one. Its application gives $\mathrm{rank}\,E(\mathbb Q)=1$. The rank implication depends on this preprint. The finite local computations and verification of a supplied integer witness are independent of that implication. [Kriz, Theorem 1.1](https://arxiv.org/pdf/2002.04767#page=3)

## The square obtained from this rank

Take a rational point $x^3+y^3=N$ near $x=y=(N/2)^{1/3}$ and put

$$
h=-\frac{x^3-y^3}{6(1-\rho^2)},\qquad
b=(1+h,\rho-h,x),\qquad c=(1-h,\rho+h,y).
$$

Then $\sum b_i^3=\sum c_i^3=V$ and $\sum\delta_i(b_i^3+c_i^3)=0$, by direct expansion. For $0\le i,j<3$ put $k=-i-j\bmod3$. The roots in positions $(i,j),(5-i,j),(i,5-j),(5-i,5-j)$ are respectively $a_i b_k,d_i b_k,d_i c_k,a_i c_k$. Each of the six rows and six columns has cube sum $UV$. The two diagonal sums add to $2UV$, and their difference is exactly the weighted sum just shown to vanish. All 36 products are positive in a real neighborhood of the equal-coordinate point.

Only finitely many points cause a repeated product. The four linear functions of $h$ have distinct roots and pairwise nonconstant ratios because $0<\rho<1$. On the smooth projective cubic $x/y$ is nonconstant. Both $x$ and $y$ have poles of order one at infinity, whereas $h$ has poles of order three there. Thus neither coordinate is proportional to any of the four remaining multipliers. Each unwanted equality is therefore a nonzero rational-function equation with finitely many zeros. Since $E(\mathbb R)$ is a connected real elliptic group and the multiples of an infinite-order rational point are dense, infinitely many rational points lie in this neighborhood outside the exceptional set. Clear the denominators of the resulting roots. Their cubes satisfy the original integer problem. The ratio $x/y$ varies, giving infinitely many examples up to scaling.

## Coordinate recovery and finite checks

An exhaustive search in principle can examine primitive integer triples satisfying the Fermat equation at each denominator. The project did not obtain an affine rational point on this particular curve or an integer square. The numerical searches ceased when Boyer's October 2026 announcement was identified. The sponsor's notice gave no solver, solution method or payment information. We make no priority or reward claim.

The [finite Selmer enumerator](boyer_six_three_selmer.py) checks the outer identities, the rational scaling and all 6,561 assignments. The companion [descent note](boyer-six-three-selmer.md) includes the PARI/GP commands for the Tamagawa factors. The [constructor](sixth_cube_weighted_constructor.py) accepts a supplied point as rational arguments. With no arguments it runs only the fourteen-line polynomial identity fixture. The [independent verifier](verify_six_cube_square.py) takes a JSON matrix of six rows of six integer roots and checks positivity, distinctness, and the fourteen actual sums. A successful run on the identity fixture is not an integer witness.
