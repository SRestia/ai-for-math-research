# AI for Math Research

我和 AI 一起研究公开数学问题。我负责选题、研究决策和方法调整，AI 参与查文献、推导、计算和交叉审阅。这里记录每道题的出处、前人的工作、我们补上的一步，以及别人可以复查的证明和计算。

**截至 2026 年 12 月 30 日，收藏册收录 21 道。** 第三层 6 道，第四层 5 道，第五层 4 道，第六层 6 道。收录按项目内部验收计，包含独立重新发现。优先权、外部评审和形式化范围逐题注明。

[代表性证明](#已完成的证明) · [逐题核验](docs/results.md) · [研究目标](GOAL.md) · [方法与版本](docs/README.md) · [3,933 条题表记录](catalog/) · [研究档案](#研究档案)

## 最近的复盘

- **[框架到底优化了什么](docs/what-the-framework-optimizes.md)**　O(3) 和 Dyson 的整稿当初都只评到第 3 档。哪一步让它们进入终审？哪些判断需要收回？
- **[试攻与用时记录](docs/weekly/2026-12-08_12-30.md)**　五篇发布稿从开题到首份候选的中位数是 35 分钟，到首次公开约 7 小时 26 分钟。另列各批中止、交卷与校准题的记录。
- **[第六层高档题怎样选，怎样试](docs/v3-high.md)**　12 月 26 日复评的 52 道题中，28 道保留在 6-high。12 月 30 日开始按原始出处、题面和开放性独立核对新题。
- **[未解案例 · 强宇宙监督猜想（6-high）](https://github.com/SRestia/strong-cosmic-censorship)**　近 Kerr 数据上的条件性候选尚不能推到一般真空初值。公开记录包括撤回的引理和重启条件。

## 研究方法的演变

项目从 2026 年 12 月 2 日开始，研究方法经历了三个阶段。

| 版本 | 时段 | 主要做法 | 本阶段收录 |
|:---|:---|:---|:---|
| **[v1](docs/ai-for-math-pipeline.png)** | 12 月 2–6 日 | 推导与核验分开，保留可复算的证书 | 11 道，覆盖第三、四层 |
| **[v2](docs/ai-for-math-pipeline-v2.md)** | 12 月 7–17 日 | 从原题结论倒推，集中攻克关键引理 | 5 道，首次进入第六层 |
| **[v3](docs/v3-anti-layer6.md)** | 12 月 18 日起 | 多题并行试攻，经独立评阅再集中研究 | 5 道，其中 2 道为 6-medium |

### 为什么更新框架

**Layer 3–4（v1）· 为什么能同时做几道题？**　第一周选中的不少题，找到一个合适的构造，或排除最后一种可能，就能回答原题。几道题可以各自推进，交卷后由另一方检查有没有遗漏。比如做 22 阶正交拉丁方时，三套程序都找到了 3,196 条公共横截线。为确认清单完整，我们又专门搜索清单以外的横截线，把搜索拆成 968 个分支，逐一核对[完备性证书](problems/claude-round10/mols22-maxpair/complete/report.md)。

**Layer 5（v1 → v2）· 为什么改成一次主攻一道？**　这一批老问题已经被反复研究过。能直接套用的构造和计算，往往只能解决其中一部分。最难的一步可能要连续推导几个小时，才看得出办法是否有效。沿用第一周的做法，容易让好几道题各有一点进展，却没有一道能答完。

所以 v2 先从原题倒推，选出关键缺口最清楚的一道，把几条思路集中到这一步上。[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) 就是这样选出来的。已有工作帮助处理了一个方向，我们集中攻反方向，研究能否从快速混合推出磁化率有界。花了几个小时做出的推导，两天后又用在了 [cutoff 猜想](https://github.com/SRestia/peres-cutoff-ising-transitive) 上。

**Layer 6（v2 → v3）· 为什么又让多道题同时起步？**　用 v2 时，我们也完成了最早两道第六层题。但面对更多第六层候选，光读题面和文献，越来越难判断哪一道值得长期投入。即使能把缺口精确地写成一条引理，证明它也可能和原题一样难。按 v2 的规则，只要当初选题的理由还成立，其他题就得继续等。

我们在[哥德巴赫猜想](https://github.com/SRestia/goldbach-attempt-2026-12)上花了约 30 小时，几条路线最后都卡在同一个估计上。反过来，初筛时看不出突破口的 [Rayleigh 夹持板问题](https://github.com/SRestia/rayleigh-clamped-plate)，借用屈曲问题中的构造后，约半小时就有了全维比较初稿，因 Dai–Sun–Zhang 提交在先，记为独立重新发现。

因此，**v3 把第一小时也用来选题**。先让多道题并行试攻，请独立评阅人检查每份推导究竟跨过了哪个障碍，再决定集中攻哪一道。即使还没有完整答案，只要最难的一步有了实质进展，就值得沿用 v2 的办法继续深挖。

[![图书馆里共同研究几何手稿的 GPT 与 Claude。点击查看 v3 完整框架图。](docs/layer6-library.png)](docs/v3-anti-layer6-full.svg)

[为什么换方法](GOAL.md#为什么换方法) · [历版流程图](docs/README.md) · [试攻与选题规则](docs/v3-high.md) · [分期记录](docs/weekly/README.md)

## 难度尺子与进度刻度

满分 120 分，按解决前完整原题的历史难度分层。前人的进度、可用工具、剩余工作量和实际解题时间都不影响正式分。估计误差约 ±10 分。表中的专家投入和经典参照只作示意。

[12 月 24 日的题表](catalog/)有 3,933 条记录，含旧筛分、变体和待核项。后续复评另列，详见[评分依据](docs/v3-high.md#三个问题分开回答)。

| 档位 | 分数 | 难度示意 | 收藏册 | 经典参照 |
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

**收录口径**　有评分、完整回答所列问题并通过内部验收。每题只计一次。条件结果、局部进展和未验收的候选单列。内部验收不代表已通过外部同行评审。

**形式化**　6 道有完整 Lean 证明，2 道的 Lean 证明带显式前提，13 道未形式化。

[完整分档与进度标准](problems/claude-round10/solved-table.md#三难度尺子) · [逐题查看 Lean 覆盖与发表状态](problems/claude-round10/solved-table.md)

## 已完成的证明

### Layer-6

**二维正方格 O(3) 模型 · 精确低温质量渐近**　[论文](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [核验](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665905)

指数质量衡量相隔很远的自旋之间的相关性衰减得有多快。1990 年，Hasenfratz、Maggiore 和 Niedermayer 预言了质量公式中的常数。我们在原格点模型上推导出低温下轴向指数质量的完整首项，确定了前因子，相对误差趋于零。证明引用了 OpenAI 的 O3、Pole 和 Sharp 三份未经同行评审的预印本。

**三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）**　[论文](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf) · [核验](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665909)

足够稀薄的玻色气体在绝对零度时，是否总有固定比例的粒子处在同一个量子态里？OpenAI 此前对硬球和有界势给出了肯定回答。我们沿用他们的方法，把结论推广到全部非负、径向、有限程的相互作用，包括不可积的奇异势和带尾巴的硬核，回答了开放量子问题集现行的 B13。证明给出凝聚比例的正下界，没有证明该比例收敛。所依方法来自两份未经同行评审的预印本，用到的各步都在文中重新证明。

**三维拟正则映射 · 锐高阶可积指数**　[论文](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf) · [核验](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665910)

若一个三维映射的外伸缩不超过 K，它的导数能有多高的可积性？我们证明对每个 **p < 3K/(K−1)** 都成立，这个上界不能再改进，也不要求映射是单射。二维情形由 Astala 在 1994 年证明，这里解决的是三维、从自然指数 3 出发的外伸缩猜想。Gehring 1973 年用最大伸缩表述的版本不在范围内。

**三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项**　[论文](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf) · [核验](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665908)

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

[早期未评级题目、部分结果与用时记录](docs/archive.md)保留原始材料和复算入口。[未解决的强宇宙监督猜想](docs/archive.md#强宇宙监督猜想)另列最强条件结果和当前缺口。这些记录均不另计入收藏册。
