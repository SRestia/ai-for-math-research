# Quantile and exponential-tilt comparisons for the one-shot separability constant

For a real random variable with law $\mu$, write $\phi_\mu(x)=\inf_{c\in\mathbb R}\mathbb E e^{c(X-x)}=e^{-\Lambda_\mu^*(x)}$ and $b_\mu=\mathbb E\phi_\mu(X)$. Infinite moment generating function values are allowed inside the infimum. Grechuk asked whether the largest $b_\mu$ among nondegenerate log-concave distributions is attained by the Laplace law $L$, with density $e^{-|x|}/2$. Changes of location and nonzero scale preserve $b$. [Original question](https://mathoverflow.net/questions/387490) · [Platform statement](https://lefttosolve.com/p/mo-387490#lean)

For symmetric log-concave distributions, the expectation inequality $b_\mu\le b_L$ is a special case of a higher-dimensional theorem of Brazitikos and Chasapis. Their proof compares the Cramér transforms at a common coordinate after variance normalization and then compares the integrals. Below we obtain a pointwise inequality at matched quantiles. For nonsymmetric laws we obtain the elementary uniform bound $1-1/(2e)$ and the stronger bound $b_\mu<0.810$, improving the $1-1/(4e)$ in their Proposition 1.4. We also prove the exact maximum within the entire asymmetric Laplace family. The sharp bound for general nonsymmetric densities remains open here. [Brazitikos and Chasapis, Proposition 1.4, Theorem 4.13 and Corollary 4.18](https://arxiv.org/html/2405.07253v2)

## A one-sided quantile bound

Let $F$ be the distribution function of any nondegenerate log-concave density and $Q$ its inverse on $(0,1)$. For $u\ge1$,

$$\phi_\mu(Q(1-e^{-u}))\le ue^{1-u},\qquad \phi_\mu(Q(e^{-u}))\le ue^{1-u}.$$

Indeed $H(x)=-\log(1-F(x))$ is strictly increasing and convex in the interior of the support, by log-concavity of the survival function. Its inverse $g$ is strictly increasing and concave on $(0,\infty)$. If $V$ is a standard exponential, $g(V)$ has law $\mu$. Given $u>0$, choose a positive, finite supporting slope $m$ of $g$ at $u$. Such a slope exists at every interior point of a strictly increasing concave function on this open half-line. For $0\le a<1$,

$$\phi_\mu(g(u))\le \mathbb E \exp((a/m)(g(V)-g(u)))\le \frac{e^{-au}}{1-a}.$$

At $u\ge1$ choose $a=1-1/u$. Reflection gives the second inequality. Each of these one-sided bounds is attained at all $u\ge1$ by the corresponding one-sided exponential law. Since $1/e<1/2$, the two affected tails are disjoint. On the intervening quantiles use $\phi\le1$. Integration gives

$$1-b_\mu\ge 2\int_1^\infty (1-ue^{1-u})e^{-u}\,du=\frac{1}{2e},\qquad b_\mu\le 0.8160602795.$$

This uses the supporting-line method of Brazitikos and Chasapis, Theorem 3.4, with each one-sided survival function in place of the minimum half-space depth.

## A stronger uniform bound from the density at a median

Normalize the median to zero and the density there to $1/2$. Choose a supporting slope $g$ of the concave $\log f$ at zero, so $f(x)\le e^{gx}/2$. Integrating on the left if $g>0$, and on the right if $g<0$, gives $|g|\le1$. Write

$$\psi_+(v)=Q(1-e^{-v}/2),\qquad \psi_-(v)=-Q(e^{-v}/2).$$

Both are increasing concave functions starting at zero, with right derivative $1$ there because $f$ is continuous at its interior median. In particular every interior supporting slope $m$ satisfies $0<m\le1$. The density bound gives, for $v>0$,

$$1-e^{-v}=2\int_0^{\psi_+(v)} f(y)\,dy\le \int_0^{\psi_+(v)}e^{gy}\,dy,\qquad \psi_+(v)\ge\frac{\log(1+g(1-e^{-v}))}{g}.$$

The limiting expression at $g=0$ is $1-e^{-v}$. Reflection gives the same statement for $\psi_-$ with $-g$. At $\psi_+(t)$ test the tilt $a/m$, $0\le a<1$, with $m$ a supporting slope of $\psi_+$ at $t$. On the positive half, use the same tangent as in the one-sided argument. On the negative half use $\psi_+(t)\ge mt$, $m\le1$ and the lower bound for $\psi_-$. Since $1-e^{-V}$ is uniform on $(0,1)$ when $V$ is standard exponential, this gives

$$\phi_\mu(\psi_+(t))\le\tfrac12 e^{-at}\big((1-a)^{-1}+J_{-g}(a)\big),\qquad J_g(a)=\int_0^1(1+gv)^{-a/g}\,dv.$$

On the negative half one obtains $J_g$ instead. We claim $g\mapsto J_g(a)$ is concave on $[-1,1]$. To prove it, put $z=1+gv$, $b=av\le1$ and $F(z)=\log(z)/(z-1)$. The integrand becomes $e^{-b F(z)}$. For $z>0$,

$$F(z)=\int_0^\infty\frac{ds}{(z+s)(1+s)}.$$

Differentiate twice. After the substitution $r=1/(z+s)$, write $w(r)=1/(1+s)$ for $0<r<1/z$, and zero elsewhere. Then $0\le w\le1$, $-F'(z)=\int w(r)\,dr$ and $F''(z)=2\int r w(r)\,dr$. Since $\int_0^r w(s)\,ds\le r$, squaring the first integral gives $F'(z)^2\le F''(z)$. Thus $(e^{-bF})''=be^{-bF}(bF'^2-F'')\le0$. Continuity of the integral covers the endpoints. Consequently $(J_g+J_{-g})/2\le J_0=(1-e^{-a})/a$.

Average the two half-line estimates and integrate in $t$ to obtain the uniform bound

$$b_\mu\le\int_0^\infty e^{-t}\inf_{0\le a<1}\frac{e^{-at}}2\left(\frac1{1-a}+\frac{1-e^{-a}}a\right)\,dt<0.810.$$

The last inequality is independently reproducible in [check_universal_bound.py](check_universal_bound.py). It chooses one rational $a$ per interval of length $1/40$ up to $t=16$, integrates the resulting exponential in closed form with outward-rounded interval arithmetic and uses $a=0$ in the remaining tail. Every choice in $[0,1)$ is valid.

## A stochastic comparison for symmetric laws

Assume $X$ is symmetric about zero. Its radial survival $S(r)=\mathbb P(|X|\ge r)$ is log-concave for $r\ge0$, as it equals twice the right tail there. Let $V$ be a standard exponential and write $|X|=\psi(V)$ in distribution, where $\psi=(-\log S)^{-1}$ is increasing, concave and $\psi(0)=0$. For every $t>0$,

$$\phi_\mu(\psi(t))\le \phi_L(t).$$

To see this, choose a positive supporting slope $m$ at $t$ and let $\eta=\psi(t)/m-t\ge0$. Concavity gives $\psi(v)/m\le v+\eta$ for all $v\ge0$. For every $a\ge0$,

$$e^{-a\psi(t)/m}\cosh(a\psi(v)/m)\le e^{-a(t+\eta)}\cosh(a(v+\eta))\le e^{-at}\cosh(av).$$

The second comparison follows by expanding the two exponentials in the hyperbolic cosine. Average in $v=V$ and minimize over $0\le a<1$. The even moment generating function of $L$ is $(1-a^2)^{-1}$, and a nonnegative tilt suffices for its right half-line. This proves the comparison. Thus one may couple $\phi_\mu(X)$ and $\phi_L(L)$ so the first is almost surely at most the second. The comparison applies to every increasing bounded function of these variables, including their positive powers.

## Exact comparison throughout the asymmetric Laplace family

Let $f_\beta(x)=(1-\beta^2)e^{\beta x}e^{-|x|}/2$ for $|\beta|<1$. Up to positive scale and location these are exactly the two-sided exponential densities continuous at their mode, since the two decay rates are $1-\beta,1+\beta$. The quantity $b_\beta$ is an even function of $\beta$, strictly decreasing on $[0,1)$. Its full range is

$$\frac e4 < b_\beta\le b_L=\frac34+\frac{e E_1(1)}{16}=0.7872717101451997\ldots,\qquad E_1(1)=\int_1^\infty e^{-z}\frac{dz}{z}.$$

For the proof put $s=\sqrt{1+x^2}$, so minimizing $e^{-cx}/(1-c^2)$ gives $c=x/(1+s)$ and $\phi_L(x)=(1+s)e^{1-s}/2$. Set $j(x)=e^{-|x|}\phi_L(x)/2$. Under exponential tilt, $\phi_\beta(x)=(1-\beta^2)e^{\beta x}\phi_L(x)$, by translating the parameter in the infimum. Let $h(x)=(|x|+1/2)e^{-2|x|}$ be the convolution of two centered Laplace densities of scale $1/2$. Its moment generating function is $(1-z^2/4)^{-2}$. Consequently

$$ b_\beta=\frac{\int_0^\infty j(x)\cosh(2\beta x)\,dx}{\int_0^\infty h(x)\cosh(2\beta x)\,dx}. $$

For $x\ge0$, the ratio $j/h$ is positive and strictly decreasing, with values $1$ at zero and $e/4$ in the limit at infinity. Indeed

$$\frac{d}{dx}\log(j/h)=1-\frac{x}{1+s}-\frac2{1+2x}=\frac2{1+x+s}-\frac2{1+2x}<0.$$

For $0\le\beta_1<\beta_2<1$, the likelihood ratio $\cosh(2\beta_2 x)/\cosh(2\beta_1 x)$ is strictly increasing in $x>0$, as seen by logarithmic differentiation. Taking expectations of the decreasing $j/h$ under the probability densities proportional to $h(x)\cosh(2\beta_i x)$ therefore proves $b_{\beta_2}<b_{\beta_1}$. Equivalently, this follows by integrating the product of the oppositely signed differences of the two functions over two independent copies. As $\beta\uparrow1$, the normalizing denominator diverges while the weight of every bounded interval stays bounded, so the limit is $e/4$.

Finally, in $b_L=\int_0^\infty e^{-x}(1+s)e^{1-s}\,dx/2$, substitute $z=x+s$. The result is

$$ b_L=\frac e8\int_1^\infty e^{-z}(z+2+2z^{-1}+2z^{-2}+z^{-3})\,dz. $$

Writing $I_k=\int_1^\infty e^{-z}z^{-k}\,dz$ and integrating by parts gives $k I_{k+1}=e^{-1}-I_k$ for $k\ge1$. Substitution gives the asserted exact expression.

## An obstruction to quantile symmetrization

One might try to reduce the general problem to the symmetric case using the law $Y$ with quantile $Q_Y(p)=(Q_X(p)-Q_X(1-p))/2$. Even for log-concave $X$, this transformation can strictly decrease $b$. Take $\ell=3/40$ and the density proportional to $e^{x/\ell}$ on $x<0$, to $1$ on $[0,1]$, and zero above $1$. Then $b_X>0.6267032$ while $b_Y<0.6264186$. Both are below $b_L$.

Here $Q_X(p)=\ell\log(p/\alpha)$ for $p<\alpha=\ell/(1+\ell)$, and $Q_X(p)=(1+\ell)p-\ell$ otherwise. For $0<q\le1/2$, put $w(q)=(Q_X(1-q)-Q_X(q))/2$. The moment generating functions are

$$ M_X(c)=\frac{\ell/(1+\ell c)+(e^c-1)/c}{1+\ell},\quad M_Y(c)=M_+(c)+M_+(-c),\quad M_+(c)=\int_0^{1/2}e^{cw(q)}dq. $$

Put $a=c\ell/2$. For $|a|<1$, splitting the integral at $\alpha$ gives

$$M_+(c)=\alpha e^{c/2}\sum_{j\ge0}\frac{(-a)^j}{j!(1-a+j)}+\frac{e^{c(1-\ell)/2}-1}{c(1+\ell)}.$$

The sum is obtained by putting $q=\alpha v$ and expanding $e^{-av}$ under the integral. For $j\ge24$ the total absolute remainder is at most $2/24!$. [check_quantile_symmetrization.py](check_quantile_symmetrization.py) uses $16\,384$ equiprobable intervals. For $X$ it brackets the minimizer by verified signs of $(\log M_X)'(c)-Q_X(p)$ and uses a supporting line to lower-bound $\inf_c M_X(c)e^{-cQ_X(p)}$. The integrand $\phi_X(Q_X(p))$ is unimodal, so the sum of interior grid values minus one, divided by the grid size, is a lower bound for $b_X$. For $Y$ the integrand is increasing on $[0,1/2]$, and an upper bound on each right endpoint comes from any admissible trial tilt. The resulting strict lower bound on $b_X-b_Y$ is $0.0002847129$.

These analytic proofs and interval certificates provide partial results. The platform's full Lean target remains outstanding.
