# The lower Riesz bound for the divisor cross-energy along primorials

**Research note, 2 December 2026.** Let $m=\prod_{p\le R}p$, where $R$ runs through the primes, and $M=m^2$. Let $A_m$ denote the optimal lower Riesz bound in Pedro Caceres's question, with exponential vectors normalized to norm one. Then

$$
\boxed{\displaystyle \log A_m \sim -\,\frac{8\sqrt R}{\log R}.}
$$

In particular, the lower bound tends to zero. We obtain matching upper and lower bounds on the logarithmic scale. The argument does not determine a multiplicative asymptotic for $A_m$. The underlying zero set, its Riesz-basis property and its cardinal interpolation formula were established in the question author's preprint, especially Corollary 18. [MathOverflow 518234](https://mathoverflow.net/questions/518234/zeros-of-a-symmetrized-divisor-sum-an-arithmetic-fourier-quasicrystal-how-do-i) · [Caceres, §13](https://hexagonmath.org/pdf/2611.01136v1#page=21)

## 1. The norm and the phase

Write $r_p=p^{-1/2}$, $\ell_p=\log p$, $L=\log M=2\sum_{p\le R}\ell_p$. Define

$$
 B(z)=\prod_{p\le R}(1+r_pe^{i\ell_p z}),\qquad E(z)=e^{-iLz}B(z),
 \qquad F=(E+E^\#)/2,
$$

where $G^\#(z)=\overline{G(\bar z)}$. Expanding the product shows $F(t)=\sqrt M\,D_m(1/2+it)/2$ on the real line. Let $\Gamma$ consist of its zeros. Use the ordinary $L^2(\mathbb R)$ norm in the Paley–Wiener space $PW_L$ of functions with Fourier support in $[-L,L]$. Plancherel and the Riesz-basis property identify $A_m$ with the optimal constant in

$$
 A_m\|f\|_2^2\le \frac{\pi}{L}\sum_{\gamma\in\Gamma}|f(\gamma)|^2
 \qquad(f\in PW_L).
\tag{1}
$$

Indeed the norm of each point evaluation in $PW_L$ is $\sqrt{L/\pi}$, and an invertible basis synthesis operator and its adjoint have the same lower bound. This gives $A=1$ for the reference lattice in the question.

Take the continuous phase $\phi(t)=-\arg E(t)$. With $w=e^{i\ell_p t}$, each local contribution to $\phi'$ is

$$
 \ell_p\left(2-\operatorname{Re}\frac{r_pw}{1+r_pw}\right).
$$

The real part lies between $-r_p/(1-r_p)$ and $r_p/(1+r_p)$. Consequently there are absolute constants, valid for all $R,t$, such that

$$
 \tfrac34 L \le \phi'(t)\le C_0 L,\qquad C_0=1+\frac{1}{2(\sqrt2-1)}.
\tag{2}
$$

The same bounds hold when each local angle $\ell_p t$ is shifted by its own real constant.

## 2. A lower estimate from exact sampling

Set $b_-=\prod_{p\le R}(1-r_p)$ and $b_+=\prod_{p\le R}(1+r_p)$. In the upper half-plane, $B$ and $1/B$ are bounded. Furthermore

$$
 \frac{E^\#(z)}{E(z)}=\prod_{p\le R}w_p^3\,\frac{w_p+r_p}{1+r_pw_p},
 \qquad w_p=e^{i\ell_p z},
$$

has modulus less than one there. Thus $E$ is Hermite–Biehler. The de Branges space $H(E)$ coincides as a set with $PW_L=H(e^{-iLz})$: the two Hardy-space conditions on $f/E$ and $f^\#/E$ are preserved by multiplication by $B$ or $1/B$. Its norm is $\int_{\mathbb R}|f|^2/|E|^2$.

The de Branges orthogonal sampling theorem at the zeros of $F$ gives

$$
 \int_{\mathbb R}\frac{|f(t)|^2}{|E(t)|^2}\,dt
 =\sum_{\gamma\in\Gamma}
 \frac{\pi |f(\gamma)|^2}{|E(\gamma)|^2\phi'(\gamma)}.
\tag{3}
$$

For clarity, the normalized evaluation kernels at $\phi(\gamma)=\pi/2\bmod\pi$ form an orthonormal basis unless $F\in H(E)$. Here $|F/E|^2=\cos^2\phi$ has infinite integral by (2), so the exceptional case is excluded. The kernel's squared norm is $|E(\gamma)|^2\phi'(\gamma)/\pi$. [de Branges sampling and the kernel norm, §1](https://arxiv.org/abs/1504.01769)

Since $b_-\le|E(t)|\le b_+$ on the real line, (2) and (3) imply the explicit estimate

$$
 A_m\ge \frac34\left(\frac{b_-}{b_+}\right)^2.
\tag{4}
$$

## 3. An upper estimate from a cardinal function

For $\gamma\in\Gamma$, set $g_\gamma(t)=F(t)/((t-\gamma)F'(\gamma))$, with the singularity removed. This is entire of exponential type at most $L$, bounded at $\gamma$, and square-integrable on the real line since $F$ is bounded there. Thus $g_\gamma\in PW_L$. Its samples are $g_\gamma(\eta)=\mathbf 1_{\eta=\gamma}$. From (1) and the evaluation norm in $PW_L$,

$$
 |g_\gamma(t)|\le A_m^{-1/2}\qquad(t\in\mathbb R).
\tag{5}
$$

We next realize nearly the smallest possible amplitude at a zero, followed by nearly the largest amplitude before much time has passed. Keep $R$ fixed while taking the following translation limit. For angles $\theta=(\theta_p)_{p\le R}$ let

$$
 E_\theta(t)=\prod_{p\le R}e^{-2i(\theta_p+t\ell_p)}
                  (1+r_pe^{i(\theta_p+t\ell_p)}),\qquad
 F_\theta(t)=\operatorname{Re}E_\theta(t)\quad (t\in\mathbb R).
$$

Take $\theta_p=\pi$ for $p>2$, giving a positive real local factor at $t=0$. Choose $\theta_2$ to put the remaining local factor on the imaginary axis. Such an angle exists because the argument of $e^{-2i\theta}(1+r_2e^{i\theta})$ winds twice as $\theta$ runs through a full circle. Then $F_\theta(0)=0$; this zero is simple by (2).

Unique prime factorization makes the $\ell_p$ rationally independent. Kronecker's theorem gives real translates $t_n$ for which all $\ell_p t_n\bmod 2\pi$ tend to $\theta_p$. Thus $F(t_n+\cdot)$ and its first derivative converge locally uniformly to $F_\theta$ and its derivative. The simple sign-changing zero at 0 gives zeros $\gamma_n\in\Gamma$ with $\gamma_n-t_n\to0$. Consequently (5) evaluated at $t_n+h$ gives, for every real $h\ne0$,

$$
 A_m\le\left|\frac{h F_\theta'(0)}{F_\theta(h)}\right|^2
\tag{6}
$$

whenever the denominator is nonzero. The limit here uses the basis of the original question with its original bound.

Let $h_0=\pi/\log R$. By (2) the phase of $E_\theta$ increases, in the convention $-\arg E_\theta$, by at least $\pi$ on $[h_0,h_0+4\pi/(3L)]$. Choose $h$ in this interval with $|F_\theta(h)|=|E_\theta(h)|$. Also $|F_\theta'(0)|=|E_\theta(0)|\phi_\theta'(0)\le C_0 L|E_\theta(0)|$. An explicit product upper bound resulting from (6) is

$$
 A_m\le \left[
 C_0 L h\,\frac{1+r_2}{1-r_2}
 \prod_{2<p\le R}\frac{1-r_p}{|1-r_p e^{ih\log p}|}
 \right]^2 .
\tag{7}
$$

Equivalently one can take the supremum of the right-hand side over this short interval to obtain an upper bound with no phase choice.

## 4. Evaluation along primorials

Let $S_R=\sum_{p\le R}r_p$. The prime number theorem and partial summation give $L\sim2R$ and $S_R\sim2\sqrt R/\log R$. Since $\sum_p r_p^3<\infty$,

$$
 \log(b_+/b_-)=2S_R+O(1).
\tag{8}
$$

For $R/(\log R)^4\le p\le R$, our choice of $h$ gives $h\log p=\pi+o(1)$ uniformly as $R\to\infty$. On this range

$$
 \log\frac{|1-r_p e^{ih\log p}|}{1-r_p}
 =\log\frac{1+r_p}{1-r_p}+o(r_p)
$$

uniformly. This follows, for example, by squaring the absolute value and using
$|1-r e^{i(\pi+\delta)}|^2=(1+r)^2-2r(1-\cos\delta)$. The primes below $R/(\log R)^4$ contribute $o(S_R)$ to (8), by partial summation. All the corresponding factors in the product in (7) are at most one. The prime 2 contributes only a constant and $\log(Lh)=O(\log R)=o(S_R)$. Consequently (7) implies

$$
 \log A_m\le -4S_R+o(S_R).
$$

The reverse estimate $\log A_m\ge-4S_R-O(1)$ follows from (4) and (8). Together these prove the asserted asymptotic and give the equivalent product formulation

$$
 A_m=\left(\prod_{p\le R}\frac{1-p^{-1/2}}{1+p^{-1/2}}\right)^{2+o(1)} .
$$

## Scope and public record

The proof concerns the optimal bound for the infinite exponential basis. Its translation argument can use zeros arbitrarily far up the line. A numerical Gram matrix on an initial finite segment need not be close to this optimal bound. The result is a written mathematical proof using the cited sampling theorem and the prime number theorem. It has not been formalized in Lean.

On 2 December 2026 the original MathOverflow post had no posted answers or comments in the public API. Version 1 of the author's paper reported finite numerical estimates for the Riesz bounds. A search for subsequent results on this primorial asymptotic found no earlier proof of the stated limit. The Left to Solve desk returned HTTP 404 for the matching identifier, so this note has no platform-card status. [Public question and discussion](https://mathoverflow.net/questions/518234/zeros-of-a-symmetrized-divisor-sum-an-arithmetic-fourier-quasicrystal-how-do-i) · [Preprint and version history](https://hexagonmath.org/2611.01136)
