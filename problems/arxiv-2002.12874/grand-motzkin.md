# Mirror symmetry in grand Motzkin paths

Let $S(P)$ count the steps in the left half of a grand Motzkin path that coincide geometrically with their reflected partners. The path starts and ends at height zero, has increments $-1,0,1$, and may go below zero. At odd length the midpoint lies in the interior of the central step. Only the complete steps in the left half are counted, so the central step contributes zero. This is the grand-path part of [Elizalde, Problem 8.4](https://arxiv.org/html/2002.12874#S8).

Write $x$ for ordinary length, $s$ for degree of symmetry, and
$$
 F(x)=\frac1{\sqrt{(1-3x)(1+x)}} .
$$
The generating function over all lengths is
$$
 \boxed{\displaystyle
 \sum_P x^{|P|}s^{S(P)}
  =\frac{F(x)}
     {1-\tfrac32(s-1)x^2\big(F(x)+F(-x)\big)}.}                 \tag{1}
$$
The square roots have constant coefficient one. For a uniform grand Motzkin path of length $N$, the variable $S(P)/\sqrt N$ converges in distribution and in every nonnegative integer moment to the Rayleigh law with density $24u e^{-12u^2}$ for $u>0$.

## Folding and marking

Read the outside pairs of steps towards the middle, reversing the direction and the time order of the right part to obtain the reflected half. If their current heights are $h_L,h_R$, set $d=h_L-h_R$. The difference starts at zero and its one-step inventory, recording multiplicities, is
$$
 P(y)^2,\qquad P(y)=1+y+y^{-1}.
$$
The folded step at this time is symmetric exactly when $d=0$ before and after the step. There are three such pairs of original increments. A jump from $1$ to $-1$ crosses zero without producing a mark. At even length $2n$, the two parts must meet after $n$ pairs, so their terminal difference is zero. At length $2n+1$, the central step must bridge the two terminal heights. Each terminal difference in $\{-1,0,1\}$ admits exactly one such step.

At $s=1$, the number of length-$N$ bridges is $T_N=[y^0]P(y)^N$. Its ordinary generating function is $F(x)$. Indeed, the constant term in $1/(1-xP(y))$, expanded in $x(y+y^{-1})/(1-x)$, equals $((1-x)^2-4x^2)^{-1/2}$. With $z$ marking a pair, the unweighted series for even and odd lengths, respectively, are
$$
 B(z)=\frac{F(\sqrt z)+F(-\sqrt z)}2,\qquad
 O(z)=\frac{F(\sqrt z)-F(-\sqrt z)}{2\sqrt z}.
$$
In particular $B(z)=[y^0](1-zP(y)^2)^{-1}$.

Expand each marked weight $s=1+(s-1)$. Choose $r$ distinguished symmetric pairs in temporal order. Each has three possibilities and costs $z$; each preceding gap is an unweighted difference walk from zero back to zero. The interval following the last distinguished pair has series $B$ or $O$, depending on the parity of the original length. Unselected symmetric pairs are allowed anywhere. Summing over $r\ge0$ gives
$$
 G_{\rm even}(s,z)=\frac{B(z)}{1-3(s-1)zB(z)},\qquad
 G_{\rm odd}(s,z)=\frac{O(z)}{1-3(s-1)zB(z)}.
$$
Taking $z=x^2$ and adding $xG_{\rm odd}$ to $G_{\rm even}$ proves (1). For example lengths $0,\dots,5$ have respective weight polynomials
$$
 1,\quad 1,\quad 3s,\quad 4+3s,\quad 10+9s^2,\quad 30+12s+9s^2.
$$

## The Rayleigh limit

Fix $r\ge0$, and write $H=B$ for even and $H=O$ for odd lengths. Then
$$
 \mathbb E\binom{S}{r}
 =\frac{[z^n]H(z)(3zB(z))^r}{[z^n]H(z)}
$$
for $N=2n$ or $N=2n+1$, respectively. Put $\rho=1/9$ and $b=\sqrt6/4$. Near their unique dominant singularity in $z$,
$$
 B(z)=b(1-9z)^{-1/2}+O(1),\qquad
 O(z)=3b(1-9z)^{-1/2}+O(1).
$$
These follow by expanding $F(\sqrt z)$ at $\sqrt z=1/3$; $F(-\sqrt z)$ is regular there. The displayed even and odd expressions are analytic at zero. Away from zero their only possible finite branch points in $z$ are $1/9$ and $1$, as follows from the four possible branch points in $\sqrt z$. Therefore the convergent local Puiseux expansions give the usual coefficient transfer at $1/9$ with no other singularities on the same circle.

The singular exponents of the numerator and denominator are $(r+1)/2$ and $1/2$. Since $3\rho b=1/(2\sqrt6)$, transfer gives
$$
 \lim_{n\to\infty} n^{-r/2}\mathbb E\binom Sr
 =\left(\frac1{2\sqrt6}\right)^r
  \frac{\sqrt\pi}{\Gamma((r+1)/2)}.
$$
Ordinary moments follow from the falling factorials. Gamma duplication and $N/n\to2$ give for either parity
$$
 \lim_{N\to\infty}\mathbb E(S/\sqrt N)^r
       =12^{-r/2}\Gamma(1+r/2).
$$
These are the moments of the asserted density, which has finite exponential moments. In particular $\mathbb ES\sim\sqrt{\pi N/48}$ and $\operatorname{Var}(S)\sim(4-\pi)N/48$.

## Relation to earlier work

Elizalde's Theorem 3.1 treats grand Dyck paths and §8 identifies the new jumps that can cross the axis in the grand Motzkin extension. Banderier and Wallner obtain Rayleigh laws for bridge local times marked at touches or crossings. Here the marked event is a horizontal loop of the folded difference specifically at zero, and the odd-length endpoint has three possibilities. A search on December 2, 2026 for Problem 8.4 and grand Motzkin mirror symmetry, including works citing the original paper, found no earlier formula for this statistic. The nonnegative Motzkin part of Problem 8.4 is outside the scope of (1). [Elizalde's paper](https://arxiv.org/abs/2002.12874) · [Banderier and Wallner](https://arxiv.org/abs/1805.09065)

The [independent check](verify_grand_motzkin.py) compares the full polynomials from (1) with enumeration of the original bridges.
