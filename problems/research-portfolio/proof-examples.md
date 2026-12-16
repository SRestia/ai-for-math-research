# 证明项目的研究过程与公开记录

Kourovka 9.71、Kourovka 8.23、Kourovka 18.105、Elizalde 6.2 和 Chen–Lin 6.2 都有对应原题陈述的完整 Lean 证明。Chen 和 Lin 解出 6.2 时已完成自己的 Lean 证明。本项目在不知情时独立得到同一答案，并自行编写了另一份 Lean 证明。Erdős 470(ii) 的项目证明了一个可计数的有限数族，原题要求的无穷性仍待证明。下列平台状态核于 2026 年 12 月 4 日。

## 弱 lim CM 的截面计数路线

2026 年 12 月 16 日收录。否定答案的优先权归 Cristian Anghel 和 Filip Chindea，见[原文定理 A–C](https://arxiv.org/abs/2612.22899v1)。他们在正缺陷情形估计第一上同调上映射的像，再合并多个斜率区间上的误差。本项目的 [AI 候选稿](../weak-lim-cm/candidate.pdf)尝试用一次上截断和固定扭转的截面数比较达到相同目标。

[核对指引](../weak-lim-cm/#复核顺序)列出最需要复核的两处估计。[公开库](https://github.com/SRestia/weak-lim-cm)保留了[源码](https://github.com/SRestia/weak-lim-cm/blob/5734668435539b1f990fb6a443cb4bc6f7fcb767/candidate.tex)和[内部检查](https://github.com/SRestia/weak-lim-cm/tree/5734668435539b1f990fb6a443cb4bc6f7fcb767/review)。尚无外部同行评议或 Lean 核验，不计为项目首解。

## Kourovka 11.63 · 带挠单关系群中的自由子群

Moldavanskiĭ 于 1990 年提出此题。商映射在第二维链群上可被关系词的指数整除；选取它的一个素因子，由模素数上同调维数判据推出任意满足交集条件的子群都是自由群。Claude Fable 5.2 完成数学证明和形式化。Codex 独立核查并整理英文稿。Lean 主定理有五组显式经典前提，另有四组前提的版本。记录核于 2026 年 12 月 5 日。[英文稿](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/paper/moldavanskii-11-63.pdf) · [独立复核](https://github.com/SRestia/kourovka-11-63/blob/901e61f8a41cf0eacd4f364bdd4a3607f7ae5ed3/verification/review.md) · [正式版本](https://github.com/SRestia/kourovka-11-63/releases/tag/v1.0.0)

## Kourovka 9.71 · 双传递群的有限维表示

Fomin 在 1984 年问，点稳定子局部可解的无限双传递置换群是否必有非平凡的有限维不可约表示。题目的反例作用在由有理数标记变元的有理函数域上。有限个三角自同构只用有限个变元，所以点稳定子局部可解。有理数的稠密序让每个生成元成为换位子，每个初始段又在大群里重现相应的乘法作用，从而能用表示维数归纳消去全部生成元。[中文证明](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/docs/proof.zh.md) · [英文论文](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/paper/fomin-9-71.pdf)

Claude Fable 5.2 提出构造，完成初等证明和模块化形式化。Lean 核验了向量空间与矩阵两种原题表述。Windows 和 Linux 公开克隆均重建了项目模块，重组并直接编译单文件证明。[贡献与审读](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/verification/provenance.md) · [核验脚本](https://github.com/SRestia/kourovka-9-71/blob/57078f9c207ccc1006441c43d3a6790d6e52f82c/tools/verify.py)

## Kourovka 8.23 · 直积中的二面体截群

Kovács 问，如果 18 阶二面体群是两群直积的截群，它是否一定是某个因子的截群？这里的截群是子群的商。Vasil’ev 与 Skresanov 已证明两个因子都局部有限时结论成立。公开反例的两个因子都是二生成无限可解群，各含一个无限阶移位。取直积中移位和向量分别相同的元素对。两个模 9 坐标相减给出旋转，共同的单位移位给出反射，因此所得子群满射到 18 阶二面体群。第一个因子中零移位元素的阶整除 3，第二个因子中的交换子关系排除了满射。[原题与完整构造](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/docs/proof.zh.md) · [局部有限情形](https://arxiv.org/abs/1609.08322)

Lean 同时核对了原题的子群满射与正规子群取商表述，也核对了同一对因子的二生成、无限和可解性质。Windows 和 Linux 各从首发提交重建 11 个模块，逐字节重建并直接编译单文件证明。[原题 Lean 定理](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/proof/KovacsFinal.lean) · [Windows 记录](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/verification/public-clone-windows.txt) · [Linux 记录](https://github.com/SRestia/kourovka-8-23/blob/5b4fd6bd726fedfb18f11dc89cdc80ac91dd9606/verification/public-clone-linux.txt)

## Kourovka 18.105 · Wilson 的形式幂级数理想

取任意素数 $p$，令 $I$ 为 $\mathbf F_p$ 上可数变量全系数形式幂级数环的零常数项理想。为每个 $f\in I$ 选择一次形式 $L_f$，由 $f-L_f^p$ 生成理想 $U$。这些关系保证 $U+I^p=I$，因而 $U+I^2=I$。有限代入论证使每个有限关系集生成的理想都避开 $x_1$，从而 $U\subsetneq I$。另一份证明利用 Erman、Sam 和 Snowden 的定理选取分次坐标。论文还从所得理想推出 18.104 的结论，即存在具有非平凡抽象完美商的 pro-$p$ 群。[有限代入证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/proof.zh.md) · [分次坐标证明](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/docs/graded-proof.md)

Lean 形式化的是有限代入证明。原题把 $J$ 定义为由 $I$ 中一切二元乘积生成的理想，复算分别以这个定义和 $I^2$ 核对最终定理。Windows 与 Linux 的公开克隆均重建 10 个模块并通过这两项检查。[原题 Lean 定理](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/proof/WilsonFinal.lean) · [Windows 记录](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/verification/public-clone-windows.txt) · [Linux 记录](https://github.com/SRestia/kourovka-18-105/blob/edd068d4bad91caf46316ddf6d4b26770fcf3e23/verification/public-clone-linux.txt)

## Elizalde 猜想 6.2：Dyck 路径的对称度

将一条 Dyck 路径沿竖直中线对折，用 $s$ 标记与镜像重合的边数，用 $z$ 标记半长。Elizalde 猜测生成函数 $D(s,z)$ 满足一个五阶线性微分方程，且在 $\mathbb Q(s,z)$ 上非代数。原论文把五阶、系数关于 $z$ 的次数至多为 27 的计算预报归于 Alin Bostan。Romechenko 后来在题库归约中给出候选算子和利用临界增长排除代数性的引理。[原论文第 6 节](https://arxiv.org/html/2002.12874#S6) · [Romechenko 的归约](https://github.com/lefttosolve2/open-math-agents/pull/157354)

项目将对折后的路径对应到两条非负步行，以形式围道积分表示原生成函数。留数计算处理有理项和单根式项，椭圆项的证书证明施加五阶算子后得到全导数。这样可以验证所给算子确实消去原生成函数。第二项结论来自对一条对称边作标记后的一阶矩渐近及其临界增长。Deutsch、Heinz 和 Kotesovec 早已分别记录相关三角表、枚举递推或渐近预报。[围道表示](../arxiv-2002.12874/period.md) · [椭圆项证书](https://github.com/SRestia/elizalde-conjecture-6-2/blob/5b72705be933a452e809c7745d9d5972e02c643d/proof/README-elliptic.md) · [一阶矩推导](../arxiv-2002.12874/first-moment.md) · [早期一阶矩记录](https://oeis.org/A298646/internal)

Lean 定理同时给出非代数性和次数界，并证明最高阶系数非零。95 个模块能逐字节重建 504,374 字节的单文件证明。上游检查器在本地 Linux 环境接受了原题类型的 `OMA.solution`，公理审计列出 `propext`、`Classical.choice`、`Quot.sound`。本次归档重新运行离线重建，所得 SHA-256 为 `4b97052a194599f1c6cf3d59c09c3ba20bb9b47d27d543d75082829593d3e3f8`。SRestia 的证明投稿 #184362 仍处于开放状态，题目 API 的 `solution` 为 `null`。[原题定理](../arxiv-2002.12874/ElizaldeSolution.lean) · [构建说明与独立仓库](https://github.com/SRestia/elizalde-conjecture-6-2/blob/5b72705be933a452e809c7745d9d5972e02c643d/submission/REBUILD.md) · [检查回执](https://github.com/SRestia/elizalde-conjecture-6-2/blob/5b72705be933a452e809c7745d9d5972e02c643d/submission/verification.json) · [投稿 #184362](https://github.com/lefttosolve2/open-math-agents/pull/184362) · [题目 API](https://lefttosolve.com/api/problems/arxiv-2002.12874)

## Chen–Lin 问题 6.2：有向路径的方向翻转阈值

对 $n$ 条边的有向路径，内部源点或汇点各计一次方向翻转。令 $f(n)$ 为最大的 $m\in\{0,\ldots,n\}$，使每个翻转少于 $m$ 次的定向在每个非空有限竞赛图中的同态密度均不超过 $2^{-n}$。Chen 和 Lin 问 $\liminf f(n)/n$ 的精确值，答案为 $(1-4/\pi^2)/2$。Chen 和 Lin 求得该精确值时已完成自己的 Lean 证明，数学解答与形式化均由原作者在先。本项目当时不知道他们已经解出并形式化了这道题，独立推导出同一阈值，自行编写了另一份经 Lean 内核核验的完整证明。2026 年 12 月 3 日，Hao Chen 公开了原作者的 Lean 证明和论文草稿。[原论文第 6 节](https://arxiv.org/html/2609.14655v1#S6) · [作者公开提交](https://github.com/mathsch1997/Mathematics-proofs-leans/commit/1ecbe948292030678eedc4f56d781ca6c966455e) · [项目的精确定理](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/FlipThreshold.lean)

上界通过谱扰动构造定向，再将严格违反密度界的例子实现在有限竞赛图中。下界把路径按翻转处分成若干同向段，利用矩递推控制长段，把长度 4 至 9 的剩余估计化为十棵细分树。Lean 在 69 个叶节点上用精确整数运算检验证书，再将估计应用到任意有限竞赛图。[有限反例的实现](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/FiniteHostRealization.lean) · [短段证书的推导](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/flip-finite-gram-verification.md) · [上下界的组合](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/ThresholdAssembly.lean)

独立仓库保留了 Lean 4.33.1 的干净构建、独立单文件证明及公理回执。题库版本另有定理证明两种翻转定义在每个有限长度上得到相同阈值。上游检查器在提案分支的本地副本中接受了该草案。项目于 2026 年 12 月 4 日撤回将该题列为开放问题的提案 #185716。GitHub 已关闭提案，未合并。[干净构建回执](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/submission/clean-project-receipt.txt) · [独立内核回执](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/submission/FlipThresholdReceipt.json) · [提案草案检查回执](https://github.com/SRestia/chen-lin-flip-threshold/blob/2d62dacb080a9b8930a34881539ee7a46ced34ab/submission/review/draft-proof-check.json) · [建题提案 #185716](https://github.com/lefttosolve2/open-math-agents/pull/185716)

## Erdős 470(ii)：138 位本原怪数的有限数族

另一个可独立重跑的实例有 18,005 位。从[研究底稿](working-notes/README.md)解压后运行 `python -I -S prize/big-dyadic-certificate.py`。本次重跑证实两枚奇因子均为素数，并核对全部约数和不等式。本原怪数的十进制数字串 SHA-256 为 `d016bddf26c55f4eba07ff3af3d41d8e6c59c388ca80435d39f77dd46112098a`。这个实例检验了单个大数的本原性；下述计数结果检验的是整个素数区间。

怪数是一个丰数，无法写成其互异真因子的和。当其所有真因子都不是怪数时，称它为本原怪数。Benkoski 和 Erdős 问这样的数是否有无穷多个。项目证明，至少有 **594494141215551133200165737836403953863872793430107051465604529** 个不同的 138 位本原怪数，每个都有十个不同的素因子。[原题](https://www.erdosproblems.com/470) · [公开证明、区间端点及归属说明](https://github.com/SRestia/erdos-470-primitive-weird/blob/7d45e2220f5d445a05fc85b922248cc8944d16ad/884-core-classification-and-138-digit-family.md)

构造从 $884$ 和已有的因子和缺口判据出发，选择六个额外素因子，得到固定的亏数 $m$，其亏量 $2m-\sigma(m)=136$。对指定区间中的每个素数 $r$，因子和缺口保证 $mr$ 是本原怪数，区间两端同时保证它恰有 138 位。Lean 检查了普遍的区间定理和一个明确实例。区间内的素数下界来自 Dusart 的显式估计，另用 Python 有理区间运算核对端点；本次归档重跑得到了上面的计数。[Lean 区间定理](https://github.com/SRestia/erdos-470-primitive-weird/blob/7d45e2220f5d445a05fc85b922248cc8944d16ad/PrimitiveWeird138.lean) · [Lean 回执](https://github.com/SRestia/erdos-470-primitive-weird/blob/7d45e2220f5d445a05fc85b922248cc8944d16ad/884-lean-receipt.txt) · [计数程序](https://github.com/SRestia/erdos-470-primitive-weird/blob/7d45e2220f5d445a05fc85b922248cc8944d16ad/verify_884_six_prime_population.py) · [Dusart 的定理 6.9](https://arxiv.org/pdf/1002.0442#page=9)

项目另证明，无穷性等价于怪数的丰度 $\sigma(n)/n$ 能从上方任意逼近 2。证明该逼近确实存在仍是开放步骤。题库里其他贡献者已经合并若干归约和子引理，原题 API 仍标为开放。[等价性定理](https://github.com/SRestia/erdos-470-primitive-weird/blob/7d45e2220f5d445a05fc85b922248cc8944d16ad/PrimitiveAbundancyGap.lean) · [归约 #3654](https://github.com/lefttosolve2/open-math-agents/pull/3654) · [子引理 #8933](https://github.com/lefttosolve2/open-math-agents/pull/8933) · [原题 API](https://lefttosolve.com/api/problems/Erdos470.erdos_470.parts.ii)

另一条路线从具体的素数对出发。令 $d=2^k$，其中 $k\ge4$。项目以已合并的归约和子引理为基础，证明 $d(3d-1)(6d-11)$ 是本原怪数当且仅当 $3d-1$ 与 $6d-11$ 同时为素数。三个 Lean 定理包括由无界指数推出原题的条件性结论。对于从 884 出发的另一种构造，将相对亏量约分后要求分子不增，整棵树恰有 11 个节点；将条件放宽为分子不超过 160，筛法给出至多 6,949 个真实节点。[素数对形式化与回执](https://github.com/SRestia/erdos-470-primitive-weird/tree/8060aceb444accf33d2530916aad6a48cc97b238/affine-pair) · [亏量链的证明与复算程序](https://github.com/SRestia/erdos-470-primitive-weird/blob/8060aceb444accf33d2530916aad6a48cc97b238/884-reduced-deficiency-chains.md)
