# The exact two lowest degrees as isolated critical points

Krasniqi's first question in §6 asks for the real completely monotonic degrees of the Stirling remainder $R_2$ and its negative derivative. The paper gives lower bounds on their fractional parts of approximately $0.728292486$ and $0.572408378$, respectively, with upper bound 1 for both. We characterize each degree by a unique solution of two explicit analytic equations in a certified rectangle, and bound its fractional part by a rational interval of width $2\times 10^{-20}$. [Original question](https://arxiv.org/html/2610.33699v1#S6) · [Prior bounds](https://arxiv.org/html/2610.33699v1#S4)

Define

$$
h_p(y)=1-\operatorname{Re}(1+iy)^{-p},\qquad
H_p(x)=\sum_{j=1}^{\infty}j^{-4}h_p(x/j),\qquad
f_p(\alpha,x)=\int_0^1 H_p'\!\left(x(1-z^{1/(1-\alpha)})\right)\,dz.
$$

**Theorem.** For $p=3,4$, there is exactly one pair $(\alpha_p,x_p)$ in the indicated rectangle satisfying

$$
f_p(\alpha_p,x_p)=\partial_x f_p(\alpha_p,x_p)=0.
$$

| $p$ | open interval for $\alpha_p$ | interval for $x_p$ |
| --- | --- | --- |
| 3 | $(0.86670425523798337996,\ 0.86670425523798337998)$ | $(1.65,\ 2.01)$ |
| 4 | $(0.79843547761568666122,\ 0.79843547761568666124)$ | $(1.13,\ 1.43)$ |

