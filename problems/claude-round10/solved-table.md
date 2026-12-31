# 已完成题目总表与难度尺子

截至 2026 年 12 月 31 日，[收藏册](../../README.md)收录 24 道有评分、通过项目验收的题目。前 11 道于 12 月 6 日前后完成，第 12–24 行为此后补入的第五、六层结果。项目 100% 指内部验收通过。外部同行评审、形式化覆盖和优先权各自单列。

## 一、已完成（项目 100%）

**Pure** 表示我们用实质性的原创论证独立攻克了核心难点，完整回答了原题，查新时未见同等范围的在先解答。

第 12–24 行对应收藏卡 S12–S24，采用[标尺 v2](../../docs/scoring-v2.md)。贴线题的分数写在相邻两档之间，下一行注明正式归档。有 v1 旧分的题保留旧分。第 1–11 行仍用 v1，两套分数不能直接比较。

| # | 题 | 领域 | 难度 | 结论 | Lean | 对外状态 |
|---|---|---|---|---|---|---|
| 1 | [Elizalde 6.2](../arxiv-2002.12874/)：Dyck 路径对称度 | 计数组合（D-有限生成函数） | 52（校准点） | 两项都成立：生成函数满足五阶、系数次数至多 27 的微分方程，且在 ℚ(s,z) 上不代数 | 完整 | 已公开；据已核查来源，是首个公开的完整形式化证明 |
| 2 | [Chen–Lin 6.2](https://github.com/SRestia/chen-lin-flip-threshold)：路径翻转阈值 | 组合概率 | 58（校准点） | 精确下极限 (1 − 4/π²)/2 | 完整（自写） | 已公开。**原作者在先**：Chen 与 Lin 解出时已有自己的 Lean 证明；本项目为独立再发现，已撤回开放题提案并更新署名 |
| 3 | Kourovka 18.105 | 环论（形式幂级数环的理想） | 55 | 对每个素数 p 构造理想 U ⊊ I，使 U + I² = I | 完整 | GitHub + Zenodo |
| 4 | Kourovka 8.23 | 群论（无限可解群） | 58 | 否定：两个二生成无限可解群，直积有满射到 18 阶二面体群的子群，因子都没有 | 完整 | GitHub + Zenodo |
| 5 | Kourovka 9.71 | 群论（置换群与表示） | 66 | 否定：显式可数无限 2-传递群，点稳定子局部可解，任何域上的有限维表示都平凡 | 完整 | GitHub v1.0.0 |
| 6 | 孙智伟 2405.03626 猜想 5.1(ii)(iii) | 数论（模 p 的 Jacobi 符号行列式） | 55 | 两条都成立 | 完整（1525 行，无文献假设） | 独立仓库 |
| 7 | Kourovka 11.63 | 组合群论（单关系群） | 66 | 肯定：带挠单关系群中与挠元生成子群交平凡的子群都是自由群（GPT 终审"有条件接受"） | [显式经典定理假设](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/proof/Moldavanskii1163/Final.lean) | Zenodo + GitHub，写明假设 |
| 8 | 孙智伟 2207.13039 猜想 4.8(i) | 数论 / 组合（错排积和式模 p） | 60（GPT 另评 48 与 74） | 对奇素数 p，无符号错排积和式模 p 等于 1 − 2(−1)^((p−1)/2)（有条件接受） | 带 2 条显式文献假设 | 独立仓库 |
| 9 | **Ball 弧界表 m_9(2,11)** | 有限几何（射影平面的弧与阻塞集） | **76** | PG(2,11) 中不存在 (90,9)-弧，即不存在 43 点三重阻塞集，所以 m_9(2,11) = 89 | **没有** | [独立仓库](https://github.com/SRestia/ball-m9-pg2-11)已公开 |
| 10 | **Kourovka 17.78** | 群论（群簇） | **72** | 肯定：对每个素数 p，W_p = C_p wr H（H 取 17.79 的群）有限生成、周期，且 𝔄_p𝔄 ⊊ var(W_p) ⊊ 全体群。GPT 终审接受（2026-12-06） | **没有**（17.79 那条只能作显式假设） | [公开仓库](https://github.com/SRestia/kourovka-17-78) |
| 11 | **22 阶极大正交拉丁方对 2-maxMOLS(22)** | 组合设计 | **64** | 存在：显式的一对 22 阶正交拉丁方，没有拉丁方与两者都正交。两段机检证书（无精确覆盖、清单完备性 968 个立方体）均经 drat-trim 检查；GPT 终审接受（2026-12-06） | **没有** | [公开仓库](https://github.com/SRestia/maximal-mols-22) |
| 12 | [LPW §26.1 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive) · 传递图上 Ising 的弛豫与混合（Pure） | 概率（马尔可夫链混合） | 5-low ─ **87.7** ─ 5-medium<br>贴线，归 5-low（v1：86） | 连通点传递图上 t_rel=O(n) ⇔ t_mix=O(n log n) ⇔ sup χ<∞；反方向是新的 | 没有 | GitHub + Zenodo 10.5281/zenodo.25063356 |
| 13 | [Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive) · 点传递图上 Ising 的 cutoff（Pure） | 概率（马尔可夫链混合） | 5-medium ─ **92.1** ─ 5-high<br>贴线，归 5-medium（v1：94） | 快速混合 ⇒ cutoff（依赖第 12 行） | 没有 | GitHub + Zenodo 10.5281/zenodo.25114386 |
| 14 | [Pólya–Szegő 屈曲猜想](https://github.com/SRestia/polya-szego-buckling) | 谱几何 | 5-medium ─ **94.8** ─ 5-high<br>贴线，归 5-high（v1：97） | 全维体积比较与等号刻画；n≥48 为独立重新发现（Dai–Sun–Zhang 在先） | 没有 | GitHub + Zenodo 10.5281/zenodo.25223647 |
| 15 | [Rayleigh 夹持板猜想](https://github.com/SRestia/rayleigh-clamped-plate) | 谱几何 | 5-low ─ **89.2** ─ 5-medium<br>贴线，归 5-medium（v1：103） | 全维体积比较与等号刻画；n≥6 为独立重新发现（Dai–Sun–Zhang 在先） | 没有 | GitHub + Zenodo 10.5281/zenodo.25223605 |
| 16 | [蜂窝格自避游走端距](https://github.com/SRestia/honeycomb-endpoint)：全部长度的 3/4 指数 | 概率 / 统计物理 | 6-low ─ **109.3** ─ 6-medium<br>贴线，归 6-medium（v1：102.7） | 对每个 n 有 n^{3/4±γ}，各阶矩 n^{3p/4+o(1)}；依赖 OpenAI 未评审预印本 Uniform Thm 1.1（我方两家逐节核验） | 没有 | GitHub + Zenodo 10.5281/zenodo.25332946 |
| 17 | [二维格点 O(3) 模型](https://github.com/SRestia/o3-lattice-mass) | 数学物理 | 6-medium ─ **114.2** ─ 6-high<br>贴线，归 6-high（v1：110） | 原格点轴向自旋相关的指数质量，给出低温渐近首项与精确前因子。依赖 OpenAI 未经同行评审的 O3、Pole、Sharp 预印本 | 没有 | [GitHub](https://github.com/SRestia/o3-lattice-mass) · [Zenodo](https://doi.org/10.5281/zenodo.25665905) |
| 18 | [三维量子 Heisenberg 铁磁体](https://github.com/SRestia/heisenberg-dyson-t4)：磁化的 Dyson T⁴ 项 | 数学物理 | **105.5** · 6-low（v1：104.7） | 简单立方、每个固定自旋，S−m_S(T)−ρ_free 除以 T⁴ 的极限等于 Dyson（1956）未舍入的相互作用系数。正文依赖 OpenAI 未经同行评审的 P、O 预印本，附录另证钉扎输入 | 没有 | [GitHub](https://github.com/SRestia/heisenberg-dyson-t4) · [Zenodo](https://doi.org/10.5281/zenodo.25665908) |
| 19 | [三维拟正则映射](https://github.com/SRestia/quasiregular-sharp-integrability-3d)：锐高阶可积指数 | 几何函数论 / 偏微分方程 | **103.8** · 6-low（v1：105） | f∈W^{1,3}_loc 且外伸缩不超过 K 时，对每个 p<3K/(K−1) 有 f∈W^{1,p}_loc，指数最优。方法承自 arXiv:2609.28311 | 没有 | [GitHub](https://github.com/SRestia/quasiregular-sharp-integrability-3d) · [Zenodo](https://doi.org/10.5281/zenodo.25665910) |
| 20 | [四面体与立方八面体的最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing) | 离散几何 | **90.2** · 5-medium（v1：90） | 任意平移堆积的最大密度为 18/49 与 45/49。420 个有理系数的证书，两个精确整数程序验证 | 没有 | [GitHub](https://github.com/SRestia/translative-tetrahedron-packing) · [Zenodo](https://doi.org/10.5281/zenodo.25513164) |
| 21 | [三维稀薄玻色气体](https://github.com/SRestia/bose-condensation-singular-potentials)：固定密度基态凝聚（B13） | 数学物理 | 6-low ─ **107.1** ─ 6-medium<br>贴线，归 6-low（v1：109.3） | 对全部非负径向有限程势（含不可积奇异势、硬核加尾），稀薄时凝聚比有正下界。方法承自 OpenAI 两份未经同行评审的预印本，各步重证 | 没有 | [GitHub](https://github.com/SRestia/bose-condensation-singular-potentials) · [Zenodo](https://doi.org/10.5281/zenodo.25665909) |
| 22 | [光滑真空初值产生的裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)（Pure） | 数学相对论 | **110.1** · 6-medium | 构造光滑、完备、强渐近平坦的真空初值，使最大整体双曲发展的未来零无穷不完备 | 没有 | [GitHub](https://github.com/SRestia/smooth-vacuum-naked-singularity) · [Zenodo](https://doi.org/10.5281/zenodo.25821021) |
| 23 | [渐近平坦真空极大切片长期存在猜想的反例](https://github.com/SRestia/maximal-slicing-counterexample)（Pure） | 数学相对论 | 6-medium ── **115.3** ── 6-high<br>归 6-high | 否定 Moncrief–Eardley 1981 年的猜想：有光滑渐近平坦的真空极大初值，其极大切片只能延续有限的无穷远时间。依赖第 22 行的论文 | 没有 | [GitHub](https://github.com/SRestia/maximal-slicing-counterexample) · [Zenodo](https://doi.org/10.5281/zenodo.25822113) |
| 24 | [紧致真空宇宙的 CMC 叶状化猜想的光滑反例](https://github.com/SRestia/cmc-foliation-counterexample)（Pure） | 数学相对论 | 6-medium ── **114.3** ── 6-high<br>归 6-high | 否定 Rendall 1996 年、Andersson 的猜想：ℝP³#ℝP³ 上有光滑的极大真空初值，其发展中紧 CMC 超曲面的平均曲率取不遍全体实数。推论同时否定 Rendall 猜想 2 的正 Yamabe 型部分。依赖第 22、23 行的论文 | 没有 | [GitHub](https://github.com/SRestia/cmc-foliation-counterexample) · [Zenodo](https://doi.org/10.5281/zenodo.25824022) |

[按分界线查看贴线题](../../README.md#难度尺子与进度刻度) · [同题多卡](../../docs/scoring-v2.md#同题多卡)

第 17 行 O(3) 的收藏卡为 114.2，旧题库卡 A2-30 为 113.2，两张都贴 114 线。此前已有项目内部审阅，未因这次改档追加终审。第 21 行 B13 采用收藏卡 107.1，旧题库卡 AT-PHYSICS-007 为 110.2。每道题仍只计一次。

## 二、其他记录

[研究档案](../../docs/archive.md)收录早期未评级题目、部分结果和待审替代证明。

## 三、难度尺子

**第 5、6 层已改用 v2**（2026 年 12 月 30 日），刻度与锚点见 [README 的难度尺子](../../README.md#难度尺子与进度刻度)。详见[固定点、贴线与虚值](../../docs/scoring-v2.md#刻度与精度)。

### v1 历史标尺

第 4 层及以下继续适用。第 5、6 层旧表及折算方式仅供读旧记录，不用于推算 v2。

**难度**评的是题目本身的难度：按题目被解决之前的状态估计，不因后来出现的新工具（包括我们自己的方法）或我们解题的快慢而降低（2026-12-14 起；此前写作"从公开起点独立做完整题"）。主观估计，误差约 ±10。分数由侦察方估、质疑方调整。尺子从 1 到 120，分六层，每层 20 分，按三分位再分 low / medium / high；**千禧年难题级在 120**。两个校准点是 Elizalde 6.2 ≈ 52、Chen–Lin 6.2 ≈ 58。

难度大致按数量级增长：越往上，每一层比下一层多出的投入越大。所以第 5、6 两层留给开放几十年到上百年的名题，研究级的题落在第 3、4 层。"经典参照"把名题放到尺子上只为直观，没有经过评分流程；已解决的名题按解决之前的难度放。第 3 层少有公认的单个名题，所以给的是题的类别。

| 档 | 分数 | 大致投入 | 经典参照（示意） |
|---|---|---|---|
| 1 | 1–20 | 课程习题 | 教科书习题 |
| 2 | 21–40 | 竞赛高手几小时到几天 | 奥数难题，例如 IMO 第 6 题 |
| 3-low | 41–47 | 强博士生几周 | 论文末尾提出的小问题 |
| 3-medium | 48–53 | 强博士生几周到几个月 | 期刊问题栏的难题（如 American Mathematical Monthly 问题栏）；OEIS 条目里待证的猜想公式 |
| 3-high | 54–60 | 专家几个月 | Kourovka 笔记本、Erdős Problems 里公开后几个月到一两年内被专家解决的题 |
| 4-low | 61–67 | 专家几个月到一年 | 欧拉 36 军官问题（Tarry 1900 年穷举） |
| 4-medium | 68–73 | 专家一到几年，或大规模计算 | Ramsey 数 R(4,5) = 25（1995）；布尔毕达哥拉斯三元组（2016） |
| 4-high | 74–80 | 专家多年，或超大规模计算 | 不存在 10 阶射影平面（Lam 等 1989）；Keller 猜想 7 维（2020） |
| 5-low | 81–87 | 开放多年，顶尖团队突破 | Ringel 猜想（2020）；Kahn–Kalai 猜想（2022）；敏感度猜想（2019） |
| 5-medium | 88–93 | 几十年名题 | 四色定理（1976）；开普勒猜想（1998）；Catalan 猜想（2002） |
| 5-high | 94–100 | 几十年核心猜想的突破 | 素数间隔有界（张益唐 2013）；Green–Tao 定理（2004）；弱哥德巴赫猜想（2013） |
| 6-low | 101–107 | 半个世纪以上的中心问题 | Mordell 猜想（Faltings 1983）；Bieberbach 猜想（de Branges 1984） |
| 6-medium | 108–113 | 百年级难题，一代人的里程碑 | 费马大定理（1994）；孪生素数猜想、哥德巴赫猜想 |
| 6-high | 114–120 | 千禧年难题级 | 庞加莱猜想（2003）；黎曼猜想、P vs NP |

2026 年 12 月 6 日把尺子从 1–100 扩到 1–120：1–80 的定义和分数都不变，原第 5 层（81–100）拉开成现在的第 5、6 两层。旧刻度下 81 分以上的分数按"新分 = 81 + 2 ×（旧分 − 81）"换算，例如旧 98 分换成 115 分。

### 早期选题记录

**选题门槛的变化**　12-04 起 ≥ 50；12-05 孙智伟题源 3-high 以上（≥ 55）；12-05 晚 4-low（≥ 61）；12-06 05:10 起新开的题至少 4-medium（≥ 68），已在推进的题不受影响。

**谁来打分**：侦察方估分，质疑方调整，选题以调整后的分数为准；GPT 复核时另评的分数也记下（例如孙 4.8(i) 被评为 48 和 74，差异很大）。

## 四、进度刻度

**进度**按完整原题计：

| 进度 | 达到了什么 |
| --- | --- |
| 10% | 开题核验通过，题面、量词、方向和交付物对齐 |
| 25% | 有说得清的路线：已知结果梳理清楚、找到归约、缺的命题写明 |
| 50% | 关键引理证出，或问题缩到有边界的有限剩余情形 |
| 75% | 数学上闭合的完整草稿或完整反例，附可复算的计算证书，并经过一轮对抗式找错 |
| 90% | 独立复核通过 |
| 100% | 数学闭合、独立复核与终审通过、归属准确；能形式化的部分在 Lean 4 原题陈述下通过。缺 Lean 或带显式前提的在进度栏注明 |

[v3-anti-layer6](../../docs/v3-anti-layer6.md) 的试攻评级只决定下一小时怎么用。上表记录原题的验收进度。100% 指项目内部验收通过，外部同行评审、Lean 覆盖范围与优先权分别注明。旧记录的中间进度沿用当时的 [v2 口径](../../docs/ai-for-math-pipeline-v2.md)。
