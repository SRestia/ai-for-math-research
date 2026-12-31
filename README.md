# AI for Math Research

本项目旨在考察一名独立研究者与 GPT、Claude 等主流付费模型合作，能在数学开放问题上取得怎样的进展。

[难度评分](#难度尺子与进度刻度)　·　[证明收藏册](#已完成的证明)　·　[研究框架](#研究方法的演变)　·　[未解与撤回](#研究档案)　·　[研究复盘](#最近的复盘)　·　[题库](catalog/)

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

## 难度尺子与进度刻度

12 月 2 日，我们收录了第三层的 Dyck 路径问题。12 月 31 日，光滑真空裸奇点成为第六层第一道标为 **Pure** 的题。图中是这一路收录的全部 22 道题。

第三、四层保留最初的 **v1** 分数，第五、六层按 **v2** 评分，两版分数不能直接比较。虚线划分档位，空心圆表示 v2 分数距分界线不超过 2 分。

**Pure** 表示我们用实质性的原创论证独立攻克了核心难点，完整回答了原题，查新时未见同等范围的在先解答。

<p>
<picture>
  <source media="(max-width: 700px)" srcset="docs/ratings-3-6-mobile.svg">
  <img width="100%" src="docs/ratings-3-6.svg" alt="第三至第六层共 22 道，依次为 6、5、5、6 道。第六层的光滑真空裸奇点为 110.1 分，和第五层的 Ising cutoff、LPW 混合问题同标 Pure。">
</picture>
</p>

[为什么换评分标准？](#为什么换评分标准)　·　[难度和进度怎么分？](#难度和进度怎么分)　·　[查看全部 22 道题](problems/claude-round10/solved-table.md)

## 已完成的证明

截至 2026 年 12 月 31 日，**第三、六层各 6 道，第四、五层各 5 道**。每道题通过项目内部审阅后计一次，包含独立重新发现。外部同行评审、优先权和证明依赖逐题注明。

[逐题核验](docs/results.md)　·　[用时记录](docs/archive.md#用时与开放时长)　·　[发表与形式化记录](problems/claude-round10/solved-table.md)　·　[研究目标](GOAL.md)

用时按北京时间粗计。首稿指第一份候选证明，后续从交稿算到验收或首次公开，含审阅、补证和等待。早期只记了总用时的题，标为“合计”。

<details>
<summary><strong>Layer 6　·　6 道</strong>　O(3)、光滑真空裸奇点（Pure）、蜂窝格、玻色气体、铁磁体、拟正则映射</summary>

**[二维正方格 O(3) 模型 · 精确低温质量渐近](https://github.com/SRestia/o3-lattice-mass)**　[论文](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [核验](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665905)

**12 月 20 日首稿，21 日公开**　·　首稿 40 分钟 · 后续 8 个半小时<br>
GPT-6.3 主笔并两次重写，Claude Opus 5.5 三轮审阅。

指数质量衡量相隔很远的自旋之间的相关性衰减得有多快。1990 年，Hasenfratz、Maggiore 和 Niedermayer 预言了质量公式中的常数。我们在原格点模型上推导出低温下轴向指数质量的完整首项，确定了前因子，相对误差趋于零。证明引用了 OpenAI 的 O3、Pole 和 Sharp 三份未经同行评审的预印本。

**[光滑真空初值产生的裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)（Pure）**　[论文](https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/paper/smooth-vacuum-naked-singularity.pdf) · [核验](https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25821021)

**12 月 31 日完成并公开**　·　开题到稀疏波束路线完整初稿约 14 小时半 · 审阅、修订和发布约 1 小时 40 分钟<br>
GPT-6.3 提出稀疏波束构造并起草前半部分和几何证明。Claude Opus 5.6 补全跨尺度估计、修订几何证明并整稿。两方均参与复核。

从光滑、完备、远处趋近平坦的真空初值出发，能否形成裸奇点？我们构造了一个例子。关键是让同一个真空解在趋近奇点的无穷多个尺度上都满足所需的估计。论文回答了[综述 §4.5 问题 (2)](https://doi.org/10.5802/crmeca.284) 的光滑情形，奇点是否普遍出现仍是另一个问题。

**[蜂窝格自避游走 · 全部长度的 3/4 指数](https://github.com/SRestia/honeycomb-endpoint)**　[论文](https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf) · [核验](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25332946)

**12 月 13–14 日条件稿，17 日公开**　·　首稿用时未记 · 17 日审读、补证和发布约 12 小时<br>
GPT 写条件稿，Claude Opus 5.5 和 GPT-6.3 分别审读，补写了 10 处论证。

从蜂窝格上所有起点固定、走 n 步且不重复经过顶点的路径中等概率选一条，起点和终点的典型距离随 n 的 **3/4 次幂**增长（指数意义下）。此前的证明允许排除密度为零的一组长度，其中可能有无穷多个例外。我们把结论推广到全部长度，并得到各阶正矩的指数。证明依赖 OpenAI 未经同行评审的 Uniform 预印本定理 1.1。

**[三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）](https://github.com/SRestia/bose-condensation-singular-potentials)**　[论文](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf) · [核验](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665909)

**12 月 22 日首稿并公开**　·　首稿不到 10 分钟 · 后续近 5 小时<br>
Claude Opus 5.6 写出原证明，GPT-6.3 终审并修订。

足够稀薄的玻色气体在绝对零度时，是否总有固定比例的粒子处在同一个量子态里？OpenAI 此前对硬球和有界势给出了肯定回答。我们沿用他们的方法，把结论推广到全部非负、径向、有限程的相互作用，包括不可积的奇异势和带尾巴的硬核，回答了开放量子问题集现行的 B13。证明给出凝聚比例的正下界，没有证明该比例收敛。所依方法来自两份未经同行评审的预印本，用到的各步都在文中重新证明。

**[三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项](https://github.com/SRestia/heisenberg-dyson-t4)**　[论文](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf) · [核验](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665908)

**12 月 21 日首稿，22 日公开**　·　首稿 35 分钟 · 后续 14 个半小时<br>
GPT-6.3 主笔，GPT 和 Claude Opus 5.5 独立终审，GPT 据此修订。

低温下，三维铁磁体的磁化偏离饱和值，首项是 Bloch 的 T^{3/2} 律，由互不相干的自旋波给出。1956 年 Dyson 预言，自旋波之间的相互作用最早在 **T⁴** 阶才影响磁化，并算出了系数。我们对简单立方晶格、每个固定自旋证明了这一项：扣除完整的晶格自由磁振子密度后，余下部分除以 T⁴ 的极限正是 Dyson 系数，余项为 o(T⁴)。证明的正文引用 OpenAI 两份未经同行评审的预印本（P、O），附录另给出不依赖 P 定理的钉扎输入证明。

**[三维拟正则映射 · 锐高阶可积指数](https://github.com/SRestia/quasiregular-sharp-integrability-3d)**　[论文](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf) · [核验](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25665910)

**12 月 22 日首稿并公开**　·　首稿不到 10 分钟 · 后续 6 个多小时<br>
Claude Opus 5.6 写出原证明，GPT-6.3 终审并修订。

若一个三维映射的外伸缩不超过 K，它的导数能有多高的可积性？我们证明对每个 **p < 3K/(K−1)** 都成立，这个上界不能再改进，也不要求映射是单射。二维情形由 Astala 在 1994 年证明，这里解决的是三维、从自然指数 3 出发的外伸缩猜想。Gehring 1973 年用最大伸缩表述的版本不在范围内。

以上六份稿件各自发布前的独立检索均未发现更早的同范围证明。查新范围和外部依赖见各自的核验记录。

</details>

<details>
<summary><strong>Layer 5　·　5 道</strong>　屈曲、Ising 模型两题、平移堆积、夹持板</summary>

**Pólya–Szegő 屈曲猜想**　[论文与计算证书](https://github.com/SRestia/polya-szego-buckling) · [Zenodo](https://doi.org/10.5281/zenodo.25223647)

**12 月 13 日完成体积比较**　·　首稿近 3 小时 · 复核和修正约 4 小时<br>
GPT 主笔，Claude 指出符号错误并复核修正。14 日另补等号证明，未计入上述用时。

等体积下，球使第一夹持屈曲载荷最小。证明覆盖 n ≥ 2，并给出等号条件。n ≥ 48 的结论由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19973) 先完成，本项目记为独立重新发现。

**[LPW 问题 4 · 传递图上 Ising 的弛豫与混合](https://github.com/SRestia/lpw-q4-ising-transitive)（Pure）**

**12 月 10 日初版**　·　首稿 9 小时 · 后续约 1 个半小时至验收<br>
Claude Fable 5.2 和 Opus 5.5 完成第一部分并整稿，GPT-6.2 攻下第二部分，Gemini 4 参与归约和审阅。

在连通点传递图上，我们证明了弛豫时间为 O(n)、混合时间为 O(n log n) 和磁化率有界三者等价。我们引入随机钉扎链，从快速混合反推出磁化率有界，补上了等价关系中最难的逆向推论。12 月 11 日的修订去掉了初版对逆温度与度数乘积的额外限制。

**[Levin–Luczak–Peres 猜想 1 · Ising 的 cutoff](https://github.com/SRestia/peres-cutoff-ising-transitive)（Pure）**

**12 月 12 日完成**　·　首稿 7 个多小时 · 后续约 7 小时至验收<br>
GPT-6.3 写主证明，GPT-6.2 补上顶点度数较大的情形，Claude Opus 5.5 和 Gemini 4 参与复核。

在 LPW 的基础上，我们估计初始自旋的影响随时间衰减得有多快，进而证明了反向 Poincaré 不等式。由此得到，有限点传递图上的零场铁磁 Ising 热浴动力学只要混合得足够快，就会在很短的时间窗口内从远离平衡过渡到接近平衡，即出现 cutoff。

**[四面体与立方八面体的最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)**　[论文](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/paper/translative-tetrahedron-packing.pdf) · [核验](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25513164)

**12 月 22 日首稿并公开**　·　首稿 50 分钟 · 后续 6 个半小时<br>
Claude Opus 5.6 找到证书并主笔，GPT-6.3 终审并重写验证程序，Claude 复算。

只许平移、不许转动时，四面体最多能填满空间的 **18/49**，立方八面体最多 **45/49**，摆法不必成格，也不必有周期。这是宗传明 2012 年提出的猜想。我们找到一个含 420 个有理系数的显式函数，使线性规划上界恰好取等，两项符号条件由整数精确运算验证，任何人都可以重跑。

**[Rayleigh 夹持板猜想 · 全维比较与等号条件](https://github.com/SRestia/rayleigh-clamped-plate)**　[论文](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf) · [核验](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25223605)

**12 月 14 日完成体积比较**　·　首稿半小时 · 复核约半小时<br>
GPT-6.3 写证明和证书，Claude Opus 5.5 两路复核。后补的等号证明另计。

在体积固定时，球使夹持板的第一特征值最小。我们给出了所有维数 n ≥ 2 的统一证明，并刻画取等情形。n ≥ 6 的结果由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19965) 先完成，本项目记为独立重新发现。

</details>

<details>
<summary><strong>Layer 4　·　5 道</strong>　有限几何、群论、正交拉丁方</summary>

**[22 阶正交拉丁方](https://github.com/SRestia/maximal-mols-22)**　能否找到一对正交拉丁方，让任何第三个拉丁方都无法同时与它们正交？我们给出了具体的一对。计算证书记录了我们如何排除所有可能的第三个拉丁方。

另一道题确定了十一阶射影平面中 9-弧的最大点数为 **89**。

| 问题与 v1 评级 | 完成日 | 首稿 | 首稿后至验收 | 模型分工 |
|:---|:---|:---|:---|:---|
| [Ball 弧界表 · 最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11)<br>76 · 4-high | 12/06 | 30–50 分 | 约 1 小时 | GPT 提出反证，Claude 补证，GPT 复核 |
| [Kourovka 17.78 · 群簇](https://github.com/SRestia/kourovka-17-78)<br>72 · 4-medium | 12/05–06 | 10 分 | 约 27 小时，含过夜 | Claude 主证，Gemini 补论证，GPT 终审 |
| [Kourovka 11.63 · 单关系群](https://github.com/SRestia/kourovka-11-63)<br>66 · 4-low | 12/05 | 15 分 | 约 1 小时 40 分 | Claude Fable 5.2 证明及 Lean，GPT 复核 |
| [Kourovka 9.71 · 双传递群](https://github.com/SRestia/kourovka-9-71)<br>66 · 4-low | 12/04 | 不到 20 分 | 约 40–60 分 | Claude Fable 5.2 构造及 Lean，GPT 审读 |
| [22 阶极大正交拉丁方对](https://github.com/SRestia/maximal-mols-22)<br>64 · 4-low | 12/06 | 2–3 小时 | 12–13 小时，含暂停 | Claude 主导计算和证明，GPT 参与并终审 |

[第四层核验记录](docs/results.md#第四层)　·　[早期证明稿](problems/claude-round10/kourovka-17-78/proof.md)（Kourovka 17.78）　·　[22 阶拉丁方证明](problems/claude-round10/mols22-maxpair/proof.md)　·　[v1 分档](problems/claude-round10/solved-table.md#三难度尺子)

</details>

<details>
<summary><strong>Layer 3　·　6 道</strong>　计数组合、群论、环论、数论</summary>

**Chen–Lin 6.2**　原作者已先得到答案和 Lean 证明。我们独立得到了同一结果。

| 问题与 v1 评级 | 完成日 | 首稿 | 首稿后至验收 | 模型分工 |
|:---|:---|:---|:---|:---|
| [孙智伟 4.8(i) · 错排积和](https://github.com/SRestia/sun-permanent-4-8-i)<br>60 · 3-high | 12/05 | 10 分 | 约 2 小时 | Claude 写证明和 Lean，GPT 补移位论证并复核 |
| [Chen–Lin 6.2 · 路径翻转阈值](https://github.com/SRestia/chen-lin-flip-threshold)<br>58 · 3-high | 12/03 | 未分记 | 合计约 11 小时，跨夜 | GPT 主攻，含 Lean 证明 |
| [Kourovka 8.23 · 二面体群](https://github.com/SRestia/kourovka-8-23)<br>58 · 3-high | 12/04 | 20 分 | 约 20 分 | GPT 构造及 Lean，Claude 复核 |
| [Kourovka 18.105 · 形式幂级数环](https://github.com/SRestia/kourovka-18-105)<br>55 · 3-high | 12/04 | 十多分钟 | 约 1 小时 | GPT 证明及 Lean，Claude 独立复算 |
| [孙智伟 5.1(ii)(iii) · Jacobi 行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1)<br>55 · 3-high | 12/05 | 10 分 | 约 50 分 | GPT 提出分块思路并终审，Claude 写证明和 Lean |
| [Elizalde 6.2 · Dyck 路径](https://github.com/SRestia/elizalde-conjecture-6-2)<br>52 · 3-medium | 12/02 | 未分记 | 合计约 4 小时 | GPT 主攻，含 Lean 核验 |

[第三层核验记录](docs/results.md#第三层)　·　[Elizalde 猜想早期证明](problems/arxiv-2002.12874/)　·　[v1 分档](problems/claude-round10/solved-table.md#三难度尺子)

</details>

## 研究方法的演变

早期，我们让几道题各自推进。后来，大家花几小时一起攻一条引理。到了第六层，我们又让多道题同时起步。

| 研究框架 | 当时最重要的决定 | 期间收录 |
|:---|:---|---:|
| **[v1](docs/ai-for-math-pipeline.png)**　12 月 2–6 日 | 多题并行，推导和核验分开做 | 11 道 |
| **[v2](docs/ai-for-math-pipeline-v2.md)**　12 月 7–17 日 | 选定一道题，把几条思路集中到关键引理 | 5 道 |
| **[v3](docs/v3-anti-layer6.md)**　12 月 18 日起 | 多题各试一小时，再按实际进展决定主攻哪道 | 6 道 |

[为什么更新框架？](#为什么更新框架)　·　[历版流程图](docs/README.md)　·　[分期记录](docs/weekly/README.md)

## 研究档案

**[未解决 · 强宇宙监督猜想](https://github.com/SRestia/strong-cosmic-censorship)**　这道题评为 117.7，属于 6-high。最接近原题的候选仍要对初值加条件。我们还不能从一般真空初值推出这些条件，所以暂时停在这里。独立库列出了前人的结果、GPT 与 Claude 各自的推进、撤回的引理和重启研究所需的新进展。

[全部档案](docs/archive.md)　·　[强宇宙监督](docs/archive.md#强宇宙监督猜想)　·　[部分结论](docs/archive.md#开放猜想上的部分结论)　·　[待外审的替代证明](docs/archive.md#待外审的替代证明)　·　[早期未评级题目](docs/archive.md#早期未评级题目)

## 最近的复盘

- **[框架到底优化了什么](docs/what-the-framework-optimizes.md)**　O(3) 和 Dyson 的初稿都没被评为完整候选。后来为什么进入终审？
- **[从开题到公开用了多久](docs/weekly/2026-12-08_12-30.md)**　五篇发布稿到首份候选的中位数是 35 分钟，到首次公开约 7 小时 26 分钟。另列中止和未发布的记录。
- **[第六层高档题怎样选，怎样试](docs/v3-high.md)**　为什么 12 月 26 日按旧标尺复评 52 道题，只有 28 道留在高档？怎样核对原题和开放性？

---

## 评分与研究方法详解

### 为什么换评分标准

只许平移，不许旋转，正四面体最多能填满多少空间？[这道题](docs/results.md#第五层)在我们的题表里换过一次层。

**GPT 给了 102 分，Claude 给了 86 分，Gemini 给了 83 分。** 起初只有 GPT 的评分，题目进了第六层。后来三方取平均，约 90 分，又归到第五层。

这会影响我们挑哪道题来做。比如只挑第六层的题试一小时，这道题前一次能入选，后一次就会被跳过。取平均能给出一个数，却解释不了最高和最低的估计为什么差了 **19 分**。

**从 12 月 30 日起，第五、六层改用[新标尺 v2](docs/scoring-v2.md)。** 我们请 GPT 和 Claude 各自把待评题和同一组名题按难易排序，再结合各自的估分。比如四色定理定在 90，有界素数间隔定在 97。再评四面体题时，GPT 给出 **89.2**，Claude 给出 **91.1**，两边都把它放在四色定理附近。

在同一批 202 道题上，GPT 和 Claude 的旧评分平均相差 **4.06 分**，换尺后缩到 **2.97 分**。两方评得更接近了，仍可能一起判断错。新旧分数不能相减来衡量进展。

以 [O(3) 精确质量渐近](https://github.com/SRestia/o3-lattice-mass) 为例，收藏册取 **114.2**，刚过 114 线。同一道题在旧题库中[另有一张卡](docs/scoring-v2.md#同题多卡)，按新标准评为 **113.2**。两次只差 1 分，恰好落在两档。稿件此前已内部审阅，仍依赖三份未经同行评审的预印本。本次只重评难度，没有重新终审。

[11 道 v2 收藏的分数和链接](docs/scoring-v2.md#收藏册怎样读)　·　[评分办法与局限](docs/scoring-v2.md#怎样复评)　·　[494 张评分卡](catalog/scores-v2.md)　·　[3,933 条新旧对照](catalog/)

[↑ 回到分层图](#难度尺子与进度刻度)

### 难度和进度怎么分

**难度**评完整原题在解决前有多难。经典黎曼猜想定在 120，超过它的估计经双方直接比较后[另列](docs/scoring-v2.md#刻度与精度)。前人已经做了多少、我们还差几步、最后用了多久，都单独记录。第三、四层沿用旧评。

**进度**看原题的结论证到了哪里。只有附加条件下的结果，就把条件写清楚。尚未验收的候选、局部结果和撤回的推论都单列。22 道收藏中，6 道有完整 Lean 证明，2 道的 Lean 证明带显式前提，14 道未形式化。[查看进度标准](problems/claude-round10/solved-table.md#四进度刻度)

[↑ 回到分层图](#难度尺子与进度刻度)　·　[回到证明收藏册](#已完成的证明)

### 为什么更新框架

**Layer 3–4 · 找到一个构造后，怎么知道没有遗漏？**　早期不少题只要找到一个构造或排除最后一种可能，就能完整回答。我们让几道题同时推进，每道题再交给另一方核查。做 22 阶正交拉丁方时，三套程序都找到了 3,196 条公共横截线。为了确认清单完整，我们专门搜索清单以外的横截线，把搜索拆成 968 个分支，逐一核对[完备性证书](problems/claude-round10/mols22-maxpair/complete/report.md)。

**Layer 5 · 为什么改成一次主攻一道？**　现成办法往往只够证明一个方向。另一个方向要连续推导几个小时，才看得出思路是否有效。把时间分散给好几道题，很容易每道都推进了一点，最后一道也没答完。

于是 v2 先从结论往回找，挑出缺口最清楚的一道。[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) 中，我们集中研究能否从快速混合推出磁化率有界。这一步用了几个小时，两天后又用在了 [cutoff 猜想](https://github.com/SRestia/peres-cutoff-ising-transitive) 上。

**Layer 6 · 为什么又让多道题同时起步？**　读完题面和文献，有时能列出一条漂亮的引理，真正去证才发现它和原题一样难。只要选题理由还成立就一直做下去，其他题可能要等很久。

我们在[哥德巴赫猜想](https://github.com/SRestia/goldbach-attempt-2026-12)上花了约 30 小时，几条路线最后都卡在同一个估计上。反过来，初筛时看不出突破口的 [Rayleigh 夹持板问题](https://github.com/SRestia/rayleigh-clamped-plate)，借用屈曲问题中的构造后，约半小时就有了全维比较初稿，因 Dai–Sun–Zhang 提交在先，记为独立重新发现。

所以 **v3 把第一小时也用来选题**。多道题同时试，独立评阅人检查每份推导跨过了哪个障碍。哪怕还没有完整答案，只要关键一步有了实质进展，就值得用 v2 的办法继续深挖。

这里按当时的难度分档回顾。研究框架决定怎样做题，评分标准决定怎样给原题分层，两者分别编号。

[历版流程图](docs/README.md)　·　[为什么换方法](GOAL.md#为什么换方法)　·　[高档题的试攻与复评](docs/v3-high.md)　·　[分期记录](docs/weekly/README.md)

---

[↑ 回到页面顶部](#ai-for-math-research)　·　[回到研究框架](#研究方法的演变)
