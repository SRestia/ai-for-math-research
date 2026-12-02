# 交错高斯矩的符号及其最小量级

令 $k$ 为正整数，记

$$
S_k=\sum_{j\ge1}(-1)^j e^{-j^2}j^k,\qquad
x=\sqrt{k/2},\qquad H_k=x^k e^{-x^2}.
$$

原题问这种和以及相应的截断和、二项式和如何估计。每一项绝对值都在 $j$ 邻近 $x$ 时最大。最难取得下界的情况是 $x$ 靠近半整数，此时两个最大的项几乎相消。[MathOverflow 原题](https://mathoverflow.net/questions/372353) · [Left to Solve 题面](https://lefttosolve.com/p/mo-372353)

**定理。** 对所有充分大的整数 $k$，$S_k$ 的符号为 $(-1)^{\lfloor x+1/2\rfloor}$。定义

$$
A=\sum_{l\in\mathbb Z}(-1)^l(l+\tfrac12)e^{-2(l+1/2)^2},
\qquad B=\sum_{l\in\mathbb Z}(-1)^l(l+\tfrac12)^3e^{-2(l+1/2)^2}.
$$

则精确下极限为

$$
\liminf_{k\to\infty}\frac{\sqrt{k}\,|S_k|}{H_k}
=\sqrt2\left(\frac A2-\frac{2B}{3}\right)>0.
$$

子列 $k=2m(m+1)$ 达到该下极限。因此 $H_k/\sqrt{k}$ 是适用于所有充分大整数 $k$ 的最优下界量级，而通常离半整数较远时，$|S_k|$ 的量级是 $H_k$。

## 格点鞍点展开

对任意正整数 $T$（也允许 $T=\infty$），置 $u=j-x$。一致于 $T$ 有

$$
\frac1{H_k}\sum_{1\le j\le T}(-1)^j e^{-j^2}j^k
=\sum_{\substack{j\in\mathbb Z\\j\le T}}(-1)^j e^{-2u^2}
+\frac{2}{3x}\sum_{\substack{j\in\mathbb Z\\j\le T}}(-1)^j u^3e^{-2u^2}
+O(x^{-2}).
$$

事实上，$\log(t^k e^{-t^2})$ 在 $x$ 处的一阶导数为零，在整个正半轴上的二阶导数为 $-k/t^2-2\le-2$。故每个归一化项至多为 $e^{-u^2}$。在 $|u|\le x^{1/12}$ 内，以 $k=2x^2$ 展开 $k\log(1+u/x)-2xu-u^2$，得到 $-2u^2+2u^3/(3x)+O(u^4/x^2)$。取指数后被舍去的部分至多为 $C e^{-2u^2}(u^4+u^6)/x^2$。这一误差对任意平移的整数格求和都为 $O(x^{-2})$。中心区外用高斯尾界，补入的 $j\le0$ 也属于尾部。以上均是绝对误差估计，故可同时用于所有截断位置。

## 主项的零点

令 $\Theta(x)=\sum_{j\in\mathbb Z}(-1)^j e^{-2(j-x)^2}$。Poisson 求和给出

$$
\Theta(x)=\sqrt{2\pi}\sum_{l\ge0}
e^{-\pi^2(2l+1)^2/8}\cos((2l+1)\pi x).
$$

因为 $|\cos((2l+1)t)|\le(2l+1)|\cos t|$，首个谐波决定符号。具体地，其余谐波振幅乘以 $2l+1$ 后与首项振幅之比的和至多为 $\sum_{l\ge1}(2l+1)e^{-\pi^2 l}<1$。因此 $\Theta$ 与 $\cos(\pi x)$ 同号，并且 $|\Theta(x)|\ge c\,\mathrm{dist}(x,\mathbb Z+1/2)$，其中 $c>0$ 与 $x$ 无关。

取离 $x$ 最近的半整数 $h=m+1/2$，并令 $\delta=k-2h^2$。它属于 $\mathbb Z+1/2$。当 $|\delta|\to\infty$ 时，由 $|\delta|=2(x+h)|x-h|$ 和格点展开得到 $\sqrt{k}|S_k|/H_k\to\infty$，且符号与 $\cos(\pi x)$ 一致。对于并列最近的两个半整数可任选其一。

## 半整数附近的抵消

现在固定 $\delta\in\mathbb Z+1/2$，令 $m\to\infty$。在 $h$ 处展开，置 $v=j-h=l+1/2$，其中 $l=j-m-1$。有

$$
\log\frac{j^k e^{-j^2}}{h^k e^{-h^2}}
=-2v^2+\frac{\delta v+(2/3)v^3}{h}
+O_\delta((v^2+v^4)/h^2)
$$

在 $|v|\le h^{1/12}$ 上成立。与前面相同的尾界和求和估计适用，因为 $x-h=O_\delta(1/h)$ 且 $h^k e^{-h^2}/H_k=1+O_\delta(h^{-2})$。零阶项在 $l$ 与 $-l-1$ 之间严格相消，于是

$$
\frac{S_k}{H_k}
=\frac{(-1)^{m+1}}{h}
\left(\delta A+\frac23 B\right)+O_\delta(h^{-2}).
$$

利用对称性，$A,B$ 均为相应正半轴交错级数的两倍。其绝对项对 $l\ge0$ 严格下降（立方情形的首次比值是 $27e^{-4}<1$）。所以

$$
A\ge e^{-1/2}-3e^{-9/2}>0,\qquad
0<B\le\tfrac14e^{-1/2},\qquad 0<\frac{2B}{3A}<\frac12 .
$$

对所有半整数 $\delta$，$\delta A+2B/3$ 均与 $\delta$ 同号，其绝对值在 $\delta=-1/2$ 处唯一最小。此时 $k=2m(m+1)$。结合 $\sqrt{k}/h\to\sqrt2$，即得定理的下极限。若符号结论出现无穷多个例外，可从这些例外抽出 $|\delta|\to\infty$ 或 $\delta$ 固定的子列；上面两种估计都排除了例外。

## 有限截断

给定 $\varepsilon>0$。只要 $T\ge x+(1/2+\varepsilon)\sqrt{\log k}$，去掉的尾和便一致为 $o(H_k/\sqrt{k})$。事实上，$j>x$ 后项的绝对值递减，故尾和不超过首个遗漏项。以中心展开估计门槛处的连续项，再用单调性，得到归一化上界 $k^{-2(1/2+\varepsilon)^2+o(1)}$。这些截断因此保持上述符号和精确下极限。更靠近峰值或位于其左侧的截断，可直接使用一致的双项格点展开。

## 原帖特别提出的二项式一阶矩

令 $n$ 为偶数，$M$ 为正整数，$M/\sqrt n\to c>0$，$k>0$ 固定。记原帖中的未截断二项式矩为 $B_n=2^{-n}\sum_{j>0}(-1)^j\binom n{n/2+jM}(jM)^k$。则

$$
n^{(1-k)/2}B_n\longrightarrow
\sqrt{\frac2\pi}\,c^k\sum_{j\ge1}(-1)^j j^k e^{-2c^2j^2}.
$$

对固定 $j$，这是中心区的 Stirling 公式。对所有 $0\le l\le n/2$，归一化二项系数与中央项之比为 $\prod_{v=1}^l(1-(2v-1)/(n/2+v))\le\exp(-l^2/n)$。结合中央项为 $O(n^{-1/2})$，即有可求和的高斯控制，可交换求和与极限。

当 $0<k\le2$ 时该极限严格为负，尤其覆盖原帖点名的 $k=1$。事实上，$\vartheta(a)=\sum_{j\in\mathbb Z}(-1)^j e^{-a j^2}$ 由 Jacobi 三重积等于 $\prod_{m\ge1}(1-e^{-2ma})(1-e^{-(2m-1)a})^2$，故 $\vartheta'(a)>0$。这里对数导数是局部一致收敛的正项级数。对 $k=2$，所需和为 $-\vartheta'(a)/2$。对 $0<k<2$，使用 $j^k=c_k\int_0^\infty(1-e^{-t j^2})t^{-1-k/2}\,dt$（$c_k>0$），可将和写为 $\frac{c_k}{2}\int_0^\infty[\vartheta(a)-\vartheta(a+t)]t^{-1-k/2}\,dt<0$。交换次序由去符号后 $\sum_{j\ge1}e^{-a j^2}j^k<\infty$ 保证。

随 $n$ 增长的矩阶、任意上截断和二项式与高斯符号相反的实例见 [二项式矩的统一展开](binomial.md)。截至 2026-12-02，原帖无正式回答。平台当日的 Lean 目标仅是 $k=0$ 时成对截断和为负。本文给出原始解析问题在上述参数范围的书面证明。
