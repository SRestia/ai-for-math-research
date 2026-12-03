# Erdős 与其他赏金题的研究进度

归档日期为 2026 年 12 月 4 日。这批研究解决了若干受限情形，给出可复算的有限构造，也发现了两处与原赏金题有关的反证。其中一处否定了孙智伟另提的 Pell 表示数下界，另一处针对一篇预印本的估计。以下各项均未形成相应原赏金题的完整解答。历史出价按原文所指的命题记录。

## 加法表示与 Sidon 集

以下用 $A(X)=|A\cap[1,X]|$。除非另有说明，二项表示数 $r_A(n)$ 按有序对计，允许两个加数相同。Sidon 性则指每个二项和唯一确定其无序加数多重集。

### Erdős #30 · 有限 Sidon 集的常数误差

设 $h(N)$ 是 $[1,N]$ 中 Sidon 集的最大大小。有出价的分题问是否 $h(N)=\sqrt N+O(1)$。一个明确的有限下界是

$$h(21\,736\,956\,613)\ge147\,448>\sqrt{21\,736\,956\,613}+13.41.$$

构造取素数 $p=147457$、生成元 $g=10^{7771}\bmod p$，由 $a_i\equiv i\pmod{p-1}$、$a_i\equiv g^i\pmod p$ 在圆周上定点。非零有向差先确定 $i-j$，再由 $g^j(g^{i-j}-1)$ 确定 $j$，故所有有向差唯一。删去指定弧内部的八点，在端点剪开即可。复核程序重建全部点、检查素性和乘法阶，并用整数平方核验 $13.41$。一般的删弧思路还需要在一列参数上证明超额趋于无穷，或者对所有 Sidon 集证明统一上界。该分题有 500 美元历史出价。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/30.lean) · [Erdős 1982 年原文](https://users.renyi.hu/~p_erdos/1982-32.pdf) · [Martin–O’Bryant 原文](https://personal.math.ubc.ca/~gerg/papers/downloads/CGSS.pdf) · [两组有限证书](evidence/erdos/verify_gap.py)

### Erdős #40 · 有界表示数容许多密的集合

计数函数版本问，哪些趋于无穷的 $g$ 能使 $A(N)\gg\sqrt N/g(N)$ 推出 $\limsup_n r_A(n)=\infty$。项目已判定一个可随输入长度改变规则的模型。固定进制 $b\ge3$，允许识别每个长度的程序和每一位的转移规则不同，只要求每一层的状态数有共同上界。在这类集合中，有界表示数与上述密度下界能同时成立，当且仅当存在整数 $t\ge0$ 使 $\sqrt N/g(N)=O((1+\log N)^t)$。对一般集合，疏隔的有限 Sidon 块还排除了一族非单调 $g$。任意慢发散函数的分类仍缺。Erdős 1995 年的 500 美元出价用第 $n$ 项 $a_n$ 的上界表述；对于非单调 $g$，两种写法须通过单调包络和广义反函数换算。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/40.lean) · [Erdős 原文 §I.6](https://users.ime.usp.br/~yoshi/resenhas/abstracts/Erdos.pdf#page=5) · [受限模型的证明和反例构造](evidence/erdos/erdos40-bounded-width.md)

### Erdős #41 · 无限 $B_3$ 集的下极限

$B_3$ 集的任意三项和必须唯一确定加数多重集。原题问对每个无限 $B_3$ 集是否总有 $\liminf_{X\to\infty} A(X)/X^{1/3}=0$。项目笔记排除了两种候选反例构造：同一整数 $B_3$ 集不能在任意平移下包含无界阶的完整三次 Bose–Chowla 块或四次射影 Singer 块。对于一般有限 $B_3$ 集也有一项必要条件：若 $A\subset [1,N]$ 且 $|A|\ge\lambda N^{1/3}$，其累计分布与 $t^{1/3}$ 的最大偏差，对固定 $\lambda>0$ 和充分大 $N$ 有严格正下界。附文给出后一结论的证明。Wang–Yang 的构造使用独立加法数位；正的**上极限**可以与零下极限共存。原题要求控制下极限。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/41.lean) · [Wang–Yang 原文](https://arxiv.org/abs/2611.01871) · [临界规模的累计分布证明](evidence/erdos/erdos41-critical-profiles.md)

### Erdős #66 · 每个整数上的对数渐近

原题要求同一个集合 $A$ 在所有充分大的整数上满足 $r_A(n)\sim c\log n$，其中 $c>0$。项目的单集合构造能指定下极限为 $c$，使上极限有限，并在一列区间 $[a_j,b_j]$ 上一致达到这个渐近，且 $b_j/a_j\to\infty$。区间之间仍缺逐点控制。

另一个有完整推导的结果允许使用两个固定集合。对任意 $s_A,s_B>0$，可取 $A(X)\sim2s_A\sqrt{X\log X}$、$B(X)\sim2s_B\sqrt{X\log X}$，使每个充分大 $n$ 上的混合表示数 $\#\{(a,b)\in A\times B:a+b=n\}\sim\pi s_As_B\log n$。同一构造的单色自和有子列达到 $\gg\sqrt{n\log n}$，所以直接取并集仍保留过大的峰值。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/66.lean) · [双集合构造、端点估计和同色峰值](evidence/erdos/erdos66-trace-strip-mixed.md)

**相关的 Erdős #28。** Erdős–Turán 问每个二阶渐近基的表示数是否必无界。项目另有一份针对对数加强式的候选构造。其目标界为固定 $0<b<1$ 时 $(\log n)^b\ll r_A(n)\ll\log n/\log\log n$。这个界本身容许表示数趋于无穷，也不产生 #66 所需的非零极限。1989 年原文第 181 页的 500 美元出价指向无界性；该构造在此仅作候选手稿记录。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/28.lean) · [Erdős 1989 年原文](https://users.renyi.hu/~p_erdos/1989-33.pdf#page=1)

## 图与超图

### Erdős #19 · 线性超图的边着色

在等价的对偶表述中，给定 $n$ 个点的有限线性超图，边大小至少为二，任意两边至多交于一点。要求以至多 $n$ 色给边着色，使相交边不同色。Kang、Kelly、Kühn、Methuku、Osthus 已证明充分大 $n$ 的一般情形。项目处理所有阶数中的一类：若存在一点 $v$，避开 $v$ 的长边至多两条，结论成立。长边指至少含三点的边，合法二元边可任意加入。三条例外时，项目得到奇数 $n\ge25001$、偶数 $n\ge160471976$ 的显式构造。一般有限情形仍缺。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/19.lean) · [充分大情形的已发表证明](https://annals.math.princeton.edu/2023/198-2/p02)

可单独核验的一项构造取有限仿射平面，每条线可独立选择保留，或者拆成该线上的全部点对。所得超图能用点数种颜色正常着边。附带的程序逐点检查了三阶平面全部 $2^{12}=4096$ 种选择，以及五阶的 124 种、七阶的 228 种选择；这些计数针对仿射平面实例。[着色构造与检查](evidence/erdos/check_19_affine_refinements.py)

### Erdős #161 · 二染色阈值的零密度端点

记 $F_t(n,\alpha)$ 为可给 $n$ 点的全部 $t$ 元组二染色、使每个至少有 $F_t(n,\alpha)$ 个点的集合都含两色且各色比例至少为 $\alpha$ 的最小阈值。问题关注此阈值随密度和均匀度的增长。令 $R_t(k)$ 为对角二色 Ramsey 数，则 $F_t(n,0)\le k$ 当且仅当 $n<R_t(k)$。对固定 $0<\alpha<1/2$，三元情形的几乎单色子集定理与随机着色给出 $F_3(n,\alpha)=\Theta_\alpha(\sqrt{\log n})$。由上述反演，零端点与正密度同阶，当且仅当 $\log R_3(k)=O(k^2)$。项目的归约保留了这个 Ramsey 上界本身的开放性。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/161.lean) · [Conlon–Fox–Sudakov 的几乎单色子集定理](https://arxiv.org/abs/0901.3912)

### Erdős #713(ii) · 已有幂渐近时的指数

设 $H$ 是至少有两条边的固定二部图。若极值数 $\operatorname{ex}(n,H)\sim c n^\alpha$，指数 $\alpha$ 是否总为有理数？对固定森林，项目证明 $\operatorname{ex}(n,H)/n$ 有正的有限极限，故指数为一。若 $H$ 含圈，设 $C_i$ 是各含圈连通分支反复删除叶顶点所得的非空核心，则

$$\max_i\operatorname{ex}(n,C_i)\le \operatorname{ex}(n,H)\le \max_i\operatorname{ex}(n,C_i)+2|V(H)|n.$$

上界的做法是删低度点，依次保留互不相交的核心，再贪心补回悬挂树和森林分支。核心自身可能出现的指数仍未判定。即使知道给定有理指数可以实现，也不能推出每个已有幂渐近的图都具有有理指数。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/713.lean) · [森林及核心的证明](evidence/erdos/erdos713-forest-and-core.md) · [有限禁图族背景](https://arxiv.org/abs/1306.5167) · [给定有理指数的实现方向](https://arxiv.org/abs/2611.07290)

## 其他赏金题

### Althöfer 的 $3n\pm1$ 双人博弈 · Prize 3

从正奇数开始，轮流任选 $3n+1$ 或 $3n-1$，除尽二的因子，先到 1 者胜。出资人悬赏 500 欧元，问双方最优时是否从每个正奇数都会结束。项目给出了保持胜、负、和三种标签的下降恒等式。设 $L$ 为轮到行动者的局面值，$u$ 是正奇数，$e\ge2$，$\varepsilon=\pm1$，则 $L(\varepsilon+2^{e+3}u)=L(\varepsilon+9\cdot2^eu)$。程序在任意指定叶值的有限博弈树样例上作了 5,040 次精确比较。

结合出资人报告的 $10^9-1$ 以内奇数验证，若存在和局，至少有 31,867 个不同和局位置。其理由是沿和局后继前进，若不重复便已有无穷多个位置；若形成周期，将每步移除的二次幂相乘，周期长度便给出 $\log_2 3$ 的一个极精确有理逼近。这个条件仍允许无穷路径。[出资人规则与已查范围](https://althofer.de/collatz-prizes.html) · [有限树复核脚本](evidence/erdos/verify_cylinder.py)

### 侯–曾 · 奇素数、Fibonacci 数与 Catalan 数

侯庆虎、曾江的猜想问每个 $n>4$ 是否都是一个奇素数、一个正 Fibonacci 数与一个 Catalan 数之和。按三个加数的值计，数列开头重复的 1 只计一次。在 $n\equiv208641,218331\pmod{312018}$ 这两个分别指定的剩余类，项目给出了表示数在 $X<n\le2X$ 上的平均渐近，平均量级均为 $(\log X)^{\log_{23}12}$。模周期内恰有四个关键 Fibonacci 下标，主项由不被 23 整除的 Catalan 数下标个数确定。增长的区间平均仍容许某个整数没有表示。原文给首个在知名数学期刊发表的肯定解出价 1,000 美元，给首个可由出资人用计算机复查的明确反例出价 200 美元。[原文猜想 1.13 及赏金说明](https://arxiv.org/html/0901.3075v3) · [主项、四个下标与证明](evidence/erdos/progression-asymptotic.md)

### 孙智伟 · 24 猜想及 Pell 表示数

**24 猜想。** 对每个非负整数 $N$，要求 $N=x^2+y^2+z^2+w^2$，其中四个变量为非负整数，$x$ 与 $x+24y$ 都是平方数。OEIS 记录链接了 2,400 美元的出价。项目发现 Bo He 预印本 v1 的式 (7.21) 在零频处失效：固定 $N=1$、取 $l=9,m=3$，单个非负项已有 $\gg p^{54}$ 的下界，所称上界仅为 $O(p^{45})$。所用事实是光滑四次曲线的点数为 $p+O(\sqrt p)$，其归一化 Fourier 核在原点因而有 $\sqrt p$ 的量级。随附程序复核具体素数的点数。此处反驳了所引估计，24 猜想本身仍待证明或给出反例。[OEIS 原始记录及出价书目](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A281/A281976.seq) · [预印本 v1 §7.8](https://arxiv.org/html/2609.13338v1#S7.SS8) · [零频复核](evidence/erdos/check_zero_frequency.py)

**Pell 猜想。** 设 $P_0=0,P_1=1,P_{j+2}=2P_{j+1}+P_j$。原文猜想 1.7 问每个 $n>5$ 是否可写成奇素数 $p$ 加 $P_s+2P_t$，其中 $s,t\ge0$。文末另问，按所有素数和有序下标计的表示数 $R(n)$ 是否有 $\liminf R(n)/\log n>0.6$。项目构造一条固定等差数列，用素数等差数列定理得到 **$\liminf R(n)/\log n<0.482$**。整数证书在 $720^2=518400$ 对周期下标中数出 30,850 对互素剩余类。被否定的是附加的定量下界，逐数存在性的猜想 1.7 仍未解决。原文对这项猜想给首个在知名数学期刊发表的肯定解出价 1,000 美元，给作者可用计算机复查的首个明确反例出价 100 美元。[原文猜想 1.7 与第 3 节末](https://arxiv.org/html/0901.3075v3#S3) · [证明](evidence/erdos/pell-liminf-counterexample.md) · [精确算术证书](evidence/erdos/verify_pell_liminf.py)

## 两道低额历史题

**Erdős #64。** 每个最小度至少为三的有限简单图是否都有长度为二的幂的简单圈？项目证明了由三个完美匹配构成的一个二部图类。将其中一匹配标为恒等，其余两个匹配给出两个置换；若生成群的幂零类至多为三，每个连通分量均含长度 $4,8,16,32$ 之一的简单圈。32 是这一类的最佳普适上界：显式 6,250 点图没有前三种长度，却有 32 圈。对原题单独两方向可追溯的历史记载为证明 100 美元、反例 50 美元；一般图仍待处理。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/64.lean) · [Gunderson 讲义第 106 页的定向金额和书目](https://mspace.lib.umanitoba.ca/server/api/core/bitstreams/e30d277b-ce98-470c-9f13-131ae385666f/content#page=106) · [尖锐实例复核](evidence/erdos/sharp_example.py)

**Erdős #470(ii)。** 怪数的真约数之和大于自身，但任何互异真约数的子集之和都不等于自身；本原怪数的每个真因子都不是怪数。问题是这样的整数是否无穷多。项目公开了一个有限族：至少 $5.94\times10^{62}$ 个互不相同的 138 位本原怪数，每个恰有十种素因子。固定亏核与末端素数区间保证本原怪性，显式素数计数界给出族的大小。分开的 Lean 证明与整数证书可以在该项目复算。无穷性仍缺，早期平台清单列 10 美元。[公开题面与原始书目](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/470.lean) · [定版的族、素性证书与复算说明](https://github.com/SRestia/erdos-470-primitive-weird/blob/b59684f1298b01437c4ffa0c0aba69caffe3f651/884-core-classification-and-138-digit-family.md)

## 复现范围

在本页的 `evidence/erdos` 子目录运行以下六条命令。各脚本仅使用 Python 标准库，归档时均已执行。#19 与 #64 的脚本分别检查特定的有限仿射平面和尖锐实例。#30 检查两个显式标尺，博弈脚本检查有限树，两个孙氏脚本分别核对有限域点数和精确同余计数。无限命题所用的解析论证与有限证书应分别阅读。

```sh
python -I -B check_19_affine_refinements.py
python -I -B verify_gap.py
python -I -B sharp_example.py
python -I -B verify_cylinder.py
python -I -B check_zero_frequency.py
python -I -B verify_pell_liminf.py
```