The degrees are exactly $d_{\rm CM}(R_2)=2+\alpha_3$ and $d_{\rm CM}(-R_2')=3+\alpha_4$. The equations use a convergent series of explicit elementary kernels and identify isolated real numbers without taking a supremum over exponents or imposing a positivity condition at infinitely many points. We do not know an expression in familiar elementary constants.

## From complete monotonicity to a scalar integral

Use the unscaled kernels $h_p$ of Krasniqi §4. In Proposition 3.2 take $n=2,m=p-3$ and rescale the independent positive variable by $2\pi$. The sign criterion is $D^\alpha H_p(x)\ge0$ for all $x>0$, where

$$
D^\alpha H(x)=\frac1{\Gamma(1-\alpha)}\int_0^x(x-u)^{-\alpha}H'(u)\,du .
$$

The dilation $h_p(x/j)$ contributes the factor $j^{-\alpha}$ of the author's density series. Substituting $u=x(1-z^{1/(1-\alpha)})$ shows that $D^\alpha H_p(x)$ is $f_p(\alpha,x)$ times the positive factor $x^{1-\alpha}/[(1-\alpha)\Gamma(1-\alpha)]$. All the kernels and their derivatives of each fixed order converge uniformly in the series defining $H_p$. In particular $\|H_p^{(r)}\|_\infty\le 2(p)_r$ for $r\ge1$, with $(p)_r=p(p+1)\cdots(p+r-1)$.

## The two unbounded ends of the sign test

For $0<x\le1/2$ every term of $H_p'$ is positive on $(0,x]$, since

$$
h_p'(y)=p(1+y^2)^{-(p+1)/2}\sin((p+1)\arctan y).
$$

For $x\ge40$ and $0<\alpha\le0.9$, write $\Gamma(1-\alpha)x^\alpha D^\alpha H_p(x)$ as $\int_0^x(1-u/x)^{-\alpha}H_p'(u)\,du$. Replacing the weight by 1 gives $H_p(x)$. On $u\le x/2$ the change of integrand is at most $4u|H_p'(u)|/x$. The derivative formula implies

$$
\int_0^\infty u|H_p'(u)|\,du\le \frac{p}{p-1}\zeta(3),
\qquad
|H_p'(u)|\le p\zeta(2)u^{-3}.
$$

The latter follows from $y^3(1+y^2)^{-(p+1)/2}\le1$. On $x/2\le u\le x$, bound the difference in weights by $(1-u/x)^{-\alpha}$. The combined error is at most $8/x+640/x^2\le0.6$. On this range $H_p(x)\ge h_p(x)\ge1-(1+x^2)^{-p/2}>0.99$, so the sign is strictly positive.

## Finite interval certificate

The attached [Arb certificate](verify_low_degrees.py) verifies three strict inequalities for each row of the table. Write $[a,b]$ for the closed interval between the displayed rational endpoints, and $J$ for the closed spatial interval.

1. Throughout $[a,b]$, $f_p>0$ on both closed intervals joining $1/2$ to the left endpoint of $J$, and the right endpoint of $J$ to 40.
2. Throughout $[a,b]\times J$, $\partial_x^2 f_p>1/100$.
3. At a specified rational center $x_0\in J$, $f_p(a,x_0)-50(\partial_x f_p(a,x_0))^2>0$ and $f_p(b,x_0)<0$.

For the integrations, put $c=2-\alpha$ and $t=1-z^{1/(1-\alpha)}$. Its $r$th moment for $z$ uniform on $[0,1]$ is $r!/(c)_r$. Euler's beta integral gives the contribution of index $j$ to $\partial_x^r f_p$ as

$$
\frac{r!}{(c)_r j^{5+r}}\operatorname{Re}
\left[-(-i)^{r+1}(p)_{r+1}
\,{}_2F_1(1+r,p+1+r;c+r;-ix/j)\right].
$$

The ordinary interval checks retain 14 indices. The omitted absolute sum is at most $(p)_{r+1}/[(4+r)14^{4+r}]$ by the original integral. To control a whole spatial interval $[l,u]$ from the endpoint values, linear interpolation costs at most $\|H_p^{(r+3)}\|_\infty(u-l)^2/8$. Passing from the midpoint of the $\alpha$ interval to any $\alpha$ in it costs at most

$$
\tfrac{b-a}{2}\left(r\|H_p^{(r+1)}\|_\infty+u\|H_p^{(r+2)}\|_\infty\right).
$$

Indeed $\partial_\alpha t\ge0$ and $\int_0^1\partial_\alpha t\,dz=(2-\alpha)^{-2}\le1$. Each recursion that fails a strict interval comparison subdivides before making any claim.

For the last two endpoint tests at $x_0<2$, the script keeps 16 indices and expands the contribution of the remainder using $(1+ix t/j)^{-p-1-r}$. The term of order $l$ uses the exact moment $(r+l)!/(c)_{r+l}$ and the Hurwitz sum $\zeta(5+r+l,17)$. Starting at $l=48$, successive absolute binomial majorants have ratio below $1/2$, giving the explicit error used by the script. All endpoint numbers are rational inputs and Arb encloses the special functions and the arithmetic with outward error bounds. Install python-flint and run python verify_low_degrees.py to reproduce the checks.

## Why the isolated root equals the degree

Write $\delta$ for the true fractional excess. At $\alpha=a$, the lower tangent parabola from the curvature bound and inequality 3 proves strict positivity on all of $J$. By compactness the same holds for some $\alpha>a$. At $b$, a strictly negative value persists for some $\alpha<b$. The other intervals are already covered uniformly, so $a<\delta<b$. Downward closure of admissibility and continuity in $\alpha$ show that $\delta$ itself is admissible.

At $\delta$ the function must vanish somewhere in the interior of $J$. Otherwise its minimum on $J$ is positive, and uniform continuity there, together with the bounds outside $J$, gives admissibility for some larger exponent. Strict convexity gives a unique point of vanishing, with derivative zero.

Conversely, any simultaneous root in the rectangle is a global sign-test minimum of value zero on $J$, hence its exponent is admissible. A smaller exponent than $\delta$ has strictly positive density everywhere. Indeed for $0<\alpha<\beta\le\delta$ one has $D^\alpha H_p=I^{\beta-\alpha}D^\beta H_p$ by the beta integral and Fubini, where $I^\gamma$ is the fractional integral with kernel $u^{\gamma-1}/\Gamma(\gamma)$. The input density is nonnegative everywhere and strictly positive near zero. The resulting integral is positive at every $x>0$. This excludes every exponent except $\delta$ and proves uniqueness.
