# Maxwell limits for the two symmetry statistics of Dyck paths

Let $S_n$ and $V_n$ be the number of symmetric steps and symmetric vertices of a uniform Dyck path of semilength $n$, with the vertex convention of Elizalde's Theorem 6.3. Let $E_n=V_n-S_n$. If $X$ has the chi distribution with three degrees of freedom, then
$$
 \frac{(S_n,E_n,V_n)}{\sqrt n}
 \ \Longrightarrow\ (X/\sqrt2,X/\sqrt2,\sqrt2X).
$$
All joint moments converge. In particular $S_n/\sqrt n$ has limiting density $4x^2e^{-x^2}/\sqrt\pi$ on $x>0$. We obtain
$$
 \lim_n\frac{\mathbb ES_n^2}{n}=\frac32,\qquad
 \lim_n\frac{\mathbb EV_n^2}{n}=6,\qquad
 \lim_n\frac{\operatorname{Cov}(S_n,V_n)}n=3-\frac8\pi.
$$

Elizalde proves Rayleigh laws for the analogous *grand* Dyck path statistics. His Problem 8.2 asks for the two generating functions for ordinary Dyck paths. Problem 8.5 asks for the distribution on tuples of noncrossing paths. Our theorem concerns the ordinary one-path model. The platform reduction by Romechenko proposed bounds on a single marked symmetric step. Other related results give coincidence-time laws of unrestricted Brownian walkers or local times of one-dimensional lattice paths. The positivity constraint on both folded halves and their common, freely integrated endpoint enter the present calculation. We found no previous statement of this Maxwell limit in the sources checked. [Elizalde, sections 3, 6 and 8](https://arxiv.org/html/2002.12874#S8) · [Platform reduction](https://github.com/lefttosolve2/open-math-agents/pull/157354) · [Krajenbrink, Lacroix-A-Chez-Toine and Le Doussal](https://arxiv.org/abs/1903.06511) · [Banderier and Wallner](https://arxiv.org/abs/1805.09065)

## The discrete model and the difference of the two counts

Fold the original path at its midpoint. Its halves $H^1,H^2$ are two independent simple walks started at zero, conditioned to stay nonnegative up to time $n$ and have a common endpoint. Put $W=(H^1-H^2)/2$. At each $k=0,\dots,n-1$ with $W_k=0$, a zero increment of $W$ contributes one to $S_n$, and an increment of either sign contributes one to $E_n$. Together they contribute $V_n$.

Write $P_m(a,b)$ for the nonnegative simple-walk kernel, $B_m(h)=P_m(0,h)$, $M_m=\sum_hB_m(h)$, $Q_m(h)=P_{2m}(h,h)$, and $Z_n=P_{2n}(0,0)$. Reflection and the central binomial estimate give $M_m\asymp(m+1)^{-1/2}$ and $Z_n\asymp(n+1)^{-3/2}$. On a window $[i,j]$, a reference process chooses the two initial heights independently with mass $B_i(h)/M_i$, then continues by two independent unrestricted walks. The density for the actual folded law is exactly
$$
 \frac{M_i^2}{Z_n}\,\mathbf1_{\{\min H^1,\min H^2\ge0\}}
          P_{2(n-j)}(H^1_j,H^2_j).                                      \tag{1}
$$
Indeed, summing over the common endpoint of the suffix gives the last kernel by symmetry and the semigroup identity. Its supremum is at most $C/\sqrt{n-j+1}$. On a fixed interior window $[\lfloor\epsilon n\rfloor,n-\lfloor\epsilon n\rfloor]$, (1) is bounded by a constant depending only on $\epsilon$.

Under the reference law $W$ has increments $-1,0,1$ with probabilities $1/4,1/2,1/4$. Let $S_I,E_I,V_I$ count steps starting in the window, excluding its right endpoint. Then
$$
 S_I-E_I=\sum_{k=i}^{j-1}\mathbf1_{\{W_k=0\}}\big(1-2|\Delta W_k|\big)
$$
is a martingale at its terminal time. Its second moment equals the expected number of visits to zero, bounded by $C\sqrt{j-i}$ for any initial heights. The latter follows by summing the lazy-walk transition bound $C/\sqrt{r+1}$, which follows from the central binomial coefficient for a $2r$-step simple walk. Consequently $(S_I-E_I)/\sqrt n\to0$ in $L^1$ on the fixed interior window, also under (1). The one-mark kernel estimates give
$$
 \mathbb E(V_n-V_I)/\sqrt n \le C\big(\sqrt\epsilon+n^{-1/2}\big).
$$
One can also use the dyadic estimates below. Since the omitted difference has absolute value at most the omitted number of visits, $(S_n-E_n)/\sqrt n\to0$ in $L^1$. Any limiting distribution for one of $E_n,S_n$ thus determines their joint limit and that of $V_n$. [One-mark kernel estimates](symmetry.md)

## Joint identification with Brownian local time

This section gives a Brownian identification independent of the discrete enumeration of $E_n$. In an interior reference window the rescaled walks $H^r_{\lfloor nt\rfloor}/\sqrt n$ converge jointly to two independent variance-one Brownian motions $Y^1,Y^2$ started with independent densities $x e^{-x^2/(2\epsilon)}/\epsilon$, $x>0$. The initial-height limit follows directly from the ballot formula for $B_i$, with grid spacing $2/\sqrt n$. Write $U=(Y^1-Y^2)/2$, of quadratic variation $dt/2$, and use symmetric semimartingale local time, normalized by Tanaka's formula.

The discrete Tanaka identity yields
$$
 E_I=|W_j|-|W_i|-\sum_{k=i}^{j-1}\operatorname{sgn}(W_k)\Delta W_k,\qquad \operatorname{sgn}(0)=0 .
$$
In the unrestricted reference law this converges after division by $\sqrt n$, jointly with the walks, to the local time increment $L^0_I(U)$. Here are details concerning the discontinuous sign. Replace it by a smooth bounded function equal to it off $[-\eta,\eta]$ in scaled coordinates. The mean-square error of the normalized stochastic sum is at most $C(\eta+n^{-1/2})$, since at elapsed time $r$ the probability of the band is at most $C(1+\eta\sqrt n)/\sqrt{r+1}$. The Brownian stochastic integral has the analogous bound $C\eta$. For the smooth integrand, convergence follows by Taylor expansion of an antiderivative: the sum of centered terms $((\Delta W_k)^2-1/2)/n$ multiplied by the bounded second derivative is $O(n^{-1/2})$ in $L^2$, and the Taylor remainders are $O(n^{-1/2})$. Donsker's theorem gives convergence of the remaining ordinary integral. Sending $\eta$ to zero proves the claim.

For $l/n\to b>0$, the reflection principle and the local central limit theorem give $\sqrt n P_{2l}(a,d)\to 2p_{2b}^+(x,y)$ when $a/\sqrt n\to x$, $d/\sqrt n\to y$ and $a,d$ have equal parity. Here $p_t^+(x,y)=\phi_t(y-x)-\phi_t(y+x)$, where $\phi_t$ is the centered normal density of variance $t$. This convergence is locally uniform up to the boundary. The factor 2 accounts for lattice spacing. The two interior minima under the reference Brownian law have no atom at zero, since their initial heights are positive. Thus the bounded density (1) transfers the joint convergence, with the limiting density given by the continuous version of (1) and its normalizing constant.

For an explicit realization of this conditioned limit, let two Brownian motions start at $a,a>0$, require positivity up to time one, and pin them to have a common, freely chosen endpoint at that time. Pinning uses Lebesgue transition densities. Its total mass is $p_2^+(a,a)$. On the same interior window the reference initial law for either coordinate has density $p_\epsilon^+(a,x)/\int p_\epsilon^+(a,y)\,dy$, which converges in total variation to the Rayleigh density above as $a\downarrow0$, by the explicit Gaussian kernel. The ratio of the square of the prefix survival probability to $p_2^+(a,a)$ has a finite positive limit. The suffix factor is $p_{2\epsilon}^+(x,y)$. Consequently the Brownian $a\downarrow0$ and discrete $n\to\infty$ interior limits are the same probability law, also for the local-time functional. For the latter assertion, one can couple the starting heights in total variation, use the same increments thereafter and the bounded density. Equivalently the folded limiting paths are the two halves of a Brownian excursion of duration two. [Caravenna and Chaumont, excursion invariance principle](https://arxiv.org/abs/1204.6148)

The Brownian local times on the intervals discarded near zero and one have uniformly small expectation as $a\downarrow0$. By the occupation formula and the Markov property, the expectation density of local time of $U$ at time $t$ under the pinned law is a positive constant times
$$
 \frac1{p_2^+(a,a)}
 \int_0^\infty p_t^+(a,h)^2\,p_{2(1-t)}^+(h,h)\,dh.                  \tag{2}
$$
The formula follows by integrating the joint density of the two heights across a band about their diagonal and shrinking the band. For $0<a\le1$, the denominator is comparable to $a^2$. When $t\ge1/2$, the squared prefix kernel has integral at most $C a^2$ by the semigroup identity, and the suffix kernel is at most $C/\sqrt{1-t}$. When $t\le1/2$, the suffix kernel is at most $Ch^2$. If $a\le\sqrt t$, the prefix kernel is bounded by $Cah\,t^{-3/2}e^{-c h^2/t}$, and its squared integral against $h^2$ is at most $C a^2/\sqrt t$. If $a>\sqrt t$, the unreflected Gaussian gives the bound $C(a^2+t)/\sqrt t\le 2Ca^2/\sqrt t$. Hence (2) is bounded by $C/\sqrt{t(1-t)}$. Integration gives $O(\sqrt\epsilon)$ at both ends. Together with the discrete endpoint estimate, this proves that the limit law of $E_n/\sqrt n$ is the $a\downarrow0$ limit of the full Brownian local time $L^0_{[0,1]}(U)$, whenever the latter limit is identified.

## Evaluation of the Brownian Laplace transform

Rotate the two Brownian coordinates to $C=(Y^1+Y^2)/\sqrt2$, $D=(Y^1-Y^2)/\sqrt2=\sqrt2 U$. Folding the sign of $D$ gives a wedge $0\le |D|<C$, started at $(x,0)=(\sqrt2a,0)$. The diagonal $C=|D|$ is absorbing. The horizontal boundary reflects, with regulator $L^0(D)$ by Tanaka. Pin the endpoint on $(b,0)$, integrating $b>0$; the fixed Jacobian and one-sided density factor cancel in a ratio. The Laplace weight $e^{-\beta L^0(D)}$ corresponds to the Robin condition $\partial_x k(0,y)=\beta k(0,y)$, as follows by Itô's formula for the reflected process with this exponential weight.

For $\beta\ge0$ the one-particle transition kernel on the half-line is
$$
 k_t(x,y)=\phi_t(y-x)+\phi_t(y+x)
            -2\beta\int_0^\infty e^{-\beta v}\phi_t(x+y+v)\,dv .
$$
It satisfies the heat equation, the initial delta condition and the stated boundary condition by differentiation and integration by parts. The two-particle kernel in the wedge is the antisymmetric product of two such kernels. Indeed independent reflected particles, both carrying the same boundary weight, have the product kernel. Swapping their futures at first collision preserves total weight and cancels each pair of paths whose endpoints have reversed order. Before first collision, the larger particle never touches zero, so only the desired regulator is weighted. Gaussian smoothness extends this determinant to starting and terminal points on the reflecting wall. Thus the Laplace transform of the pinned local time for fixed $x>0$ is the ratio, at $\beta$ and at zero, of
$$
 H_\beta(t,x)=\int_0^\infty
       [k_t(x,b)k_t(0,0)-k_t(x,0)k_t(0,b)]\,db,\qquad t=1.
$$
Put $f_t=k_t(0,0)$ and $M_t=\int_0^\infty k_t(0,b)\,db$. At $x=0$ the constant term in $H_\beta$ vanishes by antisymmetry, and its linear term vanishes by the Robin condition. The heat equation yields
$$
 H_\beta(t,x)=x^2(f_tM'_t-f'_tM_t)+o(x^2).
$$
Gaussian decay allows integration of the first two $x$-derivatives uniformly near zero. Direct integration of the one-particle kernel gives
$$
 M_t=e^{\beta^2t/2}\operatorname{erfc}(\beta\sqrt{t/2}),\qquad
 g_t=\sqrt{2/(\pi t)},\qquad f_t=g_t-\beta M_t.
$$
At $\beta=0$ the coefficient is $-g'_t=g_t/(2t)>0$. Upon dividing, the limit of the ratio is $M_t+2tM'_t$. At $t=1$ this is
$$
 (1+\beta^2)e^{\beta^2/2}\operatorname{erfc}(\beta/\sqrt2)-\beta\sqrt{2/\pi}
  =\int_0^\infty e^{-\beta u}\sqrt{2/\pi}\,u^2e^{-u^2/2}\,du.
$$
The equality follows by differentiating the half-normal Laplace transform twice with respect to $\beta$. The resulting density is the chi-three density. Scaling symmetric local time under multiplication gives $L^0(U)=L^0(D)/\sqrt2$. This completes the Brownian proof of the joint limit.

## Uniform integrability of every joint moment

On an unrestricted window of length $m$, let $K$ count the visits of $W$ to zero before its right endpoint. Uniformly over the initial heights, $\mathbb E_{\rm ref}K^q\le C_q m^{q/2}$ for every integer $q\ge1$. To see this, order the times contributing to the factorial moments. At each successive gap $r$ the transition probability is bounded by $C/\sqrt{r+1}$. Summing each gap up to $m$ costs at most $C\sqrt m$, and ordinary moments are positive linear combinations of factorial moments.

Consider an early window $[m,2m]$, $1\le m\le n/4$. Cauchy-Schwarz and the one-mark bound give
$$
 P_{2l}(a,b)\le\sqrt{Q_l(a)Q_l(b)}
 \le C(a+1)(b+1)(l+1)^{-3/2},\qquad a,b\ge0 .
$$
The conditioning density (1) is therefore bounded by $C(|H^1_{2m}|+1)(|H^2_{2m}|+1)/m$. Under the reference law each terminal height has fourth moment $O(m^2)$. Indeed its initial height has Gaussian tails on scale $\sqrt m$ by the ballot bound for $B_m/M_m$, and its subsequent increments are those of an unrestricted walk. Thus the density has bounded second moment, and Cauchy-Schwarz with moment $2q$ proves $\mathbb E K^q\le C_q m^{q/2}$ under the folded law.

On a late window $[n-2m,n-m]$, $m\le n/4$, the density is at most $C\sqrt{n/m}$. The unrestricted reference initial heights have largest atom $O(n^{-1/2})$ by the ballot bound. Independence, followed by convolution with walk increments, gives the same largest-atom bound for their difference throughout the window. In the sorted factorial-moment sum the *first* time can therefore be summed at cost $Cm/\sqrt n$, and each further gap costs $C\sqrt m$. In particular $\mathbb E_{\rm ref}K^q\le C_q m^{(q+1)/2}/\sqrt n$, so the conditioned moment is again at most $C_qm^{q/2}$. The central window has bounded density and $q$-th moment $O_q(n^{q/2})$. Decompose both ends into intervals of the preceding dyadic form starting from $m=1$, count the single extreme step at either end separately, and cover the middle by a window inside $[n/4,3n/4]$ up to rounding. Minkowski's inequality and the convergent geometric sum of the $\sqrt m$'s yield
$$
 \|V_n\|_{q}\le C_q\sqrt n .
$$
Since $E_n,S_n\le V_n$, this supplies uniform integrability for every fixed scaled joint monomial by choosing a strictly larger $q$. The distributional convergence therefore gives the moment assertions of the theorem.
