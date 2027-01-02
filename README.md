# AI for Math Research

本项目旨在考察一名没有数学/物理背景的自由研究者与 GPT、Claude 等主流付费模型合作，能在数学/物理开放问题上取得怎样的进展。

**自12月31日起，该项目进入半暂停阶段**

Layer层级的收藏已经足够完善，也已充分验证我本人的ai使用能力，核心宗旨并非扫光所有可解问题。

~后续可能将持续烧掉一些不想浪费的token在 强宇宙监督 的解决中。~ 已经被Oai创飞了喵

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

[![图书馆里共同研究几何手稿的 GPT 与 Claude。点击查看 v3.3 双组进攻与接力。](docs/layer6-library.png)](docs/v3.3.md)

## 难度尺子与进度刻度

12 月 2 日，我们收录了第三层的 Dyck 路径问题。12 月 31 日，光滑真空裸奇点成为第六层第一道标为 **Pure** 的题，同一天又用它造出了极大切片和 CMC 叶状化两个猜想的反例。图中是这一路收录的全部 24 道题。

第三、四层保留最初的 **v1** 分数，第五、六层按 **v2** 评分，两版分数不能直接比较。虚线划分档位，空心圆表示 v2 分数距分界线不超过 2 分。

**Pure** 表示我们用**实质性的原创论证独立攻克了核心难点**，完整回答了原题

<p>
<picture>
  <source media="(max-width: 700px)" srcset="docs/ratings-3-6-mobile.svg">
  <img width="100%" src="docs/ratings-3-6.svg" alt="第三至第六层共 24 道，依次为 6、5、5、8 道。第六层的极大切片反例为 115.3 分，CMC 叶状化反例为 114.3 分，光滑真空裸奇点为 110.1 分，和第五层的 Ising cutoff、LPW 混合问题同标 Pure。">
</picture>
</p>

