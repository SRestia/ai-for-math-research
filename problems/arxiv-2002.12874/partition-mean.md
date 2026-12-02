# The area-conditioned symmetry of a partition

Let $\lambda$ be uniformly distributed on the partitions of $n$. Write
$S(\lambda)=\#\{i:\lambda_i=\lambda'_i>0\}$ and
$\epsilon=\pi/\sqrt{6n}$. Then
$$
 \Pr\{\epsilon S(\lambda)\le x\}\ \longrightarrow\ \tanh x
 \qquad (x\ge0).
$$
The convergence holds in all positive integer moments. In particular,
$$
 \mathbb E S(\lambda)\sim\frac{\sqrt6\log 2}{\pi}\sqrt n,
 \qquad
 \operatorname{Var} S(\lambda)\sim
 \frac{6}{\pi^2}\left(\frac{\pi^2}{12}-(\log2)^2\right)n .
$$
The same law and moment convergence hold under the measure proportional to $q^{|\lambda|}$, with $\epsilon=-\log q\downarrow0$. In that ensemble the asymptotic mean is $(\log 2)/\epsilon$.

## Frobenius levels

Write $A,B$ for the sets of arm lengths and leg lengths of the diagonal boxes, listed in decreasing order $a_j,b_j$ for $1\le j\le d$. Both sets have size $d$. For $i\le d$, the equality of row $i$ and column $i$ is equivalent to $a_i=b_i=k$. There is then a level $k$ occupied in both sets, with equal numbers of larger elements. Conversely, every such common occupied level gives one equal pair.

For $i>d$, suppose the common length of row $i$ and column $i$ is $h>0$. Put $k=i-h-1$. The first $h$ columns extend through row $i$; the other columns end before it. This says $b_h\ge k+1$ and, when $h<d$, $b_{h+1}\le k-1$. The same inequalities hold for the arms. Thus level $k$ is vacant on both sides and the numbers of larger elements on each side are equal to $h>0$. Conversely such a vacancy gives the equality at $i=k+h+1>d$, since the $d-h$ smaller elements must fit into $0,\ldots,k-1$.

Let $C_k$ denote the event counted at level $k$, so $S=\sum_k\mathbf 1_{C_k}$. It requires equal occupation at $k$ and equal counts above it. If $k$ is doubly vacant, this common count must be positive. When the total counts are equal, the contact also requires equal counts strictly below $k$.

## Independent arms and legs under two lattice constraints

Under a product measure take all $A_j,B_j$, now denoting membership indicators at level $j\ge0$, mutually independent Bernoulli variables with probabilities
$$
 p_j=(1+e^{\epsilon(j+1/2)})^{-1},\qquad v_j=p_j(1-p_j).
$$
Almost surely the sets are finite. Define two integer-valued coordinates
$$
 D=\sum_{j\ge0}(A_j-B_j),\qquad
 E=\sum_{j\ge0}\big((j+1)A_j+j B_j\big).
$$
The probability of a configuration is a constant times
$\exp[-\epsilon(E-D/2)]$. Conditional on $D=0$, this is the partition measure proportional to $q^{|\lambda|}$. Conditional on $(D,E)=(0,n)$, it gives exactly the uniform partition of $n$.

We record the bounds for conditioning. For $L=\lfloor1/\epsilon\rfloor$, every subset of levels that contains a consecutive block of length $L$ inside $[0,3L]$ has maximum joint point probability for its $(D,E)$ bounded by $C\epsilon^2$. The full vector satisfies
$$
 \Pr(D=0,E=n)\sim c_0\epsilon^2,\qquad c_0=\frac{\sqrt3}{2\pi^2}.
 \tag{1}
$$
For each fixed $M>0$, choose $k_M$ as the least integer with $t_{k_M}\le M$, where
$$
 t_j=\epsilon^{-1}e^{-\epsilon(j+1/2)}.
$$
For the prefix $j<k_M$, its point probability at any integer displacement
$(o(\epsilon^{-1/2}),o(\epsilon^{-3/2}))$ from its own mean is also
$(c_0+o(1))\epsilon^2$.

