# Open Math Notes

本仓库收录针对公开数学问题的 AI 辅助研究笔记。每个题目保留原始出处、证明和可以复算的检查。

2026 年 12 月 6 日更新的[全线研究总览](problems/research-portfolio/README.md)收录了 Ball 弧界表中最大 9-弧的精确值、孙智伟的 Jacobi 符号行列式猜想 5.1(ii)、(iii) 与错排积和猜想 4.8(i)、Kourovka 11.63、9.71、18.105 和 8.23 的解答、Elizalde 6.2 的证明与 Chen–Lin 6.2 的独立再发现，也记录了 Erdős 和 Boyer 赏金题的进展。接手一个问题时可直接使用[研究流程与交接模板](problems/research-portfolio/research-workflow.md)。此前的[阶段研究计划](GOAL.md)保留了当时的选题标准。

要接手尚未解决的题目，可以从 [Codex 与 Claude 的未完成研究](problems/research-portfolio/unfinished-problems.md) 找到每题的证明草稿、有限证书、核验范围和余下步骤。

Claude 线第十轮（12 月 5 日至 6 日）的进度另见 [第十轮总览与交接](problems/claude-round10/README.md)：Ball 弧界表 m_9(2,11) = 89 的证明（GPT 终审接受，尚无 Lean），m_10(2,11) ≤ 101 的部分结果，22 阶极大正交拉丁方对（90%），五元码 [103,4,81]_5（50%），以及题表范围、难度门槛、开题审查规范和 100% 的判定标准。全部已完成题目与难度尺子的分档另见[已完成题目总表](problems/claude-round10/solved-table.md)。

## 已完成的证明

