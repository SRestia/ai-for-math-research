# AI for Math Research

项目皆在记录 我 与 AI 合作研究公开数学问题，如何逐步从layer3跨越到layer6也就是数学的最前沿。
本人 主要负责选题/研究决策/框架制定和优化，AI 主要参与推导、计算和交叉审阅。

我把本项目的开放数学问题的所有完整解答编成一份「收藏册」。每道题都尽量写清前人走到了哪里，我们补上了哪一步。

**已收录 21 道**　
[研究方法](#研究方法的演变) · [代表性证明](#已完成的证明) · [全部证明与核验记录](docs/results.md) · [研究档案](#研究档案)

[Layer 3–6 题表](catalog/) · 共 3,933 条记录，含旧表与待核项

## 研究方法的演变

项目从 2026 年 12 月 2 日开始，选题门槛随结果逐层上调。

| 时间 | 层级 | 方法 | 代表结果 |
|:---|:---|:---|:---|
| 12 月 2–6 日 | 第三、四层（门槛从 50 逐步提到 68） | v1 | Elizalde 6.2、Kourovka 与孙智伟的猜想、Ball 弧界表、22 阶极大正交拉丁方对，共 11 道 |
| 12 月 7–12 日 | 第五层（门槛 81） | v2 | 12 月 10 日 LPW 问题 4（86），12 月 12 日 Levin–Luczak–Peres 猜想 1（94），随后 Pólya–Szegő 屈曲（97） |
| 12 月 13–17 日 | 第六层的首批完整解答 | v2 | Rayleigh 夹持板（103，独立重新发现）、蜂窝格端距全长度指数（102.7） |
| 12 月 18 日起 | 第六层 | v3-anti-layer6 | 12 月 21 日二维 O(3) 精确质量渐近（110，首个 6-medium），12 月 22 日稀薄玻色气体凝聚 B13（109.3）、三维拟正则映射锐可积指数（105）、Dyson T⁴ 磁化项（104.7） |

**[v1 · 独立核验](docs/ai-for-math-pipeline.png)**　最初几道题的难点在于判断计算有没有遗漏。做 22 阶拉丁方时，三套程序找到了相同的 3,196 条公共横截线。我们又把“清单之外还有没有”分成 968 个分支，逐一检查[完备性证书](problems/claude-round10/mols22-maxpair/complete/report.md)。从这一阶段起，写证明和检查证明分开进行。

**[v2 · 集中解决关键步骤](docs/ai-for-math-pipeline-v2.md)**　到了第五层，一条局部结论可能很难证明，却对回答原题帮助有限。我们先写出从已有定理通向完整结论所缺的步骤，再集中处理其中决定成败的一步。LPW 问题 4 的逆向推导后来也用在了 cutoff 猜想上。

**[v3-anti-layer6 · 并行探索](docs/v3-anti-layer6.md)**　第六层很难在动笔前判断哪道题有机会。我们先查在先工作和可独立贡献的部分，再让多道题各自获得一小时的探索时间。由未参与推导的模型评估实际进展，决定哪些值得继续。完整候选另交独立核验，最后核对证明范围与归属。

[![图书馆里共同研究几何手稿的 GPT 与 Claude。点击查看 v3 完整框架图。](docs/layer6-library.png)](docs/v3-anti-layer6-full.svg)

[研究目标](GOAL.md) · [三版流程图](docs/README.md) · [v3 分工与交接](docs/v3-coordination.md) · [周记录](docs/weekly/README.md)

## 难度尺子与进度刻度

满分 120 分，分为六层。按原题解决前的历史难度估分，后来的新工具和解题用时不影响分数。估计误差约 ±10 分，经典参照仅作示意。

| 档位 | 分数 | 大致投入 | 收藏册 | 经典参照 |
|:---|:---|:---|:---|:---|
| 6-high | 114–120 | 千禧年难题级 | — | 黎曼猜想 |
| **6-medium** | 108–113 | 百年级难题，一代人的里程碑 | **[二维格点 O(3) 精确质量渐近](https://github.com/SRestia/o3-lattice-mass)（110）**<br>**[稀薄玻色气体凝聚 B13](https://github.com/SRestia/bose-condensation-singular-potentials)（109.3）** | 费马大定理 |
| **6-low** | 101–107 | 半个世纪以上的中心问题 | [三维拟正则映射锐可积指数](https://github.com/SRestia/quasiregular-sharp-integrability-3d)（105）<br>[三维 Heisenberg 铁磁体磁化的 Dyson T⁴ 项](https://github.com/SRestia/heisenberg-dyson-t4)（104.7）<br>[Rayleigh 夹持板](https://github.com/SRestia/rayleigh-clamped-plate)（103）<br>[蜂窝格自避游走端距指数](https://github.com/SRestia/honeycomb-endpoint)（102.7） | Mordell 猜想 |
| 5-high | 94–100 | 几十年核心猜想的突破 | [Pólya–Szegő 屈曲](https://github.com/SRestia/polya-szego-buckling)（97）<br>[Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive)（94） | 有界素数间隔 |
| 5-medium | 88–93 | 几十年名题 | [四面体最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)（90） | 四色定理 |
| 5-low | 81–87 | 开放多年，顶尖团队突破 | [LPW §26.1 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive)（86） | 敏感度猜想 |
| 4-high | 74–80 | 专家多年，或超大规模计算 | [Ball 弧界表](https://github.com/SRestia/ball-m9-pg2-11)（76） | 10 阶射影平面不存在 |
| 4-medium | 68–73 | 专家一到几年，或大规模计算 | [Kourovka 17.78](problems/claude-round10/kourovka-17-78/proof.md)（72） | R(4, 5) = 25 |
| 4-low | 61–67 | 专家几个月到一年 | [Kourovka 11.63](https://github.com/SRestia/kourovka-11-63)（66）、[Kourovka 9.71](https://github.com/SRestia/kourovka-9-71)（66）<br>[22 阶极大正交拉丁方对](problems/claude-round10/mols22-maxpair/proof.md)（64） | 36 军官问题 |
| 3-high | 54–60 | 专家几个月 | [孙智伟 4.8(i)](https://github.com/SRestia/sun-permanent-4-8-i)（60）、[Chen–Lin 6.2](https://github.com/SRestia/chen-lin-flip-threshold)（58）<br>[Kourovka 8.23](https://github.com/SRestia/kourovka-8-23)（58）、[Kourovka 18.105](https://github.com/SRestia/kourovka-18-105)（55）<br>[孙智伟 5.1(ii)(iii)](https://github.com/SRestia/sun-jacobi-determinant-5-1)（55） | 专业问题集中的猜想 |
| 3-medium | 48–53 | 强博士生几周到几个月 | [Elizalde 6.2](problems/arxiv-2002.12874/)（52） | 期刊问题栏难题 |
| 3-low | 41–47 | 强博士生几周 | — | 论文末尾的小问题 |
| 2 | 21–40 | 竞赛高手几小时到几天 | — | 竞赛题 |
| 1 | 1–20 | 课程习题 | — | 教科书习题 |

**收录口径**　有评分、完整回答所列问题并通过内部验收。21 道中包括独立重新发现，优先权逐题注明。项目验收不等同于外部同行评审。

**形式化**　6 道有完整 Lean 证明，2 道的 Lean 证明带显式前提，13 道未形式化。

[完整分档与进度标准](problems/claude-round10/solved-table.md#三难度尺子) · [逐题查看 Lean 覆盖与发表状态](problems/claude-round10/solved-table.md)

## 已完成的证明

### Layer-6

**二维正方格 O(3) 模型 · 精确低温质量渐近**　[论文](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [核验](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25465303)

指数质量衡量相隔很远的自旋之间的相关性衰减得有多快。1990 年，Hasenfratz、Maggiore 和 Niedermayer 预言了质量公式中的常数。我们在原格点模型上推导出低温下轴向指数质量的完整首项，确定了前因子，相对误差趋于零。证明引用了 OpenAI 的 O3、Pole 和 Sharp 三份未经同行评审的预印本。

**三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）**　[论文](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf) · [核验](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25513180)

足够稀薄的玻色气体在绝对零度时，是否总有固定比例的粒子处在同一个量子态里？OpenAI 此前对硬球和有界势给出了肯定回答。我们沿用他们的方法，把结论推广到全部非负、径向、有限程的相互作用，包括不可积的奇异势和带尾巴的硬核，回答了开放量子问题集现行的 B13。证明给出凝聚比例的正下界，没有证明该比例收敛。所依方法来自两份未经同行评审的预印本，用到的各步都在文中重新证明。

**三维拟正则映射 · 锐高阶可积指数**　[论文](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf) · [核验](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25513162)

若一个三维映射的外伸缩不超过 K，它的导数能有多高的可积性？我们证明对每个 **p < 3K/(K−1)** 都成立，这个上界不能再改进，也不要求映射是单射。二维情形由 Astala 在 1994 年证明，这里解决的是三维、从自然指数 3 出发的外伸缩猜想。Gehring 1973 年用最大伸缩表述的版本不在范围内。

**三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项**　[论文](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf) · [核验](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25503021)

低温下，三维铁磁体的磁化偏离饱和值，首项是 Bloch 的 T^{3/2} 律，由互不相干的自旋波给出。1956 年 Dyson 预言，自旋波之间的相互作用最早在 **T⁴** 阶才影响磁化，并算出了系数。我们对简单立方晶格、每个固定自旋证明了这一项：扣除完整的晶格自由磁振子密度后，余下部分除以 T⁴ 的极限正是 Dyson 系数，余项为 o(T⁴)。证明的正文引用 OpenAI 两份未经同行评审的预印本（P、O），附录另给出不依赖 P 定理的钉扎输入证明。

**蜂窝格自避游走 · 全部长度的 3/4 指数**　[论文](https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf) · [核验](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25332946)

从蜂窝格上所有起点固定、走 n 步且不重复经过顶点的路径中等概率选一条，起点和终点的典型距离随 n 的 **3/4 次幂**增长（指数意义下）。此前的证明允许排除密度为零的一组长度，其中可能有无穷多个例外。我们把结论推广到全部长度，并得到各阶正矩的指数。证明依赖 OpenAI 未经同行评审的 Uniform 预印本定理 1.1。

以上五份稿件各自发布前的独立检索均未发现更早的同范围证明。查新范围和外部依赖见各自的核验记录。

**Rayleigh 夹持板猜想 · 全维比较与等号条件**　[论文](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf) · [核验](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25223605)

在体积固定时，球使夹持板的第一特征值最小。我们给出了所有维数 n ≥ 2 的统一证明，并刻画取等情形。n ≥ 6 的结果由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19965) 先完成，本项目记为独立重新发现。

### Layer-5
**四面体与立方八面体的最密平移堆积**　[论文](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/paper/translative-tetrahedron-packing.pdf) · [核验](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25513164)

只许平移、不许转动时，四面体最多能填满空间的 **18/49**，立方八面体最多 **45/49**，摆法不必成格，也不必有周期。这是宗传明 2012 年提出的猜想。我们找到一个含 420 个有理系数的显式函数，使线性规划上界恰好取等，两项符号条件由整数精确运算验证，任何人都可以重跑。

**传递图上的 Ising 模型**　[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) · [Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive)

在连通点传递图上，我们证明了弛豫时间为 O(n)、混合时间为 O(n log n) 和磁化率有界三者等价。第一篇的主要贡献是逆向推导。第二篇用到第一篇的结果，证明在有限点传递图上，零场铁磁 Ising 模型的热浴动力学若快速混合，便会在短时间窗口内从远离平衡过渡到接近平衡，即出现 cutoff。

**Pólya–Szegő 屈曲猜想**　[论文与计算证书](https://github.com/SRestia/polya-szego-buckling) · [Zenodo](https://doi.org/10.5281/zenodo.25223647)

等体积下，球使第一夹持屈曲载荷最小。证明覆盖 n ≥ 2，并给出等号条件。n ≥ 48 的结论由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19973) 先完成，本项目记为独立重新发现。

### Layer-3 / Layer-4

[第四层的 5 道题](docs/results.md#第四层)包括把十一阶射影平面中 9-弧的最大点数确定为 **89**，以及构造一对 **22 阶**正交拉丁方并证明无法再加入第三个。[第三层的 6 道题](docs/results.md#第三层)涉及组合计数、群论、环论与数论。其中 Chen–Lin 6.2 的原作者已先得到答案和 Lean 证明，我们独立得到了同一结果。

## 研究档案

[早期未评级题目、部分结果与用时记录](docs/archive.md)保留原始材料和复算入口，均不另计入首页总数。
