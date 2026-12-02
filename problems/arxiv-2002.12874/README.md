# Elizalde 猜想 6.2：Dyck 路径对称度的五阶方程

将一条 Dyck 路径沿中线对折，记左右两半重合的步数为 $S$。用 $s$ 标记 $S$，用 $z$ 标记半长，得到生成函数 $D(s,z)$。Elizalde 猜想它对 $z$ 满足一个五阶线性微分方程，系数在 $z$ 中最高 27 次，并且它在 $\mathbb Q(s,z)$ 上不代数。[原论文第 6 节，猜想 6.2](https://arxiv.org/html/2002.12874#S6)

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

## 运行核验

使用 Python、python-flint、SymPy 和 mpmath。在本目录运行下列命令。前面三个程序在多项式环中计算并检查整式恒等式；后两个程序分别通过直接枚举和独立的数值积分检查组合模型。

~~~sh
python verify_elliptic.py
python verify_elementary.py
python verify_elliptic_reduction.py
python verify.py
python verify_period.py
~~~

这里证明了指定的五阶方程及非代数性。猜想询问的是该阶数和次数的方程是否存在，本文没有给出最小微分阶数的判定。2026 年 12 月 2 日检索时，Left to Solve 已有该题的归约提交，主问题未标为解决。以上为数学证明和精确计算证书，尚无覆盖原题全链条的 Lean 证书或平台合并记录。[题库记录](https://lefttosolve.com/p/arxiv-2002.12874)
