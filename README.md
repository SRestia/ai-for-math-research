# AI for Math Research

这里记录我们用 AI 研究公开数学问题的过程，收录原题出处、证明和可供复算的材料。

[收藏册](#已完成的证明) · [难度尺子](#难度尺子与进度刻度) · [研究目标](GOAL.md) · [方法沿革](#研究方法的演变) · [v3-anti-layer6](docs/v3-anti-layer6.md) · [周记录](docs/weekly/README.md)

## 关于这个项目

最初，我只是想试试能不能和 AI 一起解出 Left to Solve 题单上的一道题。后来做的题多了，我就把这份记录叫作「收藏册」。

按我们自己的难度分级，第五层还有不少值得做的题。留在这一层，收藏册大概会厚得更快。不过，做完几道以后，我越来越想试试那些几十年都没人解开的问题。哪怕只解出其中一道，也很值得。所以最近我们把主要精力放在了第六层。

## 研究方法的演变

### v1 · 第 3、4 层，怎样确认一道题真的做完了

2026 年 12 月 4–6 日 · [完整流程图](docs/ai-for-math-pipeline.png) · [第一周记录](docs/weekly/2026-12-02_12-07.md)

最早几天，我们在 [Boyer 4b](problems/research-portfolio/boyer.md) 上花了不少时间才发现，出资人的首页写着这道题在 10 月就已经解决。我们一直看的题面页还没改。从那以后，开工前先让两方各自去查，连维护者的公告和更新记录也一起看。

那时几道题同时做，每道题都把写证明和挑错分开。做 [22 阶极大正交拉丁方对](problems/claude-round10/mols22-maxpair/proof.md)时，三套程序列出了完全相同的 3,196 条公共横截线。要是三套程序都漏掉了同一条呢？我们把“清单外还有没有别的横截线”单独作为一道题，分成 968 个分支，逐一核验每个分支的证明。读者可以在仓库里找到[复算记录](problems/claude-round10/mols22-maxpair/complete/report.md)。

### v2 · 从第 5 层开始，怎样决定把人手用在哪一步

12 月 7–17 日 · [完整流程图](docs/ai-for-math-pipeline-v2.png) · [当时的做法与修订记录](docs/ai-for-math-pipeline-v2.md)

第一周结束时，我们已经知道怎么检查一份证明，最拿不准的却是手上的工作离完整答案还有多远。[Ball 弧界表](problems/claude-round10/README.md)上相邻的两格，我们都排除了一个可能的值。一格原来只剩两种可能，于是有了精确答案。另一格还剩两种可能，余下的计算远比预想的难。

到了第五层，我们开始沿着新发表的定理回头找老题，挑一道看得出具体缺口的集中做。先写清哪些引理合在一起足以回答原题，再挑最容易出错的一步，主动找反例。只有确认某一步绕不开、路线又经得起初步检验，才请多家模型同时攻它。第一道这样做出来的是 [LPW 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive)。两天后，这个结果又用在了 [Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive) 的证明里。

### v3-anti-layer6

12 月 18 日起 · 第 6 层 · [分工与交接](docs/v3-coordination.md) · [完整框架图（SVG）](docs/v3-anti-layer6-full.svg) · [高清 PNG](docs/v3-anti-layer6-full.png) · [现行方法与验收标准](docs/v3-anti-layer6.md)

v2 很依赖最初那次选题。我们花了约 30 小时研究[哥德巴赫猜想](https://github.com/SRestia/goldbach-attempt-2026-12)，几条路线最后都被同一个估计挡住。初筛时同样看不出办法的 [Rayleigh 夹持板问题](https://github.com/SRestia/rayleigh-clamped-plate)，借用前一道屈曲问题里摸索出来的方法，约半小时就有了全维比较的证明初稿。后来查到已有他人提交在先，记作独立重新发现。

派题之前，负责人先查有没有人已经给出答案，再问一句，假如这道题做成，哪一步会是我们的贡献？只要还有独立的数学困难，即使初筛时谁也想不出解法，这道题也有机会入选。

几道题并行，每人最多用 10 分钟想路线、查文献，另有 60 分钟独立解题。交卷后，由没参与推导的人判断哪一步真正有了突破。有时一份没做完的答卷，能让下一位研究者立刻知道该试什么。我们把这个问题也记下来。

[![傍晚的图书馆里，银发的 GPT 和橘发的 Claude 一起研究手稿上的几何图形。点击查看第六层完整框架图。](docs/layer6-library.png)](docs/v3-anti-layer6-full.svg)

一份证明提前交卷，其他题还在做，谁来检查它？我们把试攻和核验分给两组。前线同时试十道题，后方最多并行核三份稿。两位负责人各自每 20 分钟检查运行，总协调每小时对照两组记录，决定有没有必要暂缓下一批。

[查看两组如何交接](docs/v3-coordination.svg) · [从建库到收藏的九个环节](docs/v3-anti-layer6-full.svg)

[为什么改了两次研究方法](GOAL.md#为什么换方法) · [三版流程图与原始记录](docs/README.md)

## 研究成果

12 月 21 日新增[二维格点 O(3) 模型的精确低温质量渐近](https://github.com/SRestia/o3-lattice-mass)（6-medium，110），依赖 OpenAI 未评审预印本 O3、Pole、Sharp 中所列结果，详见下方[已完成的证明](#已完成的证明)。

12 月 17 日新增[蜂窝格自避游走端距的全长度 3/4 指数](https://github.com/SRestia/honeycomb-endpoint)（6-low，102.7），依赖 OpenAI 未评审预印本 Uniform Thm 1.1，详见下方[已完成的证明](#已完成的证明)。

12 月 16 日新增[弱 lim Cohen–Macaulay 替代证明稿](problems/weak-lim-cm/)，否定答案的优先权归 [Anghel 和 Chindea](https://arxiv.org/abs/2612.22899v1)。详见下方[待外审的替代证明](#待外审的替代证明)。

[全线研究总览](problems/research-portfolio/README.md)收录了 Ball 弧界表中最大 9-弧的精确值、Kourovka 17.78 的肯定解答、22 阶极大正交拉丁方对的存在性、孙智伟的 Jacobi 符号行列式猜想 5.1(ii)、(iii) 与错排积和猜想 4.8(i)、Kourovka 11.63、9.71、18.105 和 8.23 的解答、Elizalde 6.2 的证明与 Chen–Lin 6.2 的独立再发现，也记录了 Erdős 和 Boyer 赏金题的进展。早期的工作方式见[研究流程与交接模板](problems/research-portfolio/research-workflow.md)。第六层新题按 [v3-anti-layer6](docs/v3-anti-layer6.md) 推进。

要接手尚未解决的题目，可以从 [Codex 与 Claude 的未完成研究](problems/research-portfolio/unfinished-problems.md) 找到每题的证明草稿、有限证书、核验范围和余下步骤。

Claude 线第十轮（12 月 5 日至 6 日）的进度另见 [第十轮总览与交接](problems/claude-round10/README.md)：Ball 弧界表 m_9(2,11) = 89、Kourovka 17.78 与 22 阶极大正交拉丁方对的证明（都经 GPT 终审接受，尚无 Lean），m_10(2,11) ≤ 101 的部分结果，五元码 [103,4,81]_5（50%），以及题表范围、难度门槛、开题审查规范和 100% 的判定标准。全部已完成题目与难度尺子的分档另见[已完成题目总表](problems/claude-round10/solved-table.md)。

## 已完成的证明

| 题目 | [难度](#难度尺子与进度刻度) | 进度 | 结论 | 验证范围 |
| --- | --- | --- | --- | --- |
| [二维正方格 O(3) 模型 · 精确低温指数质量](https://github.com/SRestia/o3-lattice-mass) | 110 · 6-medium | 100%，依赖未评审预印本，无 Lean | 无外场、每边计一次的正方格经典 Heisenberg 模型，在周期（等价于自由边界）热力学极限态中，轴向自旋相关的指数质量满足 m(β) ~ (8/e)√32·e^{π/2}·(2πβ)e^{-2πβ}（β→∞），相对误差趋零。常数是 Hasenfratz–Maggiore–Niedermayer 1990 的物理预测 m/Λ_MS = 8/e，按 Caracciolo–Edwards–Pelissetto–Sokal 的格点归一化写出；本稿给出格点自旋关联的证明。此前 OpenAI Family 215 只对 O(4) 证明了精确质量渐近，O(3) 只有连续极限、质量隙与粒子极点。路线：球面场与实提升的四个动能经局部变换 (II) 与射击同时匹配到极性热环；两种时长的奇偶配分函数把格点质量化为热环谱差；增长粒子数的三色接触算子配对谱给出 128πb·e^{-2πb}；低频试验定出指数中的有限位移 β−b。外部输入是 OpenAI 的 O3（Prop 2.1、Thm 5.1、Prop 7.1、Cor 7.5、§§12–13 等）、Pole Prop 4.1、Sharp (6.18)–(6.19)，均未经同行评审，本稿未重证；O4 只借方法。证明由 GPT 写成（12-20 首攻 41 分钟出候选，12-21 R2、R3 两轮整稿重写）。Claude（Opus 5.5）三轮审稿：R1 指出局部变换无卷内证明，R2 判 (II) 条件成立并列 8 处缺证，R3 以 1+10 路覆盖正文与全部 11 份附录，判“小修可通过”，GPT 按十项小修修订后由 Claude 轻度核对。发布前 Claude、Astra、Neon 三家背靠背查新，均未见在先工作。附录为中文，正文有英文版。**第 6 层难度最高的一道（110）** | [论文 PDF](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [英文正文](https://github.com/SRestia/o3-lattice-mass/blob/main/manuscript/main-en.md) · [Zenodo v1.0](https://doi.org/10.5281/zenodo.25465303) · [核验记录](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md) |
| [蜂窝格自避游走端距 · 全部长度的 3/4 指数](https://github.com/SRestia/honeycomb-endpoint) | 102.7 · 6-low | 100%，依赖未评审预印本，无 Lean | 蜂窝格上 n 步均匀自避游走的端距 R_n，对**每个** n 都有 n^{3/4±γ}（依概率），各阶矩 E R_n^p = n^{3p/4+o(1)}，p=2 即 Flory–Nienhuis 预测 E R_n² = n^{3/2+o(1)}。此前 OpenAI Family 237 只在密度一的长度集上证明端距律（Renewal Thm 8.2），其引言写明定长没有逐长度的精确抵消。唯一外部输入是 OpenAI Uniform 预印本 Thm 1.1 (1.1)–(1.3)，未经同行评审；Claude（Opus 5.5）与 GPT-6.3 Astra 两家逐节审读其 §2–§10，未发现错误，10 处省略由附录 A 和正文补写，补写经 Astra 三轮审稿闭合。新意是组合：极值切割保留两端余段与两次转折检验，在精确长度 N 或 N+1 用同一对余段造分母使尾权逐长度抵消，再用一块预留增量做长度–高度联合检验；极值桥、预留块长度检验等工具来自 Renewal。条件稿由 GPT 写成，12-17 两家审读、补证并发布。发布前 Claude、Astra、Neon 三家背靠背查新，均未见在先工作。更强的渐近式与 SLE_{8/3} 极限仍开放。**第一道归属清晰的第 6 层首解（据查新）** | [英文论文](https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf) · [附录 A：对依赖的补写](https://github.com/SRestia/honeycomb-endpoint/blob/main/appA.tex) · [Zenodo v1.0](https://doi.org/10.5281/zenodo.25332946) · [核验记录](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md) |
| [Rayleigh 夹持板猜想 · 全维体积比较与等号刻画](https://github.com/SRestia/rayleigh-clamped-plate) | 103 · 6-low | 100%，无 Lean | 对每个 n≥2，有限正体积开集的夹持板第一特征值不小于等体积球的值。**v2 第 6 节定理 2** 给出等号的充要条件。局部 Lipschitz 区域中只有球取等号。一般开集可以从球中去掉相对闭的零 H² 容量集合，取等时第一特征值单重。Rayleigh 于 1877 年提出平面问题，n=2、3 于 1995 年解决，n=4、5 已有 Suragan 和 Dai–Sun–Zhang 的工作。n≥6（含等号刻画）由 Dai–Sun–Zhang 先完成：[arXiv:2612.19965](https://arxiv.org/abs/2612.19965)，2026-12-12 提交，早于我们约一天；我们的证明是在其预印本公开前独立得到的，属**独立重新发现**，不主张优先权。统一重证低维。v1 由 GPT-6.3 从球上模态重建非线性能量，1–1500 维用 Arb 逐维验证，n≥1500 用两份统一证书。Claude（Opus 5.5）两路复核覆盖 v1。v2 由 GPT 利用局部平方余项确定球心，沿用原证书，经 GPT 内部复核和第三路 Claude 独立审稿，结论闭合无缺口。尚未同行评审。**第一道第 6 层结果（独立重新发现）** | [英文论文 v3](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf) · [等号证明](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rigidity.tex) · [Zenodo v3](https://doi.org/10.5281/zenodo.25223605) · [Zenodo v2](https://doi.org/10.5281/zenodo.25166087) · [Zenodo v1](https://doi.org/10.5281/zenodo.25164964) · [核验记录](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md) |
| [LPW §26.1 问题 4 · 传递图上 Ising 的弛豫与混合](https://github.com/SRestia/lpw-q4-ising-transitive) | 86 · 5-low | 100%，无 Lean | 肯定：在所有连通点传递图上（温度、度数可任意变化），t_rel = O(n)、t_mix = O(n log n)、磁化率有界三者等价；另给定量下界 t^c_mix ≥ (½−o(1))·log(2χ)/log 9·log n。正向接近谱独立性一线的已知结果，新的是逆向（v1.1 补充了与先行工作的关系，v1.2 去掉了 β·deg(G) 有界的限制）。第一道第 5 层结果 | [英文论文](https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/paper/lpw-q4-ising.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25030288) · [复核记录](https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/verification/review.md) |
| [Levin–Luczak–Peres 猜想 1 · 点传递图上 Ising 的 cutoff](https://github.com/SRestia/peres-cutoff-ising-transitive) | 94 · 5-high | 100%，无 Lean | 肯定：有限点传递图上零场铁磁 Ising 热浴 Glauber 若 t_mix = O(n log n)，则有最坏初态 TV cutoff（离散窗口 O(n)，连续时间窗口 O(1)；度数、耦合可变，允许不连通；常数不可构造）。证明由 GPT-6.3 写。核心经两家非作者厂商三路独立核验；整稿分五段由不带作者上下文的 6.3 新会话复核，neon 另核两段，每路埋雷全被抓，此外只有小问题，已改。文献逐条核对无误，假设审计认定完整覆盖原猜想，引用追踪查新（约 460 条）未见在先证明。最后一步用到的 Pedrotti–Salez 定理特例已在附录 B 自证并另行埋雷复核。未同行评审，唯一未评审的依赖是本方 LPW §26.1 问题 4 v1.2 预印本。第二道第 5 层结果 | [英文论文](https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/paper/peres-cutoff-ising.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25114386) · [核验记录](https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/verification/README.md) |
| [Pólya–Szegő 屈曲猜想 · 全维体积比较与等号刻画](https://github.com/SRestia/polya-szego-buckling) | 97 · 5-high | 100%，无 Lean | 对每个 n≥2，等体积下球使第一夹持屈曲载荷最小。**v3 第 6 节定理 6.1** 给出等号的充要条件。局部 Lipschitz 区域中只有球取等号。一般开集允许从球内去掉相对闭的零 (2,2) 容量集，取等时第一屈曲特征值单重。Dai–Sun–Zhang 已给出 2–47 维的等号分类；n≥48（含等号）也由他们先完成：[arXiv:2612.19973](https://arxiv.org/abs/2612.19973)，2026-12-12 提交，早于我们约一天。本稿是在其预印本公开前独立得到的，属**独立重新发现**，不主张优先权。GPT 从有理 Hessian 校正反推非线性能量。Claude 发现初版 Jensen 常数的符号错误，并复核了 v2 的修正和全维证书。v3 利用严格行列式界确定球心，新增证明由 GPT 内部复核，五个原脚本隔离复跑一致。v3 等号部分另经 Claude（Opus 5.5）独立审稿，结论闭合无缺口。尚未同行评审。第三道第 5 层结果（独立重新发现） | [英文论文 v4](https://github.com/SRestia/polya-szego-buckling/blob/main/paper.pdf) · [等号证明](https://github.com/SRestia/polya-szego-buckling/blob/main/rigidity.tex) · [Zenodo v4](https://doi.org/10.5281/zenodo.25223647) · [Zenodo v3](https://doi.org/10.5281/zenodo.25166494) · [Zenodo v2](https://doi.org/10.5281/zenodo.25163131) · [核验说明](https://github.com/SRestia/polya-szego-buckling/blob/main/CHECKS.md) · [补充复跑记录](https://github.com/SRestia/polya-szego-buckling/blob/main/RIGIDITY-REPLAY.txt) |
| [Ball 弧界表 · 十一阶射影平面的最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11) | 76 · 4-high | 100%，无 Lean | 89 点构造已知。本文排除 90 点，将最大值确定为 89，等价地确定三重阻塞集的最小基数为 44。 | [英文论文](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/paper/ball-m9.pdf) · [中文证明](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/docs/proof.zh.md) · [有限算术复算](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/BUILD.md) · [既有文献](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/verification/literature.md) |
| [Kourovka 17.78 · Macedońska 的群簇问题](problems/claude-round10/kourovka-17-78/) | 72 · 4-medium | 100%，无 Lean | 肯定：对每个素数 p，存在有限生成的周期群 W_p（因而没有自由子半群），它生成的簇是真簇且包含 𝔄_p𝔄。取 17.79 已知答案给出的群 H，W_p = C_p wr H。 | [公开仓库](https://github.com/SRestia/kourovka-17-78) · [英文论文](https://github.com/SRestia/kourovka-17-78/blob/6c29997b20cfccf98ac1de85e62aaa95fb2060a2/paper/macedonska-17-78.pdf) · [证明](problems/claude-round10/kourovka-17-78/proof.md) · [GPT 90% 复核](problems/claude-round10/kourovka-17-78/GPT回答_Kourovka-17.78_90复核.md) · [GPT 终审](problems/claude-round10/kourovka-17-78/GPT回答_Kourovka-17.78_终审.md) · [终审前重查](problems/claude-round10/kourovka-17-78/终审前重查-2026-12-06.md) |
| [22 阶极大正交拉丁方对 2-maxMOLS(22)](problems/claude-round10/mols22-maxpair/) | 64 · 4-low | 100%，无 Lean | Danziger–Wanless–Webb 2011 定理 1.1 留下的最小例外阶。给出一对 22 阶正交拉丁方，并证明没有拉丁方同时与两者正交。 | [公开仓库](https://github.com/SRestia/maximal-mols-22) · [英文论文](https://github.com/SRestia/maximal-mols-22/blob/543ca2a0f8036f30a63227554eaf0dfba552e115/paper/maximal-mols-22.pdf) · [证明](problems/claude-round10/mols22-maxpair/proof.md) · [显式方阵](problems/claude-round10/mols22-maxpair/FOUND_pair.txt) · 无精确覆盖与清单完备性两段证书均经 drat-trim 检查（[报告](problems/claude-round10/mols22-maxpair/complete/report.md)） · [GPT 终审](problems/claude-round10/mols22-maxpair/GPT回答_MOLS-22_终审.md) · [终审前重查](problems/claude-round10/mols22-maxpair/终审前重查-2026-12-06.md) |
| [孙智伟猜想 5.1(ii)、(iii) · 截断 Jacobi 符号行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1) | 55 · 3-high | 100% | 当 n ≡ 3 (mod 4) 时，φ(n)/2 整除行列式；当 n ≡ 3 (mod 8) 时，商是整数平方。第 (i) 问由 Li–Yan 证明。 | [英文论文](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/paper/sun-5-1.pdf) · [中文证明](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/docs/proof.zh.md) · [原题两问的 Lean 定理](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/Sun51.lean) |
| [孙智伟猜想 4.8(i) · 错排积和同余](https://github.com/SRestia/sun-permanent-4-8-i) | 60 · 3-high（GPT 另评 48 与 74） | 100%，带文献前提 | 对每个奇素数，无符号错排积和模 p 等于 $1-2(-1)^{(p-1)/2}$；并给出带不动点权的多项式公式。 | [英文论文](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/paper/sun-4-8-i.pdf) · [中文证明](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/docs/proof.zh.md) · [Lean 推导（两条显式文献前提）](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/Sun48.lean) |
| [Kourovka 11.63 · Moldavanskiĭ 的单关系群问题](https://github.com/SRestia/kourovka-11-63) | 66 · 4-low | 100%，带经典前提 | 带挠单关系群中，与全体挠元生成的子群交平凡的任意子群都是自由群。 | [Zenodo 预印本](https://doi.org/10.5281/zenodo.24855517) · [英文论文](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf) · [中文证明](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/docs/proof.zh.md) · [Lean 推导（五项经典前提）](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/proof/Moldavanskii1163/Final.lean) |
| [Kourovka 9.71 · Fomin 的双传递群问题](https://github.com/SRestia/kourovka-9-71) | 66 · 4-low | 100% | 构造可数无限双传递群，其点稳定子局部可解，而该群在任意域上的有限维表示都平凡。 | [英文论文](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf) · [中文证明](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/proof/Fomin971/Final.lean) |
| [Kourovka 8.23 · Kovács 的二面体群问题](https://github.com/SRestia/kourovka-8-23) | 58 · 3-high | 100% | 给出两个二生成无限可解群。它们的直积有一个子群满射到 18 阶二面体群，两个因子中都没有这样的子群。 | [预印本](https://doi.org/10.5281/zenodo.24828141) · [中文构造与证明](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/proof/KovacsFinal.lean) |
| [Kourovka 18.105 · Wilson 的形式幂级数理想问题](https://github.com/SRestia/kourovka-18-105) | 55 · 3-high | 100% | 对每个素数 $p$，在 $\mathbf F_p$ 上可数变量的全系数形式幂级数环中，零常数项理想 $I$ 含有真子理想 $U$，满足 $U+I^2=I$。 | [预印本](https://doi.org/10.5281/zenodo.24828360) · [有限代入证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md) · [分次坐标证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/graded-proof.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/proof/WilsonFinal.lean) |
| [OEIS A089677 与 Helms 的矩阵](problems/oeis-a089677/) | 未评（早期） | 完成 | 证明 Helms 于 2007 年记录的第二逆列恒等式，并计算所有逆列 | 第二列通过题库的本地官方 Lean 检查，全矩阵有生成函数证明和有理数复算 |
| [Elizalde 的 Dyck 路径对称度猜想 6.2](problems/arxiv-2002.12874/) | 52 · 3-medium（校准点） | 100% | 据已核查的来源，这是原题两项结论的首个公开记录的完整形式化证明。生成函数满足五阶、系数次数至多 27 的微分方程，并且在 ℚ(s,z) 上不代数 | [完整 Lean 定理](problems/arxiv-2002.12874/ElizaldeSolution.lean)、[内核复算说明](problems/arxiv-2002.12874/lean-check.md)、[最低阶的独立区间证明](problems/arxiv-2002.12874/minimal-order.md) |
| [Chen–Lin 的路径翻转阈值问题 6.2](https://github.com/SRestia/chen-lin-flip-threshold) | 58 · 3-high（校准点） | 100%，原作者在先 | Chen 和 Lin 求得精确下极限 $(1-4/\pi^2)/2$ 时已完成自己的 Lean 证明。本项目在不知情时独立得到同一结论，并自行编写了另一份 Lean 证明。 | [原作者的公开稿](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) · [独立证明与核验记录](problems/research-portfolio/proof-examples.md) |
| [MathOverflow 369515 的第二问](problems/mo-369515/) | 未评（早期） | 完成 | 偶数层布尔格的对称化包含矩阵中，特征值 2 的重数恰为 Catalan 数，给出由非交叉完美匹配索引的基 | 一般证明、投影引理的 Lean 核验；原帖关于全部不可约因子数的第一问仍开放 |
| [Elizalde 的面积与对称度问题 8.1](problems/arxiv-2002.12874/partition-area.md) | 未评（早期） | 完成 | 分别给出整数分拆与[单峰组合](problems/arxiv-2002.12874/unimodal.md)的显式生成函数；固定面积分拆的缩放对称度有分布函数 $\tanh x$ | 分拆面积至 32 的完整多项式及单峰组合的有限枚举，另附[分布定理](problems/arxiv-2002.12874/partition-mean.md) |
| [Krasniqi 的 Stirling 余项问题](problems/arxiv-2610.33699/) | 未评（早期） | 完成 | 固定导数阶时极限为 8.0976273568665…；两个最低阶单调度由唯一临界点刻画，并各有宽度 2×10⁻²⁰ 的严格区间 | 全局解析证明、Arb 区间证书与部分 Lean 引理 |
| [Qi 的 Hurwitz zeta 连接系数](problems/arxiv-2502.00624/) | 未评（早期） | 完成 | 求出连接系数的有限 Stirling 和与全部符号，并证明原文 Remark 8 要求的展开无法同时适用于所有实数 t>−1 | 生成函数和 Mellin 变换证明，703 个系数及多项式求值用精确算术复核 |
| [MathOverflow 518117](problems/mo-518117/) | 未评（早期） | 完成 | 二阶模递推生成的系统二元码，偶模最佳距离为 2，充分大的奇模最佳距离为 4 | [完整中文证明](problems/mo-518117/parity-blocks.pdf)、[Lean 证书](problems/mo-518117/Certificates.lean)、[复算程序](problems/mo-518117/verify.py) |
| [MathOverflow 414211](problems/mo-414211/) | 未评（早期） | 完成 | 在 n 个实数中，相邻间隔单调的子集数的最坏情形满足 log₂ M(n) ∼ (log₂ n)²/4，严格与非严格两种定义均成立 | 一般证明及有限构造的两种计数核验 |
| [MathOverflow 518234](problems/mo-518234/) | 未评（早期） | 完成 | 对所有不超过 R 的素数之积 m，指数基的最优下 Riesz 界满足 log Aₘ ∼ −8√R/log R | 基于 de Branges 采样和插值的双向估计，书面证明 |
| [OEIS A399659](problems/oeis-a399659/) | 未评（早期） | 完成 | 避免 4321 和 4231 的对合数满足带指数余项的两项渐近，确定两个振幅；给出所有正实极点的二项计数律 | 复圆绕数、实极点留数和谱计数均有 Arb 区间证书；非 D-finite 性此前已由 Soni 证明 |
| [MathOverflow 372353](problems/mo-372353/) | 未评（早期） | 完成 | 交错高斯矩在所有充分大整数阶的符号和最优下界，二项式矩的截断展开及符号反转 | 格点鞍点证明、精确二项式反转样例 |

"未评（早期）"的题做于难度尺子建立之前，按当时的标准列为完成。"带前提"指 Lean 把列出的经典定理或文献结果作为显式假设；m_9、Kourovka 17.78 和 22 阶极大正交对的数学证明经 GPT 终审接受，形式化尚未做。

### 用时与开放时长

"开放时长"从题目首次提出算到我们完成。"我们用时"按墙钟算，前一段到闭合稿（75%），后一段到 100%；时间来自 git 提交、文件时间、状态记录和会话记录（UTC+8）。12-02 那批题做于进度刻度建立之前，没有 75% 一档，而且同一会话里并行开工，只能给"会话开工 → 提交"的上界，题与题之间重叠，不能相加。

| 题目 | 提出 | 开放时长 | 我们用时（→75%；→100%） | 可信度 |
| --- | --- | --- | --- | --- |
| 二维格点 O(3) 精确质量渐近 | 1990（HMN 预测；CEPS 1994 格点归一化） | 约 36 年；O(4) 版 2026-10 由 OpenAI 证明 | 首攻 12-20 21:25 起，41 分钟交完整候选（扣服务重试净 21 分钟）；三轮重写与审稿后 12-21 06:40 发布，合计约 9 小时 15 分 | 精确 |
| 蜂窝格自避游走端距（全部长度） | 1982（Nienhuis 预测）；密度一限制自 2026-09（Family 237） | 约 44 年；全长度缺口约 3 个月 | 条件稿 GPT 于 12-13 至 12-14 写成（起点未记录）；12-17 两家审读、10 处补写与发布约 12 小时 | 粗略 |
| Rayleigh 夹持板（所有维数） | 1877（n≥4 自 1995 年起） | 约 149 年；n≥4 约 30 年 | v1 约 30 分钟，含两路 AI 复核约 1 小时（不含 v2 等号扩展） | 精确 |
| Pólya–Szegő 屈曲（所有维数） | 1951 | 约 75 年；n≥48 不到 1 个月 | 约 2.8 小时，含复核约 6.5 小时（并行另 3 题，不含 v3 等号扩展） | 精确 |
| Levin–Luczak–Peres 猜想 1 | 2007 | 约 19 年 | 约 7.3 小时；约 14.5 小时 | 精确 |
| LPW §26.1 问题 4 | 2017（第 2 版） | 约 9 年 | 约 9 小时；约 10.4 小时 | 精确 |
| Ball m₉(2,11) | 1996（Ball 的表） | 约 30 年 | 约 0.5–0.8 小时；约 1.5 小时 | 近似 |
| Kourovka 17.78 | 2010 | 约 16 年 | 约 10 分钟；约 27 小时（中间整夜搁置） | 近似 |
| 2-maxMOLS(22) | 2011 | 约 15 年 | 约 2–3 小时；约 15 小时（含约 5 小时叫停） | 近似 |
| 孙智伟 5.1(ii)(iii) | 2024 | 约 2.6 年 | 约 10 分钟；约 1 小时 | 精确 |
| 孙智伟 4.8(i) | 2022 | 约 4.4 年 | 约 10 分钟；约 2.2 小时 | 精确 |
| Kourovka 11.63 | 1990 | 约 36 年 | 约 15 分钟；约 1.9 小时 | 精确 |
| Kourovka 9.71 | 1984 | 约 42 年 | 不到 20 分钟；约 1 小时 | 精确 |
| Kourovka 8.23 | 1982 | 约 44 年 | 约 20 分钟；约 40 分钟 | 近似 |
| Kourovka 18.105 | 2014（按辑号推算） | 约 12 年 | 约 12 分钟；约 1.3 小时 | 近似 |
| Elizalde 6.2 | 2020 | 约 6.8 年 | —；约 4.1 小时（含 Lean） | 近似 |
| Chen–Lin 6.2 | 2026（原作者在先） | 不到 3 个月 | —；约 11 小时（跨夜） | 近似 |
| OEIS A089677（Helms） | 2007 | 约 19 年 | —；≤ 约 3.2 小时 | 估计 |
| MO 369515 第二问 | 2020 | 约 6.3 年 | —；≤ 约 3.6 小时 | 估计 |
| Elizalde 8.1 | 2020 | 约 6.8 年 | —；≤ 约 1.5 小时 | 估计 |
| Krasniqi Stirling 余项 | 2026 | 约 1–2 个月 | —；≤ 约 55 分钟 | 估计 |
| Qi Hurwitz zeta | 2025 | 约 1.8 年 | —；≤ 约 1 小时 | 估计 |
| MO 518117 | 2026 | 9 天 | —；≤ 约 21 分钟 | 估计 |
| MO 414211 | 2022 | 约 4.9 年 | —；≤ 约 28 分钟 | 估计 |
| MO 518234 | 2026 | 6 天 | —；≤ 约 28 分钟 | 估计 |
| OEIS A399659 | 2026 | 约 2–3 个月 | —；≤ 约 50 分钟 | 估计 |
| MO 372353 | 2020 | 约 6.2 年 | —；≤ 约 50 分钟 | 估计 |

用时只说明我们这边花了多久，不进入难度分（难度只评题目本身）。LPW 问题 4 若第 1 版（2009）已列出，开放时长约 17 年，未核。

## 待外审的替代证明

| 题目 | 历史难度 | 证明路线与归属 | 材料 |
|---|---|---|---|
| [混合特征弱 lim Cohen–Macaulay 猜想 13.1](problems/weak-lim-cm/) | 94 · 5-high | [Cristian Anghel 和 Filip Chindea](https://arxiv.org/abs/2612.22899v1) 给出了否定答案。本稿尝试在固定扭转处比较全局截面数，覆盖深度一情形。AI 生成，内部复核，尚无外部同行评议或 Lean 核验。不主张优先权，不计入已验收题数及均分。 | [英文稿](problems/weak-lim-cm/candidate.pdf) · [源码](problems/weak-lim-cm/candidate.tex) · [公开库](https://github.com/SRestia/weak-lim-cm) · [方法对照](https://github.com/SRestia/weak-lim-cm/blob/5734668435539b1f990fb6a443cb4bc6f7fcb767/review/lit-final.md) |

## 推进中的题目

| 题目 | [难度](#难度尺子与进度刻度) | 进度 | 现状 | 材料 |
| --- | --- | --- | --- | --- |
| Ball 弧界表 m_10(2,11) · 最小二重阻塞集 | 74 · 4-high | 50% | 31 点二重阻塞集不存在，故 m_10(2,11) ≤ 101；32 点归约为 210 个 SAT 分支，已判 78 支不可行 | [第十轮](problems/claude-round10/ball-m10-pg2-11/) |
| 二元哥德巴赫猜想 | 116 · 6-high | 0%，已停止 | 2026-12-12/13 约 30 小时的全力尝试（含 GPT 持续模式约 12 小时）：定位到奇偶障碍下 Huang–Li 单端点目标 T(N)=o(N) 与已得全局界 N(log N)^{3/2+ε} 之间的缺口，未闭合。原样留档，不再推进 | [尝试留档](https://github.com/SRestia/goldbach-attempt-2026-12) |
| 五元线性码 [103,4,81]_5 | 72 · 4-medium | 50% | 等价于 PG(3,5) 中 (103,22)-弧；3、8、13 点平面情形排除，18 点情形 264 类中 179 类不可行 | [第十轮](problems/claude-round10/code-103-4-81/) |
| Kourovka 18.20 · 半比例特征标 | 55 · 3-high | 50% | 亚阿贝尔群已证，余下异核分支；暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Croot–Lev 7.17 · 循环群上的 Hamilton 圈 | 58 · 3-high | 50% | 模 4–24 全部有证书，{0,1,3,4} 全族构造；暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Alspach–Rosenfeld · 平面立方图的棱柱 | 66 · 4-low | 50% | 至多 16 顶点的 306 个底图有证书，小面约化待证；暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Newman · 有符号分拆 | 62 · 4-low | 50% | 截断到 120 次有见证，另有增长估计；暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Kourovka 5.59 · 两个素数子群的乘积 | 70 · 4-medium | 25% | 归约到无限局部有限单群，数据倾向肯定；未复核，暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Kourovka 16.33 · 有限 p-群中的阿贝尔子群 | 72 · 4-medium | 25% | (b) 的 2-群反例若存在至少 2¹¹ 阶（计算机辅助，未复核）；暂缓 | [未完成研究](problems/research-portfolio/unfinished-problems.md) |
| Negami 平面覆盖猜想 · K_{1,2,2,2} 有无有限平面覆盖 | 89 · 5-medium | 25% | 模二交叉判据对奇数折、二折、四折、初等阿贝尔正则覆盖成立，另有降折定理和锦标赛约化；几条路线都撞上"折数无上界"，暂时行不通，暂停 | [未完成研究](problems/research-portfolio/unfinished-problems.md#第-5-层2026-12-11) |
| 有限拟阵中等重数基多重集的对换连通性（CB-35） | 95.3 · 5-high | 25% | 2026-12-17 十题并行：秩或余秩 ≤ 8 的情形全部排除（26 份 RUP 证书，共 3,803,867 步回放）；围长 g ≥ r−2 时对任意重数成立；无反例。一般秩仍缺；未外审，暂停 | 内部记录 |
| Fujita 非常充足猜想（K_X+mL，m ≥ n+2）（R3M-15） | 103.3 · 6-low | 25% | 2026-12-17：点分离由 OpenAI 预印本与 Nugent 的结果覆盖（依赖审查有条件可接受）；切向分离归约到高重数、低次、非切的奇异曲线；除子中心对所有 n 排除，三维光滑曲线情形完成。剩余曲线类与经典“切割”同样难；未外审，暂停 | 内部记录 |
| MDS 码长度猜想（R3M-20） | 104.7 · 6-low | 25% | 2026-12-17：特征 ≥ 5 由 CHZ（arXiv:2612.20692）声称，审查有条件可接受；特征 3 在 CHZ 框架下归结为一个左核猜想 C1。已证一般域版 C1 为假（n=83，F_{3^65536}），故证明必须用到域大小 q；临界 q=81、k=30 仍开；未外审，暂停 | 内部记录 |
| 奇模覆盖问题（R3L-18） | 102.0 · 6-low | 25% | 2026-12-17：只用素因子 3、5、7、11 的奇模数不能覆盖（覆盖密度上界 50317/50400）；逐层法每层只换来常数级余量，到 13 后失效；未外审，暂停 | 内部记录 |
| 五维赋范空间的 Busemann–Hausdorff 密度延拓（C1-30） | 97.7 · 5-high | 25% | 2026-12-17：全题等价于一个加权中位数不等式，五循环在坐标八面体等情形已证；Goel（Hexagon 2612.01097）在做同一方向，重启前须先查新；未外审，暂停 | 内部记录 |
| R³ 单色单位正方形 d(2)（Gasarch–Gezalyan–Parker 6.16(1)） | 76 · 4-high | 10% | 候选模被代数染色否定，没有证书；暂缓 | [第十轮](problems/claude-round10/unit-square-d2/) |

2026-12-17 的十题并行另有五题停在 10%，都没有外审：
- 有理 Mordell 曲线上七点等差列（K6-04，97.3）：|x| ≤ 32000 内无见证，中心对称族已排除。
- a⁵+b⁵=c⁵+d⁵ 的非平凡解（K6-16，104.3）：81/131、311/461 两条曲线无有理点；n ≤ 1000 的 545 个比值排除了 541 个。
- 平面单位距离图的色数（K2-25，104.3）：OpenAI 声称 χ ≥ 6，剩 6 与 7 之争；其局部机制在 6 色下失效。
- 球面 Laughlin 1/5 的谱隙（A2-31，96.3）：CSDP 外推显示现有框架大概不够。
- 固定度顶点传递扩张图族的 cutoff（B1-14，97.0）：只做了一轮初步分析。

另有一题在开题时已被近期工作覆盖：多边形台球的遍历性（A2-46），见 Hexagon 2612.02169。

## 难度尺子与进度刻度

**难度**评的是题目本身的难度：按题目被解决之前的状态估计，不因后来出现的新工具（包括我们自己的方法）或我们解题的快慢而降低（2026-12-14 起；此前写作"从公开起点独立做完整题"）。主观估计，误差约 ±10。分数由侦察方估、质疑方调整。尺子从 1 到 120，分六层，每层 20 分，按三分位再分 low / medium / high；**千禧年难题级在 120**。两个校准点是 Elizalde 6.2 ≈ 52、Chen–Lin 6.2 ≈ 58。

难度大致按数量级增长：越往上，每一层比下一层多出的投入越大。所以第 5、6 两层留给开放几十年到上百年的名题，研究级的题落在第 3、4 层。"经典参照"把名题放到尺子上只为直观，没有经过评分流程；已解决的名题按解决之前的难度放。第 3 层少有公认的单个名题，所以给的是题的类别。

| 档 | 分数 | 大致投入 | 本仓库的题 | 经典参照（示意） |
| --- | --- | --- | --- | --- |
| 1 | 1–20 | 课程习题 | — | 教科书习题 |
| 2 | 21–40 | 竞赛高手几小时到几天 | — | 奥数难题，例如 IMO 第 6 题 |
| 3-low | 41–47 | 强博士生几周 | — | 论文末尾提出的小问题 |
| 3-medium | 48–53 | 强博士生几周到几个月 | Elizalde 6.2（52） | 期刊问题栏的难题（如 American Mathematical Monthly 问题栏）；OEIS 条目里待证的猜想公式 |
| 3-high | 54–60 | 专家几个月 | Chen–Lin 6.2（58）、Kourovka 8.23（58）、18.105（55）、孙智伟 5.1（55）、4.8(i)（60） | Kourovka 笔记本、Erdős Problems 里公开后几个月到一两年内被专家解决的题 |
| 4-low | 61–67 | 专家几个月到一年 | Kourovka 9.71（66）、11.63（66）、22 阶极大正交对（64） | 欧拉 36 军官问题（Tarry 1900 年穷举） |
| 4-medium | 68–73 | 专家一到几年，或大规模计算 | Kourovka 17.78（72）、[103,4,81]_5（72） | Ramsey 数 R(4,5) = 25（1995）；布尔毕达哥拉斯三元组（2016） |
| 4-high | 74–80 | 专家多年，或超大规模计算 | Ball 表 m_9(2,11)（76）、m_10(2,11)（74） | 不存在 10 阶射影平面（Lam 等 1989）；Keller 猜想 7 维（2020） |
| 5-low | 81–87 | 开放多年，顶尖团队突破 | LPW §26.1 问题 4（86） | Ringel 猜想（2020）；Kahn–Kalai 猜想（2022）；敏感度猜想（2019） |
| 5-medium | 88–93 | 几十年名题 | — | 四色定理（1976）；开普勒猜想（1998）；Catalan 猜想（2002） |
| 5-high | 94–100 | 几十年核心猜想的突破 | Levin–Luczak–Peres 猜想 1（94）；Pólya–Szegő 屈曲猜想（97）、[弱 lim CM](problems/weak-lim-cm/)（94，候选稿待外审） | 素数间隔有界（张益唐 2013）；Green–Tao 定理（2004）；弱哥德巴赫猜想（2013） |
| 6-low | 101–107 | 半个世纪以上的中心问题 | Rayleigh 夹持板猜想（103，独立重新发现）、蜂窝格自避游走端距的全长度 3/4 指数（102.7） | Mordell 猜想（Faltings 1983）；Bieberbach 猜想（de Branges 1984） |
| 6-medium | 108–113 | 百年级难题，一代人的里程碑 | [二维格点 O(3) 模型的精确低温质量渐近](https://github.com/SRestia/o3-lattice-mass)（110） | 费马大定理（1994）；仍开放的孪生素数猜想、哥德巴赫猜想 |
| 6-high | 114–120 | 千禧年难题级 | — | 庞加莱猜想（2003）；仍开放的黎曼猜想、P vs NP |

2026 年 12 月 6 日把尺子从 1–100 扩到 1–120：1–80 的定义和分数都不变，原第 5 层（81–100）拉开成现在的第 5、6 两层。旧刻度下 81 分以上的分数按"新分 = 81 + 2 ×（旧分 − 81）"换算，例如旧 98 分换成 115 分。选题全表里有 281 道题受影响，它们都在选题门槛以上很远，表格本身留到下次刷新时再改。

**进度**按完整原题计：

| 进度 | 达到了什么 |
| --- | --- |
| 10% | 开题核验通过，题面、量词、方向和交付物对齐 |
| 25% | 有说得清的路线：已知结果梳理清楚、找到归约、缺的命题写明 |
| 50% | 关键引理证出，或问题缩到有边界的有限剩余情形 |
| 75% | 数学上闭合的完整草稿或完整反例，附可复算的计算证书，并经过一轮对抗式找错 |
| 90% | 独立复核通过 |
| 100% | 数学闭合、独立复核与终审通过、归属准确；能形式化的部分在 Lean 4 原题陈述下通过。缺 Lean 或带显式前提的在进度栏注明 |

[v3-anti-layer6](docs/v3-anti-layer6.md) 的试攻评级只决定下一小时怎么用。上表记录原题的验收进度。100% 指项目内部验收通过，外部同行评审、Lean 覆盖范围与优先权分别注明。旧记录的中间进度沿用当时的 [v2 口径](docs/ai-for-math-pipeline-v2.md)。

更细的口径与全部已完成题目的分档见[已完成题目总表](problems/claude-round10/solved-table.md)。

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
