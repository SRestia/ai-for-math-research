# An analytic critical branch and a second asymptotic coefficient

This supplement uses the notation and the global estimates of [the sharp-limit proof](sharp-limit.md). The critical point of the first resonance is nondegenerate. Following that point gives an analytic expansion of the excess to arbitrary order for every fixed $m$. In particular,

$$
 \delta_{n,m}=\frac{C}{p}+\frac{D}{p^2}+O(p^{-3}+4^{-n}),\qquad
 D=-52.76630647374962094\ldots, \qquad p=2n+m-1. \tag{1}
$$

The estimate is uniform in $m\ge0$ for sufficiently large $n$. More precisely, a real-analytic function $a(z)$ in a neighborhood of zero satisfies

$$
 a(1/p)\le\delta_{n,m}\le a(1/p)+O(4^{-n}),\qquad
 a(z)=Cz+Dz^2+O(z^3). \tag{2}
$$

## Following the critical point

Put $g_z(x)=1-\operatorname{Re}\exp[-z^{-1}\log(1+izx)]$ for real $z$ near zero with the removable value $g_0(x)=1-\cos x$. For complex parameters, use half the sum of the two expressions with $+i$ and $-i$ in the exponential in place of the real part. This gives a holomorphic extension on a neighborhood of $\{0\}\times[0,B]$ for any fixed $B$.

Consider the normalized fractional sign test continued to orders near zero,

$$
 H(z,\alpha,x)=g_z(x)+\alpha\int_0^1
       \frac{g_z(x)-g_z(xv)}{(1-v)^{1+\alpha}}\,dv.
$$

On a complex neighborhood of $(0,0,L)$ this function is jointly holomorphic. The numerator is $O(1-v)$ uniformly on compact parameter neighborhoods, and the integral is locally dominated when $\operatorname{Re}\alpha<1$.

At $(z,\alpha,x)=(0,0,L)$ we have $H=H_x=0$, $H_\alpha=-J$ and $H_{xx}=1$. The implicit-function theorem for the pair $(H,H_x)$ in the variables $(\alpha,x)$ gives unique real-analytic $a(z),s(z)$ near zero with $a(0)=0$, $s(0)=L$, and

$$
 H(z,a(z),s(z))=H_x(z,a(z),s(z))=0.
$$

Since $H_z(0,0,L)=L^2/2$, differentiation gives $a'(0)=C$. In particular $0<a(1/p)<(C+1)/p$ for sufficiently large $p$.

We check the full sign condition at $a(1/p)$. In a fixed small neighborhood of $L$, $H_{xx}>0$, so $H(z,a(z),x)\ge H(z,a(z),s(z))=0$ for $z>0$ sufficiently small. The large-$x$ and small-$x$ estimates in the main proof apply uniformly up to $(C+1)/p$. On the remaining compact interval, away from all resonances the leading term $1-\cos x$ is positive. Near each higher resonance $L_k$, the coefficient of $p^{-1}$ at its center is $L_k^2/2-CJ_k>0$, so it is positive on the whole of a sufficiently small fixed neighborhood. These neighborhoods are finite in number. Thus $D^{a(1/p)}g_{1/p}$ is nonnegative everywhere, proving the lower bound in (2) term by term.

For the upper bound, evaluate the full density at $x=s(1/p)$, multiplying it by the positive factor $\Gamma(1-\alpha)x^\alpha$. Its first summand is $H(1/p,\alpha,s(1/p))$. All other terms have total absolute value at most $K4^{-n}$, uniformly in $0<\alpha\le1/2$, since $s(1/p)$ stays bounded and the rescaled kernels have derivative bounded by 1. Uniformly near $(0,0,L)$, $H_\alpha<-J/2$. At $\alpha=a(1/p)+M4^{-n}$ the first term is at most $-JM4^{-n}/2$. Any fixed $M>2K/J$ makes the test negative for all sufficiently large $n$, uniformly in $p\ge2n-1$. This proves (2).

## Evaluation of the second coefficient

Use the operators

$$
 T h(x)=\int_0^1\frac{h(x)-h(xv)}{1-v}\,dv,\qquad
 U h(x)=\int_0^1\frac{[h(x)-h(xv)]\,[-\log(1-v)]}{1-v}\,dv .
$$

Write $g=g_0$. The local expansion of the kernel is

$$
 g_z(x)=g(x)+z b(x)+z^2d(x)+O(z^3),\quad
 b(x)=\frac{x^2}2\cos x,\quad
 d(x)=-\frac{x^3}3\sin x-\frac{x^4}8\cos x.
$$

For $a(z)=Cz+Dz^2+O(z^3)$, the first-order coefficient of $H(z,a(z),x)$ is $q(x)=b(x)+C T g(x)$. Since $g''(L)=1$ and the critical point satisfies $H_x=0$,

$$
 s(z)=L-zq'(L)+O(z^2).
$$

The value at this displaced critical point therefore has second-order coefficient

$$
 d(L)+C T b(L)+C^2 U g(L)+D T g(L)-\tfrac12 q'(L)^2,
$$

which vanishes. With $J_{\log}=\int_0^1 (1-\cos(Lw))(-\log w)\,dw/w$ and $\operatorname{Si}(L)=\int_0^L\sin u\,du/u$, direct substitution $w=1-v$ gives

$$
 T g(L)=-J,\quad (Tg)'(L)=\operatorname{Si}(L),\quad
 Tb(L)=\tfrac12L^2J,\quad Ug(L)=-J_{\log}.
$$

For example, the extra integral in $2Tb(L)/L^2-J$ is $\int_0^1(2-w)\cos(Lw)\,dw=0$. Also $d(L)=-L^4/8$, and $q'(L)=L+C\operatorname{Si}(L)$. Hence

$$
 \boxed{\displaystyle
 D=\frac{L^4/8-C^2J_{\log}-\tfrac12(L+C\operatorname{Si}(L))^2}{J}.}
$$

The companion [numerical check](verify_coefficients.py) evaluates these constants and independently evaluates the critical branch by quadrature of the original fractional derivative and its spatial derivative. The numerical calculation illustrates the expansion. Equations (1) and (2) follow from the analytic argument.
