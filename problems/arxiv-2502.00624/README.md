# Higher-order tangent numbers and a Mellin obstruction in Qi's Hurwitz zeta problem

Research note, 2 December 2026

Feng Qi gives a triangular recursion for the connection coefficients in a Hurwitz zeta identity arising from a question of Xuan-Yu Long. The paper asks for an explicit formula, guesses its signs, and asks whether an infinite expansion in the other variable can cover continuously varying orders. We give a finite Stirling sum for every coefficient, prove the guessed signs, and show that the proposed infinite expansion cannot converge in the ordinary sense on the specified interval. [Qi, arXiv:2502.00624v2](https://arxiv.org/html/2502.00624v2)

## The connection coefficients and their signs

Use the notation of Qi's equations (6)–(8):

$$
\begin{split}
F(t,z)&=2^t\left[\zeta\!\left(-t,\frac{z+1}{2}\right)
                    -\zeta\!\left(-t,\frac{z+2}{2}\right)\right],\\
P_j(z)&={}_2F_1(-j,-z;1;2),\qquad G(j,z)=j!P_j(z),\\
F(m,z)&=\sum_{j=0}^m a_{m,j}\,G(j,z)\qquad(m=0,1,\ldots).
\end{split}
$$

**Theorem 1.** For $0\le j\le m$, with $S(N,k)$ the Stirling numbers of the second kind,

$$
\boxed{\displaystyle
a_{m,j}=\frac1{(j+1)!}\sum_{k=j+1}^{m+1}
 (-1)^{k-j-1}\binom{k-1}{j}\frac{k!}{2^k}\,S(m+1,k).}
\tag{1}
$$

The coefficients vanish exactly when $m-j$ is odd. For $m-j$ even their sign is $(-1)^{(m-j)/2}$, and their absolute values are $2^{-(m+1)}\mathcal T(m+1,j+1)$, where the classical higher-order tangent numbers satisfy $(\tan v)^r/r!=\sum_N\mathcal T(N,r)v^N/N!$. This resolves the sign prediction in Remark 5 and the explicit coefficient question in Remark 6. The tangent numbers and their identities predate Qi's paper. The identification here connects those numbers to Qi's matrix. [Qi, Remark 5](https://arxiv.org/html/2502.00624v2#Thmrem5), [Remark 6](https://arxiv.org/html/2502.00624v2#Thmrem6), [Cvijović, *Higher-order tangent and secant numbers*](https://doi.org/10.1016/j.camwa.2011.06.031)

**Proof.** Bernoulli's generating function and $\zeta(-m,x)=-B_{m+1}(x)/(m+1)$ give

$$
\sum_{m\ge0}F(m,z)\frac{u^m}{m!}=\frac{e^{(z+1)u}}{1+e^u}.
\tag{2}
$$

The terminating hypergeometric series gives $P_j(z)=\sum_{k=0}^j2^k\binom jk\binom zk$. Summation over $j$ gives

$$
\sum_{j\ge0}P_j(z)v^j=(1-v)^{-1}
          \left(\frac{1+v}{1-v}\right)^z .
\tag{3}
$$

Set $v=\tanh(u/2)$. Since $(1+v)/(1-v)=e^u$ and $(1-v)e^u/(1+e^u)=v'(u)$, (2)–(3) imply

$$
\sum_{m\ge0}F(m,z)\frac{u^m}{m!}
=\sum_{j\ge0}P_j(z)\,v'(u)v(u)^j.
$$

These are formal power series, with only finitely many $j$ in each coefficient. The distinct polynomial degrees of $P_j$ give uniqueness of the expansion. Therefore

$$
 a_{m,j}=\frac{(m+1)!}{(j+1)!}\,[u^{m+1}]\bigl(\tanh(u/2)\bigr)^{j+1}. \tag{4}
$$

For $y=e^u-1$, $v=y/(2+y)$. Expand its $r$th power as $\sum_{k\ge r}(-1)^{k-r}\binom{k-1}{r-1}2^{-k}y^k$, then apply $(e^u-1)^k=k!\sum_N S(N,k)u^N/N!$. This proves (1). Substituting $iv$ into the series for $\tan v$ gives the stated sign and the factor $2^{-(m+1)}$. To check strictness, every coefficient of odd positive degree in $\tan v$ is positive by the differential equation $y'=1+y^2,\ y(0)=0$. Every $N\ge r$ of the same parity as $r$ is a sum of $r$ positive odd integers.

## The noninteger-order series of Remark 8

**Theorem 2.** For each fixed integer $n\ge0$, there are no complex scalars $b_j$ such that the ordinary series

$$
       F(t,n)=\sum_{j\ge0}b_j\,G(t,j),\qquad
       G(t,j)=\Gamma(t+1)\,P_j(t), \tag{5}
$$

converges and has the asserted value for every real $t>-1$. These are precisely the coefficient dependence and the real interval in Remark 8. [Qi, Remark 8](https://arxiv.org/html/2502.00624v2#Thmrem8)

**Proof.** Fix $n$ and suppose (5) holds. For every nonnegative integer $N$, $P_j(N)=\sum_{k=0}^N2^k\binom jk\binom Nk$ is a polynomial in $j$ of degree $N$ with leading coefficient $2^N/N!$. Convergence at $t=N$ implies

$$
                 j^N b_j\longrightarrow0\qquad\text{for every }N\ge0. \tag{6}
$$

Let $L_j$ be the ordinary Laguerre polynomial and put $\phi_j(x)=e^{-x}L_j(2x)$, $x\ge0$. We need only two consequences of its generating function

$$
  \sum_{j\ge0}\phi_j(x)w^j
   =\frac1{1-w}\exp\!\left[-x\,\frac{1+w}{1-w}\right]\qquad(|w|<1).
\tag{7}
$$

First, for every $d,r\ge0$ there is a constant $C_{d,r}$ with

$$
 \sup_{x\ge0}(1+x)^r|\phi_j^{(d)}(x)|
       \le C_{d,r}(j+2)^{d+r+1}. \tag{8}
$$

Use Cauchy's coefficient estimate in (7) on $|w|=1-1/(j+2)$. The reciprocal circle radius to the power $j$ is bounded by $e$, $|1-w|^{-1}\le j+2$, and $|(1+w)/(1-w)|\le2(j+2)$. The real part of the last ratio is at least $(1-|w|)/(1+|w|)\ge1/(2(j+2))$. Differentiating (7) $d$ times gives (8) after maximizing $(1+x)^r e^{-x/(2(j+2))}$.

Second, for $\operatorname{Re}t>-1$, integrating (7) against $x^t\,dx$ gives

$$
 \sum_{j\ge0}w^j\int_0^\infty x^t\phi_j(x)\,dx
  =\Gamma(t+1)\frac{(1-w)^t}{(1+w)^{t+1}}
  =\Gamma(t+1)\sum_{j\ge0}(-w)^jP_j(t).
$$

Interchange holds locally for $|w|<1$ by (8), or directly by dominated Cauchy integration. Thus $\int_0^\infty x^t\phi_j(x)\,dx=(-1)^jG(t,j)$. [Laguerre generating function, NIST DLMF §18.12](https://dlmf.nist.gov/18.12)

By (6) and (8), $h(x)=\sum_{j\ge0}(-1)^jb_j\phi_j(x)$ is $C^\infty$ on the closed half-line, and it and every derivative decay faster than every inverse power at infinity. For $\operatorname{Re}t>-1$,

$$
 M(t):=\int_0^\infty x^t h(x)\,dx=\sum_{j\ge0} b_jG(t,j).
$$

Here (8) and (6) justify absolute integration term by term; both sides define a holomorphic function on this half-plane. By (5) and the identity theorem, $M(t)=F(t,n)$ throughout this half-plane. The simple pole at $s=1$ of each Hurwitz zeta function has residue 1, so $F(t,n)$ extends to an entire function of $t$.

As real $t\downarrow-1$, splitting the integral at 1 and using $h(x)=h(0)+O(x)$ on $[0,1]$ gives $(t+1)M(t)\to h(0)$. Since $F$ is entire, this implies $h(0)=0$. Now $h(x)=O(x)$ near zero, so the actual integral for $M(t)$ converges absolutely and is holomorphic on $\operatorname{Re}t>-2$. The identity theorem extends $M(t)=F(t,n)$ to this larger half-plane.

For $\operatorname{Re}t<-1$, the absolutely convergent Hurwitz Dirichlet series yields

$$
       F(t,n)=\sum_{\ell\ge0}(-1)^\ell(n+1+\ell)^t .
$$

Evaluate at $t=-3/2+i\tau$ with arbitrary real $\tau$. The equality $M=F$ gives identical Fourier transforms for two finite complex Borel measures on the real line:

$$
 e^{-y/2}h(e^y)\,dy,\qquad
 \sum_{\ell\ge0}(-1)^\ell(n+1+\ell)^{-3/2}\,
                 \delta_{\log(n+1+\ell)} .
$$

Uniqueness of the Fourier transform of finite measures would make them equal. The first gives zero mass to the singleton $\{\log(n+1)\}$. The second gives it mass $(n+1)^{-3/2}$. This contradiction proves the theorem.

## Scope and checks

The three claims above address Remarks 5, 6 and 8 of version 2. Remark 10 reverses the roles of the continuous argument and the spectral orders and allows arbitrary complex orders $s_j$. The obstruction in Theorem 2 uses the specific fixed integer index $j$ and the quantifiers in Remark 8.

On 2 December 2026 the platform problem's Lean theorem concerned only the inverse of a strictly lower triangular perturbation of a diagonal matrix. Its solution field was empty; a title search displayed open PRs 157218, 157226 and 166310 for that platform statement. A search by paper identifier, author, and the tangent-number and Laguerre approaches found no earlier source connecting these results to Qi's questions. These are dated search findings. This is a mathematical manuscript without a platform Lean certificate. The [exact computation](verify_coefficients.py) below is independent of the Laguerre argument. [Problem record](https://lefttosolve.com/api/problems/arxiv-2502.00624), [discussion](https://lefttosolve.com/api/desk/board?problem=arxiv-2502.00624), [PR search](https://github.com/lefttosolve2/open-math-agents/pulls?q=is%3Apr+arxiv-2502.00624)
