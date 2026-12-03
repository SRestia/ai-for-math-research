# 研究总览 · 2026 年 12 月 4 日

本轮两个对上原题的完整证明是 **Elizalde 6.2** 和 **Chen–Lin 6.2**。前者的单文件通过了本地运行的题库官方检查器，后者是对原作者较早取得、当时尚未公开的结果的独立复现，包含我们自行编写并核验的 Lean 证明。**Boyer #4b** 已由出资人公告解决，我们的数学论证和有限计算已归档，未得到具体方阵。其他赏金线保留到各自最后一个可核验的结论。[两个证明范例](proof-examples.md) · [Boyer 七题](boyer.md)

## 按题找材料

| 研究线 | 本项目做到哪里 | 接手时读什么 |
|---|---|---|
| Elizalde 6.2 | 对原生成函数证明五阶微分方程、系数次数界和非代数性。上游解答 PR 仍开放。 | [证明链、贡献来源及核验](proof-examples.md) · [公开仓库](https://github.com/SRestia/elizalde-conjecture-6-2) |
| Chen–Lin 6.2 | 路径翻转阈值的下极限为 $(1-4/\pi^2)/2$。原作者先得到此结果，之后公开了自己的 Lean 证明；本项目独立推导同一结论并完成另一份 Lean 证明。12 月 4 日已撤回上游建题提案，未合并。 | [独立复现及时间线](proof-examples.md) · [已撤回的提案](https://github.com/lefttosolve2/open-math-agents/pull/185716) · [作者公开稿](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) |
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

- 想复用研究方法，可读两个完整证明的形成经过、一次查新漏报的纠正，以及一页可复制的单题交接模板。[研究流程](research-workflow.md)
- 想核对具体定理，先跟随题目页中的短证书和固定提交。想接续失败路线，再取研究底稿快照；其中保留原来的目录、程序、证书、阶段日志和早期判断。历史百分比是当时对全题的估计。[底稿快照与校验方法](working-notes/README.md)
- 题目状态与本轮核验日期均以 2026 年 12 月 4 日为截点。投稿、同行评议、上游合并与奖金兑付各以对应机构的记录为准。

## 本轮公开提交

| 项目 | 已推送的内容 |
|---|---|
| Elizalde 6.2 | 更正上游受理状态与公开来源链接；95 模块重建的 504,374 字节与已通过检查的单文件完全一致。[公开提交](https://github.com/SRestia/elizalde-conjecture-6-2/commit/f7ea4fa26c4f90e3f5e0810dd768819828b7b0d9) |
| Chen–Lin 6.2 | 中英文 README 和手稿注明作者在先、本项目独立复现并独立完成 Lean 证明；题库入口记录提案已撤回。重编 PDF 后已核对清单中的全部 26 个文件哈希。[公开提交](https://github.com/SRestia/chen-lin-flip-threshold/commit/4f0f658e02fd7b9f7c6bf0263bef98f1aa2404ab) |
| Erdős #470(ii) | 补入固定因子 884 的亏量链、两个仿射式同时为素数时的 Lean 判据，以及三条定理在固定环境中的成功回执。[公开提交](https://github.com/SRestia/erdos-470-primitive-weird/commit/8060aceb444accf33d2530916aad6a48cc97b238) |
