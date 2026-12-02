# 固定截断阶时分数超额的精确对数衰减指数

设 $n\ge2$ 固定，$p=2n+m-1$，$\delta_{n,m}$ 为 Stirling 余项的完全单调度超出其整数部分的差。沿用 [Krasniqi 第 6 节](https://arxiv.org/html/2610.33699v1#S6) 的定义。以下结果确定导数阶 $m\to\infty$ 时的对数指数。

**定理。** 令 $d=2n$。存在只依赖 $n$ 的正常数 $a_n,b_n$，使所有充分大的 $p$ 满足

$$
\frac{a_n}{(\log p)^d(\log\log p)^{d+3}}
\ \le\ \delta_{n,m}\ \le\
\frac{b_n}{(\log p)^d\log\log p}.
$$

特别地，$\log(1/\delta_{n,m})/\log\log p\longrightarrow 2n$。

## 判据与积分误差

令 $g_p(y)=1-\mathrm{Re}(1+iy/p)^{-p}$，$H(x)=\sum_{k\ge1} k^{-d}g_p(x/k)$。由原论文命题 3.2 及分数阶分部积分，给定 $0<\alpha<1$，$\alpha$ 可取作超额当且仅当对一切 $x>0$，

$$
H(x)+\alpha I_\alpha(x)\ge0,\qquad
I_\alpha(x)=\int_0^1
\frac{H(x)-H(x(1-u))}{u^{1+\alpha}}\,du .
$$

可取的指数向下封闭。缩放每个分数导数时的因子 $k^{-\alpha}$ 已包含在 $H$ 的分数导数中。级数及其一阶导数一致收敛。[原论文判据](https://arxiv.org/html/2610.33699v1#S3.SS2)

下文的常数可依赖 $d$。有 $0\le H\le2\zeta(d)$、$|H'|\le\zeta(d+1)$，且 $\sup_{y>0}|yH'(y)|\le\zeta(d)\sqrt p$。最后一式由单核导数包络 $y(1+y^2/p^2)^{-(p+1)/2}\le\sqrt p$ 得出。对 $0<u<1/2$，积分的分子绝对值至多 $C\min(1,\sqrt p\,u)$。对 $1/2\le u<1$ 用常数界。因此只要 $\alpha\log p\le1$，在 $u=p^{-1/2}$ 处分段即得所有 $x>0$ 上 $|I_\alpha(x)|\le C\log p$。

## 上界：同时回到多个余弦的最大点

取 $K=\lfloor c\log p\rfloor$，$c>0$ 充分小。令 $L=\mathrm{lcm}(1,\ldots,K)$，$x=2\pi L$。经典 Chebyshev 估计 $\log L\asymp K$ 给出 $\log x\asymp K$ 且 $x\le p^{1/4}$。对 $0\le y\le x$，将 $p\arctan(y/p)$ 与 $y$ 比较，并使用 $1-(1+y^2/p^2)^{-p/2}\le y^2/(2p)$，可得

$$
|g_p(y)-(1-\cos y)|\le C x^2/p .
$$

若 $k\mid L$，则 $\cos(x/k)=1$。若 $k\nmid L$，它含某个大于 $K$ 的素数幂 $q$ 作因子。素数幂至 $z$ 的计数为 $O(z/\log z)$，这是素数的 Chebyshev 上界及对高次幂直接计数的结果。按二倍区间求和，

$$
\sum_{k\nmid L}k^{-d}
\le\zeta(d)\sum_{\substack{q>K\\q\text{ 为素数幂}}}q^{-d}
\ll K^{1-d}/\log K .
$$

从而 $H(x)\ll x^2/p+K^{1-d}/\log K\ll K^{1-d}/\log K$。

取 $\alpha=B K^{-d}/\log K$，其中 $B$ 为待选的常数。此时 $\alpha\log x=o(1)$。在 $u<1/x$ 用普通 Lipschitz 界，积分贡献绝对值 $O(x^\alpha)=O(1)$。在 $u\ge1/x$，分子中正的 $H(x)$ 贡献 $O(H(x)x^\alpha\log x)=o(1)$。负项只保留 $g_p$ 的第一项，利用 $u^{-\alpha}\ge1$ 和换元 $v=xu$，得到

$$
I_\alpha(x)\le O(1)-\int_1^x g_p(x-v)\frac{dv}{v}
\le -\log x+O(1).
$$

最后一步用 $\cos(x-v)=\cos v$、$\int_1^x\cos v\,dv/v=O(1)$ 及 $x^2\log x/p=o(1)$。因此选 $B$ 足够大就有 $H(x)+\alpha I_\alpha(x)<0$，得到定理上界。

## 下界：寻找未同时返回的频率

在 $0<x\le1$，每项 $g_p(x/k)$ 都非减，故分数导数非负。在 $x\ge\sqrt p$，首项由 Bernoulli 不等式满足 $g_p(x)\ge x^2/(2p+x^2)\ge1/3$。在 $1\le x\le\pi$，相位 $p\arctan(x/p)$ 对充分大 $p$ 落在 $[1/2,\pi]$，故首项同样有常数正下界。下面只需考虑 $\pi\le x\le\sqrt p$。

取 $K=\lceil C\log p\rceil$，$C$ 充分大，令 $\ell$ 为最接近 $x/(2\pi)$ 的整数，在 $x=\pi$ 取 $\ell=1$。取 $A=\lceil C'\log K\rceil$，令 $D=\mathrm{lcm}(1,\ldots,A)>K$，这可由同一 Chebyshev 估计保证。对 $y=x/k$，振幅 $(1+y^2/p^2)^{-p/2}\ge e^{-1/2}$，相位与 $y$ 的差至多 $y^3/(3p^2)\le1/(3\sqrt p)$。故一旦 $x/(2\pi k)$ 距整数至少 $\eta\gg p^{-1/2}$，即有 $g_p(x/k)\gg\eta^2$。这是由 $1-\cos v\gg\mathrm{dist}(v,2\pi\mathbb Z)^2$ 得出的。

若 $D\nmid\ell$，选 $a\le A$ 使 $a\nmid\ell$。由于 $|x/(2\pi)-\ell|\le1/2$，$x/(2\pi a)$ 距整数至少 $1/(2a)$。单项已给 $H(x)\gg A^{-d-2}$。

若 $D\mid\ell$，考察 $[K/2,K]$ 中不整除 $\ell$ 的素数 $j$。由素数定理，该区间内所有素数的对数和为 $(1/2+o(1))K$，而整除 $\ell$ 的不同素数的对数之和至多 $\log\ell\le(\log p)/2$。因此可选的 $j$ 至少有 $c_1 K/\log K$ 个。对每个 $j$，取最接近 $\ell/j$ 的整数 $b$，置 $r=\ell-jb$。则 $0<|r|\le j/2<D$，所以 $D\nmid b$，否则 $D$ 同时整除 $\ell$ 和 $jb$，因而整除 $r$。取某个 $a=a_j\le A$ 使 $a\nmid b$。由三角不等式，

$$
\mathrm{dist}\!\left(\frac{x}{2\pi a j},\mathbb Z\right)
\ge \frac1a-\frac{|r|+1/2}{a j}\ge\frac1{3a}
$$

对充分大的 $K$ 成立。不同的素数 $j$ 给出不同的 $a_jj$，因为 $A<K/2$。把这些归一化项相加，得到

$$
H(x)\gg\frac{K}{\log K}\, K^{-d} A^{-d-2}
\gg \frac{K^{1-d}}{(\log K)^{d+3}} .
$$

这个下界也被前一分支的 $A^{-d-2}$ 和区间外的常数下界满足。取 $\alpha=c_2 K^{-d}(\log K)^{-d-3}$，由全局 $|I_\alpha|\le C\log p$，减小 $c_2>0$ 即可保证所有 $x\ge1$ 的非负性。与 $x\le1$ 的单调性合并，得到定理下界。

这里确定了衰减的主对数指数。[后续证明](iterated-log.md)还确定了第二个对数指数。精确的乘法首项常数仍有待确定。
