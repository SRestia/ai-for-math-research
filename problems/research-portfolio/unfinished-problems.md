# 尚未完成的研究 · 2026 年 12 月 6 日

前两节的八条都有本项目留下的构造、证明草稿或计算，第三节是 Claude 第十轮新增的四题。前四条由 Codex 主攻，Claude 在第九轮重跑了交接检查并审视剩余情形。后四条记录 Claude 的工作，其中 Boyer 第 6 题也有 Codex 更早的构造。这里的状态指项目做到哪一步。先前已有专题的赏金题与早期问题见[文末索引](#早期研究与选题记录)。

## Codex 推进、Claude 回看的四题

| 问题 | 已经得到什么 | 接手时先看什么 |
|---|---|---|
| **Kourovka 18.20 · 半比例特征标**。有限群的两个不可约复特征标若在两个互补的正规子集上分别成比例，次数必相等吗？ | 项目留下了对所有有限亚阿贝尔群的证明。在四维五元权空间上，对 647 个不可约线性作用逐一核对，次数比 2∶1 的 2,977 对候选不同权轨道均被排除，4∶3 没有大小匹配的候选。 | 同一权轨道仍可能出现，两个特征标核不同的情形也有待处理。Claude 提议先对正规子群的每个陪集分别求和。Lean 文件核对的是逐点比值判据。[亚阿贝尔群证明](evidence/unfinished/k18-20/metabelian.md) · [轨道检查](evidence/unfinished/k18-20/verify_orbits_625.py) · [Lean 判据](evidence/unfinished/k18-20/CharacterRatios.lean) |
| **Croot–Lev 7.17 · 循环群上的 Hamilton 圈**。在模 $m$ 的剩余类上，当 $x+y$ 属于指定四元集时连接不同的 $x,y$。图连通时总有经过每个顶点恰一次的圈吗？ | 模数 4 至 24 的全部 51,421 个连通输入有圈证书，仿射等价下共 591 类。分块构造还证明了当四元集为 $\{0,1,3,4\}$ 时，每个 $m\geq5$ 都有圈。 | 素数模数下，四个颜色可随模数变化。固定颜色的构造在这里不够。可先研究每次删一个颜色都破坏 Hamilton 性的四元集。[分块构造](evidence/unfinished/croot-lev/blocks.md) · [圈证书](evidence/unfinished/croot-lev/cycles.jsonl) · [核验器](evidence/unfinished/croot-lev/verify_cycles.py) |
| **Alspach–Rosenfeld · 平面立方图的棱柱**。对简单、三连通、三正则平面图 $G$，能否把 $G\mathbin{\square}K_2$ 的全部边分成两个 Hamilton 圈？ | plantri 枚举输出中，至多 16 个顶点的 306 个底图各有一对显式圈。逐边核验两圈覆盖性与不交性。项目另给出了把底边换成奇数档梯子后延拓分解的方法。 | 看一个孤立的方形面。两种平滑都可能遇到端口同色的障碍，需要证明至少一种能与外部的分解匹配。有限清单的覆盖范围依赖 plantri 的枚举。[306 对圈及对照](evidence/unfinished/prisms/decompositions-4-16.jsonl) · [逐边核验器](evidence/unfinished/prisms/verify_witnesses.py) |
| **Newman · 有符号分拆**。为每个部件大小及其重数赋一个符号，能否让每一阶分拆的带符号总和都在 $\{-1,0,1\}$ 中？ | 两张截断表各有 602 个符号，直到 120 次均满足目标。对某些按素数进赋值选择的行，项目得到了系数增长下界，也写出了另一种增长较慢、系数仍无界的随机选行构造。 | 原题允许每一行的符号任意变化。肯定答案需要任意深度均有见证，否定答案可以是一份在某个深度无解的完备证书。[增长估计](evidence/unfinished/newman/growth.md) · [两份截断表与精确乘法检查](evidence/unfinished/newman/) |

## Claude 推进的四题

| 问题 | 工作与证据 | 尚缺的步骤 |
|---|---|---|
| **Kourovka 5.59 · 两个素数子群的乘积**。局部有限群 $G=PQ$ 中，若 $P,Q$ 分别是 $p$-群和 $q$-群，元素阶还能出现第三个素因子吗？ | Claude 写出了向无限局部有限单群的归约草稿。工作记录报告检查了 42 个有限单群或几乎单群。在所查的 Sylow 子群乘积集中，整个落入乘积集的第三素数阶循环子群仅见阶 2、3。这里附上第一批的驱动程序与输出。 | 归约与整批统计待独立复核。下一步是解释哪些第三素数阶循环群可以**整个**包含在乘积集中。在其中找到单个该阶元素只满足较弱的条件。[推导草稿](evidence/unfinished/k5-59/推导笔记.md) · [GAP 程序及第一批输出](evidence/unfinished/k5-59/) |
| **Kourovka 16.33 · 有限 $p$-群中的阿贝尔子群**。重点研究 (b) 中同阶阿贝尔子群能否选为在其正规闭包中正规。 | 草稿把问题约化到最大阶阿贝尔子群，并用奇偶筛和指数 2 扩张检查 2-群。计算报告的候选结论为，(b) 的 **2-群**反例至少有 $2^{11}$ 阶。报告中的 188 个同构型属于相关的 **21.51** 的 512 阶反例，这些群都通过了 16.33 的检查。 | 独立审查中断。接手时先核对筛法引理、扩张枚举的完备性与同构去重。三个小问均无完整解答。[引理和计算依赖](evidence/unfinished/k16-33/归约与引理.md) · [扩张程序、种子和对照输出](evidence/unfinished/k16-33/) |
| **Boyer 第 6 题 · 五阶和积幻方**。要求 25 个互异正整数的五行、五列和两条主对角线都有相同的和与积。 | Codex 的十线整数构造与十二线正实数解见旧专题。Claude 另写固定乘积的搜索程序，试跑覆盖 5,944 个乘积。保存的 350 张方阵都满足行列条件，满足全部对角条件的有 0 张。 | 所缺的是同一张整数方阵的两条合格对角线。本次试跑已停止，多周搜索没有启动。可用同一验方器直接检查新的整数候选。[早期构造](boyer.md) · [搜索程序](evidence/unfinished/boyer-6/am5.cpp) · [试跑方阵与验方器](evidence/unfinished/boyer-6/) |
| **OEIS A299322 · 交替幂塔的名次**。Barker 给出了由 2 和 3 组成的交替幂塔在全部此类数字幂塔中的名次序列，猜测其生成函数和递推式。 | Claude 从幂塔的排序推导了递推，留下中文稿与集成 Lean 草稿。数值检查重现了前 12 个交替塔的名次及通用名次规则的六个小例外。 | 交接时已通过本地快速编译，题库官方检查与独立复核尚缺。交接记录已列出另外两份在先提交。此处按独立草稿归档。[中文稿与源码](evidence/unfinished/a299322/) · [在先提交一](https://github.com/lefttosolve2/open-math-agents/pull/108694) · [在先提交二](https://github.com/lefttosolve2/open-math-agents/pull/110511) |

## Claude 第十轮新增（2026-12-06）

已完成的 m_9(2,11) = 89 由独立仓库发布；下表只列未完成的四题，全部进度与交接见 [第十轮总览](../claude-round10/README.md)。

| 问题 | 已经得到什么 | 尚缺的步骤 |
|---|---|---|
| **Ball 弧界表 m_10(2,11) · 最小二重阻塞集**。PG(2,11) 中有没有 31 或 32 点的二重阻塞集？它是"素数 p 时二重阻塞集至少 3p 点"猜想的第一个开放情形。 | 31 点不存在（局部缺项多项式加能量论证，六位核查人与裁判判成立），所以 m_10(2,11) ≤ 101。32 点归约为 210 个精确 SAT 分支，已判 78 支不可行，没有可行解。 | 其余 132 支（可加以 31 点结论为前提的剪枝）与可机检证书；31 点部分的正式稿与外部复核。[材料与思路](../claude-round10/README.md) |
| **五元线性码 [103,4,81]_5**。n_5(4,81) 是 103 还是 104？ | 等价于 PG(3,5) 中 (103,22)-弧；3、8、13 点平面情形全部排除，18 点情形 264 类中 179 类不可行，伪布尔证书覆盖 364 类。 | 18 点情形余下 85 类（8 类超时），以及证书补齐和正式稿。[材料与思路](../claude-round10/README.md) |
| **22 阶极大正交拉丁方对**。Danziger–Wanless–Webb 2011 的例外阶。 | 显式的一对，精确覆盖不存在与清单完备性两段证书均经 drat-trim 检查。2026-12-06 GPT 终审接受，记 100% | 只剩可选的 Lean。[材料](../claude-round10/mols22-maxpair/) |
| **Kourovka 17.78**。 | 肯定答案的构造 C_p wr H（H 取 17.79 的群）。2026-12-06 GPT 终审接受，记 100%。 | 只剩可选的 Lean（17.79 作显式假设）。[材料](../claude-round10/kourovka-17-78/) |

## 复算

从本页旁的 [evidence/unfinished](evidence/unfinished/) 目录运行。下面六项已从归档副本重新执行。轨道检查会下载并按 SHA-256 校验 PrimGrp 4.0.3 数据，也可把本地的 `gps5.g` 路径作为参数传入。幂塔数值检查使用 Python 包 `mpmath`。两项待复核的 GAP 研究保留了核心程序与历史输出，此次归档没有重跑其完整枚举。

```sh
python k18-20/verify_orbits_625.py
python croot-lev/verify_cycles.py
python prisms/verify_witnesses.py prisms/decompositions-4-16.jsonl
python newman/check_witnesses.py
python boyer-6/check_square.py boyer-6/job.squares.txt --quiet --require-semi
python a299322/check_structure.py
```

## 早期研究与选题记录

- **赏金题与其他专题**。Erdős #470(ii) 有确定性验证的本原怪数，仍缺无界构造。Erdős 加法与图论题、侯–曾、孙智伟、Althöfer、Boyer 其余各题，以及锦标赛树定向、四次有理导出多项式和 Roller Coaster 排列均有逐题记录。[本原怪数](proof-examples.md) · [Erdős 等赏金题](erdos-and-other-bounties.md) · [Boyer 各题](boyer.md) · [三条专题](other-gold-cards.md)
- **题面改变了路线**。Kourovka 2.22(a) 的原文给群类符号加了上划线，原拟的自由群反例失效。14.41 的无限秩字面定义与 Baumslag 的 parafree 定义有差异，按字面构造的直积候选留下了文献依赖，有限生成版本仍缺论证。OEIS A286429 留下了岛屿边界给出高度下界、用单点岛达到下界的思路，停在构思阶段。[Kourovka 原题集](https://arxiv.org/abs/1401.0300) · [A286429](https://oeis.org/A286429)
- **只到选题核验的题目**。Kotzig 的 $K_{64}$、Kimberling 驱逐问题、Erdős #734、Rüdinger 幂级数和 Erdős #592 均暂缓或撤出。Landman–Robertson 素数差、Brewster–Noel 圆染色混合、Krenn–Gu 及 KCIK 两拷贝问题的核验找到了在先工作或解答声明。仓库此前也记录了更早的 MathOverflow、OEIS 研究与未闭合的问题。[早期逐题记录](../../README.md) · [赏金题底稿](working-notes/README.md)