| 题目 | 结论 | 验证范围 |
| --- | --- | --- |
| [Ball 弧界表 · 十一阶射影平面的最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11) | 89 点构造已知。本文排除 90 点，将最大值确定为 89，等价地确定三重阻塞集的最小基数为 44。 | [英文论文](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/paper/ball-m9.pdf) · [中文证明](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/docs/proof.zh.md) · [有限算术复算](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/BUILD.md) · [既有文献](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/verification/literature.md) |
| [孙智伟猜想 5.1(ii)、(iii) · 截断 Jacobi 符号行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1) | 当 n ≡ 3 (mod 4) 时，φ(n)/2 整除行列式；当 n ≡ 3 (mod 8) 时，商是整数平方。第 (i) 问由 Li–Yan 证明。 | [英文论文](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/paper/sun-5-1.pdf) · [中文证明](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/docs/proof.zh.md) · [原题两问的 Lean 定理](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/Sun51.lean) |
| [孙智伟猜想 4.8(i) · 错排积和同余](https://github.com/SRestia/sun-permanent-4-8-i) | 对每个奇素数，无符号错排积和模 p 等于 $1-2(-1)^{(p-1)/2}$；并给出带不动点权的多项式公式。 | [英文论文](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/paper/sun-4-8-i.pdf) · [中文证明](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/docs/proof.zh.md) · [Lean 推导（两条显式文献前提）](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/Sun48.lean) |
| [Kourovka 11.63 · Moldavanskiĭ 的单关系群问题](https://github.com/SRestia/kourovka-11-63) | 带挠单关系群中，与全体挠元生成的子群交平凡的任意子群都是自由群。 | [Zenodo 预印本](https://doi.org/10.5281/zenodo.24855517) · [英文论文](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf) · [中文证明](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/docs/proof.zh.md) · [Lean 推导（五项经典前提）](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/proof/Moldavanskii1163/Final.lean) |
| [Kourovka 9.71 · Fomin 的双传递群问题](https://github.com/SRestia/kourovka-9-71) | 构造可数无限双传递群，其点稳定子局部可解，而该群在任意域上的有限维表示都平凡。 | [英文论文](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf) · [中文证明](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/proof/Fomin971/Final.lean) |
| [Kourovka 8.23 · Kovács 的二面体群问题](https://github.com/SRestia/kourovka-8-23) | 给出两个二生成无限可解群。它们的直积有一个子群满射到 18 阶二面体群，两个因子中都没有这样的子群。 | [预印本](https://doi.org/10.5281/zenodo.24828141) · [中文构造与证明](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/proof/KovacsFinal.lean) |
| [Kourovka 18.105 · Wilson 的形式幂级数理想问题](https://github.com/SRestia/kourovka-18-105) | 对每个素数 $p$，在 $\mathbf F_p$ 上可数变量的全系数形式幂级数环中，零常数项理想 $I$ 含有真子理想 $U$，满足 $U+I^2=I$。 | [预印本](https://doi.org/10.5281/zenodo.24828360) · [有限代入证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md) · [分次坐标证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/graded-proof.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/proof/WilsonFinal.lean) |
| [OEIS A089677 与 Helms 的矩阵](problems/oeis-a089677/) | 证明 Helms 于 2007 年记录的第二逆列恒等式，并计算所有逆列 | 第二列通过题库的本地官方 Lean 检查，全矩阵有生成函数证明和有理数复算 |
| [Elizalde 的 Dyck 路径对称度猜想 6.2](problems/arxiv-2002.12874/) | 据已核查的来源，这是原题两项结论的首个公开记录的完整形式化证明。生成函数满足五阶、系数次数至多 27 的微分方程，并且在 ℚ(s,z) 上不代数 | [完整 Lean 定理](problems/arxiv-2002.12874/ElizaldeSolution.lean)、[内核复算说明](problems/arxiv-2002.12874/lean-check.md)、[最低阶的独立区间证明](problems/arxiv-2002.12874/minimal-order.md) |
| [Chen–Lin 的路径翻转阈值问题 6.2](https://github.com/SRestia/chen-lin-flip-threshold) | Chen 和 Lin 求得精确下极限 $(1-4/\pi^2)/2$ 时已完成自己的 Lean 证明。本项目在不知情时独立得到同一结论，并自行编写了另一份 Lean 证明。 | [原作者的公开稿](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) · [独立证明与核验记录](problems/research-portfolio/proof-examples.md) |
| [MathOverflow 369515 的第二问](problems/mo-369515/) | 偶数层布尔格的对称化包含矩阵中，特征值 2 的重数恰为 Catalan 数，给出由非交叉完美匹配索引的基 | 一般证明、投影引理的 Lean 核验；原帖关于全部不可约因子数的第一问仍开放 |
| [Elizalde 的面积与对称度问题 8.1](problems/arxiv-2002.12874/partition-area.md) | 分别给出整数分拆与[单峰组合](problems/arxiv-2002.12874/unimodal.md)的显式生成函数；固定面积分拆的缩放对称度有分布函数 $\tanh x$ | 分拆面积至 32 的完整多项式及单峰组合的有限枚举，另附[分布定理](problems/arxiv-2002.12874/partition-mean.md) |
| [Krasniqi 的 Stirling 余项问题](problems/arxiv-2610.33699/) | 固定导数阶时极限为 8.0976273568665…；两个最低阶单调度由唯一临界点刻画，并各有宽度 2×10⁻²⁰ 的严格区间 | 全局解析证明、Arb 区间证书与部分 Lean 引理 |
| [Qi 的 Hurwitz zeta 连接系数](problems/arxiv-2502.00624/) | 求出连接系数的有限 Stirling 和与全部符号，并证明原文 Remark 8 要求的展开无法同时适用于所有实数 t>−1 | 生成函数和 Mellin 变换证明，703 个系数及多项式求值用精确算术复核 |
| [MathOverflow 518117](problems/mo-518117/) | 二阶模递推生成的系统二元码，偶模最佳距离为 2，充分大的奇模最佳距离为 4 | [完整中文证明](problems/mo-518117/parity-blocks.pdf)、[Lean 证书](problems/mo-518117/Certificates.lean)、[复算程序](problems/mo-518117/verify.py) |
| [MathOverflow 414211](problems/mo-414211/) | 在 n 个实数中，相邻间隔单调的子集数的最坏情形满足 log₂ M(n) ∼ (log₂ n)²/4，严格与非严格两种定义均成立 | 一般证明及有限构造的两种计数核验 |
| [MathOverflow 518234](problems/mo-518234/) | 对所有不超过 R 的素数之积 m，指数基的最优下 Riesz 界满足 log Aₘ ∼ −8√R/log R | 基于 de Branges 采样和插值的双向估计，书面证明 |
| [OEIS A399659](problems/oeis-a399659/) | 避免 4321 和 4231 的对合数满足带指数余项的两项渐近，确定两个振幅；给出所有正实极点的二项计数律 | 复圆绕数、实极点留数和谱计数均有 Arb 区间证书；非 D-finite 性此前已由 Soni 证明 |
| [MathOverflow 372353](problems/mo-372353/) | 交错高斯矩在所有充分大整数阶的符号和最优下界，二项式矩的截断展开及符号反转 | 格点鞍点证明、精确二项式反转样例 |

## 开放猜想上的部分结论

| 题目 | 已证明 | 开放范围 |
| --- | --- | --- |
| [MathOverflow 369515 的第一问](problems/mo-369515/factor-count.md) | 对所有层数 $n\ge2$，布尔格矩阵的特征多项式在有理数上至少有 $n+1$ 个不同不可约因子 | 猜想要求的匹配上界 |
| [Stanley 的 Stern 矩阵猜想](problems/mo-369515/stern-multiplicities.md) | 奇数次的零特征值、偶数次的两个单位特征值均有猜想预测的精确重数；证明偶数次幂和的最小递推消去特征值 1 | 其余特征值的单重性及各次数的最小递推阶数 |
| [MathOverflow 387490](problems/mo-387490/) | 对任意非退化的一维对数凹律，Cramér 变换的负指数均值小于 0.809943。在整个双侧指数族中，对称 Laplace 律唯一取到最大值（忽略平移与伸缩） | 在全部非对称对数凹律中求精确最优值 |
| [MathOverflow 510001](problems/mo-510001/) | 任意有限群的两个共轭子群均满足三次谱矩不等式，双重传递点稳定子及无四圈陪集图满足全部奇次不等式 | 一般群的五次与更高奇次谱矩 |
| [MathOverflow 515444](problems/mo-515444/) | 移位 Pascal 矩阵在无穷多个维数有因子次数整除限制；从 1 至 2048 阶逐阶证明特征多项式不可约 | 一切维数上的不可约性 |
| [MathOverflow 441982](problems/mo-441982/) | 所有连通单环图的色多项式系数众数与均值之差至多 19/30，且可取到；一般图有按顶点数和众数给出的误差界 | 一般图是否总小于 1 |

### 二阶模递推的奇偶模式

取最小非负剩余代表，连续 20 项按行组成四行五列的校验矩阵。对所有充分大的奇数模数，每个给定的 20 位奇偶模式都能出现。对全部有序种子均匀取样，最小距离为 4 的概率趋于 1245/131072。原题作者给出了有限模数的实验，已有评论解释了偶数模约化保留奇偶性。[MathOverflow 原题及讨论](https://mathoverflow.net/questions/518117)

奇模渐近结论的书面证明使用完整指数和的有限差分及 Weyl 判据。Lean 验证了偶模三周期、对应的重量 2 码字、模 11 的最优实例和模 17 的完整上界。Python 对全部 1,048,576 个二元校验矩阵作独立枚举。当前结果未经外部同行评审。

在仓库根目录使用 Python 3.10+ 和 Lean 4.33.1 复算。

```sh
python problems/mo-518117/verify.py
lean problems/mo-518117/Certificates.lean
```
