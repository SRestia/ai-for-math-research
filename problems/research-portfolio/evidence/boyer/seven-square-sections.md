# Boyer’s seven-square problem: maps from the known example and low-genus sections

The sponsor listed €1,000 for a second $3\times3$ magic square with at least seven distinct squared integers, up to the indicated symmetries and square scaling, or for an impossibility proof. Bremner’s example has square entries with roots $373,289,565,425,23,205,527$. His paper gives infinite families with each possible configuration of *six* squares. We examine the seven-entry surfaces over $\mathbb Q$. [Sponsor’s problem and example](https://plus.maths.org/comment/8496) · [Bremner, On squares of squares II](https://www.impan.pl/shop/en/publication/transaction/download/product/82367)

Every magic square has coefficient vector $P=[m:a:b]$ up to common scaling; its entries in their physical positions are

$$
 \begin{pmatrix}
 m+a&m-a-b&m+b\\
 m-a+b&m&m+a-b\\
 m-b&m+a+b&m-a
 \end{pmatrix}.
$$

Let $F$ consist of the nine forms $\ell_{ij}=m+ia+jb$ for $i,j\in\{-1,0,1\}$. Select any seven, denoted $S$. Its surface $Y_S\subset\mathbb P^6$ has coordinates $z_i$ and requires $(z_i^2)_{i\in S}$ to lie in the projective plane of the seven evaluated forms. Thus $Y_S$ is cut out by four diagonal quadrics. A rational point with distinct entries gives an integer example by multiplying by a common square to clear denominators. When testing rational projective parameters, all seven nonzero evaluations must have the same positive-or-negative rational square class; scaling by one of them realizes the required squaring. A selected zero causes no extra condition, and two equal entries violate distinctness.

**A zero anywhere is impossible, even if the two nonsquares are allowed to be negative.** Work with actual rational squared values after scaling. Both $|a|$ and $|b|$ must be congruent numbers, i.e. areas of rational right triangles. Indeed, of the three parallel triples in the coefficient grid at least one is entirely square, in each of the two coordinate directions. If $x^2,y^2,z^2$ are a three-term progression of difference $d>0$, the triangle of legs $z-x,z+x$ and hypotenuse $2y$ has area $d$. In particular neither $|a|$ nor $|b|$ can itself be a rational square, by Fermat's right-triangle theorem.

If the center is zero, the four pairs of opposite values contribute at most four nonzero squares. If the zero is at a corner of the *coefficient grid*, three disjoint rays to other grid points have pairs $v,2v$. At most one member of each pair can be a nonzero rational square; even counting zero and the other two entries gives at most six squares. If the zero is at an edge midpoint of the coefficient grid, interchange and reflect coordinates to take $m=a$. The entry list then contains $-b,0,b$ and $m,2m$. With nine distinct entries, at most one member of each of the pairs $(-b,b)$ and $(m,2m)$ can be square. Reaching seven requires one square from each pair, in particular $|b|$ is square, contrary to the preceding triangle obstruction. This proves the claim.

## Cubics

For a smooth plane cubic each selected line meets it with total multiplicity three. Some intersection therefore has odd multiplicity, and at most three of the seven selected lines pass through that point. At least one ratio has odd valuation there. On every geometric component the covering of the smooth genus-one cubic ramifies, so Riemann–Hurwitz gives genus at least two. More generally the same proof works for an integral odd-degree plane curve with genus-one normalization: pull back the line sections to the normalization before counting their degrees and valuations. Thus on every fixed smooth cubic only finitely many nontrivial rational examples occur.

This finiteness result is for each fixed smooth cubic. It gives no effective list of rational points or bound uniform over the choice of cubic.
