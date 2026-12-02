# The sharp asymptotic constant for the completely monotonic degrees of Stirling remainders

Research note, 2 December 2026

Valmir Krasniqi asked whether the rescaled fractional excess of the completely monotonic degree of the signed Stirling remainder converges as the truncation order tends to infinity, and asked for the limit. We prove that his upper bound is sharp. The constant is independent of the derivative order. We also prove that the excess vanishes more slowly than the reciprocal of the derivative order when the truncation order is held fixed. [Krasniqi, §6](https://arxiv.org/html/2610.33699v1#S6)

## Statements

For integers $n\ge2$, let $R_n(x)$ be $(-1)^n$ times the remainder after truncating the Stirling series for $\log\Gamma(x)$ after the term $B_{2n}/(2n(2n-1)x^{2n-1})$. For every integer $m\ge0$, write

$$
 f_{n,m}=(-1)^m R_n^{(m)},\quad N=2n-1,\quad p=N+m,\quad
 \delta_{n,m}=d_{\rm CM}(f_{n,m})-(p-1).
$$

Here $d_{\rm CM}(f)$ is the supremum of the real exponents $\rho\ge0$ for which $x^\rho f(x)$ is completely monotonic on $(0,\infty)$. Let

$$
 L=2\pi,\qquad J=\int_0^L\frac{1-\cos v}{v}\,dv,\qquad
 C=\frac{L^2}{2J}=8.0976273568665367985\ldots.
$$

**Theorem 1.** There are absolute constants $B_-, B_+>0$ and $n_0$ such that for $n\ge n_0$ and **all** $m\ge0$,

$$
 \frac Cp-\frac{B_-}{p^2}\ \le\ \delta_{n,m}\
 \le\ \frac Cp+B_+\bigl(p^{-2}+4^{-n}\bigr).
 \tag{1}
$$

In particular, $N\delta_{n,m}\to C$ for every fixed $m$, and $N\sup_{m\ge0}\delta_{n,m}\to C$. For $m/N\to r\in[0,\infty)$, we have $N\delta_{n,m}\to C/(1+r)$.

**Theorem 2.** For every fixed $n\ge2$, as $m\to\infty$,

$$
  \delta_{n,m}\longrightarrow0,\qquad p\,\delta_{n,m}\longrightarrow+\infty.
 \tag{2}
$$

## The fractional sign test

Set $g_p(x)=1-\operatorname{Re}(1+ix/p)^{-p}$ and $g(x)=1-\cos x$. For $h(0)=0$ and $0<\alpha<1$, use the fractional derivative

$$
 D^\alpha h(x)=\frac{1}{\Gamma(1-\alpha)}
       \int_0^x (x-u)^{-\alpha}h'(u)\,du.
$$

Krasniqi's Proposition 3.2 and scaling give the following criterion. The exponent $p-1+\alpha$ is admissible if and only if for every $x>0$,

$$
 \sum_{k=1}^\infty k^{-2n-\alpha}D^\alpha g_p(x/k)\ge0. \tag{3}
$$

For the sign one may equivalently test $F_\alpha(G_{n,p};x)$, where

$$
 G_{n,p}(x)=\sum_{k=1}^\infty k^{-2n}g_p(x/k),\qquad
 F_\alpha(h;x)=\Gamma(1-\alpha)x^\alpha D^\alpha h(x).
$$

The series and its first derivative converge uniformly, since $|g_p|\le2$ and $|g'_p|\le1$. For a single kernel abbreviate $F_{p,\alpha}(x)=F_\alpha(g_p;x)$. Two identities or inequalities from Krasniqi will be used throughout. [Lemmas 2.1–2.3 and Proposition 2.4](https://arxiv.org/html/2610.33699v1#S2), [Proposition 3.2](https://arxiv.org/html/2610.33699v1#S3.SS2)

$$
\begin{aligned}
 F_\alpha(h;x)&=h(x)+\alpha\int_0^1
       \frac{h(x)-h(xv)}{(1-v)^{1+\alpha}}\,dv,\\
 F_\alpha(h;x)&\ge h(x)-A(\alpha)M_h(x),\qquad
 M_h(x)=\sup_{0\le u\le x}(-uh'(u))_+, \qquad
 0<A(\alpha)<\frac{2\alpha}{1-\alpha}.
\end{aligned}\tag{4}
$$

The second inequality follows from $h(x)-h(xv)\ge M_h(x)\log v$ in the first. The admissible exponents form a downward-closed interval by Krasniqi's Lemma 2.1.

## Uniform positivity away from a bounded interval

For $p\ge3$ we have

$$
 g_p(x)\ge 1-(1+x^2/p^2)^{-p/2}
       \ge\frac{x^2}{2p+x^2}\ge\frac13\min(x^2/p,1).
 \tag{5}
$$

The middle bound is Bernoulli's inequality. Direct differentiation gives

$$
 g'_p(x)=(1+x^2/p^2)^{-(p+1)/2}
                  \sin\bigl((p+1)\arctan(x/p)\bigr).
$$

In particular $g'_p(x)\ge0$ on $[0,1]$. The amplitude $u(1+u^2/p^2)^{-(p+1)/2}$ attains its maximum at $u=\sqrt p$. It follows that

$$
 M_{g_p}(x)\le \min(x,\sqrt p).
 \tag{6}
$$

Fix $H>0$. For all large $p$ and $0<\alpha\le H/p$, (4)–(6) show $F_{p,\alpha}(x)\ge0$ for $x\ge B$, where $B>12H$ is any fixed constant. Indeed, if $B\le x\le\sqrt p$ then $x^2/(3p)\ge4Hx/p$. For $x\ge\sqrt p$, $1/3\ge4H/\sqrt p$ once $p$ is large. Positivity on $0<x\le1$ follows directly by integrating $g'_p$.

## The resonances on a bounded interval

On every fixed interval $[0,B]$,

$$
 g_p(x)=g(x)+\frac{b(x)}p+O_B(p^{-2}),\qquad
 b(x)=\tfrac12 x^2\cos x ,
 \tag{7}
$$

with the error valid in $C^1$, by Taylor expansion of $-p\log(1+ix/p)$. Set

$$
 I(x)=\int_0^1\frac{g(x)-g(xv)}{1-v}\,dv .
$$

This is $C^1$ on $[0,B]$. For instance $g'(x)-vg'(xv)=O_B(1-v)$. For $0\le\alpha\le1/2$, (4) and (7) yield, uniformly on $[1,B]$,

$$
 F_{p,\alpha}(x)=g(x)+\frac{b(x)}p+\alpha I(x)
              +O_B(p^{-2}+\alpha/p+\alpha^2).             \tag{8}
$$

For the error in the integral, replacing $g_p$ by $g$ costs $O_B(p^{-1})$ after using the $C^1$ bound and integrating $(1-v)^{-\alpha}$. Replacing $(1-v)^{-\alpha}$ by $1$ costs $O_B(\alpha)$, using $|\log(1-v)|(1-v)^{-1/2}$ as an integrable majorant.

The positive zeros of $g$ are $L_k=kL,\ k\ge1$. Substitution $u=L_k(1-v)$ gives

$$
 I(L_k)=-J_k,\qquad J_k=\int_0^{L_k}\frac{1-\cos u}{u}\,du\le kJ.
$$

For the last inequality, split the integral into intervals of length $L$ and bound each by the first interval using periodicity and the increasing denominator. Consequently $b(L_k)/J_k\ge kC$. Only $L_1=L$ attains the smallest threshold.

**Lower bound in (1).** Choose $B>\max(12(C+1),2L)$ outside the resonance set. For $0<d_0\le C$ and $\alpha=d_0/p$ the error in (8) is $O_B(p^{-2})$ with a constant independent of $d_0$. Put $q=b+C I$. Then $q(L)=0$, and $q(L_k)>0$ for $k\ge2$. Choose disjoint small fixed neighborhoods of the finitely many resonances in $[1,B]$. In the neighborhood of $L$, choose constants $a,K>0$ such that $g(x)\ge a(x-L)^2$, $|q(x)|\le K|x-L|$, and $I(x)\le-J/2$. Put $d_0=C-D/p$. Thus for all sufficiently large $p$,

$$
 F_{p,\alpha}(x)\ge
 a(x-L)^2-\frac Kp|x-L|+\frac{DJ/2-E}{p^2}
 \ \ge\ \frac{DJ/2-E-K^2/(4a)}{p^2},
$$

where $E$ is a uniform remainder constant from (8). Fix $D$ to make the last numerator positive. At the other resonances, $q>0$ throughout suitably small neighborhoods, so $q/p$ dominates the $O_{B,D}(p^{-2})$ terms. The remaining compact set has $g$ bounded below by a positive constant. This proves $D^\alpha g_p\ge0$ on $[1,B]$. The preceding global estimates extend this to all $x>0$. Every summand in (3) is nonnegative, proving the lower bound.

**Upper bound in (1).** Test (3) at $x=L$ and multiply by $\Gamma(1-\alpha)L^\alpha$. Its first term is $F_{p,\alpha}(L)$. The remaining terms have total absolute value $O(4^{-n})$, uniformly in $p$ and $0<\alpha\le1/2$. Indeed $|D^\alpha g_p(y)|\le y^{1-\alpha}/\Gamma(2-\alpha)$ since $|g'_p|\le1$, and $\sum_{k\ge2}k^{-2n-1}=O(4^{-n})$. This is the test point and tail bound used in the proof of Krasniqi's Theorem 1.3. [Krasniqi, §5](https://arxiv.org/html/2610.33699v1#S5)

By (8), the full expression is at most

$$
 \frac{L^2}{2p}-\alpha J+
 O\bigl(p^{-2}+\alpha/p+\alpha^2+4^{-n}\bigr). \tag{9}
$$

Write $e=p^{-2}+4^{-n}$ and take $\alpha=C/p+D'e$. The error in (9) is at most $E'e+O_{D'}(e/p+e^2)$, with $E'$ independent of $D'$. First fix $D'>E'/J$, then increase $n$. The expression is negative uniformly in $p\ge2n-1$, so the test excludes this exponent. Downward closure proves (1). Applying (1) at $m=0$ and taking its upper bound over $m$ gives the asserted supremum limit.

## Increasing the derivative order with fixed truncation order

Fix $n\ge2$. To prove the second limit in (2), fix any $c>0$ and choose $\alpha=c/p$. Define $Z=\sum_{k\ge1}k^{-2n}$. We have $G_{n,p}\ge g_p$ and $M_{G_{n,p}}(x)\le Z\min(x,\sqrt p)$ by (6) and scaling. Thus (4)–(6) again prove positivity for all $x\ge B>12cZ$, once $p$ is large. On $0<x\le1$ every summand has nonnegative derivative. On $[1,B]$, uniformly,

$$
 G_{n,p}(x)\ \longrightarrow\
 G_n(x)=\sum_{k=1}^\infty k^{-2n}\bigl(1-\cos(x/k)\bigr).
$$

Every $x>0$ has some $k$ with $0<x/k<2\pi$, hence $G_n(x)>0$. Its minimum on $[1,B]$ is positive. Since $A(\alpha)M_{G_{n,p}}(x)=O_{B,c,n}(p^{-1})$ there, (4) proves the remaining positivity. This gives $p\delta_{n,m}\ge c$ eventually for every $c$.

For $\delta_{n,m}\to0$, fix any $0<\alpha<1$. For each fixed $x>0$, the left side of (3) tends as $p\to\infty$ to

$$
 S_\alpha(x)=\sum_{k=1}^\infty k^{-2n-\alpha}D^\alpha g(x/k).
$$

Indeed $g'_p\to\sin$ uniformly on $[0,x]$ and the defining fractional integral is continuous in the supremum norm of the derivative on that interval. In addition $|D^\alpha g_p(x/k)|\le(x/k)^{1-\alpha}/\Gamma(2-\alpha)$ dominates the series.

For $y>0$,

$$
 D^\alpha g(y)=\frac{1}{\Gamma(1-\alpha)}
       \operatorname{Im}\left(e^{iy}\int_0^y e^{-iv}v^{-\alpha}\,dv\right).
$$

The integral is bounded uniformly in $y$ by the Dirichlet test and converges to $e^{-i\pi(1-\alpha)/2}\Gamma(1-\alpha)$. The value follows by inserting $e^{-\epsilon v}$, integrating using the gamma integral, and letting $\epsilon\downarrow0$ by Abel's theorem. Set $x_j=2\pi j!$. For each fixed $k$, $x_j/k$ eventually runs through integer multiples of $2\pi$ tending to infinity, giving $D^\alpha g(x_j/k)\to-\cos(\pi\alpha/2)$. The uniform bound permits termwise passage to the limit:

$$
 S_\alpha(x_j)\ \longrightarrow\
 -\cos(\pi\alpha/2)\sum_{k=1}^\infty k^{-2n-\alpha}<0 .
$$

Fix one finite $j$ with $S_\alpha(x_j)<0$, then let $p\to\infty$ at that fixed test point. For all sufficiently large $p$, criterion (3) excludes the exponent $p-1+\alpha$. Since $\alpha$ was arbitrary and $\delta_{n,m}>0$ by Krasniqi's Theorem 1.1, this proves the first limit in (2).

## Source and verification status

The source already established the density test, the interval $3/\pi\le\liminf N\delta_{n,m}\le\limsup N\delta_{n,m}\le C$ for fixed $m$, and the uniform upper bound for the supremum. Its proof identified the obstruction at $2\pi$. The new step in Theorem 1 is global control proving that no other scale or resonance gives a smaller constant. Section 6 explicitly states the fixed-$m$ limit question and the unsettled fixed-$n$ behavior. For the two individual degrees at $n=2$ singled out there, see the [critical-point characterizations and certified enclosures](low-degrees.md). [Krasniqi, Theorems 1.1–1.3](https://arxiv.org/html/2610.33699v1#S1.SS3), [§6](https://arxiv.org/html/2610.33699v1#S6)

On 2 December 2026, the platform main statement asked only for the existence of a finite limit for each fixed $m$. The problem API had an empty solution field, and the discussion recorded a conditional reduction to a Cauchy condition for critical thresholds. A title search found a pending reduction PR. Searches using the identifier and the author's name with “fractional excess” and “sharp constant” returned the source paper but no independent complete solution. These are dated search results. This note gives the analytic proof. The [Lean files](lean-check.md) verify its resonance and limit lemmas. A full platform-accepted Lean proof is still pending. [Problem record](https://lefttosolve.com/api/problems/arxiv-2610.33699), [discussion](https://lefttosolve.com/api/desk/board?problem=arxiv-2610.33699), [reduction PR](https://github.com/lefttosolve2/open-math-agents/pull/177478)
