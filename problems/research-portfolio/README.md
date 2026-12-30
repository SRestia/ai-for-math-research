# 研究总览

> 本目录的历史材料按当时的难度口径阅读（早期百分制及 v1）。原审稿记录和进度不随重评改变。第五、六层现行评级见[难度标尺 v2](../../docs/scoring-v2.md)。

**2026 年 12 月 16 日增补**　[弱 lim Cohen–Macaulay 猜想](../weak-lim-cm/)（94，5-high）新增截面计数候选稿。否定答案的优先权归 [Anghel 和 Chindea](https://arxiv.org/abs/2612.22899v1)。稿件已内部复核，待外审。[证明路线对照](proof-examples.md#弱-lim-cm-的截面计数路线)

## 2026 年 12 月 6 日记录

12 月 6 日发布了 Ball 弧界表中 $m_9(2,11)=89$ 的证明及有限算术复算程序。12 月 5 日发布了 **11.63** 的肯定证明，Lean 验证从列明的经典定理到原题的推导。12 月 4 日发布了三份覆盖 Kourovka 原题的解答。**9.71** 给出 Fomin 双传递群问题的反例。**18.105** 对每个素数给出 Wilson 所求的理想。**8.23** 用两个无限可解群给出 Kovács 问题的反例。此前，**Elizalde 6.2** 的单文件证明已通过本地运行的题库官方检查器。**Chen–Lin 6.2** 的原作者解出问题时已完成自己的 Lean 证明。本项目在不知情时独立得到同一结果，并自行编写、核验了另一份 Lean 证明。**Boyer #4b** 已由出资人公告解决，我们的数学论证和有限计算已归档，未得到具体方阵。其他赏金线保留到各自最后一个可核验的结论。[证明、归属与复算](proof-examples.md) · [Boyer 七题](boyer.md)

## 尚未完成的研究

[Codex 与 Claude 的八条研究记录](unfinished-problems.md)收录 Kourovka 18.20、Croot–Lev 7.17、Alspach–Rosenfeld 棱柱、Newman 有符号分拆，以及 Kourovka 5.59、16.33、Boyer 五阶和积幻方和 OEIS A299322。每题都注明了当前证据及剩余问题。Claude 第十轮新增的 m_10(2,11)和五元码 [103,4,81]_5 列在同页末尾，材料在[第十轮目录](../claude-round10/README.md)。

## 按题找材料

| 研究线 | 本项目做到哪里 | 接手时读什么 |
|---|---|---|
| [弱 lim CM](../weak-lim-cm/) | 定理 5 通过一次上截断比较固定扭转处的截面数，定理 8、9 叙述混合特征反例。候选稿不计首解。 | [英文稿](../weak-lim-cm/candidate.pdf) · [复核顺序](../weak-lim-cm/#复核顺序) |
| [Kourovka 17.78](https://github.com/SRestia/kourovka-17-78) | 对每个素数 p，用 17.79 的已知群构造所求的有限生成周期群。 | [英文论文](https://github.com/SRestia/kourovka-17-78/blob/6c29997b20cfccf98ac1de85e62aaa95fb2060a2/paper/macedonska-17-78.pdf) · [经典输入核验](https://github.com/SRestia/kourovka-17-78/blob/main/verification/review.md) |
| [22 阶极大正交拉丁方对](https://github.com/SRestia/maximal-mols-22) | 给出一对不能添第三方的显式方阵。两段证书均已从空目录复算。 | [英文论文](https://github.com/SRestia/maximal-mols-22/blob/543ca2a0f8036f30a63227554eaf0dfba552e115/paper/maximal-mols-22.pdf) · [复算说明](https://github.com/SRestia/maximal-mols-22/blob/main/BUILD.md) |
| [Ball 弧界表 · 十一阶射影平面的最大 9-弧](https://github.com/SRestia/ball-m9-pg2-11) | 89 点构造已知。本文排除 90 点，将最大值确定为 89，等价地确定三重阻塞集的最小基数为 44。 | [英文论文](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/paper/ball-m9.pdf) · [中文证明](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/docs/proof.zh.md) · [有限算术复算](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/BUILD.md) · [既有文献](https://github.com/SRestia/ball-m9-pg2-11/blob/3e571941d782df4e39692d1c1779f9d5977f98d6/verification/literature.md) |
| [孙智伟猜想 5.1(ii)、(iii) · 截断 Jacobi 符号行列式](https://github.com/SRestia/sun-jacobi-determinant-5-1) | 当 n ≡ 3 (mod 4) 时，φ(n)/2 整除行列式；当 n ≡ 3 (mod 8) 时，商是整数平方。第 (i) 问由 Li–Yan 证明。 | [英文论文](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/paper/sun-5-1.pdf) · [中文证明](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/docs/proof.zh.md) · [原题两问的 Lean 定理](https://github.com/SRestia/sun-jacobi-determinant-5-1/blob/65933eee3819606451c2cd0d1be0cd5bac5fc32f/Sun51.lean) |
| [孙智伟猜想 4.8(i) · 错排积和同余](https://github.com/SRestia/sun-permanent-4-8-i) | 对每个奇素数，无符号错排积和模 p 等于 $1-2(-1)^{(p-1)/2}$；并给出带不动点权的多项式公式。 | [英文论文](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/paper/sun-4-8-i.pdf) · [中文证明](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/docs/proof.zh.md) · [Lean 推导（两条显式文献前提）](https://github.com/SRestia/sun-permanent-4-8-i/blob/223d2be420354ad9c32d5d49b8c68cc6e2ba553a/Sun48.lean) |
| Kourovka 11.63 | 在带挠单关系群中刻画与挠元生成子群交平凡的子群：它们都是自由群。 | [Zenodo 预印本](https://doi.org/10.5281/zenodo.24855517) · [英文稿](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf) · [显式前提与核查](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/verification/review.md) |
| Kourovka 9.71 | 在有理函数域上构造可数无限双传递置换群。其点稳定子完全且局部可解，该群在任何域上的有限维表示都平凡。 | [英文论文](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf) · [中文完整证明](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md) · [Lean 定理](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/proof/Fomin971/Final.lean) |
| Kourovka 8.23 | 显式构造两个二生成无限可解群。它们的直积有以 18 阶二面体群为商的子群，每个因子都没有这样的子群。Lean 同时验证了这两个因子的生成元、无限性与可解性。 | [中文完整证明](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md) · [修订论文 PDF](https://github.com/SRestia/kourovka-8-23/blob/d32b3272944dbc39449f83f2c726cb6566739ccc/paper/kovacs-8-23.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.24828141) |
| Kourovka 18.105 | 对每个素数 $p$，在 Wilson 的全系数形式幂级数环中构造 $U\subsetneq I$ 使 $U+I^2=I$。两份证明分别使用有限代入和分次坐标，前者已形式化。论文也给出对 18.104 的推论。 | [中文完整证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md) · [修订论文 PDF](https://github.com/SRestia/kourovka-18-105/blob/f6c3fc95c322cd32c97ef7b0b53dd47c42e432ec/paper/wilson-18-105.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.24828360) |
| Elizalde 6.2 | 对原生成函数证明五阶微分方程、系数次数界和非代数性。上游解答 PR 仍开放。 | [证明链、贡献来源及核验](proof-examples.md) · [公开仓库](https://github.com/SRestia/elizalde-conjecture-6-2) |
| Chen–Lin 6.2 | 路径翻转阈值的下极限为 $(1-4/\pi^2)/2$。Chen 和 Lin 解出时已完成 Lean 证明，数学与形式化均由原作者在先。本项目在不知情时独立再发现该阈值并完成另一份 Lean 证明。12 月 4 日已撤回上游建题提案，未合并。 | [独立再发现及时间线](proof-examples.md) · [已撤回的提案](https://github.com/lefttosolve2/open-math-agents/pull/185716) · [作者公开稿](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) |
| Erdős #470(ii)，本原怪数 | 有一个确定性验证的 18,005 位实例、一族至少含 $5.94\times10^{62}$ 个 138 位实例的有限族，以及无穷性问题的若干等价条件。笔记名中的 884 是固定因子。缺少无界构造。 | [复算路径与开放步骤](proof-examples.md) · [独立仓库](https://github.com/SRestia/erdos-470-primitive-weird) |
| Erdős 加法题 #30、#40、#41、#66，及相关 #28 | 有有限 Sidon 标尺、受限模型定理、被排除的候选反例和可复用的局部判据。每题的全称或渐近量词各不相同。 | [逐题陈述与证书](erdos-and-other-bounties.md) |
| Erdős 图与超图题 #19、#64、#161、#713(ii) | 覆盖部分有限阶与结构类，得到临界条件及局部排除；#64 的原始出价低于本轮门槛。 | [逐题边界、反例模型与出价出处](erdos-and-other-bounties.md) |
| 侯–曾、孙智伟、Althöfer | 归档覆盖表示数、同余类、Pell 附加猜想及博弈局部结构。附加命题与主悬赏分别登记。 | [三条研究线及复算命令](erdos-and-other-bounties.md) |
| Boyer #4b 六阶正立方幻方 | 独立论证由固定曲线的下降计算和 Kriz 预印本定理推出方阵存在。未求出显式点或方阵。出资人已公告 2026 年 10 月解决，细节待公布，搜索已停止。 | [构造公式、3-Selmer 枚举、验方器与公告](boyer.md) |
| Boyer 其他六题 | 三阶正立方半幻方、五阶正立方幻方、五阶双幻方、五阶与六阶和积幻方、三阶七平方数。保存了每题已覆盖的参数与原题尚缺的条件。 | [六题的定理、失败分支与检查](boyer.md) |
| 锦标赛中的树定向 | 至多七叶、直径至多 9 或至多 21 点等树族有满足全部宿主的定向。另有度数一致可积树列的证明稿及最小反例的有限归约。一般树待解。 | [三张金卡的原始证书和复算说明](other-gold-cards.md) |
| 四次有理导出多项式 | 四个互异有理根的反例若存在，其规范化临界点高度至少为 61,153。该高度的剩余纤维尚未判定。 | [筛法、例外纤维与复算范围](other-gold-cards.md) |
| Roller Coaster 排列 | 每个长度至少 13 的最大化排列，其前、后十三项各自交替。长度 28 至 32 的最大化排列数为 4、512、4、1024、4。全阶计数待证。 | [端点证书与计数程序](other-gold-cards.md) |
| Scott 基金会两项 | 选题时基金会已暂停 Freudenthal inf-sup 和 SVN 零梯度奖金。Freudenthal 已有覆盖原题的定理 2.1，SVN 有针对牵引项与惩罚参数的预印本。归档为选题查新。 | [基金会公告](https://www.people.cs.uchicago.edu/~ridg/prizes/prizes.html) · [Freudenthal 论文](https://arxiv.org/html/2609.25690v1) · [SVN 预印本](https://zenodo.org/records/23044296) |

## 早期研究

本轮还筛过 Erdős #107、#142、#593、#601、#687、#712、#1191 等题。可见的原始出价、分题差异和已知解记录在底稿的 `prize/erdos-csv-dec03/prize-audit.md`。这些条目只计作选题工作。[底稿与目录说明](working-notes/README.md)

原仓库逐题保存了 OEIS A089677、A399659，Elizalde 8.1、Krasniqi、Qi，以及 MathOverflow 369515、372353、387490、414211、441982、510001、515444、518117、518234 的结果。369515 的第二问有解，第一问和相关的 Stern 矩阵猜想各有单独的部分定理。A399659 的非 D-finite 性已由 Soni 证明，本项目给出的渐近与极点计数另列。各条目的原始证明、代码和核验范围仍从仓库首页进入。[早期逐题索引](../../README.md)

## 接手与复算

- 想复用研究方法，可读各题的证明思路、查新漏报的纠正记录，以及单题交接模板。[研究流程](research-workflow.md)
- 想核对具体定理，先跟随题目页中的短证书和固定提交。想接续失败路线，再取研究底稿快照；其中保留原来的目录、程序、证书、阶段日志和早期判断。历史百分比是当时对全题的估计。[底稿快照与校验方法](working-notes/README.md)
- 弱 lim CM 的公开版本核于 2026 年 12 月 16 日。12 月上旬记录中，11.63 核于 12 月 5 日，其他条目沿用 12 月 4 日的核验日期。投稿、同行评议、上游合并与奖金兑付各以对应机构的记录为准。

## 公开提交

| 项目 | 2026 年 12 月 16 日增补 |
|---|---|
| 弱 lim CM | [公开版本](https://github.com/SRestia/weak-lim-cm/commit/5734668435539b1f990fb6a443cb4bc6f7fcb767) 含英文稿、源码、方法对照和内部核对记录。 |

### 12 月上旬记录

| 项目 | 已推送的内容 |
|---|---|
| Kourovka 11.63 | [公开版本](https://github.com/SRestia/kourovka-11-63/releases/tag/v1.0.0) 含完整书面证明、带显式前提的 Lean 推导、两平台复算记录与负对照。 |
| Kourovka 9.71 | [首发提交](https://github.com/SRestia/kourovka-9-71/commit/07bb029598453f4f947ee949e9edf1145a6ac93c)含反例、英文稿及 7 个实质 Lean 模块。两个平台均从公开仓库克隆，复算模块、单文件、定理公理及负对照。[Windows 复算](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/verification/public-clone-windows.txt) · [Linux 复算](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/verification/public-clone-linux.txt) |
| Kourovka 8.23 | [首发提交](https://github.com/SRestia/kourovka-8-23/commit/a377c752679692f2a2a435f3fdda443b74305200)含反例、论文与 11 个 Lean 模块。公开克隆重建了全部模块与单文件证明。[Windows 复算](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/verification/public-clone-windows.txt) · [Linux 复算](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/verification/public-clone-linux.txt) |
| Kourovka 18.105 | [首发提交](https://github.com/SRestia/kourovka-18-105/commit/44e4597d163889091f501b4cec37ff397624eff0)含两份证明与 10 个 Lean 模块。公开克隆重建了全部模块，并按原题的两种理想表述核对定理。[Windows 复算](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/verification/public-clone-windows.txt) · [Linux 复算](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/verification/public-clone-linux.txt) |
| Elizalde 6.2 | 更正上游受理状态与公开来源链接；95 模块重建的 504,374 字节与已通过检查的单文件完全一致。[公开提交](https://github.com/SRestia/elizalde-conjecture-6-2/commit/f7ea4fa26c4f90e3f5e0810dd768819828b7b0d9) |
| Chen–Lin 6.2 | 建题提案已撤回。原作者解题时已完成自己的 Lean 证明，本项目在不知情时独立再发现并另写了 Lean 证明。撤案时的公开提交记录了重编 PDF 与全部 26 个文件的哈希核验。[专题库归属说明](https://github.com/SRestia/chen-lin-flip-threshold) · [撤案时的历史提交](https://github.com/SRestia/chen-lin-flip-threshold/commit/4f0f658e02fd7b9f7c6bf0263bef98f1aa2404ab) |
| Erdős #470(ii) | 补入固定因子 884 的亏量链、两个仿射式同时为素数时的 Lean 判据，以及三条定理在固定环境中的成功回执。[公开提交](https://github.com/SRestia/erdos-470-primitive-weird/commit/8060aceb444accf33d2530916aad6a48cc97b238) |
