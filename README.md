# AI for Math Research

我和 GPT、Claude 一起研究公开数学问题。我负责选题和研究决策，AI 参与查文献、推导、计算和交叉审阅。每道题都写清前人做到了哪里、我们补上了哪一步、别人怎样复查。

[证明收藏册](#已完成的证明)　·　[研究框架](#研究方法的演变)　·　[难度评分](#难度尺子与进度刻度)　·　[未解与撤回](#研究档案)　·　[研究复盘](#最近的复盘)　·　[题库](catalog/)

> [!IMPORTANT]
> **欢迎自由使用与续作，Anthropic 除外 · Free to use and build on, except Anthropic**
>
> 除 Anthropic 及[许可第 2 条](LICENSE)列明的相关方外，任何人都可以免费使用、复制、修改、分享、商用和继续研究。复制或分发本项目的全部或实质部分时，请保留版权和许可声明。衍生作品也须保留第 2 条的排除规定。
>
> Everyone except Anthropic and the other parties excluded by [Section 2](LICENSE) may freely use, copy, modify, share, sell and build on this work. Keep the copyright and permission notices in all copies or substantial portions. Section 2 also applies to derivatives.
>
> [MIT + NO CLAUDE · MITNC-1.0](LICENSE) 仅适用于本项目有权许可的内容。第三方材料和独立库沿用各自条款。This grant covers only material we can license. Third-party material and separate repositories retain their own terms.

<details>
<summary>引用示例 · Suggested credit</summary>

本文沿用 [AI for Math Research 的 v2 难度标尺](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md)。本文新增〔说明你的贡献〕。

We use the [v2 difficulty scale from AI for Math Research](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md). Our contribution is [describe your new work].

</details>

[![图书馆里共同研究几何手稿的 GPT 与 Claude。点击查看 v3 完整框架图。](docs/layer6-library.png)](docs/v3-anti-layer6-full.svg)

## 已完成的证明

截至 2026 年 12 月 30 日，**收藏册收录 21 道题**。第三层 6 道，第四、五、六层各 5 道。每道题通过项目内部审阅后计一次，包含独立重新发现。外部同行评审、优先权和证明依赖逐题注明。

[逐题核验](docs/results.md)　·　[发表与形式化记录](problems/claude-round10/solved-table.md)　·　[研究目标](GOAL.md)

### Layer 6

**[蜂窝格上的自避游走](https://github.com/SRestia/honeycomb-endpoint)**　走过的点不能再走。从同一起点出发，等概率选一条这样的 n 步路径，起点和终点通常相距多远？此前的证明允许跳过一小部分长度，其中可能有无穷多个例外。我们证明了对所有足够大的 n，典型距离都按 **n 的 3/4 次幂**增长（指数意义下）。证明依赖一份未经同行评审的预印本。

<details>
<summary><strong>第六层 · 5 道</strong>　O(3)、蜂窝格、玻色气体、铁磁体、拟正则映射</summary>

**[二维正方格 O(3) 模型 · 精确低温质量渐近](https://github.com/SRestia/o3-lattice-mass)**　[论文](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [核验](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665905)

指数质量衡量相隔很远的自旋之间的相关性衰减得有多快。1990 年，Hasenfratz、Maggiore 和 Niedermayer 预言了质量公式中的常数。我们在原格点模型上推导出低温下轴向指数质量的完整首项，确定了前因子，相对误差趋于零。证明引用了 OpenAI 的 O3、Pole 和 Sharp 三份未经同行评审的预印本。

**[蜂窝格自避游走 · 全部长度的 3/4 指数](https://github.com/SRestia/honeycomb-endpoint)**　[论文](https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf) · [核验](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25332946)

从蜂窝格上所有起点固定、走 n 步且不重复经过顶点的路径中等概率选一条，起点和终点的典型距离随 n 的 **3/4 次幂**增长（指数意义下）。此前的证明允许排除密度为零的一组长度，其中可能有无穷多个例外。我们把结论推广到全部长度，并得到各阶正矩的指数。证明依赖 OpenAI 未经同行评审的 Uniform 预印本定理 1.1。

**[三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）](https://github.com/SRestia/bose-condensation-singular-potentials)**　[论文](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf) · [核验](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665909)

足够稀薄的玻色气体在绝对零度时，是否总有固定比例的粒子处在同一个量子态里？OpenAI 此前对硬球和有界势给出了肯定回答。我们沿用他们的方法，把结论推广到全部非负、径向、有限程的相互作用，包括不可积的奇异势和带尾巴的硬核，回答了开放量子问题集现行的 B13。证明给出凝聚比例的正下界，没有证明该比例收敛。所依方法来自两份未经同行评审的预印本，用到的各步都在文中重新证明。

**[三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项](https://github.com/SRestia/heisenberg-dyson-t4)**　[论文](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf) · [核验](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665908)

低温下，三维铁磁体的磁化偏离饱和值，首项是 Bloch 的 T^{3/2} 律，由互不相干的自旋波给出。1956 年 Dyson 预言，自旋波之间的相互作用最早在 **T⁴** 阶才影响磁化，并算出了系数。我们对简单立方晶格、每个固定自旋证明了这一项：扣除完整的晶格自由磁振子密度后，余下部分除以 T⁴ 的极限正是 Dyson 系数，余项为 o(T⁴)。证明的正文引用 OpenAI 两份未经同行评审的预印本（P、O），附录另给出不依赖 P 定理的钉扎输入证明。

**[三维拟正则映射 · 锐高阶可积指数](https://github.com/SRestia/quasiregular-sharp-integrability-3d)**　[论文](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf) · [核验](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665910)

若一个三维映射的外伸缩不超过 K，它的导数能有多高的可积性？我们证明对每个 **p < 3K/(K−1)** 都成立，这个上界不能再改进，也不要求映射是单射。二维情形由 Astala 在 1994 年证明，这里解决的是三维、从自然指数 3 出发的外伸缩猜想。Gehring 1973 年用最大伸缩表述的版本不在范围内。

以上五份稿件各自发布前的独立检索均未发现更早的同范围证明。查新范围和外部依赖见各自的核验记录。

</details>

### Layer 5

**[正四面体的最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)**　只许平移，不准旋转，正四面体最多能填满多少空间？答案是 **18/49**。这个上界对不成格、没有周期的摆法也成立。读者可以用整数运算复查[计算证书](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md)。

<details>
<summary><strong>第五层 · 5 道</strong>　屈曲、Ising 模型两题、平移堆积、夹持板</summary>

**Pólya–Szegő 屈曲猜想**　[论文与计算证书](https://github.com/SRestia/polya-szego-buckling) · [Zenodo](https://doi.org/10.5281/zenodo.25223647)

等体积下，球使第一夹持屈曲载荷最小。证明覆盖 n ≥ 2，并给出等号条件。n ≥ 48 的结论由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19973) 先完成，本项目记为独立重新发现。

**传递图上的 Ising 模型**　[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) · [Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive)

在连通点传递图上，我们证明了弛豫时间为 O(n)、混合时间为 O(n log n) 和磁化率有界三者等价。第一篇的主要贡献是逆向推导。第二篇用到第一篇的结果，证明在有限点传递图上，零场铁磁 Ising 模型的热浴动力学若快速混合，便会在短时间窗口内从远离平衡过渡到接近平衡，即出现 cutoff。

**[四面体与立方八面体的最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)**　[论文](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/paper/translative-tetrahedron-packing.pdf) · [核验](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25513164)

只许平移、不许转动时，四面体最多能填满空间的 **18/49**，立方八面体最多 **45/49**，摆法不必成格，也不必有周期。这是宗传明 2012 年提出的猜想。我们找到一个含 420 个有理系数的显式函数，使线性规划上界恰好取等，两项符号条件由整数精确运算验证，任何人都可以重跑。

**[Rayleigh 夹持板猜想 · 全维比较与等号条件](https://github.com/SRestia/rayleigh-clamped-plate)**　[论文](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf) · [核验](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25223605)

在体积固定时，球使夹持板的第一特征值最小。我们给出了所有维数 n ≥ 2 的统一证明，并刻画取等情形。n ≥ 6 的结果由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19965) 先完成，本项目记为独立重新发现。

</details>

### Layer 3 / Layer 4

**[22 阶正交拉丁方](https://github.com/SRestia/maximal-mols-22)**　能否找到一对正交拉丁方，让任何第三个拉丁方都无法同时与它们正交？我们给出了具体的一对。读者可以用公开的计算证书核查，所有可能的第三个拉丁方是否都已排除。

<details>
<summary><strong>第四层 5 道 · 第三层 6 道</strong>　题名、原评分与独立库</summary>

这 11 道保留 [v1 分档](problems/claude-round10/solved-table.md#三难度尺子)。题名链接到各自的独立库。

| 问题 | 旧分 | 分档 |
|:---|---:|:---|
| [Ball 弧界表 · 最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11) | 76 | 4-high |
| [Kourovka 17.78 · 群簇](https://github.com/SRestia/kourovka-17-78) | 72 | 4-medium |
| [Kourovka 11.63 · 单关系群](https://github.com/SRestia/kourovka-11-63) | 66 | 4-low |
| [Kourovka 9.71 · 双传递群](https://github.com/SRestia/kourovka-9-71) | 66 | 4-low |
| [22 阶极大正交拉丁方对](https://github.com/SRestia/maximal-mols-22) | 64 | 4-low |
| [孙智伟 4.8(i) · 错排积和](https://github.com/SRestia/sun-permanent-4-8-i) | 60 | 3-high |
| [Chen–Lin 6.2 · 路径翻转阈值](https://github.com/SRestia/chen-lin-flip-threshold) | 58 | 3-high |
| [Kourovka 8.23 · 二面体群](https://github.com/SRestia/kourovka-8-23) | 58 | 3-high |
| [Kourovka 18.105 · 形式幂级数环](https://github.com/SRestia/kourovka-18-105) | 55 | 3-high |
| [孙智伟 5.1(ii)(iii) · Jacobi 行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1) | 55 | 3-high |
| [Elizalde 6.2 · Dyck 路径](https://github.com/SRestia/elizalde-conjecture-6-2) | 52 | 3-medium |

本库也保留 [Kourovka 17.78](problems/claude-round10/kourovka-17-78/proof.md)、[22 阶拉丁方](problems/claude-round10/mols22-maxpair/proof.md)和 [Elizalde 猜想](problems/arxiv-2002.12874/)的早期证明。

[第四层的 5 道题](docs/results.md#第四层)包括把十一阶射影平面中 9-弧的最大点数确定为 **89**，以及构造一对 **22 阶**正交拉丁方并证明无法再加入第三个。[第三层的 6 道题](docs/results.md#第三层)涉及组合计数、群论、环论与数论。其中 Chen–Lin 6.2 的原作者已先得到答案和 Lean 证明，我们独立得到了同一结果。

</details>

## 研究方法的演变

早期，我们让几道题各自推进。后来，大家花几小时一起攻一条引理。到了第六层，我们又让多道题同时起步。

| 研究框架 | 当时最重要的决定 | 收录 |
|:---|:---|---:|
| **[v1](docs/ai-for-math-pipeline.png)**　12 月 2–6 日 | 多题并行，推导和核验分开做 | 11 道 |
| **[v2](docs/ai-for-math-pipeline-v2.md)**　12 月 7–17 日 | 选定一道题，把几条思路集中到关键引理 | 5 道 |
| **[v3](docs/v3-anti-layer6.md)**　12 月 18 日起 | 多题各试一小时，再按实际进展决定主攻哪道 | 5 道 |

### 为什么更新框架

**Layer 3–4 · 找到一个构造后，怎么知道没有遗漏？**　早期不少题只要找到一个构造或排除最后一种可能，就能完整回答。我们让几道题同时推进，每道题再交给另一方核查。做 22 阶正交拉丁方时，三套程序都找到了 3,196 条公共横截线。为了确认清单完整，我们专门搜索清单以外的横截线，把搜索拆成 968 个分支，逐一核对[完备性证书](problems/claude-round10/mols22-maxpair/complete/report.md)。

**Layer 5 · 为什么改成一次主攻一道？**　现成办法往往只够证明一个方向。另一个方向要连续推导几个小时，才看得出思路是否有效。把时间分散给好几道题，很容易每道都推进了一点，最后一道也没答完。

于是 v2 先从结论往回找，挑出缺口最清楚的一道。[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) 中，我们集中研究能否从快速混合推出磁化率有界。这一步用了几个小时，两天后又用在了 [cutoff 猜想](https://github.com/SRestia/peres-cutoff-ising-transitive) 上。

**Layer 6 · 为什么又让多道题同时起步？**　读完题面和文献，有时能列出一条漂亮的引理，真正去证才发现它和原题一样难。只要选题理由还成立就一直做下去，其他题可能要等很久。

我们在[哥德巴赫猜想](https://github.com/SRestia/goldbach-attempt-2026-12)上花了约 30 小时，几条路线最后都卡在同一个估计上。反过来，初筛时看不出突破口的 [Rayleigh 夹持板问题](https://github.com/SRestia/rayleigh-clamped-plate)，借用屈曲问题中的构造后，约半小时就有了全维比较初稿，因 Dai–Sun–Zhang 提交在先，记为独立重新发现。

所以 **v3 把第一小时也用来选题**。多道题同时试，独立评阅人检查每份推导跨过了哪个障碍。哪怕还没有完整答案，只要关键一步有了实质进展，就值得用 v2 的办法继续深挖。

这里按当时的难度分档回顾。研究框架决定怎样做题，下面的评分标准决定怎样给原题分层，两者分别编号。

[历版流程图](docs/README.md)　·　[为什么换方法](GOAL.md#为什么换方法)　·　[高档题的试攻与复评](docs/v3-high.md)　·　[分期记录](docs/weekly/README.md)

## 难度尺子与进度刻度

### 为什么换评分标准

**同一道四面体题，GPT 给了 102 分，Claude 给了 86 分，Gemini 给了 83 分。** 旧题表起初只有 GPT 的分数，题目进了第六层。补齐三方评分后，按平均分 90 又回到第五层。[要证明的结论](docs/results.md#第五层)始终一样。

这会影响我们挑哪道题来做。比如只挑第六层的题试一小时，这道题前一次能入选，后一次就会被跳过。取平均能给出一个数，却解释不了最高和最低的估计为什么差了 **19 分**。

**从 12 月 30 日起，第五、六层改用[新标尺 v2](docs/scoring-v2.md)。** 我们请 GPT 和 Claude 各自把待评题和同一组名题按难易排序，再结合各自的估分。比如四色定理定在 90，有界素数间隔定在 97。再评四面体题时，GPT 给出 **89.2**，Claude 给出 **91.1**，两边都把它放在四色定理附近。

在同一批 202 道题上，GPT 和 Claude 的旧评分平均相差 **4.06 分**，换尺后缩到 **2.97 分**。两方评得更接近了，仍可能一起判断错。新旧分数不能相减来衡量进展。

### 收藏册里的十道重评题

圆点标分数，虚线分档。**空心圆**离分界线不超过 2 分，按圆点所在一侧归档。

<p>
<picture>
  <source media="(max-width: 700px)" srcset="docs/ratings-v2-mobile.svg">
  <img width="100%" src="docs/ratings-v2.svg" alt="第五、六层各 5 道。贴线的 7 道中，O(3) 靠近 114，蜂窝格和 B13 靠近 108，屈曲与 cutoff 靠近 94，夹持板与 LPW 靠近 88。">
</picture>
</p>

以 [O(3) 精确质量渐近](https://github.com/SRestia/o3-lattice-mass) 为例，收藏册取 **114.2**，刚过 114 线。同一道题在旧题库中[另有一张卡](docs/scoring-v2.md#同题多卡)，按新标准评为 **113.2**。两次只差 1 分，恰好落在两档。稿件此前已内部审阅，仍依赖三份未经同行评审的预印本。本次只重评难度，没有重新终审。

[十道题的分数和链接](docs/scoring-v2.md#收藏册怎样读)　·　[评分办法与局限](docs/scoring-v2.md#怎样复评)　·　[493 张评分卡](catalog/scores-v2.md)　·　[3,933 条新旧对照](catalog/)

### 难度和进度怎么分

**难度**评完整原题在解决前有多难。经典黎曼猜想定在 120，超过它的估计经双方直接比较后[另列](docs/scoring-v2.md#刻度与精度)。前人已经做了多少、我们还差几步、最后用了多久，都单独记录。第三、四层沿用旧评。

**进度**看原题的结论证到了哪里。只有附加条件下的结果，就把条件写清楚。尚未验收的候选、局部结果和撤回的推论都单列。21 道收藏中，6 道有完整 Lean 证明，2 道的 Lean 证明带显式前提，13 道未形式化。[查看进度标准](problems/claude-round10/solved-table.md#四进度刻度)

## 研究档案

**[未解决 · 强宇宙监督猜想](https://github.com/SRestia/strong-cosmic-censorship)**　这道题评为 117.7，属于 6-high。最接近原题的候选仍要对初值加条件。我们还不能从一般真空初值推出这些条件，所以暂时停在这里。独立库列出了前人的结果、GPT 与 Claude 各自的推进、撤回的引理和重启研究所需的新进展。

[全部档案](docs/archive.md)　·　[强宇宙监督](docs/archive.md#强宇宙监督猜想)　·　[部分结论](docs/archive.md#开放猜想上的部分结论)　·　[待外审的替代证明](docs/archive.md#待外审的替代证明)　·　[早期未评级题目](docs/archive.md#早期未评级题目)

## 最近的复盘

- **[框架到底优化了什么](docs/what-the-framework-optimizes.md)**　O(3) 和 Dyson 的初稿都没被评为完整候选。后来为什么进入终审？
- **[从开题到公开用了多久](docs/weekly/2026-12-08_12-30.md)**　五篇发布稿到首份候选的中位数是 35 分钟，到首次公开约 7 小时 26 分钟。另列中止和未发布的记录。
- **[第六层高档题怎样选，怎样试](docs/v3-high.md)**　为什么 12 月 26 日按旧标尺复评 52 道题，只有 28 道留在高档？怎样核对原题和开放性？
