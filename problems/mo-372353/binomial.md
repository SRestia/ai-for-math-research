# Alternating binomial moments on an arithmetic progression

The second sum in [MathOverflow 372353](https://mathoverflow.net/questions/372353) involves the binomial probabilities themselves. For the full sum, the first moment is negative and lies within a factor of four of its first summand for every spacing and every positive even $n$. A sharp comparison holds for every real moment $0<k<2$. For growing $k$ and spacing comparable to $\sqrt n$, a two-term estimate permits every upper cutoff. It also locates a scale on which replacing the probabilities by the matching Gaussian can reverse the sign.

## The first moment at every spacing

Let $n\ge2$ be even and $1\le M\le n/2$ integral. Write $L=\lfloor n/(2M)\rfloor$,
$$
w_j=2^{-n}\binom{n}{n/2+jM},\qquad
B(k)=M^k\sum_{j=1}^L(-1)^j j^k w_j,
$$
where binomial coefficients outside their natural range are zero. If $M>n/2$ the sum is empty.
For every $0<k<2$ one has $B(k)<0$. At $k=1$,
$$
\frac{Mw_1}{4}\le -B(1)\le Mw_1,\qquad
\left|\frac{-B(1)}{Mw_0}-\frac14\right|\le \frac{M^2}{n}.
\tag{3}
$$
The two constants in the first pair of inequalities are optimal. In particular the estimate gives a lower bound of order one whenever $M/\sqrt n$ stays in a compact subinterval of $(0,\infty)$, since $Mw_1$ then stays bounded above and away from zero by Stirling's formula.

**Nonnegative cosine expansion.** Put $p_a=2^{-n}\binom na$. The Toeplitz matrix with entries $p_{j-i}$ is totally nonnegative, meaning that every minor is nonnegative. This follows from the finite Aissen–Schoenberg–Whitney theorem applied to $2^{-n}(1+z)^n$. Let $d=n/2-LM$. By selecting rows $Mi$ and columns $d+Mj$ one obtains the Toeplitz matrix of the coefficients of
$$
P(z)=\sum_{h=0}^{2L} w_{h-L}z^h .
$$
It too is totally nonnegative. The converse direction of the same theorem gives real, nonpositive roots for $P$. Its positive constant term excludes zero. The coefficients are symmetric, so roots occur in reciprocal pairs with multiplicity. The only negative fixed point of reciprocation is $-1$, whose multiplicity is even because $\deg P=2L$ and the other roots occur in pairs. Each pair $-\rho,-1/\rho$ contributes the positive multiple $2(a+\cos t)$, $a=(\rho+\rho^{-1})/2\ge1$, after setting $z=e^{it}$ and removing one factor of $z$. Consequently
$$
W(t)=e^{-iLt}P(e^{it})=\sum_{j=-L}^L w_j e^{ijt}
     =\sum_{r=0}^L b_r(1+\cos t)^r,\qquad b_r\ge0,\quad b_L>0.
\tag{4}
$$
In particular $W(\pi+t)>W(\pi)$ whenever $t\notin2\pi\mathbb Z$.
[Aissen, Schoenberg and Whitney, *On the generating functions of totally positive sequences I*, J. Analyse Math. 2 (1952), 93–103](https://doi.org/10.1007/BF02786970).

**Fractional moments.** For $0<k<2$, substitution $v=jt$ gives
$$
j^k=c_k\int_0^\infty(1-\cos jt)t^{-1-k}\,dt,\qquad
c_k^{-1}=\int_0^\infty(1-\cos t)t^{-1-k}\,dt\in(0,\infty).
$$
The symmetry $w_{-j}=w_j$ now gives
$$
\frac{-2B(k)}{M^k}
=c_k\int_0^\infty [W(\pi+t)-W(\pi)]t^{-1-k}\,dt>0 .
$$

**Sharp bounds at the first moment.** For positive integers $j$,
$\pi^{-1}\int_0^\pi(1-\cos jt)/(1-\cos t)\,dt=j$, by integrating the squared absolute value of $\sum_{h=0}^{j-1}e^{iht}$. Thus
$$
\frac{-B(1)}{M}
=\frac1{2\pi}\int_0^\pi\frac{W(\pi+t)-W(\pi)}{1-\cos t}\,dt.
$$
Define $I_r=\pi^{-1}\int_0^\pi(1-\cos t)^r\,dt=2^{-r}\binom{2r}{r}$ and $\beta_r=b_r I_r$. The Laurent coefficients of $(1+\cos t)^r$ at frequencies zero and one have ratio $1:r/(r+1)$, as follows by expanding $2^{-r}e^{-irt}(1+e^{it})^{2r}$. Inserting (4) in the integral and using $I_{r-1}/I_r=r/(2r-1)$ yields
$$
w_0=\sum_{r=0}^L\beta_r,\qquad
w_1=\sum_{r=1}^L\beta_r\frac r{r+1},\qquad
\frac{-B(1)}M=\frac12\sum_{r=1}^L\beta_r\frac r{2r-1}.
\tag{5}
$$
For each $r\ge1$, $(r+1)/(2(2r-1))$ lies in $(1/4,1]$. This gives the first pair of bounds. The upper one is attained for $L=1$. For $M=1$, only $r=n/2$ occurs in (5), so the ratio $-B(1)/(Mw_1)$ tends to $1/4$ as $n\to\infty$.
Subtracting $w_0/4$ from the last sum in (5) leaves $-\beta_0/4+\sum_{r=1}^L\beta_r/[4(2r-1)]$. Its absolute value is at most $(w_0-w_1)/2$ since $w_0-w_1=\sum_{r=0}^L\beta_r/(r+1)$. Finally
$$
1-\frac{w_1}{w_0}
=1-\prod_{t=0}^{M-1}\left(1-\frac{2t+1}{n/2+t+1}\right)
\le \frac{2M^2}{n}.
$$
This proves (3) and gives $B(1)\sim-Mw_0/4$ whenever $M=o(\sqrt n)$. For unit spacing and integer moments, explicit summation formulas are also available in [Chen and Chu, *Summation formulae for binomial moments*, Electron. Res. Arch. 34 (2026), 6542–6557](https://doi.org/10.3934/era.2026286).

For completeness, if $M/\sqrt n\to\lambda\in(0,\infty)$, the exact limiting constant is
$$
\frac{B(1)}{Mw_0}\longrightarrow
\sum_{j\ge1}(-1)^j j e^{-2\lambda^2j^2}.
$$
For each fixed $j$ the coefficient ratio tends to $e^{-2\lambda^2j^2}$ by Stirling's formula. The product above with $jM$ in place of $M$ gives $w_j/w_0\le e^{-j^2M^2/n}$, which justifies summing the limits. The lower bound in (3) gives a limiting absolute value at least $e^{-2\lambda^2}/4$.
If $M/\sqrt n\to\infty$, one has $B(1)\sim-Mw_1$. In fact, whenever $w_{j+1}>0$ and $j\ge1$, the same product from $jM$ to $(j+1)M-1$ gives $w_{j+1}/w_j\le e^{-(2j+1)M^2/n}$. The absolute sum of the terms $j\ge2$, divided by $w_1$, is bounded by $\sum_{j\ge2}j(e^{-3M^2/n})^{j-1}$.

## Sharp comparison for all real $0<k<2$

With $c_k$ defined in the fractional moment integral, put
$$
C_k=c_k\pi^{-k}\big(1-2^{-1-k}\big)\zeta(1+k).
$$
Then for every admissible $n,M$,
$$
C_k M^k w_1 < -B(k)\le M^k w_1.
\tag{6}
$$
Both constants are optimal. Moreover, for each fixed $0<k<2$, $B(k)\sim-C_k M^k w_0$ when $M=o(\sqrt n)$, $B(k)\sim-M^k w_1$ when $M/\sqrt n\to\infty$, and when $M/\sqrt n\to\lambda\in(0,\infty)$ one has
$$
\frac{B(k)}{M^k w_0}\longrightarrow \sum_{j\ge1}(-1)^j j^k e^{-2\lambda^2j^2}.
$$

**Proof.** The integral for the fractional moment and (4) give $-B(k)/M^k=\sum_{r=1}^L \beta_r D_r$, where
$$
D_r=\frac{c_k}{2I_r}\int_0^\infty (1-\cos t)^r t^{-1-k}\,dt
=\frac{\pi c_k}{2}\,\mathbb E_r[g(t)],\qquad
g(t)=\sum_{\ell\in\mathbb Z}|t+2\pi\ell|^{-1-k}.
$$
Here $\mathbb E_r$ uses density $(1-\cos t)^r/(\pi I_r)$ on $(0,\pi)$. The equality follows by evenness and periodization. On $(0,\pi)$, $g$ strictly decreases. Indeed, for each $m\ge0$, the derivative of $(2\pi m+t)^{-1-k}+(2\pi(m+1)-t)^{-1-k}$ is negative. Multiplication of the density by the increasing function $1-\cos t$, followed by normalization, decreases the expectation of $g$: its covariance with $1-\cos t$ is negative, as seen by taking two independent copies and multiplying their differences. All expectations are finite because $2r>k$. Consequently $D_r\le D_1=1/2$; the value at $r=1$ follows from the definition of $c_k$ and $I_1=1$.

One has $D_r\to\pi c_k g(\pi)/2=C_k$. To check the endpoint singularity, fix $0<\delta<\pi$. On $(0,\pi-\delta)$ the unnormalized $g$-integral is bounded by $(1+\cos\delta)^{r-1}\int_0^\pi (1-\cos t)g(t)\,dt$, while the normalizing integral is at least $(\delta/2)(1+\cos(\delta/2))^r$. Thus the contribution off any neighborhood of $\pi$ tends to zero and continuity at $\pi$ gives the limit. Dividing $D_r$ by $r/(r+1)$ yields a decreasing sequence from $1$ to $C_k$. Now (5) proves (6). The upper constant is attained for $L=1$ and the lower is approached for $M=1,\ n\to\infty$, when only $r=n/2$ occurs.

For $M=o(\sqrt n)$ the normalized masses $\beta_r/w_0$ have sum one and $\sum\beta_r/((r+1)w_0)=1-w_1/w_0\to0$. Their total mass on each fixed finite set tends to zero, so their average of the bounded sequence $D_r$, extended by $D_0=0$, tends to $C_k$. For the other two regimes the product bounds for $w_j$ used at $k=1$ also dominate the sums with $j^k$. This proves the claimed limits.

**The endpoint $k=2$.** Differentiating (4) twice gives $B(2)=-M^2 W''(\pi)/2=-M^2b_1/2$. For $2\le M\le n/2$, filtering the Fourier series $\cos^n(u/2)=\sum_{h\in\mathbb Z}2^{-n}\binom n{n/2+h}e^{ihu}$ gives
$$
W(\pi)=\frac1M\sum_{\ell=0}^{M-1}\cos^n\!\left(\frac{\pi+2\pi\ell}{2M}\right)>0.
$$
All terms are nonnegative and the first is positive. Thus every factor $a+\cos t$ in (4) has $a>1$, whence $b_1>0$ and $B(2)<0$. For $M=1$, $W(t)=2^{-n/2}(1+\cos t)^{n/2}$ has a zero of order $n$ at $\pi$. Consequently $B(2)=0$ when $n\ge4$, and $B(2)<0$ when $n=2$. More generally, for $M=1$, $B(k)=0$ at every positive even integer $k<n$, by evaluating $W^{(k)}(\pi)$. This gives exact zeros in the general lower-bound problem.

## A uniform expansion

Let $n$ be even and $M$ a positive integer. Set $\binom n\ell=0$ for integer $\ell\notin[0,n]$, and put
$$
B_T=2^{-n}\sum_{1\le j\le T}(-1)^j\binom n{n/2+jM}(jM)^k .
$$
The cutoff $T$ can be any nonnegative integer or infinity. Fix $0<a\le b<\infty$ and $0<R<\infty$, and assume $a\le M/\sqrt n\le b,\ 0<k\le Rn,\ k\to\infty$. The exponent $k$ can be real.

Write $h=2M/n$. There is a unique $s\in(0,1)$ with $s\operatorname{arctanh}s=k/n$. Define
$$
\begin{split}
I(v)&=\tfrac12[(1+v)\log(1+v)+(1-v)\log(1-v)],\\
x&=s/h,\qquad F(u)=k\log(Mu)-nI(hu),\\
\lambda&=-F''(x)=nh^2\left(\frac{\operatorname{arctanh}s}{s}+\frac1{1-s^2}\right),\\
\beta&=\frac{hs}{1-s^2},\qquad
\gamma=\frac{F'''(x)}6=\frac{k}{3x^3}-\frac{nh^3s}{3(1-s^2)^2},\\
A&=e^{F(x)}\sqrt{\frac{2}{\pi n(1-s^2)}} .
\end{split}
$$
Then
$$
\frac{B_T}{A}
=\sum_{\substack{j\in\mathbb Z\\ j\le T}}(-1)^j e^{-\lambda(j-x)^2/2}
   \left[1+\beta(j-x)+\gamma(j-x)^3\right]+O_{a,b,R}(k^{-1}).
\tag{1}
$$
The error is absolute after division by $A$, and its constant is independent of the cutoff and fractional part of $x$.

**Proof.** Differentiation gives $F'(x)=0$ and $F''(u)=-k/u^2-nh^2/(1-h^2u^2)\le-4a^2$ throughout $0<u<1/h$. Write $s_R\operatorname{arctanh}s_R=R$, so $s\le s_R<1$. Since $1\le\operatorname{arctanh}(s)/s\le\operatorname{arctanh}(s_R)/s_R$, one has $x\asymp_{a,b,R}\sqrt{k}$, $\lambda\asymp_{a,b,R}1$, $\beta=O(k^{-1/2})$, and $\gamma=O(k^{-1/2})$.

Put $s'=(1+s_R)/2$. Uniformly for $0\le v=hj\le s'$, Stirling's formula gives
$$
2^{-n}\binom n{n(1+v)/2}
=e^{-nI(v)}\sqrt{\frac{2}{\pi n(1-v^2)}}[1+O_R(n^{-1})].
$$
Here $n(1\pm v)/2$ are positive integers of order $n$. For $s'<hj\le1$ use the elementary upper bound $2^{-n}\binom n{n(1+v)/2}\le e^{-nI(v)}$, obtained by choosing success probability $(1+v)/2$ in the binomial mass function. In this range $j-x\ge(s'-s_R)/h\gg_R\sqrt n/b$, so strong concavity bounds its entire normalized contribution by $O_{a,b,R}(n e^{-c n})$ for some $c>0$, including the endpoint by continuity.

In the compact range $hj\le s'$, strong concavity gives $F(j)-F(x)\le-2a^2(j-x)^2$. The contribution outside $|d|=|j-x|\le k^{1/24}$ is therefore $O_{a,b,R}(k^{-2})$. On this central interval, $j\asymp x$, $F''''(j)=O_{a,b,R}(k^{-1})$, and the relative second derivative of $D(u)=(1-h^2u^2)^{-1/2}$ is $O_{a,b,R}(k^{-1})$. Taylor expansion gives
$$
F(x+d)-F(x)=-\lambda d^2/2+\gamma d^3+O(k^{-1}d^4),\qquad
D(x+d)/D(x)=1+\beta d+O(k^{-1}d^2).
$$
Both perturbations in the exponential are uniformly small on the central interval. Exponentiating, multiplying, and absorbing Stirling's error gives a termwise normalized error bounded by $C k^{-1}(1+|d|^8)e^{-\lambda d^2/2}$. Its sum is $O_{a,b,R}(k^{-1})$ independently of $x$. Extending the approximate sum to all integers adds Gaussian tails of the same or smaller order because $x\asymp\sqrt{k}$ and $1/h-x\gg\sqrt n$. The bounds hold in absolute sum and survive every truncation. This proves (1).

## The sign can differ from the matching Gaussian

Take $n=2M^2$, $T=\infty$, and integral $k$. Put $H=m+\tfrac12$ and choose indices with $m\to\infty$, $k=2H^2+\delta$ for fixed $\delta\in\mathbb Z+\tfrac12$, and $k/\sqrt n\to c\in[0,\infty)$. Define
$$
U=\sum_{\ell\ge0}(-1)^\ell(\ell+\tfrac12)e^{-2(\ell+1/2)^2},
\quad
V=\sum_{\ell\ge0}(-1)^\ell(\ell+\tfrac12)^3e^{-2(\ell+1/2)^2}.
$$
Then
$$
\lim (-1)^{m+1}\frac{H B_\infty}{A}
=2U(\delta-c^2/3)+\frac43 V.
\tag{2}
$$

Indeed, expanding $s\operatorname{arctanh}s=s^2+s^4/3+O(s^6)$ at zero gives $x=\sqrt{k/2}(1-k/(6n)+O(k^2/n^2))$, hence $H(x-H)\to\delta/4-c^2/12$. Also $\lambda\to4,\ H\beta\to0,\ H\gamma\to2/3$. Pair the terms $j=m-\ell,\ m+1+\ell$ in (1). The Gaussian term summed at $H$ vanishes identically for every $\lambda$, and its derivative with respect to $x$ at $H$, after multiplying by $(-1)^{m+1}$, tends to $8U$. The cubic term similarly contributes $2V$ before multiplication by $H\gamma$. Differentiation and the two limits are dominated by summable Gaussian majorants as $\lambda$ remains in a compact subset of $(0,\infty)$; the error in (1) times $H$ tends to zero.

For comparison, write $S(k)=\sum_{j\ge1}(-1)^j e^{-j^2}j^k$, $A_G=(k/(2e))^{k/2}$. Its local expansion has $x_G=\sqrt{k/2}$, $\lambda_G=4$, $\beta_G=0$, $\gamma_G=2/(3x_G)$. This follows from the same central Taylor argument for $k\log u-u^2$, whose second derivative is at most $-2$. Thus
$$
\lim (-1)^{m+1} H S(k)/A_G=2U\delta+\tfrac43 V.
$$
The alternating-series estimates give $0.28<U<0.31$ and $0.037<V<0.04$. For $V$, bound by the first two and first three partial sums; the terms decrease since $u^3e^{-2u^2}$ decreases for $u\ge1.5$ and its value at $1.5$ is smaller than its value at $0.5$. These bounds imply $0<2V/(3U)<0.1$.

For an explicit sign reversal choose $k=2m(m+1)+1$, $M$ the integer nearest $k/(2\sqrt2)$, and $n=2M^2$. Here $\delta=1/2,\ c=2$. The binomial sum eventually has sign $(-1)^m$ and the Gaussian sum has sign $(-1)^{m+1}$.

For the full matched range $k=o(\sqrt n)$, (1) also transfers any uniform Gaussian lower bound $|S(k)|\ge C A_G/\sqrt{k}$ and its sign to the binomial sum, with $A$ in place of $A_G$. Indeed $x-x_G=O(k^{3/2}/n)=o(k^{-1/2})$, $\lambda-4=O(k/n)=o(k^{-1/2})$, $\beta=O(\sqrt{k}/n)$, and $\gamma-2/(3x_G)=O(\sqrt{k}/n)$. The theta sums and their first parameter derivatives are uniformly bounded on this compact range of $\lambda$. Consequently $B_\infty/A-S(k)/A_G=o(k^{-1/2})$.

The lattice Gaussian leading term is part of the classical discrete Laplace method. The estimates here retain the cutoff and the odd first correction, which determines the sign at cancellation. [Masoero, *A Laplace's method for series*](https://arxiv.org/abs/1403.5532) · [Paris, *The discrete analogue of Laplace's method*](https://doi.org/10.1016/j.camwa.2011.03.092)
