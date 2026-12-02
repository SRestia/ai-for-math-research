# Two logarithmic exponents for the completely monotonic degree at fixed truncation order

Fix an integer $n\ge2$, set $d=2n$, $p=2n+m-1$, and let $m$ tend to infinity through nonnegative integers. Write $\delta=\delta_{n,m}$ for the excess of the completely monotonic degree above $p-1$. Put $K=\log p,\ A=\log K,\ B=\log A$. All estimates below hold for sufficiently large $p$, with constants allowed to depend on $d$.

The first construction proves
$$
 \frac{c_d}{K^d A^d B^{d+3}}\ \le\ \delta\
 \le\ \frac{C_d B^d}{K^d A^d}.                                      \tag{1}
$$
The refinements below give the stronger upper bound $C_d K^{-d}A^{-d}(\log B)^{2d}$. Both constructions admit further bounds at any fixed depth.
In particular,
$$
 \lim_{m\to\infty}
 \frac{\log(1/\delta_{n,m})-2n\log\log p}{\log\log\log p}=2n.
$$
The original paper establishes the fixed-derivative-order result as the truncation order grows. Its discussion leaves the behavior for increasing derivative order at fixed truncation open. The [earlier fixed-order estimate](fixed-order.md) determines the first logarithmic exponent. The constructions below identify the next one. [Krasniqi, Theorem 1.3 and §6](https://arxiv.org/html/2610.33699v1#S6)

## Reduction to approximate common periods

Let $g_p(y)=1-\operatorname{Re}(1+iy/p)^{-p}$ and $H(x)=\sum_{k\ge1}k^{-d}g_p(x/k)$. The Caputo criterion in [fixed-order.md](fixed-order.md) says that $0<\alpha<1$ is admissible precisely when $H(x)+\alpha I_\alpha(x)\ge0$ for every $x>0$, where
$$
 I_\alpha(x)=\int_0^1[H(x)-H(x(1-u))]\,\frac{du}{u^{1+\alpha}}.
$$
For $\alpha K\le1$, $|I_\alpha(x)|\ll K$ uniformly in $x>0$. The fractional derivative is nonnegative on $0<x\le1$ by monotonicity. On $1\le x\le\pi$ and $x\ge\sqrt p$, $H(x)\gg1$. Thus a uniform lower bound for $H$ on $[\pi,\sqrt p]$ suffices. There
$$
 g_p(x/k)\gg \eta^2\quad\text{if}\quad
 \left\|\frac{x}{2\pi k}\right\|\ge\eta,\qquad
 2\pi\eta\ge 2/\sqrt p.                                               \tag{2}
$$
Here $\|u\|$ denotes distance to the nearest integer. The amplitude of the complex power is at least $e^{-1/2}$, and the phase error is at most $1/(3\sqrt p)$.

In the opposite direction it suffices to find a positive integer $L$ such that $x=2\pi L\le p^{1/4}$, $\log x\asymp K$, and $H(x)\le h=o(1/K)$. Indeed, uniformly for $\alpha K\le1$, the portion $0<u<1/x$ of $I_\alpha(x)$ is $O(1)$ by the Lipschitz bound on $H$. On $u\ge1/x$, the term $H(x)$ contributes $O(hK)$. Retaining just the first term of $H(x(1-u))$ in the negative contribution gives
$$
 I_\alpha(x)\le O(1)-\int_1^x g_p(x-v)\,\frac{dv}{v}
             \le-\log x+O(1).
$$
This uses $|g_p(t)-(1-\cos t)|\ll x^2/p$ on $0\le t\le x$, $\cos(x-v)=\cos v$, and the boundedness of $\int_1^x(\cos v)\,dv/v$. Choosing $\alpha$ a sufficiently large constant times $h/K$ excludes it, hence $\delta\ll h/K$.

## Upper bound by simultaneous approximation

Let $K_0=\lfloor c_0 K\rfloor$, $Y=c_1 K A/B$, $\epsilon=A^{-d}$, with fixed small positive $c_0,c_1$ chosen below. Put $L_0=\mathrm{lcm}(1,\ldots,K_0)$. For each prime power $q\in(K_0,Y]$ let $D_q=\mathrm{lcm}(1,\ldots,\lfloor Y/q\rfloor)$, $N_q=\lceil D_q/\epsilon\rceil$. The prime-power count up to $t$ is $O(t/\log t)$ by the prime number theorem and the elementary bound on higher powers. Dyadic summation, and the Chebyshev bound $\log\mathrm{lcm}(1,\ldots,M)\ll M$, give
$$
 \sum_{K_0<q\le Y}\log N_q
 \ll Y\sum_{K_0<q\le Y}q^{-1}+\frac{Y}{\log Y}\log(2/\epsilon)
 \ll \frac{Y}{A}\left(1+\log(Y/K_0)+\log(2/\epsilon)\right)
 \ll_d c_1 K.
$$
Here and in prime-power sums the variable ranges over distinct prime powers. The constants in the last bound can be chosen independently of $c_1\le1$ once $c_0$ is fixed and $p$ is sufficiently large.

Partition each unit circle into $N_q$ half-open equal intervals. Among the $1+\prod_q N_q$ points with coordinates $\{jL_0/(qD_q)\}$, $0\le j\le\prod_qN_q$, two share a box. The difference $u$ of their indices satisfies
$$
 1\le u\le\prod_qN_q,\qquad \|u L_0/(qD_q)\|\le N_q^{-1}.
$$
Choose $c_0$ so that $\log L_0\le K/16$, then $c_1$ so that $\log u\le K/16$. The resulting $L=uL_0$ satisfies $\log(2\pi L)\asymp K$ and $2\pi L\le p^{1/4}$, using also $\log L_0\asymp K_0$.

If $k\mid L_0$ then $\|L/k\|=0$. Every other $k\le Y$ contains a prime power $q>K_0$. Writing $k=aq$ gives $a\mid D_q$, hence
$$
 \|L/k\|\le (D_q/a)\|L/(qD_q)\|\le\epsilon.
$$
The total weight of $k\nmid L_0$ is $O(K_0^{1-d}/A)$, by summing first over a prime-power divisor $q>K_0$. For the tail one gets the stronger estimate
$$
 \sum_{\substack{k>Y\\k\nmid L_0}} k^{-d}
 \le\sum_{q>K_0}q^{-d}\sum_{a>Y/q}a^{-d}
 \ll Y^{1-d}\frac{1+\log(Y/K_0)}{A}.
$$
For $q\le Y$ use $\sum_{a>Y/q}a^{-d}\ll(Y/q)^{1-d}$, and for $q>Y$ sum $q^{-d}$ directly. Since $1-\cos(2\pi v)\ll\|v\|^2$, at $x=2\pi L$ we obtain
$$
 H(x)\ll p^{-1/2}+\epsilon^2 K_0^{1-d}/A+
               Y^{1-d}(1+\log(Y/K_0))/A
       \ll K^{1-d} A^{-d} B^d.
$$
The preceding negative-integral test gives the upper bound in (1).

## Lower bound by two successive prime divisors

Take $x\in[\pi,\sqrt p]$, write $y=x/(2\pi)$, and let $\ell\ge1$ be a nearest integer to $y$, taking the positive choice in a tie. Choose $K_1=\lceil c_2 K\rceil,\ A_1=\lceil c_3\log K_1\rceil,\ B_1=\lceil c_4\log A_1\rceil$, with sufficiently large fixed constants. The prime number theorem gives the following elementary counting rule. If $1\le |t|\le e^{U/8}$, at least $cU/\log U$ primes in $[U/2,U]$ fail to divide $t$ for all sufficiently large $U$. Indeed the sum of their logarithms before exclusions is $(1/2+o(1))U$, whereas those dividing $t$ account for at most $\log|t|$.

Let $D_A=\mathrm{lcm}(1,\ldots,A_1)$, $D_B=\mathrm{lcm}(1,\ldots,B_1)$. The constants may be chosen so that $D_A>K_1,\ D_B>A_1,\ K\le K_1/8,\ \log K_1\le A_1/8$. If $D_A\nmid\ell$, some $a\le A_1$ does not divide $\ell$. Then $\|y/a\|\ge1/(2a)$ and a single term gives $H(x)\gg A_1^{-d-2}$, which suffices. Assume $D_A\mid\ell$.

The counting rule yields $\gg K_1/\log K_1$ primes $j\in[K_1/2,K_1]$ with $j\nmid\ell$. For each take a nearest integer $m_0$ to $\ell/j$, and $r_0=\ell-jm_0$, so $0<|r_0|\le j/2$ and $|y/j-m_0|\le1/2+1/(2j)$.

* If $D_B\nmid m_0$, choose $b\le B_1$ not dividing $m_0$. This branch contributes at least $cK_1^{-d}B_1^{-d-2}$ from the denominator $jb$, since $\|y/(jb)\|\ge1/(3b)$.
* If $D_B\mid m_0$, the counting rule supplies $\gg A_1/\log A_1$ primes $q\in[A_1/2,A_1]$ not dividing $r_0$, since $|r_0|\le K_1$. Such $q$ divide $\ell$, and therefore $q\nmid m_0$. Let $m_1$ be nearest to $m_0/q$. Then $0<|m_0-qm_1|\le q/2<D_B$, so $D_B\nmid m_1$. Take $b\le B_1$ not dividing $m_1$. The distance $|y/(jq)-m_1|\le1/2+(1/2+1/(2j))/q$ gives $\|y/(jqb)\|\ge1/(3b)$ for large $p$. This denominator contributes at least $cK_1^{-d}A_1^{-d}B_1^{-d-2}$ by (2).

The denominators counted for different $j$ are distinct: $j$ is their unique prime factor in $[K_1/2,K_1]$. Within the second branch $q$ is also uniquely recoverable since $B_1<A_1/2$. The first branch already exceeds the sum guaranteed per $j$ in the second branch. Thus uniformly on the whole middle interval,
$$
 H(x)\gg\frac{K_1^{1-d}}{\log K_1}\,
          \frac{A_1^{1-d}}{\log A_1}\,B_1^{-d-2}
       \gg K^{1-d} A^{-d} B^{-d-3}.
$$
The global integral bound from the first section now yields the lower bound in (1). This argument concerns the original continuous variable $x>0$; the nearest integers only partition the estimates.

## A smaller upper error by a second application of simultaneous approximation

Define $P_d(t)=\sum_{a\ge1}a^{-d}\|t/a\|^2$. We first need a coloring statement that applies to arbitrary real arguments. For $T\ge1$ there is a map from $\mathbb R$ to at most $\exp(C_d T)$ colors such that two numbers $u,v$ of the same color satisfy
$$
 P_d(u-v)\ll_d E(T):=
 (1+T)^{1-d}\frac{[\log\log(e^e+T)]^d}{[\log(e+T)]^d}.             \tag{3}
$$
For bounded $T$ the trivial one-color bound suffices. For large $T$ repeat the first upper construction with $K=T$. Record the boxes of all coordinates $u/(qD_q)$ of side $1/N_q$, and additionally the interval of the fractional part of $u/L_0$ in a partition into $\lceil L_0T^d\rceil$ equal pieces. The logarithm of the number of colors is $O_d(T)$. If $u,v$ have the same color then $u-v$ is within $T^{-d}$ of an integer multiple of $L_0$. The denominators dividing $L_0$ thus contribute $O(T^{-2d})$. The other denominators at most $Y$ have phase distance at most $\epsilon$ by the recorded boxes. Denominators above $Y$ not dividing $L_0$ have the same tail bound as before. These three bounds give (3).

Now let $Y=c_5KA/\log B$, keep $K_0,L_0$ from the first construction, and for $K_0<q\le Y$ set $r_q=Y/q,\ T_q=\max(1,r_q/\log(er_q))$. Color each positive integer $l$ by the vector of colors of $lL_0/q$ from (3), using parameter $T_q$. The logarithm of the number of resulting colors is $O_d(\sum T_q)$. To bound this sum, group prime powers in the bins $2^j\le r_q<2^{j+1}$. Only $0\le j\ll B$ occur, each bin contains $O(Y/(2^j A))$ prime powers, and $T_q\ll 2^j/(1+j)$. Hence $\sum T_q\ll (Y/A)\log B$. For sufficiently small $c_5$, pigeonholing consecutive positive integers gives a difference $u\ge1$ with $\log u\le K/16$ and $P_d(uL_0/q)\ll_d E(T_q)$ for every such $q$.

At $L=uL_0$, a denominator not dividing $L_0$ has a prime-power divisor $q>K_0$. Summing over all such divisors can only enlarge the nonnegative upper bound, so
$$
 P_d(L)\le \sum_{K_0<q\le Y} q^{-d}P_d(L/q)+O_d(Y^{1-d}/A).
$$
On bin $j$, equation (3) bounds $E(T_q)$ by $C_d 2^{(1-d)j}(\log(2+j))^d/(1+j)$, since $T_q\asymp 2^j/(1+j)$. Thus
$$
 P_d(L)\ll \frac{Y^{1-d}}A
     \left(1+\sum_{j\ll B}\frac{(\log(2+j))^d}{1+j}\right)
 \ll K^{1-d}A^{-d}(\log B)^{2d}.
$$
As before $\log(2\pi L)\asymp K,\ 2\pi L\le p^{1/4}$. The kernel approximation and the negative-integral test give
$$
                       \delta\ll_d K^{-d}A^{-d}(\log B)^{2d}.        \tag{4}
$$

The coloring improvement itself iterates. Denote $\log_j t$ the $j$-fold logarithm for all sufficiently large $t$, and extend each function below as a bounded positive function bounded away from zero on the remaining bounded interval. Put $W_0(t)=\log_2 t$ and, for fixed $r\ge1$, put
$$
 W_r(t)=\left(\prod_{i=3}^{r+1}\log_i t\right)(\log_{r+2}t)^2.
$$
Then for each fixed $r\ge0$,
$$
                       \delta\ll_{d,r} K^{-d} A^{-d} W_r(K)^d.      \tag{4a}
$$
For clarity, the first three error factors before raising to the power $d$ are $B$, $(\log B)^2$, and $(\log B)(\log\log B)^2$.

Here is the induction, including why one may reuse the coloring. Suppose a coloring with logarithmic cardinality $O_{d,r}(T)$ guarantees
$$
 P_d(u-v)\ll_{d,r} T^{1-d}\big(W_r(T)/\log T\big)^d
$$
for same-color pairs and all large $T$. Its base case is (3). For the next level take $Y=cKA/W_{r+1}(K)$. In dyadic bin $j$, color the arguments divided by $q$ using budget
$$
 T_j=\max\{1,\,2^j W_r(2^j)/(1+j)\}.
$$
For $j$ large one has $\log T_j\asymp j$ and $W_r(T_j)\ll_r W_r(2^j)$, directly from the displayed iterated logarithms. The small bins are handled by increasing constants. Their sum is controlled by
$$
 S_r(B):=\sum_{0\le j\ll B}\frac{W_r(2^j)}{1+j}\ll_r W_{r+1}(K).
$$
For $r=0$, sum $\log(2+j)/(1+j)$. For $r\ge1$, monotonicity at large arguments gives the upper bound $O_r(\log B\,W_r(2^{O(B)}))$, which is $O_r(W_{r+1}(K))$ since $\log_2 K=B$. Thus the total logarithmic color cost is $\ll_{d,r} YS_r(B)/A\ll_{d,r} cK$. The value of $P_d(L/q)$ in bin $j$ is at most $O_{d,r}(2^{(1-d)j}W_r(2^j)/(1+j))$. Summing over the bins bounds the weighted total by $O_{d,r}(Y^{1-d}S_r(B)/A)$, including $q>Y$. This is $O_{d,r}(K^{1-d} A^{-d}W_{r+1}(K)^d)$.

For the upper bound on $\delta$, apply the colors to multiples of $L_0$ as above. For the induction hypothesis at the next level, instead color arbitrary real arguments, appending the fractional-part color at $L_0$ with resolution $K^{-d}/L_0$, as in (3). Denominators dividing $L_0$ contribute only $O(K^{-2d})$ for a same-color difference. All other $k$ are bounded by the sum over prime-power divisors just used. The additional color costs $O(K)$ in logarithmic cardinality. This proves both the required coloring and (4a).

## Lower bounds at arbitrary fixed depth

Write $X_0=K,\ X_{i+1}=\log X_i$. For every fixed integer $h\ge1$, as $p$ tends to infinity we have
$$
 \delta\gg_{d,h}
 \left(\prod_{i=0}^{h-1}X_i^{-d}\right) X_h^{-d-2}X_{h+1}^{-1}.    \tag{5}
$$
The depth $h$ is fixed before $p$ tends to infinity. No uniformity in $h$ is claimed.

Choose $U_0=\lceil16K\rceil,\ U_{i+1}=\lceil16\log U_i\rceil$. For fixed $h$ these scales are pairwise disjoint in the sense $U_{i+1}<U_i/2$ for all $i<h$ once $p$ is sufficiently large. Also $U_i\asymp_h X_i$. At a node of depth $i$ store a product $P$ of one prime from each preceding scale, an integer $b$ with $|y/P-b|\le2/3$, and a supply of $\gg U_i/\log U_i$ primes $q\in[U_i/2,U_i]$ not dividing $b$. The root uses $P=1,b=\ell$ and the prime counting rule above.

At depth $h$, use the distinct denominators $Pq$ for the supplied primes. Since $\|y/(Pq)\|\ge1/(3q)$, they contribute at least
$$
  c_d P^{-d} U_h^{-d-1}/\log U_h.
$$
At a depth $i<h$, first check whether some $a\le U_{i+1}$ does not divide $b$. If so, $Pa$ alone contributes at least $c_d P^{-d}U_{i+1}^{-d-2}$. Otherwise, for every supplied prime $q$ create a child with product $Pq$, and $b'$ a nearest integer to $b/q$. Its approximation error is at most $1/2+2/(3q)\le2/3$. The nonzero remainder $r=b-qb'$ satisfies $|r|\le U_i\le e^{U_{i+1}/8}$. The prime counting rule supplies $\gg U_{i+1}/\log U_{i+1}$ primes at the next scale not dividing $r$. All divide $b$ by the preceding check; consequently none divide $b'$. This verifies the child invariant. In every use of (2) the distance lower bound is at least $1/(3U_0)$, which dominates $1/\sqrt p$.

All denominators from separate branches are distinct. In an expanded node the chosen prime $q$ is the only prime factor of the remaining denominator in $[U_i/2,U_i]$, since all prime factors of every later multiplier are smaller. A node that terminates early has no descendants. Starting at the leaves and summing, the contribution at depth $i$ is bounded below by a constant times
$$
 P^{-d}\left(\prod_{j=i}^{h-1}\frac{U_j^{1-d}}{\log U_j}\right)
          \frac{U_h^{-d-1}}{\log U_h}.
$$
Indeed, expansion multiplies the lower scale bound by $\gg U_i^{1-d}/\log U_i$. For early termination, $U_{i+1}^{-d-2}$ exceeds the displayed product without $P^{-d}$ for large $p$, because $U_i$ is exponential in $U_{i+1}$. Applying this bound at the root and dividing by $K$ gives (5).

In particular, (4) and (5) at depth three bound the residual exponent at the third logarithmic scale:
$$
 0\le
 \liminf_{m\to\infty}\frac{\log(1/\delta)-d\log K-d\log A}{\log B}
 \le
 \limsup_{m\to\infty}\frac{\log(1/\delta)-d\log K-d\log A}{\log B}
 \le d .
$$
The two established coefficients of $\log(1/\delta)$ are both $d$. The value of a third coefficient, or even its existence, is left open by these bounds.
