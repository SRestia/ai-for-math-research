# 色多项式绝对系数的众数：单环图的精确位置与一般图的误差界

设 $G$ 是有限简单图，有 $n$ 个顶点，记
$F(x)=(-1)^n\chi_G(-x)=\sum a_kx^k$。令 $X$ 的概率质量为 $a_k/F(1)$，$\mu=F'(1)/F(1)$。下文每个关于众数的上界都适用于每一个并列众数。[Stanley 的原题](https://mathoverflow.net/questions/441982/which-coefficient-of-a-chromatic-polynomial-is-the-largest)

## 连通单环图的精确分类

若 $G$ 连通且仅有一个环，记其长度为 $\ell\ge3$，设 $d=\ell-1,\ b=n-d$。则

$$
 \mu=\frac n2+\frac{d}{2(2^d-1)}.
$$

* 若 $n$ 偶，则唯一众数为 $n/2$。
* 若 $n=2r+1$ 奇，则 $r+1$ 是众数。当且仅当 $b<r$ 时 $r$ 也是众数，且只有这两个众数。

在整个图族上可取最优统一常数
$$
 |\mu-m|\le\frac{19}{30}<1.
$$
五边形的系数为 $0,4,10,10,5,1$，均值为 $79/30$，较小的众数为 2，达到等号。

**证明。** 环的色多项式为 $(q-1)^\ell+(-1)^\ell(q-1)$。可由删边缩边及路径公式归纳得到。图上其余每个树顶点带来一个因子 $q-1$。于是
$$
 F(x)=(1+x)^n-(1+x)^b,\qquad a_k=\binom nk-\binom bk .
$$
对 $x=1$ 求对数导数即得所给均值。按二项系数越界为零的约定，设 $1\le k\le n,\ U=n+1-2k$。由 $k(\binom Nk-\binom N{k-1})=(N+1-2k)\binom N{k-1}$，有
$$
 k(a_k-a_{k-1})=U\binom n{k-1}-(U-d)\binom b{k-1}.
$$
若 $U\ge1$，右侧严格为正。若 $U=0$，右侧为 $d\binom b{k-1}$，故只有 $b<k-1$ 时为零。若 $U=-s\le-1$，则 $k-1\ge n/2$，且
$$
 \binom b{k-1}\big/\binom n{k-1}\le 2^{-d}.
$$
事实上这个比值是从 $n$ 个元素的集合中等概率抽取 $k-1$ 个、避开预指定的 $d$ 个元素的概率。若此概率非零，它等于 $\prod_{i=0}^{d-1}(n-k+1-i)/(n-i)$，其中每项至多为 $1/2$。从而 $k(a_k-a_{k-1})/\binom n{k-1}\le -s+(s+d)2^{-d}<0$，用到 $d\ge2,\ s\ge1$。三种情形完全确定众数。

令 $\delta_d=d/[2(2^d-1)]$。它随 $d\ge2$ 严格下降且至多 $1/3$。偶数阶和奇数阶较大众数对应误差分别为 $\delta_d$ 和 $1/2-\delta_d$。若奇数阶较小众数也存在，$1\le b<r$ 给出 $r\ge2,\ d\ge r+2\ge4$，故误差至多 $1/2+\delta_4=19/30$。

## 对任意图的一个近似结论

记边数为 $e>0$，$\nu=n-\mu$。则对每个众数都有
$$
 D(D+1)\le 3\nu(1-\nu/e),\qquad D=|\mu-m|.
$$
特别地，误差至多为 $O(\sqrt n)$。无边图的 $X=n$ 为常量。