[为什么换评分标准？](#为什么换评分标准)　·　[难度和进度怎么分？](#难度和进度怎么分)　·　[查看全部 24 道题](problems/claude-round10/solved-table.md)

## 已完成的证明

截至 2026 年 12 月 31 日，共收录 **24 道**通过项目内部审阅的题目。第三、四层保留 v1 分数，第五、六层采用 v2。独立再发现计入总数，优先权、证明依赖和外部同行评审情况见[逐题核验](docs/results.md)。

**开放时长**从提出或注明的起点估算至本项目完成。展开「详情与用时」可查看证明思路和团队分工。用时按北京时间粗计，首稿指第一份候选证明，后续含审阅、补证和等待。

[用时与出处](docs/archive.md#用时与开放时长)　·　[发表与形式化记录](problems/claude-round10/solved-table.md)　·　[研究目标](GOAL.md)

<details>
<summary><strong>Layer 6　·　8 道</strong>　相对论、数学物理与分析等</summary>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/maximal-slicing-counterexample" title="渐近平坦真空极大切片 · 长期存在猜想的反例">极大切片长期存在猜想的反例</a></strong> <img src="docs/cards/pure.svg" width="50" height="19" alt="Pure"></td>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/cmc-foliation-counterexample" title="紧致真空宇宙的 CMC 叶状化猜想的光滑反例">紧致真空的 CMC 叶状化反例</a></strong> <img src="docs/cards/pure.svg" width="50" height="19" alt="Pure"></td>
</tr>
<tr>
<td valign="top">

<code>数学相对论</code> <code>极大切片</code> <code>115.3·6-high</code>

**开放约 45 年**<br>
给出光滑、渐近平坦的真空初值，使极大切片只能延续有限时间。

<a href="https://github.com/SRestia/maximal-slicing-counterexample/blob/main/paper/maximal-slicing-counterexample.pdf">论文</a> · <a href="https://github.com/SRestia/maximal-slicing-counterexample/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25822113">Zenodo</a>

<details>
<summary>详情与用时</summary>

**渐近平坦真空极大切片 · 长期存在猜想的反例**<br>
1981 年提出

Moncrief 和 Eardley 猜想，从渐近平坦的真空初值出发，即便形成奇点，平均曲率为零的切片也能延续到任意晚。我们用[真空裸奇点构造](https://github.com/SRestia/smooth-vacuum-naked-singularity)给出光滑初值，证明**这类切片只能延续有限时间**。两篇均未经同行评审。

**12 月 30–31 日**　·　两组先试攻 43 分钟和约 2 小时，次日 12:13 接续，约 30 分钟后公开。<br>
GPT-6.3 给出时间上界、条件归约并审稿。Claude Opus 5.6 提出扫掠论证、接好外端并整稿。

</details>

</td>
<td valign="top">

<code>数学相对论</code> <code>CMC 切片</code> <code>114.3·6-high</code>

**开放约 30 年**<br>
在构造的封闭真空宇宙中，CMC 切片的平均曲率取不遍全体实数。

<a href="https://github.com/SRestia/cmc-foliation-counterexample/blob/main/paper/cmc-foliation-counterexample.pdf">论文</a> · <a href="https://github.com/SRestia/cmc-foliation-counterexample/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25824022">Zenodo</a>

<details>
<summary>详情与用时</summary>

**紧致真空宇宙的 CMC 叶状化猜想的光滑反例**<br>
[Rendall 于 1996 年提出](https://arxiv.org/abs/gr-qc/9606049)，Andersson 后来也提出了这一猜想

封闭的真空宇宙能否分成一层层平均曲率处处相等的空间，让这个数取遍所有实数？我们把[极大切片反例](https://github.com/SRestia/maximal-slicing-counterexample)的初值接进封闭宇宙，保留奇点附近的几何，证明**平均曲率取不到足够大的收缩值**。同一论证还否定了 Rendall 猜想 2 的正 Yamabe 型情形，任何这样的分层都无法覆盖整个时空。证明依赖极大切片和[裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)两篇论文，三篇均未经同行评审。

**12 月 30–31 日**　·　两组先试攻约 36 分钟和约 2 小时，次日 14:14 接续，约一刻钟后公开。<br>
GPT-6.3 提议接续并证明将开放空间接成封闭宇宙的定理。Claude Opus 5.6 设计整体证明并整稿，GPT 审稿。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/o3-lattice-mass" title="二维正方格 O(3) 模型 · 精确低温质量渐近">二维 O(3) 模型的低温质量渐近</a></strong></td>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/smooth-vacuum-naked-singularity" title="光滑真空初值产生的裸奇点">光滑真空初值产生的裸奇点</a></strong> <img src="docs/cards/pure.svg" width="50" height="19" alt="Pure"></td>
</tr>
<tr>
<td valign="top">

<code>数学物理</code> <code>格点自旋</code> <code>114.2·6-high</code>

**开放约 36 年**<br>
从正方格上的自旋关联出发，证明低温指数质量的首项，确定精确前因子。

<a href="https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf">论文</a> · <a href="https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25665905">Zenodo</a>

<details>
<summary>详情与用时</summary>

**二维正方格 O(3) 模型 · 精确低温质量渐近**<br>
1990 年预测

指数质量衡量相隔很远的自旋之间的相关性衰减得有多快。1990 年，Hasenfratz、Maggiore 和 Niedermayer 预言了质量公式中的常数。我们在原格点模型上推导出低温下轴向指数质量的完整首项，确定了前因子，相对误差趋于零。证明引用了 OpenAI 的 O3、Pole 和 Sharp 三份未经同行评审的预印本。

**12 月 20 日首稿，21 日公开**　·　首稿 40 分钟 · 后续 8 个半小时<br>
GPT-6.3 主笔并两次重写，Claude Opus 5.5 三轮审阅。

</details>

</td>
<td valign="top">

<code>数学相对论</code> <code>真空方程</code> <code>110.1·6-medium</code>

**距列题约 1 年**<br>
从光滑、完备、渐近平坦的真空初值出发，得到未来零无穷不完备的例子。

<a href="https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/paper/smooth-vacuum-naked-singularity.pdf">论文</a> · <a href="https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25821021">Zenodo</a>

<details>
<summary>详情与用时</summary>

**光滑真空初值产生的裸奇点**<br>
按 2025 年综述计，首提时间待考

从光滑、完备、远处趋近平坦的真空初值出发，能否形成裸奇点？我们构造了一个**未来零无穷不完备**的例子。关键是让同一个真空解在趋近奇点的无穷多个尺度上都满足所需的估计。论文回答了[综述 §4.5 问题 (2)](https://doi.org/10.5802/crmeca.284) 的光滑情形，奇点是否普遍出现仍是另一个问题。

**12 月 31 日完成并公开**　·　开题到稀疏波束路线完整初稿约 14 小时半 · 审阅、修订和发布约 1 小时 40 分钟<br>
GPT-6.3 提出稀疏波束构造并起草前半部分和几何证明。Claude Opus 5.6 补全跨尺度估计、修订几何证明并整稿。两方均参与复核。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/honeycomb-endpoint" title="蜂窝格自避游走 · 全部长度的 3/4 指数">蜂窝格自避游走的 3/4 指数</a></strong></td>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/bose-condensation-singular-potentials" title="三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）">三维稀薄玻色气体的基态凝聚</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>概率论</code> <code>自避游走</code> <code>109.3·6-medium</code>

**距原预测约 44 年**<br>
证明典型端距按步数的 3/4 次幂增长，覆盖全部长度，且给出各阶正矩的指数。

<a href="https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf">论文</a> · <a href="https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25332946">Zenodo</a>

<details>
<summary>详情与用时</summary>

**蜂窝格自避游走 · 全部长度的 3/4 指数**<br>
1982 年提出，全长度缺口约 3 个月

从蜂窝格上所有起点固定、走 n 步且不重复经过顶点的路径中等概率选一条，起点和终点的典型距离随 n 的 **3/4 次幂**增长（指数意义下）。2026 年 9 月的证明允许排除密度为零的一组长度，其中可能有无穷多个例外。我们把结论推广到全部长度，并得到各阶正矩的指数。证明依赖 OpenAI 未经同行评审的 Uniform 预印本定理 1.1。

**12 月 13–14 日条件稿，17 日公开**　·　首稿用时未记 · 17 日审读、补证和发布约 12 小时<br>
GPT 写条件稿，Claude Opus 5.5 和 GPT-6.3 分别审读，补写了 10 处论证。

</details>

</td>
<td valign="top">

<code>数学物理</code> <code>玻色凝聚</code> <code>107.1·6-low</code>

**奇异势缺口约 3 个月**<br>
在固定密度下证明凝聚比例有正下界，涵盖不可积奇异势与带尾硬核。

<a href="https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf">论文</a> · <a href="https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25665909">Zenodo</a>

<details>
<summary>详情与用时</summary>

**三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）**<br>
从 2026 年 9 月的部分解算起

足够稀薄的玻色气体在绝对零度时，是否总有固定比例的粒子处在同一个量子态里？OpenAI 此前对硬球和有界势给出了肯定回答。我们沿用他们的方法，把结论推广到全部非负、径向、有限程的相互作用，包括不可积的奇异势和带尾巴的硬核，回答了开放量子问题集现行的 B13。证明给出凝聚比例的正下界，没有证明该比例收敛。所依方法来自两份未经同行评审的预印本，用到的各步都在文中重新证明。

**12 月 22 日首稿并公开**　·　首稿不到 10 分钟 · 后续近 5 小时<br>
Claude Opus 5.6 写出原证明，GPT-6.3 终审并修订。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/heisenberg-dyson-t4" title="三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项">量子铁磁体的 Dyson T⁴ 项</a></strong></td>
<td width="50%"><img src="docs/cards/layer-6.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/quasiregular-sharp-integrability-3d" title="三维拟正则映射 · 锐高阶可积指数">三维拟正则映射的锐可积指数</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>数学物理</code> <code>量子磁性</code> <code>105.5·6-low</code>

**开放约 70 年**<br>
在简单立方晶格上，证明自旋波相互作用对磁化的首个修正出现在 T⁴ 阶，并确定系数。

<a href="https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf">论文</a> · <a href="https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25665908">Zenodo</a>

<details>
<summary>详情与用时</summary>

**三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项**<br>
1956 年预测

低温下，三维铁磁体的磁化偏离饱和值，首项是 Bloch 的 T<sup>3/2</sup> 律，由互不相干的自旋波给出。1956 年 Dyson 预言，自旋波之间的相互作用最早在 **T⁴** 阶才影响磁化，并算出了系数。我们对简单立方晶格、每个固定自旋证明了这一项：扣除完整的晶格自由磁振子密度后，余下部分除以 T⁴ 的极限正是 Dyson 系数，余项为 o(T⁴)。证明的正文引用 OpenAI 两份未经同行评审的预印本（P、O），附录另给出不依赖 P 定理的钉扎输入证明。

**12 月 21 日首稿，22 日公开**　·　首稿 35 分钟 · 后续 14 个半小时<br>
GPT-6.3 主笔，GPT 和 Claude Opus 5.5 独立终审，GPT 据此修订。

</details>

</td>
<td valign="top">

<code>几何函数论</code> <code>拟正则映射</code> <code>103.8·6-low</code>

**距列题约 4 年**<br>
外伸缩不超过 K 时，导数对每个 p &lt; 3K/(K−1) 都局部 p 次可积。这个上界最优。

<a href="https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf">论文</a> · <a href="https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25665910">Zenodo</a>

<details>
<summary>详情与用时</summary>

**三维拟正则映射 · 锐高阶可积指数**<br>
按 2022 年文献计，首提时间待考

若一个三维映射的外伸缩不超过 K，它的导数能有多高的可积性？我们证明对每个 **p < 3K/(K−1)** 都成立，这个上界不能再改进，也不要求映射是单射。二维情形由 Astala 在 1994 年证明，这里解决的是[2022 年文献式 (1.6)](https://arxiv.org/abs/2210.14141) 所列的三维外伸缩猜想，从自然指数 3 出发。Gehring 1973 年用最大伸缩表述的版本不在范围内。

**12 月 22 日首稿并公开**　·　首稿不到 10 分钟 · 后续 6 个多小时<br>
Claude Opus 5.6 写出原证明，GPT-6.3 终审并修订。

</details>

</td>
</tr>
</table>

发布前的检索未发现更早的同范围证明。查新范围与外部依赖见[第六层核验记录](docs/results.md#第六层)。

</details>

<details>
<summary><strong>Layer 5　·　5 道</strong>　谱几何、概率论、离散几何</summary>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-5.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/polya-szego-buckling" title="Pólya–Szegő 屈曲猜想 · 全维比较与等号条件">Pólya–Szegő 屈曲猜想</a></strong> <code>独立再发现</code></td>
<td width="50%"><img src="docs/cards/layer-5.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/rayleigh-clamped-plate" title="Rayleigh 夹持板猜想 · 全维比较与等号条件">Rayleigh 夹持板猜想</a></strong> <code>独立再发现</code></td>
</tr>
<tr>
<td valign="top">

<code>谱几何</code> <code>屈曲特征值</code> <code>94.8·5-high</code>

**距原猜想约 75 年**<br>
等体积下，球使第一夹持屈曲载荷最小。证明覆盖所有维数 n ≥ 2，并给出等号条件。

<a href="https://github.com/SRestia/polya-szego-buckling/blob/main/paper.pdf">论文</a> · <a href="https://github.com/SRestia/polya-szego-buckling/blob/main/CHECKS.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25223647">Zenodo</a> · <a href="https://github.com/SRestia/polya-szego-buckling">计算证书</a>

<details>
<summary>详情与用时</summary>

**Pólya–Szegő 屈曲猜想 · 全维比较与等号条件**<br>
1951 年提出，最后的高维缺口不到 1 个月

等体积下，球使第一夹持屈曲载荷最小。证明覆盖 n ≥ 2，并给出等号条件。n ≥ 48 的结论由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19973) 先完成，本项目记为独立重新发现。

**12 月 13 日完成体积比较**　·　首稿近 3 小时 · 复核和修正约 4 小时<br>
GPT 主笔，Claude 指出符号错误并复核修正。14 日另补等号证明，未计入上述用时。

</details>

</td>
<td valign="top">

<code>谱几何</code> <code>夹持板特征值</code> <code>89.2·5-medium</code>

**距原猜想约 149 年**<br>
给出全维证明，确定等体积下球的第一夹持板特征值最小，并刻画取等情形。

<a href="https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf">论文</a> · <a href="https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25223605">Zenodo</a>

<details>
<summary>详情与用时</summary>

**Rayleigh 夹持板猜想 · 全维比较与等号条件**<br>
1877 年提出，四维及以上约 30 年

在体积固定时，球使夹持板的第一特征值最小。我们给出了所有维数 n ≥ 2 的统一证明，并刻画取等情形。n ≥ 6 的结果由 [Dai–Sun–Zhang](https://arxiv.org/abs/2612.19965) 先完成，本项目记为独立重新发现。

**12 月 14 日完成体积比较**　·　首稿半小时 · 复核约半小时<br>
GPT-6.3 写证明和证书，Claude Opus 5.5 两路复核。后补的等号证明另计。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-5.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/lpw-q4-ising-transitive" title="LPW 问题 4 · 传递图上 Ising 的弛豫与混合">LPW 问题 4 · Ising 混合</a></strong> <img src="docs/cards/pure.svg" width="50" height="19" alt="Pure"></td>
<td width="50%"><img src="docs/cards/layer-5.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/peres-cutoff-ising-transitive" title="Levin–Luczak–Peres 猜想 1 · Ising 的 cutoff">Ising 的 cutoff 猜想</a></strong> <img src="docs/cards/pure.svg" width="50" height="19" alt="Pure"></td>
</tr>
<tr>
<td valign="top">

<code>概率论</code> <code>混合时间</code> <code>87.7·5-low</code>

**开放约 9 年**<br>
对连通点传递图上的 Ising 模型，证明快速弛豫、快速混合与磁化率有界三者等价。

<a href="https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/paper/lpw-q4-ising.pdf">论文</a> · <a href="https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/verification/review.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25030288">Zenodo</a>

<details>
<summary>详情与用时</summary>

**LPW 问题 4 · 传递图上 Ising 的弛豫与混合**<br>
按 2017 年第 2 版计

在连通点传递图上，我们证明了弛豫时间为 O(n)、混合时间为 O(n log n) 和磁化率有界三者等价。我们引入随机钉扎链，从快速混合反推出磁化率有界，补上了等价关系中最难的逆向推论。12 月 11 日的修订去掉了初版对逆温度与度数乘积的额外限制。

**12 月 10 日初版**　·　首稿 9 小时 · 后续约 1 个半小时至验收<br>
Claude Fable 5.2 和 Opus 5.5 完成第一部分并整稿，GPT-6.2 攻下第二部分，Gemini 4 参与归约和审阅。

</details>

</td>
<td valign="top">

<code>概率论</code> <code>Ising 动力学</code> <code>92.1·5-medium</code>

**开放约 19 年**<br>
证明点传递图上的零场铁磁 Ising 热浴动力学只要混合足够快，就会出现 cutoff。

<a href="https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/paper/peres-cutoff-ising.pdf">论文</a> · <a href="https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25114386">Zenodo</a>

<details>
<summary>详情与用时</summary>

**Levin–Luczak–Peres 猜想 1 · Ising 的 cutoff**<br>
2007 年提出

在 LPW 的基础上，我们估计初始自旋的影响随时间衰减得有多快，进而证明了反向 Poincaré 不等式。由此得到，有限点传递图上的零场铁磁 Ising 热浴动力学只要混合得足够快，就会在很短的时间窗口内从远离平衡过渡到接近平衡，即出现 cutoff。

**12 月 12 日完成**　·　首稿 7 个多小时 · 后续约 7 小时至验收<br>
GPT-6.3 写主证明，GPT-6.2 补上顶点度数较大的情形，Claude Opus 5.5 和 Gemini 4 参与复核。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="1000"><img src="docs/cards/layer-5.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/translative-tetrahedron-packing" title="四面体与立方八面体的最密平移堆积">四面体与立方八面体的最密平移堆积</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>离散几何</code> <code>平移堆积</code> <code>90.2·5-medium</code>

**开放约 14 年**<br>
只许平移时，四面体最多能填满空间的 18/49，立方八面体最多能填满 45/49。两项上界都能达到。

<a href="https://github.com/SRestia/translative-tetrahedron-packing/blob/main/paper/translative-tetrahedron-packing.pdf">论文</a> · <a href="https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md">核验</a> · <a href="https://doi.org/10.5281/zenodo.25513164">Zenodo</a>

<details>
<summary>详情与用时</summary>

**四面体与立方八面体的最密平移堆积**<br>
2012 年提出

只许平移、不许转动时，四面体最多能填满空间的 **18/49**，立方八面体最多 **45/49**，摆法不必成格，也不必有周期。这是宗传明 2012 年提出的猜想。我们找到一个含 420 个有理系数的显式函数，使线性规划上界恰好取等，两项符号条件由整数精确运算验证，任何人都可以重跑。

**12 月 22 日首稿并公开**　·　首稿 50 分钟 · 后续 6 个半小时<br>
Claude Opus 5.6 找到证书并主笔，GPT-6.3 终审并重写验证程序，Claude 复算。

</details>

</td>
</tr>
</table>

[第五层核验记录](docs/results.md#第五层)

</details>

<details>
<summary><strong>Layer 4　·　5 道</strong>　有限几何、群论、组合设计</summary>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-4.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/ball-m9-pg2-11" title="Ball 弧界表 · 最大 9-弧">Ball 弧界表 · 最大 9-弧</a></strong></td>
<td width="50%"><img src="docs/cards/layer-4.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/kourovka-17-78" title="Kourovka 17.78 · 群簇">Kourovka 17.78 · 群簇</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>有限几何</code> <code>射影平面</code> <code>76·4-high</code>

**开放约 30 年**<br>
在十一阶射影平面中，每条直线至多选 9 个点时，全平面最多能选 89 个点。

<a href="https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/paper/ball-m9.pdf">论文</a> · <a href="https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/BUILD.md">核验</a> · <a href="https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/docs/proof.zh.md">中文证明</a>

<details>
<summary>详情与用时</summary>

**Ball 弧界表 · 最大 9-弧**<br>
1996 年列题

十一阶射影平面中，如果任一直线上至多有 9 个选中的点，最多能选多少点？已有构造能选出 89 点。我们排除了 90 点的可能，确定最大值为 **89**。

**12 月 6 日完成**　·　首稿 30–50 分钟 · 后续约 1 小时<br>
GPT 提出反证，Claude 补证，GPT 复核。

</details>

</td>
<td valign="top">

<code>群论</code> <code>群簇</code> <code>72·4-medium</code>

**开放约 16 年**<br>
对每个素数 p，构造一个有限生成的周期群，其生成的真群簇包含题目指定的群簇。

<a href="https://github.com/SRestia/kourovka-17-78/blob/6c29997b20cfccf98ac1de85e62aaa95fb2060a2/paper/macedonska-17-78.pdf">论文</a> · <a href="problems/claude-round10/kourovka-17-78/GPT回答_Kourovka-17.78_终审.md">核验</a> · <a href="problems/claude-round10/kourovka-17-78/proof.md">早期证明</a>

<details>
<summary>详情与用时</summary>

**Kourovka 17.78 · 群簇**<br>
2010 年提出

对每个素数 p，我们构造了一个有限生成的周期群。它没有自由子半群，生成的群簇是真簇，且包含题目指定的群簇 𝔄ₚ𝔄。

**12 月 5–6 日完成**　·　首稿 10 分钟 · 后续约 27 小时，含过夜<br>
Claude 主证，Gemini 补论证，GPT 终审。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-4.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/kourovka-11-63" title="Kourovka 11.63 · 单关系群">Kourovka 11.63 · 单关系群</a></strong></td>
<td width="50%"><img src="docs/cards/layer-4.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/kourovka-9-71" title="Kourovka 9.71 · 双传递群">Kourovka 9.71 · 双传递群</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>组合群论</code> <code>单关系群</code> <code>66·4-low</code>

**开放约 36 年**<br>
在带挠单关系群中，与挠元生成的子群只交于单位元的子群都是自由群。

<a href="https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf">论文</a> · <a href="https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/proof/Moldavanskii1163/Final.lean">Lean</a> · <a href="https://doi.org/10.5281/zenodo.24855517">Zenodo</a>

<details>
<summary>详情与用时</summary>

**Kourovka 11.63 · 单关系群**<br>
1990 年提出

在带挠单关系群中，如果一个子群与全体挠元生成的子群只交于单位元，那么这个子群一定是自由群。

**12 月 5 日完成**　·　首稿 15 分钟 · 后续约 1 小时 40 分钟<br>
Claude Fable 5.2 证明及 Lean，GPT 复核。

</details>

</td>
<td valign="top">

<code>群论</code> <code>置换群与表示</code> <code>66·4-low</code>

**开放约 42 年**<br>
构造可数无限双传递群，点稳定子局部可解，整个群的有限维表示却全都平凡。

<a href="https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf">论文</a> · <a href="https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/proof/Fomin971/Final.lean">Lean</a>

<details>
<summary>详情与用时</summary>

**Kourovka 9.71 · 双传递群**<br>
1984 年提出

我们构造了一个可数无限双传递群。它的点稳定子局部可解，但整个群在任意域上的有限维表示都只能是平凡表示。

**12 月 4 日完成**　·　首稿不到 20 分钟 · 后续约 40–60 分钟<br>
Claude Fable 5.2 构造及 Lean，GPT 审读。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="1000"><img src="docs/cards/layer-4.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/maximal-mols-22" title="22 阶极大正交拉丁方对">22 阶极大正交拉丁方对</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>组合设计</code> <code>正交拉丁方</code> <code>64·4-low</code>

**开放约 15 年**<br>
构造一对 22 阶正交拉丁方，并用计算证书证明，没有第三个拉丁方能与二者同时正交。

<a href="https://github.com/SRestia/maximal-mols-22/blob/543ca2a0f8036f30a63227554eaf0dfba552e115/paper/maximal-mols-22.pdf">论文</a> · <a href="problems/claude-round10/mols22-maxpair/complete/report.md">核验</a> · <a href="problems/claude-round10/mols22-maxpair/proof.md">证明</a>

<details>
<summary>详情与用时</summary>

**22 阶极大正交拉丁方对**<br>
2011 年提出

能否找到一对正交拉丁方，让任何第三个拉丁方都无法同时与它们正交？我们给出了 **22 阶**的具体例子，并用计算证书排除了所有可能的第三个拉丁方。

**12 月 6 日完成**　·　首稿 2–3 小时 · 后续 12–13 小时，含暂停<br>
Claude 主导计算和证明，GPT 参与并终审。

</details>

</td>
</tr>
</table>

[第四层核验记录](docs/results.md#第四层)　·　[v1 分档](problems/claude-round10/solved-table.md#三难度尺子)

</details>

<details>
<summary><strong>Layer 3　·　6 道</strong>　数论、组合数学、群论、环论</summary>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/sun-permanent-4-8-i" title="孙智伟 4.8(i) · 错排积和">孙智伟 4.8(i) · 错排积和</a></strong></td>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/sun-jacobi-determinant-5-1" title="孙智伟 5.1(ii)(iii) · Jacobi 行列式">孙智伟 5.1 · Jacobi 行列式</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>组合数论</code> <code>错排与同余</code> <code>60·3-high</code>

**开放约 4.4 年**<br>
确定无符号错排积和模奇素数的值，并给出带不动点权的多项式公式。

<a href="https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/paper/sun-4-8-i.pdf">论文</a> · <a href="https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/Sun48.lean">Lean</a>

<details>
<summary>详情与用时</summary>

**孙智伟 4.8(i) · 错排积和**<br>
2022 年提出

我们算出了每个奇素数 p 对应的无符号错排积和。它模 p 的值由 p 模 4 的余数决定。证明还给出了带不动点权的多项式公式。

**12 月 5 日完成**　·　首稿 10 分钟 · 后续约 2 小时<br>
Claude 写证明和 Lean，GPT 补移位论证并复核。

</details>

</td>
<td valign="top">

<code>数论</code> <code>Jacobi 符号</code> <code>55·3-high</code>

**开放约 2.6 年**<br>
证明截断 Jacobi 符号行列式的整除性与平方商结论，解答第 (ii)、(iii) 问。

<a href="https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/paper/sun-5-1.pdf">论文</a> · <a href="https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/Sun51.lean">Lean</a>

<details>
<summary>详情与用时</summary>

**孙智伟 5.1(ii)(iii) · Jacobi 行列式**<br>
2024 年提出

当 n ≡ 3 (mod 4) 时，φ(n)/2 整除截断 Jacobi 符号行列式。当 n ≡ 3 (mod 8) 时，商还是一个整数平方。这回答了猜想的第 (ii)、(iii) 问。

**12 月 5 日完成**　·　首稿 10 分钟 · 后续约 50 分钟<br>
GPT 提出分块思路并终审，Claude 写证明和 Lean。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/chen-lin-flip-threshold" title="Chen–Lin 6.2 · 路径翻转阈值">Chen–Lin 6.2 · 路径翻转</a></strong> <code>独立再发现</code></td>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/elizalde-conjecture-6-2" title="Elizalde 6.2 · Dyck 路径">Elizalde 6.2 · Dyck 路径</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>组合概率</code> <code>路径翻转</code> <code>58·3-high</code>

**提出后不到 3 个月**<br>
独立算出翻转阈值的精确下极限为 (1 − 4/π²)/2，并完成另一份 Lean 证明。

<a href="problems/research-portfolio/proof-examples.md">核验</a> · <a href="https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e">原作者公开稿</a>

<details>
<summary>详情与用时</summary>

**Chen–Lin 6.2 · 路径翻转阈值**<br>
2026 年提出，原作者在先

路径翻转阈值的精确下极限是 **(1 − 4/π²)/2**。原作者已先得到答案并完成 Lean 证明。我们独立得到同一结果，另写了一份 Lean 证明。

**12 月 3 日完成**　·　合计约 11 小时，跨夜（首稿未单独计时）<br>
GPT 主攻，含 Lean 证明。

</details>

</td>
<td valign="top">

<code>计数组合</code> <code>生成函数</code> <code>52·3-medium</code>

**开放约 6.8 年**<br>
证明路径对称度的生成函数满足五阶线性微分方程，且不是代数函数。

<a href="problems/arxiv-2002.12874/lean-check.md">核验</a> · <a href="problems/arxiv-2002.12874/ElizaldeSolution.lean">Lean</a> · <a href="problems/arxiv-2002.12874/">早期证明</a>

<details>
<summary>详情与用时</summary>

**Elizalde 6.2 · Dyck 路径**<br>
2020 年提出

Dyck 路径对称度的生成函数满足一个五阶线性微分方程，系数的次数至多为 27。我们还证明它在 ℚ(s,z) 上不是代数函数。

**12 月 2 日完成**　·　合计约 4 小时（首稿未单独计时）<br>
GPT 主攻，含 Lean 核验。

</details>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/kourovka-8-23" title="Kourovka 8.23 · 二面体群">Kourovka 8.23 · 二面体群</a></strong></td>
<td width="50%"><img src="docs/cards/layer-3.svg" width="20" height="20" alt=""> <strong><a href="https://github.com/SRestia/kourovka-18-105" title="Kourovka 18.105 · 形式幂级数环">Kourovka 18.105 · 幂级数环</a></strong></td>
</tr>
<tr>
<td valign="top">

<code>群论</code> <code>无限可解群</code> <code>58·3-high</code>

**开放约 44 年**<br>
两个群各自都没有子群能满射到 18 阶二面体群，它们的直积却有这样的子群。

<a href="https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/proof/KovacsFinal.lean">Lean</a> · <a href="https://doi.org/10.5281/zenodo.24828141">Zenodo</a>

<details>
<summary>详情与用时</summary>

**Kourovka 8.23 · 二面体群**<br>
1982 年提出

两个无限可解群各自都没有子群能满射到 18 阶二面体群，但它们的直积却有这样的子群。我们给出的两个群都只需两个生成元。

**12 月 4 日完成**　·　首稿 20 分钟 · 后续约 20 分钟<br>
GPT 构造及 Lean，Claude 复核。

</details>

</td>
<td valign="top">

<code>环论</code> <code>形式幂级数</code> <code>55·3-high</code>

**开放约 12 年**<br>
在可数变量形式幂级数环的零常数项理想 I 中，找到满足 U + I² = I 的真子理想 U。

<a href="https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md">中文证明</a> · <a href="https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/proof/WilsonFinal.lean">Lean</a> · <a href="https://doi.org/10.5281/zenodo.24828360">Zenodo</a>

<details>
<summary>详情与用时</summary>

**Kourovka 18.105 · 形式幂级数环**<br>
按辑号推算，约 2014 年列题

在素域上的可数变量全系数形式幂级数环中，令 I 为零常数项理想。我们证明，存在真子理想 U，使得 **U + I² = I**。

**12 月 4 日完成**　·　首稿十多分钟 · 后续约 1 小时<br>
GPT 证明及 Lean，Claude 独立复算。

</details>

</td>
</tr>
</table>

[第三层核验记录](docs/results.md#第三层)　·　[v1 分档](problems/claude-round10/solved-table.md#三难度尺子)

</details>

## 研究方法的演变

第五层的一条引理，常常要连续推几个小时。到了第六层，难的是判断这几个小时该花在哪道题上。

<p>
<picture>
  <source media="(max-width: 760px)" srcset="docs/methods-december-mobile.svg">
  <img width="100%" src="docs/methods-december.svg" alt="12 月 2–6 日，v1 多题并行、独立核查，收录 11 道。7–17 日，v2 集中攻一道题的关键引理，收录 5 道。18 日起，v3 多题各试一小时，独立评阅后再选主攻题，收录 8 道。">
</picture>
</p>

**[最新框架 v3.3 · 两家怎样一起攻一道题](docs/v3.3.md)**

GPT 和 Claude 各带一组，自主选路。**每轮前 15 分钟，两位负责人先拉高视角，审视全局。** 回到原题，想清楚眼前这一步即使做成了，离完整解答还差什么。再结合本组复盘和对方上轮定稿，决定继续、换路，还是集中一轮。

若任一方的路线很有希望解出原题，后 75 分钟两组就各自攻同一个关键缺口。否则各自选路，收卷后再对照推导。

<picture>
  <source media="(max-width: 760px)" srcset="docs/v3.3-mobile.svg">
  <img width="100%" src="docs/v3.3.svg" alt="v3.3 进攻轮。前 15 分钟审视全局、复盘互读。若任一方的路线很有希望解出原题，后 75 分钟两组独立攻同一缺口，否则各自选路。">
</picture>

[为什么更新框架？](#为什么更新框架)　·　[历版流程图](docs/README.md)　·　[分期记录](docs/weekly/README.md)

## 研究档案

以下三题均**未解**，不计入上面的 24 道。开放时长按各题注明的起点算至 2026 年。

<table>
<tr>
<td width="50%"><strong><a href="https://github.com/SRestia/yang-mills-attempt-2026-12">四维杨–米尔斯存在性与质量隙</a></strong></td>
<td width="50%"><strong><a href="https://github.com/SRestia/strong-cosmic-censorship">强宇宙监督猜想</a></strong></td>
</tr>
<tr>
<td valign="top">

`数学物理` `量子场论` `118.6·6-high`

**列为千禧年难题约 26 年**（2000 年起）<br>
我们尝试从有限盒中的能谱判断质量隙是否为正。盒子变大时，现有估计仍排除不了任意低能的激发。

[研究记录](https://github.com/SRestia/yang-mills-attempt-2026-12) · [最后一次尝试](https://github.com/SRestia/yang-mills-attempt-2026-12/blob/main/ym4d-ir-max-20261222/第二小时/总结.md)

</td>
<td valign="top">

`数学相对论` `真空演化` `117.7·6-high`

**所引表述约 9 年**（Dafermos–Luk，2017）<br>
候选论证只涉及接近 Kerr 解的一类特殊初值。对一般真空初值，所需的光束、蓝移和传播估计仍未得到。

[研究记录](https://github.com/SRestia/strong-cosmic-censorship) · [进展与撤回](docs/archive.md#强宇宙监督猜想)

</td>
</tr>
<tr><td colspan="2"><strong><a href="https://github.com/SRestia/goldbach-attempt-2026-12">二元哥德巴赫猜想</a></strong></td></tr>
<tr><td colspan="2">

`解析数论` `素数加法` `116·6-high（v1 旧分）`

**开放约 284 年**（1742 年起）<br>
每个大于 2 的偶数都能写成两个素数之和吗？约 30 小时的尝试后，沿 Huang–Li 路线得到的上界仍不足以突破奇偶障碍。

[研究记录](https://github.com/SRestia/goldbach-attempt-2026-12) · [全程讲解](https://github.com/SRestia/goldbach-attempt-2026-12/blob/main/全程讲解.md)

</td></tr>
</table>

[全部档案](docs/archive.md) · [部分结论](docs/archive.md#开放猜想上的部分结论) · [替代证明](docs/archive.md#待外审的替代证明) · [未评级题](docs/archive.md#早期未评级题目)

## 最近的复盘

**选题**　[52 道高档题，复评后为何只留 28 道？](docs/v3-high.md)

**审稿**　[O(3) 和 Dyson 怎样走到终审？](docs/what-the-framework-optimizes.md)

**用时**　[五篇论文，从开题到公开用了多久？](docs/weekly/2026-12-08_12-30.md#从开题到首次公开)

## 评分与研究方法详解

### 为什么换评分标准

[正四面体的平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)在我们的题表里换过一次层。最初只有 GPT 的 **102 分**，排在第六层。补上 Claude 的 86 分和 Gemini 的 83 分，平均约 **90 分**，又回到第五层。

如果只挑第六层的题，**能不能入选就取决于选题时收到了几份评分。**

12 月 30 日起，第五、六层改用[评分标尺 v2](docs/scoring-v2.md)。GPT 和 Claude 各自把待评题和同一组名题按难易排序，再用这些名题的固定分数校准估分。这一次，GPT 给了 89.2，Claude 给了 91.1，都把四面体题放在四色定理（90 分）附近。

<p>
<picture>
  <source media="(max-width: 760px)" srcset="docs/rating-gap-mobile.svg">
  <img width="100%" src="docs/rating-gap.svg" alt="同一批 202 道题，GPT 和 Claude 的平均绝对分差从旧标尺的 4.06 分降至新标尺的 2.97 分。">
</picture>
</p>

两方的判断更接近了，仍可能一起看错。新旧分数也不能直接相减来衡量研究进展。

<details>
<summary><strong>贴线的例子</strong>　O(3) 评了 114.2 还是 113.2？</summary>

[O(3) 精确质量渐近](https://github.com/SRestia/o3-lattice-mass)在收藏册和旧题库各有一条记录。两次按 v2 评分，恰好落在 114 分界线两侧。分层图采用收藏卡的 **114.2**，用空心圆标出贴线，另一次的 **113.2** 保留在[对照表](docs/scoring-v2.md#同题多卡)。

稿件经过项目内部审阅，仍依赖三份未经同行评审的预印本。这次只重评了难度，没有重新终审。

</details>

[收藏分数](docs/scoring-v2.md#收藏册怎样读) · [复评方法](docs/scoring-v2.md#怎样复评) · [496 张评分卡](catalog/scores-v2.md) · [题库](catalog/)

### 难度和进度怎么分

**难度**　评完整原题在解决前有多难。经典黎曼猜想定为 120 分。前人做了多少、我们还差几步、实际用了多久，都单独记录。[分档与参照题](docs/scoring-v2.md#刻度与精度)

**进度**　看原题的结论证到了哪里。候选稿、附加条件下的结果和撤回的推论分别记录。[进度标准](problems/claude-round10/solved-table.md#四进度刻度)

**形式化**　24 道收藏中，6 道有完整 Lean 证明，2 道带显式前提，16 道未形式化。[逐题核验](problems/claude-round10/solved-table.md)

[↑ 回到分层图](#难度尺子与进度刻度)　·　[回到证明收藏册](#已完成的证明)

### 为什么更新框架

研究框架决定怎么做题，评分标尺决定怎么分层。两者分别编号，下面的例子沿用开题时的分层。

<details>
<summary><strong>v1 · Layer 3–4</strong>　拉丁方怎样查漏？</summary>

第三、四层的题往往只差一个构造或一份排除证明，几道题可以并行做。每道题找到构造后，交给另一方专门找遗漏。

做 22 阶正交拉丁方时，三套程序列出了同样的 3,196 条公共横截线。它们也可能漏掉同一条。于是我们专门搜索清单以外的横截线，把搜索拆成 968 个分支，逐一检查排除证书。

[完备性证书](problems/claude-round10/mols22-maxpair/complete/report.md)　·　[v1 流程图](docs/ai-for-math-pipeline.png)

</details>

<details>
<summary><strong>v2 · Layer 5</strong>　　为何专攻一条引理？</summary>

现成办法往往只够证明一个方向。另一个方向要连续推导几个小时，才看得出思路是否有效。把时间平分给几道题，可能每道都只证了一半。

我们开始从结论倒推，先找出最难的一步。[LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) 里，这一步是从快速混合推出磁化率有界。集中做了几个小时才拿下的引理，两天后又用在了 [cutoff 猜想](https://github.com/SRestia/peres-cutoff-ising-transitive) 上。

[v2 的研究与审稿记录](docs/ai-for-math-pipeline-v2.md)

</details>

<details>
<summary><strong>v3 · Layer 6</strong>　　为何又同时试多题？</summary>

我们在[哥德巴赫猜想](https://github.com/SRestia/goldbach-attempt-2026-12)上花了约 30 小时，几条路线最后卡在同一个估计上。[Rayleigh 夹持板问题](https://github.com/SRestia/rayleigh-clamped-plate)初看没有突破口，借用屈曲问题里的构造后，约半小时就有了全维比较初稿。Dai–Sun–Zhang 提交在先，这项结果记为独立重新发现。

只读题面和文献，很难预判哪条路线能走通。于是我们把第一小时也用来选题。几道题各试一小时，再请没写稿的人指出哪一步有了实质进展。值得继续的题，再集中力量攻关键引理。

[v3 试攻规则](docs/v3-anti-layer6.md)　·　[高档题的试攻与复评](docs/v3-high.md)　·　[原始 v3 完整图](docs/v3-anti-layer6-full.svg)

</details>

<details>
<summary><strong>v3.3 · 集中攻一道题</strong>　　两组什么时候该看对方的稿子？</summary>

极大切片和 CMC 叶状化两道题都遇到了同一个困难。已有构造的初值不够光滑。我们先放下两道应用，集中研究能否从光滑真空初值构造裸奇点。

第四轮，Claude 的候选稿已经从初值构造写到原题的全局判据，留下一个已知的关键缺口。正因为这条路线有望走通，两组才在第五轮集中检查它。双方分别推导，直到都停笔才交换结果。GPT 找到了 Claude 组内漏掉的两个问题。此后我们暂停分轮探索，由 GPT 换用稀疏波束写出初稿，Claude 接写、修订，完整英文稿再交回 GPT 找错。

[每轮分工、集中条件与审稿经过](docs/v3.3.md)　·　[论文核验记录](https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/verification/README.md)

</details>

[完整沿革](GOAL.md#为什么换方法)　·　[回到研究框架](#研究方法的演变)　·　[↑ 回到页面顶部](#ai-for-math-research)
