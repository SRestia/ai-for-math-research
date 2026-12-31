# 证明与核验记录

[返回收藏册](../README.md) · [第六层](#第六层) · [第五层](#第五层) · [第四层](#第四层) · [第三层](#第三层) · [逐题形式化情况](../problems/claude-round10/solved-table.md)

截至 2026 年 12 月 31 日，共 **24 道**。每道题只计一次，包含独立重新发现。100% 表示项目内部验收通过。外部评审、优先权、预印本依赖和 Lean 覆盖范围逐题列出。

**Pure** 表示我们用实质性的原创论证独立攻克了核心难点，完整回答了原题，查新时未见同等范围的在先解答。

**按题名找证明**　[第五、六层的 13 道题](../README.md#难度尺子与进度刻度)用[新标尺 v2](scoring-v2.md)，第三、四层的 11 道沿用 v1。题目下的数字表示难度。论文版号与评分版本各自独立。

**按日期查进展**　12 月 31 日，[光滑真空裸奇点](https://doi.org/10.5281/zenodo.25821021)、[极大切片反例](https://doi.org/10.5281/zenodo.25822113)和 [CMC 叶状化反例](https://doi.org/10.5281/zenodo.25824022)首次公开。12 月 27 日，O(3)、B13、三维拟正则映射和 Dyson 四篇论文发布英文 v1.1，数学内容不变。[分批记录](weekly/2026-12-08_12-30.md)保留候选阶段的判断和用时。[研究档案](archive.md)收录尚无完整解答的题目。

## 第六层

### [二维正方格 O(3) 模型 · 精确低温指数质量](https://github.com/SRestia/o3-lattice-mass)

[v2 · S17](scoring-v2.md#收藏册怎样读)　**114.2** · 6-high（贴 114 线）　·　100%，依赖未评审预印本，无 Lean

无外场、每边计一次的正方格经典 Heisenberg 模型，在周期（等价于自由边界）热力学极限态中，轴向自旋相关的指数质量满足 m(β) ~ (8/e)√32·e^{π/2}·(2πβ)e^{-2πβ}（β→∞），相对误差趋零。常数是 Hasenfratz–Maggiore–Niedermayer 1990 的物理预测 m/Λ_MS = 8/e，按 Caracciolo–Edwards–Pelissetto–Sokal 的格点归一化写出；本稿给出格点自旋关联的证明。此前 OpenAI Family 215 只对 O(4) 证明了精确质量渐近，O(3) 只有连续极限、质量隙与粒子极点。

路线：球面场与实提升的四个动能经局部变换 (II) 与射击同时匹配到极性热环；两种时长的奇偶配分函数把格点质量化为热环谱差；增长粒子数的三色接触算子配对谱给出 128πb·e^{-2πb}；低频试验定出指数中的有限位移 β−b。

同一问题还有题库卡 A2-30（v2 113.2 · 6-medium），与收藏卡分居 114 线两侧。见[对照规则](scoring-v2.md#同题多卡)。这次复评没有重做终审。

外部输入是 OpenAI 的 O3（Prop 2.1、Thm 5.1、Prop 7.1、Cor 7.5、§§12–13 等）、Pole Prop 4.1、Sharp (6.18)–(6.19)，均未经同行评审，本稿未重证；O4 只借方法。

证明由 GPT 写成（12-20 首攻 41 分钟出候选，12-21 R2、R3 两轮整稿重写）。Claude（Opus 5.5）三轮审稿：R1 指出局部变换无卷内证明，R2 判 (II) 条件成立并列 8 处缺证，R3 以 1+10 路覆盖正文与全部 11 份附录，判“小修可通过”，GPT 按十项小修修订后由 Claude 轻度核对。

发布前 Claude、Astra、Neon 三家背靠背查新，均未见在先工作。v1.1 补齐了 11 份附录的英译，正文与附录均为英文。

[论文 PDF](https://github.com/SRestia/o3-lattice-mass/blob/main/paper/o3-lattice-mass.pdf) · [英文稿（Markdown）](https://github.com/SRestia/o3-lattice-mass/blob/main/manuscript/main.md) · [Zenodo v1.1](https://doi.org/10.5281/zenodo.25665905) · [核验记录](https://github.com/SRestia/o3-lattice-mass/blob/main/verification/README.md)

### [渐近平坦真空极大切片 · 长期存在猜想的反例](https://github.com/SRestia/maximal-slicing-counterexample)（Pure）

[v2 · S23](scoring-v2.md#收藏册怎样读)　**115.3** · 6-high（贴 114 线）　·　100%，依赖未评审预印本，未同行评审，无 Lean

[Moncrief 和 Eardley 1981 年的猜想](https://doi.org/10.1007/BF00764275)：渐近平坦、平均曲率为零的真空初值，在极大切片规范下（每片平均曲率为零，lapse 在无穷远趋于 1）总能演化到任意大的无穷远时间，不论是否形成奇点。论文给出 ℝ³ 上光滑、完备、单端的反例，无穷远处恰为 Schwarzschild 时空中一张超曲面的数据。任何极大切片演化的长度都不超过一个只依赖初值的有限数。

猜想的表述取自 [Beig–Ó Murchadha 的引言](https://arxiv.org/abs/gr-qc/9706046)，1981 年原文只读到摘要和后人的转引。反例光滑且各阶渐近平坦，所以不依赖正则性或衰减的取法。结论只针对单个初值，不涉及通有初值，也不涉及宇宙学版本。

证明以[光滑真空裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)为前提，那篇论文若有错，这里随之失效。GPT 先给出极大时间上界与参考极大图的条件归约，Claude 提出扫掠论证、接好 Schwarzschild 外端并整稿，GPT 分段审稿。此前用有限可微初值和弱衰减初值得到的否定结果没有收录。

[论文](https://github.com/SRestia/maximal-slicing-counterexample/blob/main/paper/maximal-slicing-counterexample.pdf) · [核验](https://github.com/SRestia/maximal-slicing-counterexample/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25822113)

### [紧致真空宇宙的 CMC 叶状化猜想的光滑反例](https://github.com/SRestia/cmc-foliation-counterexample)（Pure）

[v2 · S24](scoring-v2.md#收藏册怎样读)　**114.3** · 6-high（贴 114 线）　·　100%，依赖未评审预印本，未同行评审，无 Lean

[Rendall 1996](https://arxiv.org/abs/gr-qc/9606049) 猜想 1 和 [Andersson](https://arxiv.org/abs/gr-qc/9911032) 猜想 3：紧三维流形上平均曲率为常数的真空初值，其最大整体双曲发展有一族紧的常平均曲率叶，流形容许正标量曲率时，叶的平均曲率取遍全体实数。论文在 ℝP³#ℝP³ 上给出光滑、平均曲率为零的真空初值，其发展里没有平均曲率处处低于某个负数的紧类空超曲面，所以取不遍。推论 1.2 又证明这个时空没有能覆盖全体的紧 CMC 叶状化，否定 Rendall 猜想 2 中 Yamabe 正型的部分。它和主定理共用一套论证，合计一道题。

只给出一种拓扑上的特殊初值，不涉及通有初值，也不涉及另外两种 Yamabe 型。Rendall 在原文中已提到真空裸奇点可能破坏该猜想。30 日得到的低正则反例没有收录，这里的初值是光滑的。

证明以[极大切片反例](https://github.com/SRestia/maximal-slicing-counterexample)和[光滑真空裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)为前提，任一篇有错，这里的证明随之失效。GPT 写出保持紧部不变的封闭化定理，并指出论证对猜想 2 也有用，Claude 设计证明并整稿，GPT 另开窗口审全文。

[论文](https://github.com/SRestia/cmc-foliation-counterexample/blob/main/paper/cmc-foliation-counterexample.pdf) · [核验](https://github.com/SRestia/cmc-foliation-counterexample/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25824022)

### [光滑真空初值产生的裸奇点](https://github.com/SRestia/smooth-vacuum-naked-singularity)（Pure）

[v2 · S22](scoring-v2.md#收藏册怎样读)　**110.1** · 6-medium　·　100%，未同行评审，无 Lean

[Shlapentokh-Rothman 综述](https://doi.org/10.5802/crmeca.284) §4.5 问题 (2) 的光滑情形。论文给出 ℝ³ 上光滑、完备、单端、强渐近平坦的真空初值。其最大整体双曲发展中，沿同一条完整出射母线向无穷远移动发射点，按平行搬运的横向零方向发出的光线，其最大未来仿射长度一致有界。按定义 1.2，未来零无穷不完备。单个例子不判定弱宇宙监督的泛性命题。

[Wen 的预印本](https://doi.org/10.5281/zenodo.25726432) 讨论在固定邻域内用一列真空解逼近无质量 Einstein–Vlasov 度规。本项目用稀疏波束构造一个跨无穷多个尺度的真空解，再得到光滑初值。GPT 首审指出传播估计与波束分组两处缺口，另有两处局部错误。Claude 修订后，两方复核，GPT 六份分段复审均判小修后通过。原文和核验记录列出仍值得独立检查的估计。

[论文](https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/paper/smooth-vacuum-naked-singularity.pdf) · [核验](https://github.com/SRestia/smooth-vacuum-naked-singularity/blob/main/verification/README.md) · [Zenodo](https://doi.org/10.5281/zenodo.25821021) · [中文稿](https://github.com/SRestia/smooth-vacuum-naked-singularity/tree/main/manuscript/zh)

### [蜂窝格自避游走端距 · 全部长度的 3/4 指数](https://github.com/SRestia/honeycomb-endpoint)

[v2 · S16](scoring-v2.md#收藏册怎样读)　**109.3** · 6-medium（贴 108 线）　·　100%，依赖未评审预印本，无 Lean

蜂窝格上 n 步均匀自避游走的端距 R_n，对**每个** n 都有 n^{3/4±γ}（依概率），各阶矩 E R_n^p = n^{3p/4+o(1)}，p=2 即 Flory–Nienhuis 预测 E R_n² = n^{3/2+o(1)}。此前 OpenAI Family 237 只在密度一的长度集上证明端距律（Renewal Thm 8.2），其引言写明定长没有逐长度的精确抵消。

唯一外部输入是 OpenAI Uniform 预印本 Thm 1.1 (1.1)–(1.3)，未经同行评审；Claude（Opus 5.5）与 GPT-6.3 Astra 两家逐节审读其 §2–§10，未发现错误，10 处省略由附录 A 和正文补写，补写经 Astra 三轮审稿闭合。

新意是组合：极值切割保留两端余段与两次转折检验，在精确长度 N 或 N+1 用同一对余段造分母使尾权逐长度抵消，再用一块预留增量做长度–高度联合检验；极值桥、预留块长度检验等工具来自 Renewal。条件稿由 GPT 写成，12-17 两家审读、补证并发布。

发布前 Claude、Astra、Neon 三家背靠背查新，均未见在先工作。更强的渐近式与 SLE_{8/3} 极限仍开放。

[英文论文](https://github.com/SRestia/honeycomb-endpoint/blob/main/endpoint.pdf) · [附录 A：对依赖的补写](https://github.com/SRestia/honeycomb-endpoint/blob/main/appA.tex) · [Zenodo v1.0](https://doi.org/10.5281/zenodo.25332946) · [核验记录](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md)

### [三维稀薄玻色气体 · 固定密度下的基态凝聚（B13）](https://github.com/SRestia/bose-condensation-singular-potentials)

[v2 · S21](scoring-v2.md#收藏册怎样读)　**107.1** · 6-low（贴 108 线）　·　100%，无 Lean

三维周期盒中 N 个玻色子，两体势 v 非负、径向、有限程，散射长度 a>0。v 可以不可积，可以含硬核，也可以是硬核外加非零尾。对每个固定的 v，存在 ε₀、c₀>0，使得当 0<ρa³<ε₀、N,L→∞、N/L³→ρ 时，任意玻色基态的常数轨道占据比下极限不小于 c₀，因此单体密度矩阵的最大本征值至少为常数乘 N。这回答了 [Open Quantum Problems B13](https://openquantumproblems.com/p/B13) 的现行题面。

此前 OpenAI 的两份预印本处理了硬球（2026-09-24）和有界势（2026-09-27）。本稿沿用其路径空间方法，用到的各步重新证明，不以两篇的凝聚定理为前提。新增部分是一般奇异势的强制性估计、浴内仍有奇异相互作用时的相位控制，以及允许两体权取值于 [0,1] 的比较。不包括凝聚比的极限存在、定量耗竭、正温和非径向势。

同题旧题库卡 AT-PHYSICS-007 在 v2 评为 110.2 · 6-medium。[收藏册采用 S21](scoring-v2.md#同题多卡)。

Claude（Opus 5.6）写出原证明，GPT 独立终审通过并写出修订稿。发布前 GPT、Claude、Gemini 三家查新均未见覆盖全部势类的在先证明。v1 评分为三家均值（GPT 109、Claude 108、Gemini 111）。v1.0 是中文稿，v1.1 为英文版。

[论文 PDF](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/paper/bose-condensation-singular-potentials.pdf) · [Zenodo v1.1](https://doi.org/10.5281/zenodo.25665909) · [核验记录](https://github.com/SRestia/bose-condensation-singular-potentials/blob/main/verification/README.md)

### [三维量子 Heisenberg 铁磁体 · 磁化的 Dyson T⁴ 项](https://github.com/SRestia/heisenberg-dyson-t4)

[v2 · S18](scoring-v2.md#收藏册怎样读)　**105.5** · 6-low　·　100%，依赖未评审预印本，无 Lean

简单立方最近邻量子 Heisenberg 铁磁体，每条边计一次，固定自旋 S。先取热力学极限，再取零场右导数定义自发磁化 m_S(T)，最后降温。扣除精确晶格色散的完整理想磁振子密度 ρ_free 后，lim [S−m_S(T)−ρ_free]/T⁴ = 3ζ(3/2)ζ(5/2)/(512π³S⁵)·(1+α/(3S)+4Γ/(3(2S−Γ)))，α、Γ 为格点 Green 函数常数（S=1/2 时括号 1.6473926582…）。这是 Dyson 1956 预言的首个自旋波相互作用项；系数与按 Dyson 散射方程保留格点积分精确求解所得相同，Dyson 文中的 1.68 来自舍入输入。

外部输入是 OpenAI 的 P（自发磁化，2026-09-24）与 O（Bloch 定律首个格点修正，2026-10-05）中列明的命题，均未经同行评审；附录 A 与 §2.4a 另证 P 的钉扎输入，两条路线互不依赖。

证明由 GPT 写成。GPT 与 Claude 各自独立终审：GPT 判通过，Claude 判小修可通过；GPT 按 Claude 的 11 组小修修订，Claude 轻度核对后发布。发布前 GPT、Claude 两家查新未见在先严格证明；Goel（2026-12-17）明列 T⁴ 磁化项为开放问题。v1.0 是中文稿，v1.1 为英文版。

[论文 PDF](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/paper/heisenberg-dyson-t4.pdf) · [Zenodo v1.1](https://doi.org/10.5281/zenodo.25665908) · [核验记录](https://github.com/SRestia/heisenberg-dyson-t4/blob/main/verification/README.md)

### [三维拟正则映射 · 锐高阶可积指数](https://github.com/SRestia/quasiregular-sharp-integrability-3d)

[v2 · S19](scoring-v2.md#收藏册怎样读)　**103.8** · 6-low　·　100%，无 Lean

设 f∈W^{1,3}_loc 几乎处处满足 |Df|³ ≤ K det Df（算子范数）。对每个 p<3K/(K−1) 有 f∈W^{1,p}_loc，不要求单射。指数最优，端点一般不成立。这是 [arXiv:2210.14141](https://arxiv.org/abs/2210.14141) 式 (1.6) 所列外伸缩猜想的三维情形，二维由 Astala 于 1994 年证明。

方法把 [arXiv:2609.28311](https://arxiv.org/abs/2609.28311) 的二维 L² 投影推广到三个分量同时投影，并与余子式配对。不包括 Gehring 1973 年按最大伸缩表述的指数、Martin 综述中低于 3 的初始指数，以及四维以上。

Claude（Opus 5.6）找到路线并写出原证明，GPT 独立终审通过并写出修订稿，关键矩阵引理的恒等式另有符号验算。发布前三家查新均未见在先证明。105 是 v1 筛选分。v1.0 是中文稿，v1.1 为英文版。

[论文 PDF](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/paper/quasiregular-sharp-integrability-3d.pdf) · [Zenodo v1.1](https://doi.org/10.5281/zenodo.25665910) · [核验记录](https://github.com/SRestia/quasiregular-sharp-integrability-3d/blob/main/verification/README.md)

## 第五层

### [Pólya–Szegő 屈曲猜想 · 全维体积比较与等号刻画](https://github.com/SRestia/polya-szego-buckling)

[v2 · S14](scoring-v2.md#收藏册怎样读)　**94.8** · 5-high（贴 94 线）　·　100%，无 Lean

对每个 n≥2，等体积下球使第一夹持屈曲载荷最小。**v3 第 6 节定理 6.1** 给出等号的充要条件。局部 Lipschitz 区域中只有球取等号。一般开集允许从球内去掉相对闭的零 (2,2) 容量集，取等时第一屈曲特征值单重。

Dai–Sun–Zhang 已给出 2–47 维的等号分类；n≥48（含等号）也由他们先完成：[arXiv:2612.19973](https://arxiv.org/abs/2612.19973)，2026-12-12 提交，早于我们约一天。本稿是在其预印本公开前独立得到的，属**独立重新发现**，不主张优先权。

GPT 从有理 Hessian 校正反推非线性能量。Claude 发现初版 Jensen 常数的符号错误，并复核了 v2 的修正和全维证书。v3 利用严格行列式界确定球心，新增证明由 GPT 内部复核，五个原脚本隔离复跑一致。v3 等号部分另经 Claude（Opus 5.5）独立审稿，结论闭合无缺口。尚未同行评审。第三道第 5 层结果（独立重新发现）

[英文论文 v4](https://github.com/SRestia/polya-szego-buckling/blob/main/paper.pdf) · [等号证明](https://github.com/SRestia/polya-szego-buckling/blob/main/rigidity.tex) · [Zenodo v4](https://doi.org/10.5281/zenodo.25223647) · [Zenodo v3](https://doi.org/10.5281/zenodo.25166494) · [Zenodo v2](https://doi.org/10.5281/zenodo.25163131) · [核验说明](https://github.com/SRestia/polya-szego-buckling/blob/main/CHECKS.md) · [补充复跑记录](https://github.com/SRestia/polya-szego-buckling/blob/main/RIGIDITY-REPLAY.txt)

### [Levin–Luczak–Peres 猜想 1 · 点传递图上 Ising 的 cutoff](https://github.com/SRestia/peres-cutoff-ising-transitive)（Pure）

[v2 · S13](scoring-v2.md#收藏册怎样读)　**92.1** · 5-medium（贴 94 线）　·　100%，无 Lean

肯定：有限点传递图上零场铁磁 Ising 热浴 Glauber 若 t_mix = O(n log n)，则有最坏初态 TV cutoff（离散窗口 O(n)，连续时间窗口 O(1)；度数、耦合可变，允许不连通；常数不可构造）。

证明由 GPT-6.3 写。

核心经两家非作者厂商三路独立核验；整稿分五段由不带作者上下文的 6.3 新会话复核，neon 另核两段，每路埋雷全被抓，此外只有小问题，已改。文献逐条核对无误，假设审计认定完整覆盖原猜想，引用追踪查新（约 460 条）未见在先证明。最后一步用到的 Pedrotti–Salez 定理特例已在附录 B 自证并另行埋雷复核。未同行评审，唯一未评审的依赖是本方 LPW §26.1 问题 4 v1.2 预印本。第二道第 5 层结果

[英文论文](https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/paper/peres-cutoff-ising.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25114386) · [核验记录](https://github.com/SRestia/peres-cutoff-ising-transitive/blob/main/verification/README.md)

### [四面体与立方八面体的最密平移堆积](https://github.com/SRestia/translative-tetrahedron-packing)

[v2 · S20](scoring-v2.md#收藏册怎样读)　**90.2** · 5-medium　·　100%，计算机辅助，无 Lean

任意平移中心集下，四面体的最大堆积密度为 18/49，立方八面体为 45/49，两者均由格堆积达到。对应宗传明 2012 年的猜想（[arXiv:1208.0420](https://arxiv.org/abs/1208.0420)）。2018 年 Conjecture A 的正八面体一项（18/19）、允许转动的堆积和最优结构的唯一性不在范围内。

证明给出一个紧支撑函数，由三次 B 样条平移组成，按对称性计有 420 个有理系数，使 Cohn–Elkies 线性规划界取等。两项符号条件由两个精确整数程序验证。此前最强上界是 Houlberg 2026-12-21 的 0.367565074 与 0.918912684。

Claude（Opus 5.6）找到函数与证书并写出原证明，GPT 独立终审，把原稿中依赖浮点估计的两处检查换成精确程序，并写出修订稿，Claude 在发布前重跑通过。三家查新均未见在先的精确结果。

v1 评分取三家均值（GPT 102、Claude 86、Gemini 83），分歧较大。题库原先只有 GPT 一家的 102 分，标为 6-low，补齐后归入 5-medium。

[论文 PDF](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/paper/translative-tetrahedron-packing.pdf) · [证书与验证程序](https://github.com/SRestia/translative-tetrahedron-packing/tree/main/certificate) · [Zenodo v1.0](https://doi.org/10.5281/zenodo.25513164) · [核验记录](https://github.com/SRestia/translative-tetrahedron-packing/blob/main/verification/README.md)

### [Rayleigh 夹持板猜想 · 全维体积比较与等号刻画](https://github.com/SRestia/rayleigh-clamped-plate)

[v2 · S15](scoring-v2.md#收藏册怎样读)　**89.2** · 5-medium（贴 88 线）　·　100%，无 Lean

对每个 n≥2，有限正体积开集的夹持板第一特征值不小于等体积球的值。**v2 第 6 节定理 2** 给出等号的充要条件。局部 Lipschitz 区域中只有球取等号。一般开集可以从球中去掉相对闭的零 H² 容量集合，取等时第一特征值单重。

Rayleigh 于 1877 年提出平面问题，n=2、3 于 1995 年解决，n=4、5 已有 Suragan 和 Dai–Sun–Zhang 的工作。n≥6（含等号刻画）由 Dai–Sun–Zhang 先完成：[arXiv:2612.19965](https://arxiv.org/abs/2612.19965)，2026-12-12 提交，早于我们约一天；我们的证明是在其预印本公开前独立得到的，属**独立重新发现**，不主张优先权。统一重证低维。

v1 由 GPT-6.3 从球上模态重建非线性能量，1–1500 维用 Arb 逐维验证，n≥1500 用两份统一证书。Claude（Opus 5.5）两路复核覆盖 v1。v2 由 GPT 利用局部平方余项确定球心，沿用原证书，经 GPT 内部复核和第三路 Claude 独立审稿，结论闭合无缺口。尚未同行评审。**第一道第 6 层结果（独立重新发现）**

[英文论文 v3](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rayleigh.pdf) · [等号证明](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/rigidity.tex) · [Zenodo v3](https://doi.org/10.5281/zenodo.25223605) · [Zenodo v2](https://doi.org/10.5281/zenodo.25166087) · [Zenodo v1](https://doi.org/10.5281/zenodo.25164964) · [核验记录](https://github.com/SRestia/rayleigh-clamped-plate/blob/main/verification/README.md)

### [LPW §26.1 问题 4 · 传递图上 Ising 的弛豫与混合](https://github.com/SRestia/lpw-q4-ising-transitive)（Pure）

[v2 · S12](scoring-v2.md#收藏册怎样读)　**87.7** · 5-low（贴 88 线）　·　100%，无 Lean

肯定：在所有连通点传递图上（温度、度数可任意变化），t_rel = O(n)、t_mix = O(n log n)、磁化率有界三者等价；另给定量下界 t^c_mix ≥ (½−o(1))·log(2χ)/log 9·log n。正向接近谱独立性一线的已知结果，新的是逆向（v1.1 补充了与先行工作的关系，v1.2 去掉了 β·deg(G) 有界的限制）。第一道第 5 层结果

[英文论文](https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/paper/lpw-q4-ising.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25030288) · [复核记录](https://github.com/SRestia/lpw-q4-ising-transitive/blob/main/verification/review.md)

## 第四层

### [Ball 弧界表 · 十一阶射影平面的最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11)

76 · 4-high　·　100%，无 Lean

89 点构造已知。本文排除 90 点，将最大值确定为 89，等价地确定三重阻塞集的最小基数为 44。

[英文论文](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/paper/ball-m9.pdf) · [中文证明](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/docs/proof.zh.md) · [有限算术复算](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/BUILD.md) · [既有文献](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/verification/literature.md)

### [Kourovka 17.78 · Macedońska 的群簇问题](../problems/claude-round10/kourovka-17-78/)

72 · 4-medium　·　100%，无 Lean

肯定：对每个素数 p，存在有限生成的周期群 W_p（因而没有自由子半群），它生成的簇是真簇且包含 𝔄_p𝔄。取 17.79 已知答案给出的群 H，W_p = C_p wr H。

[公开仓库](https://github.com/SRestia/kourovka-17-78) · [英文论文](https://github.com/SRestia/kourovka-17-78/blob/6c29997b20cfccf98ac1de85e62aaa95fb2060a2/paper/macedonska-17-78.pdf) · [证明](../problems/claude-round10/kourovka-17-78/proof.md) · [GPT 90% 复核](../problems/claude-round10/kourovka-17-78/GPT回答_Kourovka-17.78_90复核.md) · [GPT 终审](../problems/claude-round10/kourovka-17-78/GPT回答_Kourovka-17.78_终审.md) · [终审前重查](../problems/claude-round10/kourovka-17-78/终审前重查-2026-12-06.md)

### [Kourovka 11.63 · Moldavanskiĭ 的单关系群问题](https://github.com/SRestia/kourovka-11-63)

66 · 4-low　·　100%，带经典前提

带挠单关系群中，与全体挠元生成的子群交平凡的任意子群都是自由群。

[Zenodo 预印本](https://doi.org/10.5281/zenodo.24855517) · [英文论文](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf) · [中文证明](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/docs/proof.zh.md) · [Lean 推导与所列经典前提](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/proof/Moldavanskii1163/Final.lean)

### [Kourovka 9.71 · Fomin 的双传递群问题](https://github.com/SRestia/kourovka-9-71)

66 · 4-low　·　100%

构造可数无限双传递群，其点稳定子局部可解，而该群在任意域上的有限维表示都平凡。

[英文论文](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf) · [中文证明](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/proof/Fomin971/Final.lean)

### [22 阶极大正交拉丁方对 2-maxMOLS(22)](../problems/claude-round10/mols22-maxpair/)

64 · 4-low　·　100%，无 Lean

Danziger–Wanless–Webb 2011 定理 1.1 留下的最小例外阶。给出一对 22 阶正交拉丁方，并证明没有拉丁方同时与两者正交。

[公开仓库](https://github.com/SRestia/maximal-mols-22) · [英文论文](https://github.com/SRestia/maximal-mols-22/blob/543ca2a0f8036f30a63227554eaf0dfba552e115/paper/maximal-mols-22.pdf) · [证明](../problems/claude-round10/mols22-maxpair/proof.md) · [显式方阵](../problems/claude-round10/mols22-maxpair/FOUND_pair.txt) · 无精确覆盖与清单完备性两段证书均经 drat-trim 检查（[报告](../problems/claude-round10/mols22-maxpair/complete/report.md)） · [GPT 终审](../problems/claude-round10/mols22-maxpair/GPT回答_MOLS-22_终审.md) · [终审前重查](../problems/claude-round10/mols22-maxpair/终审前重查-2026-12-06.md)

## 第三层

### [孙智伟猜想 4.8(i) · 错排积和同余](https://github.com/SRestia/sun-permanent-4-8-i)

60 · 3-high（GPT 另评 48 与 74）　·　100%，带文献前提

对每个奇素数，无符号错排积和模 p 等于 $1-2(-1)^{(p-1)/2}$；并给出带不动点权的多项式公式。

[英文论文](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/paper/sun-4-8-i.pdf) · [中文证明](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/docs/proof.zh.md) · [Lean 推导（两条显式文献前提）](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/Sun48.lean)

### [Chen–Lin 的路径翻转阈值问题 6.2](https://github.com/SRestia/chen-lin-flip-threshold)

58 · 3-high（校准点）　·　100%，原作者在先

Chen 和 Lin 求得精确下极限 $(1-4/\pi^2)/2$ 时已完成自己的 Lean 证明。本项目在不知情时独立得到同一结论，并自行编写了另一份 Lean 证明。

[原作者的公开稿](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) · [独立证明与核验记录](../problems/research-portfolio/proof-examples.md)

### [Kourovka 8.23 · Kovács 的二面体群问题](https://github.com/SRestia/kourovka-8-23)

58 · 3-high　·　100%

给出两个二生成无限可解群。它们的直积有一个子群满射到 18 阶二面体群，两个因子中都没有这样的子群。

[预印本](https://doi.org/10.5281/zenodo.24828141) · [中文构造与证明](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/proof/KovacsFinal.lean)

### [Kourovka 18.105 · Wilson 的形式幂级数理想问题](https://github.com/SRestia/kourovka-18-105)

55 · 3-high　·　100%

对每个素数 $p$，在 $\mathbf F_p$ 上可数变量的全系数形式幂级数环中，零常数项理想 $I$ 含有真子理想 $U$，满足 $U+I^2=I$。

[预印本](https://doi.org/10.5281/zenodo.24828360) · [有限代入证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md) · [分次坐标证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/graded-proof.md) · [原题 Lean 定理](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/proof/WilsonFinal.lean)

### [孙智伟猜想 5.1(ii)、(iii) · 截断 Jacobi 符号行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1)

55 · 3-high　·　100%

当 n ≡ 3 (mod 4) 时，φ(n)/2 整除行列式；当 n ≡ 3 (mod 8) 时，商是整数平方。第 (i) 问由 Li–Yan 证明。

[英文论文](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/paper/sun-5-1.pdf) · [中文证明](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/docs/proof.zh.md) · [原题两问的 Lean 定理](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/Sun51.lean)

### [Elizalde 的 Dyck 路径对称度猜想 6.2](../problems/arxiv-2002.12874/)

52 · 3-medium（校准点）　·　100%

据已核查的来源，这是原题两项结论的首个公开记录的完整形式化证明。生成函数满足五阶、系数次数至多 27 的微分方程，并且在 ℚ(s,z) 上不代数。

[完整 Lean 定理](../problems/arxiv-2002.12874/ElizaldeSolution.lean)、[内核复算说明](../problems/arxiv-2002.12874/lean-check.md)、[最低阶的独立区间证明](../problems/arxiv-2002.12874/minimal-order.md)