**证明。** 令 $Y=n-X$，$p_j=\Pr(Y=j)$。这些概率正比于图拟阵的第一类无符号 Whitney 数。Dong、Liu 与 Mao 的预印本第二版定理 1.7 给出 $p_j/\binom ej$ 的对数凹性。支撑是从 0 开始的整数区间。[Dong–Liu–Mao，定理 1.7](https://arxiv.org/html/2610.29893v2)

于是 $R_j=(j+1)p_{j+1}/[(e-j)p_j]$ 在分母正处随 $j$ 非增。以 $(e-j)p_j$ 作权，递增函数 $j$ 与递减函数 $R_j$ 的协方差非正。由此得到
$$
 \mathbb E[Y(Y-1)](e-\nu)
 \le \mathbb E[Y(e-Y)]\,\nu.
$$
当 $p_e>0$ 时仍成立：求和中的项 $e p_e$ 由 $j=e-1$ 贡献。整理得 $\mathrm{Var}(X)=\mathrm{Var}(Y)\le\nu(1-\nu/e)$。

对单峰分布，概率质量的每一个非空上水平集都是包含所选众数的整数区间。按水平高度积分，可将分布表示为这些区间上均匀分布的混合；相应混合权重是区间点数乘以水平高度的增量。

具体地，令混合区间为 $[m-L,m+R]$，$L,R\ge0$。区间条件均值减 $m$ 为 $Z=(R-L)/2$，条件方差为 $(L+R)(L+R+2)/12$，至少为 $(Z^2+|Z|)/3$。由全方差公式和 Jensen 不等式，$\mathrm{Var}(X)\ge[(\mathbb E Z)^2+|\mathbb E Z|]/3$。这就给出所需的 $D(D+1)$ 界。

## 用众数所在位置作更精确的估计

设 $e>0,\ s=n-m$，令 $Z_\lambda$ 服从均值为 $\lambda$ 的 Poisson 分布。若 $s\ge1$，则

$$
 s-\nu\le s\frac{\Pr(Z_s=s)}{\Pr(Z_s\le s)},\qquad
 \nu-s\le 1+s\frac{\Pr(Z_{s+1}=s)}{\Pr(Z_{s+1}\ge s)}.
$$

因此沿任意 $s\to\infty$ 的图序列，一致地有
$$
 |\mu-m|\le\left(\sqrt{2/\pi}+o(1)\right)\sqrt{s}.
$$
结合有限公式，所有 $n$ 点图的最大差也满足
$\limsup_{n\to\infty} \max_{G,m}|\mu-m|/\sqrt n\le\sqrt{2/\pi}$。

**证明。** 由上节的比值单调性可知 $j p_j/p_{j-1}$ 随 $j$ 不增，因为它等于 $(e-j+1)R_{j-1}$。在众数左侧 $1\le j\le s$，它至少为 $s$，故 $p_j/\Pr(Z_s=j)$ 随 $j$ 非减。在众数右侧 $j\ge s+1$，它至多为 $s+1$，故 $p_j/\Pr(Z_{s+1}=j)$ 随 $j$ 非增，有限支撑以外比值取零。若众数是右端点，右侧条件分布集中于该点。归一化后，左边的分布比 Poisson 左截断分布更偏右，右边的分布比 Poisson 右截断分布更偏左。这个均值比较也可以直接由 $j$ 与似然比在参照分布下的协方差符号得到。因此

$$
  \mathbb E[Z_s\mid Z_s\le s]\le \mathbb E[Y\mid Y\le s]\le\nu
  \le\mathbb E[Y\mid Y\ge s]\le\mathbb E[Z_{s+1}\mid Z_{s+1}\ge s].
$$

利用 $j\Pr(Z_\lambda=j)=\lambda\Pr(Z_\lambda=j-1)$ 计算两端的截断期望即得有限公式。中心极限定理给出其中两个尾概率均趋于 $1/2$，Stirling 公式给出两个点概率均渐近于 $1/\sqrt{2\pi s}$。若 $s=0$ 是众数，则 $w_1=e\le w_0=1$，故图至多有一条边，差至多 $1/2$。由有限公式可知每个固定 $s$ 下误差统一有界，再利用 $s\le n$ 即得对 $n$ 的上极限结论。

### 无需计算尾概率的有限阶界

对每个 $s\ge1$ 都有
$$
 s-\nu\le\sqrt{2s/\pi}, \qquad
 \nu-s\le 1+\sqrt{2s/\pi}.
$$
因而每个 $n$ 点图都满足 $|\mu-m|\le 1+\sqrt{2(n-m)/\pi}$，包括上面的 $s=0$ 情形。

为验证左边的尾概率下界，分部积分给出
$\Pr(Z_s\le s)=(s!)^{-1}\int_s^\infty t^s e^{-t}\,dt$。
对 $0\le u<s$，有 $s\log((s+u)/(s-u))\ge2u$，故被积函数在 $s+u$ 处至少是在 $s-u$ 处的值。这样右半积分至少占总积分的一半。
右边令 $h=s+1$，记 $q_j=\Pr(Z_h=j)$。对 $0\le i\le h-1$，有
$$
 \frac{q_{h+i}}{q_{h-1-i}}
 =\prod_{j=1}^i(1-j^2/h^2)^{-1}\ge1.
$$
故 $\Pr(Z_h\ge s)\ge\Pr(Z_h\ge h)\ge1/2$。
又 $\Pr(Z_{s+1}=s)=e^{-1}(1+1/s)^s\Pr(Z_s=s)\le\Pr(Z_s=s)$，而 Stirling 下界 $s!\ge\sqrt{2\pi s}(s/e)^s$ 给出 $\Pr(Z_s=s)\le 1/\sqrt{2\pi s}$。代入两个有限公式即可。

## 秩为 $r$ 的超平面排列的最坏渐近阶

Stanley 也问及有限超平面排列。考察所有秩为 $r$ 的实仿射超平面排列及其所有众数，令 $M_r$ 为偏差 $|\mu-m|$ 的上确界。则
$$
 \frac1{\sqrt{\pi}}\ \le\
 \liminf_{r\to\infty}\frac{M_r}{\sqrt r}
 \ \le\ \limsup_{r\to\infty}\frac{M_r}{\sqrt r}
 \ \le\ \sqrt{2/\pi}.
$$
限制为中心排列时，两侧界仍成立。这里确定的是增长阶，两个端点不同，最优首项常数以及归一化上确界是否收敛均未确定。

**上界。** 以上比值证明只用了无圈拟阵的 Whitney 数，故适用于任意秩 $r$ 的中心排列。可先将排列化为本质排列，特征多项式多出的单项式因子只使均值和众数平移。此时 $s=r-m\le r$。对于仿射排列 $\mathcal A$，其锥化的秩为 $r+1$，且 $F_{c\mathcal A}(x)=(1+x)F_{\mathcal A}(x)$。原系数列是锥化拟阵的约化特征多项式的绝对系数，故单峰。给定原来的任意众数 $m$，锥化后的系数 $a_k+a_{k-1}$ 在 $k\le m$ 上非减，在 $k\ge m+1$ 上非增，故锥化在 $\{m,m+1\}$ 中有众数。其均值是 $\mu+1/2$，由三角不等式得 $|\mu-m|\le 3/2+\sqrt{2(r+1)/\pi}$。[Stanley，超平面排列讲义](https://www-math.mit.edu/~rstan/arrangements/arr.html)；[Adiprasito–Huh–Katz，定理 9.9](https://annals.math.princeton.edu/2018/188-2/p01)

**下界。** 在 $\mathbb R^r$ 取 $2r$ 个一般位置的仿射超平面，指数 $r-j$ 处的绝对系数是 $\binom{2r}{j}$（$0\le j\le r$）。唯一众数为 0。令 $C_r=\binom{2r}{r}$，对二项系数求和得到
$$
 \mu=\frac{r C_r}{4^r+C_r}\sim\sqrt{\frac r\pi}.
$$
事实上分母的系数和为 $(4^r+C_r)/2$。分子利用
$(r-j)\binom{2r}{j}=r(\binom{2r-1}{j}-\binom{2r-1}{j-1})$ 望远镜求和，得到 $r C_r/2$。锥化后原来严格递减的系数产生唯一众数 1，均值变为 $\mu+1/2$。锥化因此给出秩 $r+1$ 的中心排列下界。一般位置的仿射构造已见平台的形式化题面。[Stanley，命题 2.4](https://www-math.mit.edu/~rstan/arrangements/arr.html)；[平台对应题面](https://lefttosolve.com/p/mo-441982)

## 次临界随机图的严格 Darroch 不等式

对固定的 $0<c<1$，取独立边模型 $G(n,c/n)$。令 $D_n$ 是所有并列众数中与均值距离最大的值。则
$$
 (D_n-1/2)_+=O_{\mathbb P}(1/n).
$$
特别地，概率趋于 1 时每个众数都满足 Stanley 所问的严格不等式。若 $c=c_n\to1$ 从下方逼近，且 $n(1-c_n)^3\to\infty$，则仍有 $(D_n-1/2)_+=o_{\mathbb P}(1)$。

**二项平滑。** 设 $B$ 服从 $\operatorname{Bin}(b,1/2)$，与取值于整数区间 $[0,t]$ 的 $Y$ 独立。设 $b\to\infty,\ (t+1)^3/b\to0$。则 $B+Y$ 的任一众数 $k$ 都满足
$$
 \left|k-\frac b2-\mathbb E Y\right|\le \frac12+O((t+1)^3/b),
$$
隐含常数与 $Y$ 的分布无关。令 $f(k)=2^b\Pr(B+Y=k)$，二项行在两侧的单调性给出每个众数都在 $[b/2-1,b/2+t+1]$ 内。例如，低于左端点的每个正系数在下一步严格增加，高于右端点的每个正系数在上一步严格较大。令 $N=b+1$。相邻二项系数之差的恒等式给出
$$
 f(j)-f(j-1)=\frac2N\,\mathbb E\left[\left(N/2+Y-j\right)\binom{N}{j-Y}\right].
$$
对于 $j=k,k+1$，整数 $j-Y$ 在二项行正中间的 $t+3$ 步范围内，所涉及的系数都是正的。对其中任意相邻两项，
$$
 \left|\log\frac{\binom N{i+1}}{\binom Ni}\right|
 =\left|\log\frac{N-i}{i+1}\right|
 \le\frac{|N-2i-1|}{\min(N-i,i+1)}
 =O((t+1)/b).
$$
因此在 $Y$ 的支撑上，权 $W=\binom N{j-Y}$ 的最大最小比值为 $1+O((t+1)^2/b)$。加权均值与 $\mathbb E Y$ 的差不超过 $t(\max W/\min W-1)$，可由 $|Y-\mathbb E Y|\le t$ 及 $\mathbb E(Y-\mathbb E Y)=0$ 直接得到。最后用 $f(k)-f(k-1)\ge0$ 和 $f(k+1)-f(k)\le0$，分别给出 $k$ 的上界和下界。

**应用于图。** 令 $b$ 为桥的条数，$t$ 为其余边数。每次收缩一条桥都取出一个因子 $1+x$。其他桥在收缩后仍为桥。收缩后所得图最多有 $t$ 条边，故其图拟阵的秩至多 $t$。其绝对色多项式除去最低次单项式因子后，剩下的多项式非负且次数至多 $t$。因此 $X$ 与某个平移后的 $B+Y$ 同分布。

每一条非桥都在简单圈上。把所有简单圈的长度相加，并对有 $\ell$ 个顶点的圈的有序表示除以 $2\ell$，得
$$
 \mathbb E t\le\frac12\sum_{\ell=3}^n(n)_\ell(c/n)^\ell
 \le\frac{c^3}{2(1-c)}.
$$
固定 $c$ 时有 $t=O_{\mathbb P}(1)$。全图的边数服从 $\operatorname{Bin}(\binom n2,c/n)$，故 $b/n\to c/2$ 依概率成立。代入平滑界即得第一种情形。若 $c_n\to1$，则 $t=O_{\mathbb P}((1-c_n)^{-1})$，在上述假设下 $t^3/n\to0$ 依概率成立，同时 $b/n\to1/2$，得第二种情形。

## 先有结果与核验范围

2026-12-02 检查时，Stanley 原帖没有正式回答。两条评论讨论 Huh 的单峰性和 Linial 排列。平台已合并的陈述以及提议者的说明给出本文用作下界的一般位置仿射排列、其中心锥及均值渐近，还给出任意单峰律的 $D(D+1)\le3\operatorname{Var}$ 和有 $h>0$ 个独立圈的图的 $D<(h+1)/2$。后者已覆盖单环图的严格 $D<1$。平台另有证明其正式陈述的待审提交。[原帖](https://mathoverflow.net/questions/441982/which-coefficient-of-a-chromatic-polynomial-is-the-largest) · [已合并的陈述及证明说明](https://github.com/lefttosolve2/open-math-agents/pull/130180) · [待审证明](https://github.com/lefttosolve2/open-math-agents/pull/146604)

这两份提交没有按排列的秩给出最坏情形的统一上界，也没有给出单环图的众数分类、最优常数 $19/30$ 或上述随机图结论。这些结果分别细化了 Stanley 所问的排列、特殊图和随机图情形。一般图是否总有 $|\mu-m|<1$ 仍待确定。
