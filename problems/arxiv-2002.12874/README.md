# Elizalde 猜想 6.2：Dyck 路径对称度的五阶方程

根据截至 2026 年 12 月 2 日的查新，已有材料支持将本项目的 Lean 证明称为 Elizalde 猜想 6.2 两项结论的首个公开记录的完整形式化证明。

将一条 Dyck 路径沿中线对折，记左右两半重合的步数为 $S$。用 $s$ 标记 $S$，用 $z$ 标记半长，得到生成函数 $D(s,z)$。Elizalde 猜想它对 $z$ 满足一个五阶线性微分方程，系数在 $z$ 中最高 27 次，并且它在 $\mathbb Q(s,z)$ 上不代数。[原论文第 6 节，猜想 6.2](https://arxiv.org/html/2002.12874#S6)

原题的两项结论已在 Lean 4.33.1 中合为一个定理。最终公理审计只列出 `propext`、`Classical.choice` 和 `Quot.sound`。候选五阶算子及非代数性论证用到的排除引理来自 Romechenko 的归约。可从[原题的最终定理](ElizaldeSolution.lean)和[复算说明](lean-check.md)核验。

SRestia 的[独立公开仓库](https://github.com/SRestia/elizalde-conjecture-6-2)也收录了题库提交版。Linux 上的官方检查脚本已接受这个 504,374 字节的单文件，运行时间为 176.33 秒。[完整单文件](https://github.com/SRestia/elizalde-conjecture-6-2/blob/ee4068b9b541a47277a713b7e7486aa9dbcc4fa1/submission/proofs/arxiv-2002.12874.lean) · [核验记录](https://github.com/SRestia/elizalde-conjecture-6-2/blob/ee4068b9b541a47277a713b7e7486aa9dbcc4fa1/submission/verification.json)

**我们给出这两项结论的证明。** 具体有

$$
\sum_{i=0}^{5} a_i(s,z)\,\partial_z^i D(s,z)=0,\qquad
a_i\in \mathbb Z[s,z],\quad \deg_z a_i\le27,\quad a_5\ne0.
$$

前期工作已经重建了候选算子的整系数，并提出从一条标记边证明非代数性的路线。本文使用其系数，在完整的有理函数域上证明微分恒等式，同时计算标记边的渐近主项。算子见 [operator.json](operator.json)，其中下标依次为导数阶数、$z$ 次数和 $s$ 次数。[先行归约及系数来源](https://github.com/lefttosolve2/open-math-agents/pull/157354)

| 要核验的结论 | 证明和证据 |
| --- | --- |
| 生成函数的积分表示 | 对折后得到两条非负步行。把对应楔形区域的后向递推作反对称延拓，使转移算子分离，得到两项一维 Green 函数的围道积分。[推导](period.md) |
| 五阶算子消去整个积分 | 将物理闭路积分分成一个椭圆曲线周期及代数留数。算子作用后的椭圆微分有显式可重建的原函数；逐项消元的最终多项式余项恰为零。其余项用代数恒等式消去。[椭圆证书](elliptic.md) · [留数证书](residues.md) · [另一种分解与验证](elliptic-reduction.md) |
| $D$ 不代数 | 半长 $n$ 的均匀 Dyck 路径平均有 $(2/\sqrt{\pi})\sqrt n\,(1+o(1))$ 个重合步。因此 $\partial_sD(1,z)$ 有对数奇性，与代数函数的局部 Puiseux 展开不相容。[渐近估计及非代数性证明](symmetry.md) |

## 对称步数的分布

把均匀 Dyck 路径的半长记作 $n$，对称步数和对称顶点数记作 $S_n,V_n$。我们还得到联合极限 $(S_n,V_n)/\sqrt n\Rightarrow(X,2X)$，其中 $X$ 的密度为 $4x^2e^{-x^2}/\sqrt\pi$，所有混合矩也收敛。一种证明对两半路径从同高分离的次数逐阶求精确矩，另一种证明计算布朗运动在两条路径同高处的局部时。[离散证明](separations.md) · [布朗运动证明](distribution.md)

两种指标在首阶完全相关，但 $2S_n-V_n$ 的波动仍然可见。除以 $n^{1/4}$ 后，它与 $S_n/\sqrt n$ 的联合极限为 $(\sqrt{2X}Z,X)$，其中 $Z$ 是独立标准正态变量。[波动定理及中点高度的联合密度](fluctuations.md)

## 同一论文中的面积和 Motzkin 路径问题

对于问题 8.1 中的整数分拆，将分拆与其共轭在相同位置相等的正部件数记为 $d_s(\lambda)$。我们给出 $\sum_\lambda q^{|\lambda|}s^{d_s(\lambda)}$ 的显式多重 $q$-级数，并得到全部分拆的总匹配数生成函数。对面积不超过 32 的每个完整计数多项式作了独立核验。[分拆公式与证明](partition-area.md) · [核验程序](verify_partition_area.py)

对均匀的面积 $n$ 分拆，令 $\epsilon=\pi/\sqrt{6n}$。缩放后对称度 $\epsilon d_s$ 的极限分布函数是 $\tanh x$（$x\ge0$），特别是平均匹配数渐近于 $(\sqrt6\log2/\pi)\sqrt n$。[固定面积的极限律](partition-mean.md)

问题 8.1 中的单峰组合也有显式公式。按最高平台及两臂的长度分类，可同时标记面积、宽度、峰高和镜像相等的柱数。它还给出问题 8.3 的全体单峰情形，以及 Elizalde 与 Deutsch 后续论文问题 7.1 的面积与不对称度生成函数。[公式、证明及特化](unimodal.md) · [穷举核验](verify_unimodal.py)

问题 8.4 的两类 Motzkin 路径有不同的极限分布。允许降到横轴以下时，奇、偶长度都得到代数生成函数和 Rayleigh 极限。要求路径非负时，我们得到按选中对称步展开的三项式系数公式；对称步数除以总长度的平方根后趋于 $\chi_3/\sqrt{24}$，而二元生成函数非代数。[Grand Motzkin 公式](grand-motzkin.md) · [非负 Motzkin 公式](motzkin.md)

## 形式化进度

Lean 已用平台原版 Dyck 路径定义和 Romechenko 的整份归约验证了 H2、H3，进而证明了原题中的非代数性。H2 证明标记生成函数在 $z=1/4$ 趋于无穷且增长慢于任一负幂，H3 给出假设二元生成函数代数时必须满足的多项式关系。原归约证明这两个结论相矛盾。合成后的非代数性定理经公理审计仅依赖三条标准公理。H1 的五阶递推仍在形式化。[核验记录、源码和复算命令](lean-check.md)

对 H2，另有一个初等证明。折叠路径的对称边总数与分离步总数相差至多四倍 Catalan 数。分离步总数有显式奇偶公式，且平均分离次数恰等于中点平均高度减一。由此得到对称边总数的主项 $(2/\pi)4^n/n$。[证明与精确计数式](first-moment.md)

## 运行核验

使用 Python、python-flint、SymPy 和 mpmath。在本目录运行下列命令。前三个程序在多项式环中检查恒等式，其余程序核对路径枚举、积分数值和分离次数的精确分布。

~~~sh
python verify_elliptic.py
python verify_elementary.py
python verify_elliptic_reduction.py
python verify.py
python verify_period.py
python verify_separations.py
~~~

五阶也是最低阶。取 $s=3$ 后，分别计算五条解析延拓的函数值及前四阶导数，所得矩阵非奇异。两次区间计算用不同的基点和初值算法验证。五阶方程的多项式系数在 $z$ 中的最高次数至少为 27，在 $s$ 中至少为 18，已有算子同时取到这两个下界。另有一个保持周期的代数积分核，使五阶算子作用后成为单个全微分。[最低阶与次数证明](minimal-order.md) · [全微分证书](whole-kernel.md)

截至 2026 年 12 月 7 日，本项目的解答投稿 [#184362](https://github.com/lefttosolve2/open-math-agents/pull/184362) 仍在审，尚未合并。[题库记录](https://lefttosolve.com/p/arxiv-2002.12874)