Here is a Fourier proof. A pair of successive arm step vectors $(1,j+1),(1,j+2)$ has determinant one. The full support lattice is $\mathbb Z^2$, with no periodicity factor. On a block beginning at $m$, the arm factors alone bound the characteristic function's modulus by
$$
 \exp\!\left[-c\sum_{j=m}^{m+L-1}
       (1-\cos(\theta+(j+1)\phi))\right],
 \qquad -\pi\le\theta,\phi\le\pi.
 \tag{2}
$$
Indeed $v_j$ stays bounded below there. For $|\phi|\ge 10/L$, the geometric sum has modulus at most $1/|\sin(\phi/2)|\le\pi/|\phi|\le \pi L/10$. For $1/L\le|\phi|\le10/L$, the modulus divided by $L$ is uniformly less than one for large $L$, by the formula for the sum and $\sup_{1/2\le |u|\le5}|\sin(u)/u|<1$. Both regions contribute $O(e^{-c'L})$. For $|\phi|\le1/L$, set $w=\theta+(m+(L+1)/2)\phi$. The sum of cosines is $\cos(w)\sin(L\phi/2)/\sin(\phi/2)$, and the positive sine quotient is comparable to $L$. Moreover $L-\sin(L\phi/2)/\sin(\phi/2)\ge c L^3\phi^2$, by summing $1-\cos((j-(L-1)/2)\phi)$ over $0\le j<L$. The exponent in (2) is therefore bounded above by
$-c'(L\,\operatorname{dist}(w,2\pi\mathbb Z)^2+L^3\phi^2)$. Integration gives $O(L^{-2})$. It also makes the integral outside $|\theta|\le R L^{-1/2}, |\phi|\le R L^{-3/2}$ arbitrarily small relative to $L^{-2}$ as $R\to\infty$, uniformly in $m\le 2L$. This last statement follows first by bounding the tails of the scaled variables $L^{1/2}\operatorname{dist}(w,2\pi\mathbb Z)$ and $L^{3/2}\phi$, then using $m=O(L)$.

For the full sum, midpoint Riemann sums give
$$
 \mathbb E D=0,\qquad \mathbb E E=\frac{\pi^2}{6\epsilon^2}+O(\epsilon^{-1}),
 \qquad
 \operatorname{Cov}(\epsilon^{1/2}D,\epsilon^{3/2}E)
 \ \longrightarrow\
 \begin{pmatrix}1&0\\0&\pi^2/3\end{pmatrix},
$$
where the last expression is the covariance matrix of the displayed pair. For the mean one uses
$\int_0^\infty x/(e^x+1)\,dx=\pi^2/12$, with Riemann sum error $O(\epsilon)$ because its derivative is integrable. For the variances use $2\int v(x)\,dx=1$, $2\int x^2v(x)\,dx=\pi^2/3$, where $v(x)=e^x/(1+e^x)^2$. The unscaled cross covariance is $\sum v_j$. For deletion of $j\ge k_M$, the corresponding sums of $j^\ell p_j$, for $\ell=0,1,2$, are $O_M(1+k_M^\ell)$, so the limiting covariance remains the same.

The centered characteristic functions at scaled arguments
$(\epsilon^{1/2}u,\epsilon^{3/2}v)$ tend to the corresponding Gaussian. For example, the sum of third absolute moments of the scalar combination at fixed $u,v$ is at most
$$
 C_{u,v}\sum_{j\ge0} p_j
 \big(\epsilon^{1/2}+\epsilon^{3/2}(j+1)\big)^3=O_{u,v}(\epsilon^{1/2}),
$$
which proves the triangular-array central limit estimate, also after deletion of the tail. Fourier inversion using (2) now gives, for either centered vector and displacement small on both of its scales, the central Gaussian density $\sqrt3/(2\pi^2)$ times the frequency volume $\epsilon^2$. Since the mean energy error is $o(\epsilon^{-3/2})$, this proves (1). For charge-only conditioning the one-dimensional version has maximum probability $O(\epsilon^{1/2})$ on the same blocks and central probability $(1+o(1))\sqrt{\epsilon/(2\pi)}$ for the full sum and truncated prefix. This follows directly from the same central limit estimate and a modulus bound $\exp[-cL(1-\cos\theta)]$.

## The extreme levels yield a Poisson occupation integral

Fix $M>0$. The unconditional tail $j\ge k_M$ has total charge $O_P(1)$ and energy $O_P(k_M+1)=o_P(\epsilon^{-3/2})$ by the preceding expectation bounds. Its law under the double conditioning has density, relative to its product law,
$$
 \frac{\Pr\{(D,E)_{<k_M}=(-D_{\ge k_M},\,n-E_{\ge k_M})\}}
      {\Pr\{(D,E)=(0,n)\}} .
$$
This ratio tends to one in probability by the local theorem, since the difference between $n$ and the mean prefix energy is $o(\epsilon^{-3/2})$. It is uniformly bounded by the block estimate, hence converges in $L^1$. Thus the total variation distance between the two tail laws tends to zero. Charge-only conditioning has the same conclusion by the one-dimensional estimates.

Assign an atom at $t_j$ to every occupied level, separately on the two sides. On $[0,M]$, these random point measures converge jointly to independent unit-rate Poisson point processes. In fact the grid interval $(t_{j+1},t_j]$ has length $(1-e^{-\epsilon})t_j$ and $p_j=\epsilon t_j/(1+\epsilon t_j)$. Uniformly on $t_j\le M$, the discrepancy between its interval length and $p_j$ is $O_M(\epsilon^2t_j)$. The sum of discrepancies, and the sum of $p_j^2$, tend to zero. Coupling a Bernoulli on each interval to the count of an independent Poisson process there consequently costs $o(1)$ in total probability. Moving its points to interval endpoints costs at most $(1-e^{-\epsilon})M$ in location. The terminal interval between $t_{k_M}$ and $M$ has negligible length.

Let $N_1(t),N_2(t)$ denote the two limiting counting processes. On a fixed window $0<b<t<B<\infty$, the contact sum multiplied by $\epsilon$ converges in distribution and in moments to
$$
 X_{b,B}=\int_b^B \mathbf1_{\{N_1(t)=N_2(t)>0\}}\frac{dt}{t}.
 \tag{3}
$$
On doubly vacant levels the summand is exactly the indicated test on the two tail counts. Occupied levels in this window change the scaled sum by at most $\epsilon$ times the total number of points, which tends to zero in probability. The finite-window total is bounded by $\log(B/b)+O(\epsilon)$. The mesh in the $\log t$ coordinate is $\epsilon$, and the Poisson integral is continuous under the preceding coupling away from its finitely many distinct jumps and the two window endpoints (which are almost surely not jump points).

We bound the discarded part in every $L^r$, $1\le r<\infty$. For $k<L$ a contact forces the prefix charge at $j<k$ to be zero. Its probability under the product measure is $O((1+k)^{-1/2})$ by the one-dimensional Fourier bound, since $v_j$ is bounded below there. Given this prefix, the suffix contains the block $[L,2L)$; its maximum joint point probability is $O(\epsilon^2)$. Dividing by (1) bounds the conditional contact probability by $C(1+k)^{-1/2}$. The same reasoning works with only the charge constraint. Hence the $L^r$ norm of $\epsilon\sum_{k<L}\mathbf1_{C_k}$ is $O_r(\epsilon^{1/(2r)})$ by Minkowski's inequality.

For $k\ge L$, conditioning changes the probability of an event depending only on $j\ge k$ by a factor at most $C$, since the prefix contains a suitable block. Whether $k$ is a contact is such an event under the charge constraint, by the Frobenius description. Under the product measure, $\sum_{j>k}p_j\asymp t_k$ and $\sum_{j>k}v_j\asymp t_k$ uniformly here. When $t_k\ge1$, equality of the two tail counts has probability $O(t_k^{-1/2})$ by Fourier inversion and the modulus bound $\exp[-c\,t_k(1-\cos\theta)]$. When $t_k\le1$, a contact needs either double occupation at $k$, of probability $p_k^2\le\epsilon^2t_k^2$, or a nonempty tail on each side, of probability $O(t_k^2)$ by independence. Altogether
$$
 \Pr(C_k\mid\text{constraints})\le C\min(t_k^2,t_k^{-1/2}),\qquad k\ge L.
$$
Its $1/r$-th power is integrable against $dt/t$. Summing the two geometric tails on the $\log t$ mesh bounds the $L^r$ norm outside $[b,B]$ by $O_r(b^{2/r}+B^{-1/(2r)}+\epsilon^{1/(2r)})$ for $b\le1\le B$. The same bounds for the Poisson integral follow from the direct Poisson probabilities, using the same Fourier estimate for equality. Therefore
$$
 \epsilon S\ \Longrightarrow\
 X=\int_0^\infty\mathbf1_{\{N_1(t)=N_2(t)>0\}}\frac{dt}{t}
 \tag{4}
$$
with convergence of moments. Indeed the compact window variables are bounded, and the $L^r$ error tends to zero as the window expands.

## Identifying the law

The union of the point processes has rate two. Its jump times $T_1,T_2,\ldots$ are independent of the colors of the arrivals, whose successive differences form a simple symmetric random walk $Y_j$ starting at zero. The equality in (4) holds on $[T_{2m},T_{2m+1})$ exactly when $Y_{2m}=0$, for $m\ge1$. The variables $\log(T_{j+1}/T_j)$, $j\ge1$, are independent exponentials of rates $j$. To see this, condition on $T_{K+1}$: the preceding $K$ normalized times are the order statistics of $K$ independent uniforms. Their successive lower-to-upper ratios have independent Beta$(j,1)$ laws by the triangular change of variables from the constant order-statistic density. This holds for each $K$. Thus
$$
 X\ \stackrel d=\ \sum_{m\ge1}\mathbf1_{\{Y_{2m}=0\}} Z_m,\qquad
 Z_m\sim\operatorname{Exp}(2m)
$$
with all $Z_m$ independent of one another and of the walk. The series has finite mean since $\Pr(Y_{2m}=0)=4^{-m}\binom{2m}{m}=O(m^{-1/2})$.

Fix $\theta>0$ and put $a=\theta/2$. Integrating out $Z_m$ assigns a factor $m/(m+a)$ to each positive even return $2m$. Let $f_m$ be the expected product of factors through $2m$ on the event $Y_{2m}=0$, with $f_0=1$. If $r_j$ are the first-return probabilities at $2j$, last-return decomposition gives $(1+a/m)f_m=\sum_{i<m} f_i r_{m-i}$. The usual renewal identity for $\sum_m4^{-m}\binom{2m}{m}z^m=(1-z)^{-1/2}$ gives $\sum_jr_jz^j=1-\sqrt{1-z}$. Consequently, with $F(z)=\sum_{m\ge0}f_mz^m$ and $g(z)=\sqrt{1-z}F(z)$,
$$
 g(z)=1-a\sum_{m\ge1} f_m z^m/m,\qquad
 zg'(z)=a\left(1-\frac{g(z)}{\sqrt{1-z}}\right).
$$
The expected decrease of the product at $2m$ is $a f_m/m$. Telescoping shows $g(1-)=\mathbb E e^{-\theta X}$. Set $u=(1-\sqrt{1-z})/(1+\sqrt{1-z})$, so $z=4u/(1+u)^2$. The integrating factor for the differential equation is $u^a$. Integrating from zero and letting $u\uparrow1$ gives
$$
 \mathbb E e^{-\theta X}
 =a\int_0^1 u^{a-1}\frac{1-u}{1+u}\,du
 =\int_0^\infty e^{-\theta x}\operatorname{sech}^2x\,dx,
$$
where the second equality follows by integration by parts and $u=e^{-2x}$. This proves the distribution formula. Its survival function is $2/(e^{2x}+1)$, giving $\mathbb EX=\log2$ and $\mathbb EX^2=\pi^2/12$.

## Earlier results

Elizalde's exact laws for this statistic use semiperimeter or minimal bounding square; Problem 8.1 asks for an area generating function. Pittel proved asymptotic independence and a quantitative description of extreme rows and columns. Diaconis, Janson and Rhoades identified the logistic limit of the Dyson rank (largest part minus number of parts). The limit above coincides in law with one half of the absolute value of that scaled rank limit. The finite statistics differ: for the partition $(2,1)$, the symmetry count is two and the rank is zero. A search of the original paper's citation trail and of published work on area-weighted conjugate-part coincidences on December 2, 2026 located these related results and no prior derivation of the law for $S$. [Elizalde](https://arxiv.org/abs/2002.12874) · [Pittel](https://arxiv.org/abs/1603.00923) · [Diaconis, Janson and Rhoades](https://arxiv.org/abs/1205.1252)
