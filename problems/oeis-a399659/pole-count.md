# The positive poles of the generating function for involutions avoiding 4321 and 4231

**Research note, 2 December 2026.** Let $F(x)=\sum_{n\ge0}a_nx^n$, where $a_n$ counts involutions on $n$ letters avoiding both patterns. Write $x(t)=1/(2\cosh t)$. Let $N(t)$ count the distinct poles of the continuation of $F$ in the open real interval $(0,x(t))$.

**Theorem.** Every pole in $(0,1/2)$ is simple and has negative residue. As $t\downarrow0$,

$$
N(t)=\frac{\log(1/t)-\log 2}{t}
       +O\!\left(\sqrt{\frac{\log(1/t)}{t}}\right).
$$

In particular, order the poles as $x_1<x_2<\cdots$, and set $x_k=1/(2\cosh t_k)$. Then

$$
k t_k=W(k/2)+o(1),\qquad
\tfrac12-x_k\sim\frac{(\log k)^2}{4k^2},
$$

where $W$ is the positive inverse of $w\mapsto we^w$.

Barnabei, Castronuovo and Silimbani derived the continued fraction for this series. Sourabh Kumar Soni's public note of 27 November 2026 proved that it has infinitely many positive poles accumulating at $1/2$, establishing non-D-finiteness, and explicitly allowed higher-order denominator zeros. We use that continuation and determine the real pole orders and a two-term counting law. OEIS records numerical predictions for the first two growth constants. [Original paper, Corollary 8.19](https://arxiv.org/html/2609.39952v1) · [Soni's proof](https://github.com/sourabhsoni0104/4321/blob/90f216676b232839a63ff72afb653bf83ecc8a5c/output/pdf/involution-poles.pdf) · [OEIS A399659](https://oeis.org/A399659)

## The continued fraction and simple poles

Set $s=e^{-t}$, $q=s^2$, $d=(1-q)^2$, and $x=s/(1+s^2)$. On $\ell^2(\mathbb N_0)$ take the symmetric tridiagonal matrix $M(s)$ with entries

$$
M_{00}=1-q-s,\quad M_{jj}=d-sq^j(1+q)\quad(j\ge1),\qquad
M_{j,j+1}=M_{j+1,j}=-s q^{j+1}.
$$

The germ at zero and its meromorphic continuation on $|s|<1$ satisfy

$$
F\bigl(s/(1+s^2)\bigr)=(1-s^4)\langle e_0,M(s)^{-1}e_0\rangle.
$$

Indeed the finite Schur complements give the published fraction, with successive squared off-diagonals $s^6,s^{10},s^{14},\ldots$. Extending finite sections by $dI$ on their tails gives norm convergence locally uniformly in the disk, by geometric decay of the entries of $M-dI$. Near zero the inverses converge since $M(0)=I$. The finite fractions agree to increasing Taylor orders with the infinite formal fraction. The operator $I-M/d$ is compact and holomorphic throughout the disk, and the analytic Fredholm theorem gives the continuation.

For $0<s<1$ put $K(s)=I-M(s)/d$. Expanding the tridiagonal entries gives the useful identity

$$
\langle u,K(s)u\rangle=
\frac{s}{1+s}|u_0|^2+
\sum_{j\ge0}\frac{s q^{j+1}}{(1-q)^2}|u_j+u_{j+1}|^2.
$$

Each coefficient has strictly positive derivative. The differentiated series converges in operator norm locally in $s$. If the derivative form vanishes, then $u_0=0$ and $u_{j+1}=-u_j$ for every $j$, giving $u=0$. At any singular parameter $s_*$, the compact self-adjoint operator $K(s_*)$ has eigenvalue 1. Its eigenspace is one-dimensional: the nonzero off-diagonals determine every coordinate of a null vector of $M$ from its zeroth coordinate. Consequently a normalized null vector $u$ has $u_0\ne0$. This isolated simple eigenvalue continues analytically near $s_*$ and its derivative satisfies

$$
\lambda'(s_*)=\langle u,K'(s_*)u\rangle>0.
$$

Only the corresponding spectral projection contributes to the singular part of the inverse. The residue in the $s$-coordinate is

$$
-\frac{(1-s_*^4)|u_0|^2}{(1-s_*^2)^2\lambda'(s_*)}<0.
$$

The derivative of $s\mapsto s/(1+s^2)$ is positive on this interval, so the residue in $x$ is negative as well. As $s$ increases from zero, the number of eigenvalues of $K$ strictly above 1 starts at zero and increases by exactly one at each crossing. This identifies $N(t)$ with the negative index of $M(e^{-t})$, including at a crossing under the stated open-interval convention.

## Counting negative directions

On finitely supported vectors apply diagonal congruence with $R_{jj}=s^{j+1}$. The matrix $R^{-1}MR^{-1}$ has off-diagonal entries $-1$ and diagonal

$$
g_0=e^{2t}-e^t-1,\qquad
g_j=4\sinh^2(t)e^{2jt}-2\cosh t\quad(j\ge1).
$$

Both diagonal maps are bijections on finitely supported vectors. The negative index of a bounded self-adjoint operator is the supremum of the dimensions of negative-definite subspaces in this dense space: approximate a finite orthonormal basis of a negative subspace in norm, which preserves strict negativity of its Gram matrix. We may therefore work with finite tridiagonal sections, taking the supremum of their negative indices, without making a bounded-inverse assumption on $R$. Replacing the exceptional zeroth diagonal by $G_t(0)$, where $G_t(y)=4\sinh^2(t)e^{2ty}-2\cosh t$, changes the index by at most one.

Write

$$
f(g)=\pi^{-1}|\{\theta\in[0,\pi]:2\cos\theta>g\}|.
$$

Let $J$ be the first nonnegative integer with $G_t(J)\ge2$. For sufficiently small $t$, solving this inequality gives $J=t^{-1}\log(\cosh(t/2)/\sinh t)+O(1)\asymp t^{-1}\log(1/t)$. The matrix restricted to indices $j\ge J$ is nonnegative, as $2|u_j u_{j+1}|\le |u_j|^2+|u_{j+1}|^2$. Cutting the edge at $J$ has rank at most two, uniformly in the size of the finite section.

Partition the first $J$ sites into consecutive blocks of length at most $h=\lceil\sqrt J\rceil$, with all except possibly the final block of length $h$. Cutting the intervening edges changes the index by $O(J/h+1)$. On a block of length $m$, replace the monotone diagonal by its left or right endpoint to bracket the index by the min-max principle. The constant-diagonal matrix has eigenvalues $g-2\cos(k\pi/(m+1))$ for $1\le k\le m$, so its negative index is $mf(g)+O(1)$ uniformly in $g,m$. Since $f\circ G_t$ is decreasing and takes values in $[0,1]$, the sum of upper-minus-lower endpoint approximations over all blocks is at most $h$ times its total variation, hence at most $h$. Comparing the resulting monotone sum with its integral costs at most one. This proves

$$
N(t)=\int_0^\infty f(G_t(y))\,dy+O(\sqrt J).
$$

## The second term

Interchange the nonnegative integrals over $y$ and $\theta$. The phase integral becomes

$$
I(t)=\frac1{2\pi t}\int_0^\pi
  \left[\log\frac{2\cosh t+2\cos\theta}{4\sinh^2 t}\right]_+\,d\theta,
\qquad [a]_+=\max(a,0).
$$

Without truncation the logarithmic numerator integrates to $\pi t$, since $2\cosh t+2\cos\theta=e^t|1+e^{-t+i\theta}|^2$ and the logarithm of the modulus has zero mean. The ratio in the integral is bounded below by $1/(4\cosh^2(t/2))$. Its logarithm can be negative only for $\pi-\theta=O(t)$, by $1-\cos u\ge2u^2/\pi^2$ on $[0,\pi]$. Dropping the truncation therefore changes $I(t)$ by $O(1)$. Hence

$$
I(t)=\frac{\log(1/(2\sinh t))}{t}+O(1)
=\frac{\log(1/t)-\log 2}{t}+O(1).
$$

This gives the theorem. At the $k$-th pole, $N(t_k)=k-1$; multiplying the counting law by $t_k$ yields $k t_k+\log(k t_k)=\log(k/2)+o(1)$. The function $w+\log w$ has derivative at least 1 for $w>0$, which gives the stated Lambert $W$ estimate. Finally $1/(2\cosh t)=1/2-t^2/4+O(t^4)$.

## Reproducing counts

`verify_count.py` uses python-flint's Arb ball arithmetic. It retains a finite prefix and stops once all omitted diagonal entries exceed 3. Every finite omitted tail is then bounded below by the identity, so its Schur correction on the last retained diagonal belongs to $[0,1]$. The two endpoint corrections bracket the exact negative index. The program accepts a count only if both counts agree and all LDL pivot signs are certified. Taking the supremum over finite sections gives the infinite-volume count.

| $t$ | Certified $N(t)$ | $tN(t)-\log(1/t)$ |
|---:|---:|---:|
| 0.1 | 17 | −0.602585 |
| 0.01 | 392 | −0.685170 |
| 0.001 | 6,215 | −0.692755 |
| 0.0001 | 85,173 | −0.693040 |
| 0.00005 | 184,208 | −0.693088 |

The predicted limit is $-\log 2=-0.69314718\ldots$. Run `python verify_count.py 0.1 0.01 0.001 0.0001 0.00005` to reproduce the table. [Arb arithmetic in python-flint](https://python-flint.readthedocs.io/en/latest/arb.html)
