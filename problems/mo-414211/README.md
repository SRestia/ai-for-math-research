# 有限实数集里，至少有多少个相邻差单调的子集？

给定有限实数集 $A$，把每个子集按从小到大排列。若相邻差非递减或非递增，把它计入 $W(A)$。把这两个条件改为严格递增或严格递减，得到 $S(A)$。每个子集只计一次，空集也计入。定义

$$
 W_n=\min_{|A|=n}W(A),\qquad S_n=\min_{|A|=n}S(A).
$$

**定理。** 两种定义给出相同的对数主项：

$$
\boxed{\displaystyle
\lim_{n\to\infty}\frac{\log_2 S_n}{(\log_2 n)^2}
=\lim_{n\to\infty}\frac{\log_2 W_n}{(\log_2 n)^2}=\frac14.}
$$

因此最不利的 $n$ 点集也有 $2^{(1/4+o(1))(\log_2 n)^2}$ 个这样的子集。证明只需给 $S_n$ 证下界、给 $W_n$ 证上界，因为 $S_n\le W_n$。下文的 $\log$ 都以 2 为底。

## 下界：在一侧逐层选择越来越远的点

固定 $0<\alpha<1/2$。将当前 $s$ 个点按顺序分成四块 $E_L,L,R,E_R$。两个中心块 $L,R$ 都有 $\lfloor\alpha s\rfloor$ 个点，两个边缘块平分剩余点，基数差至多为 1。保留直径较小的中心块 $K$。若保留 $L$，将右边缘 $E_R$ 记为本层候选集 $B$；若保留 $R$，就记左边缘 $E_L$。只在四块都非空时进行分割。

任意 $b\in B$ 到 $K$ 的距离**严格大于** $\operatorname{diam}K$。这是因为 $b$ 与 $K$ 之间隔着整个另一中心块，该块直径至少为 $\operatorname{diam}K$，且不同块端点之间还有正的间距。

在保留的块上重复，得到嵌套核心和两两不交的候选集 $B_0,B_1,\ldots,B_{H-1}$。固定最内核心的一点，从内到外，在每个右边缘任选一点加入，忽略所有左边缘。每次加到最右侧的新间隔都严格大于此前已选点集的直径，所以得到严格递增的间隔。不同选择给出不同子集，因为每个候选集与其他层不交。只用左边缘则得到严格递减的间隔。两种选法中，至少一种提供

$$
 \max\left\{\prod_{i:\mathrm{右}} |B_i|,\ \prod_{i:\mathrm{左}} |B_i|\right\}
 \ \ge\ \left(\prod_{i=0}^{H-1}|B_i|\right)^{1/2}
$$

个不同的子集。

设初始大小 $s_0=n$。因 $s_{i+1}=\lfloor\alpha s_i\rfloor$，有 $s_i\ge\alpha^i n-1/(1-\alpha)$。取只依赖 $\alpha$ 的充分大常数 $C$，保留 $\alpha^i n\ge C$ 的层。此时 $H=(\log n)/\log(1/\alpha)+O_\alpha(1)$，且 $|B_i|\ge c_\alpha \alpha^i n$，其中 $c_\alpha>0$。于是

$$
 \log S_n \ \ge\
 \frac12\sum_{i=0}^{H-1}(\log n+i\log\alpha+\log c_\alpha)
 =\frac{(\log n)^2}{4\log(1/\alpha)}+O_\alpha(\log n).
$$

先让 $n\to\infty$，再让 $\alpha\uparrow1/2$，得到下极限至少为 $1/4$。

## 上界：将短链构造用作每一位的数字表

固定整数 $r\ge1$。取 $D=\binom{2r}{r}$ 个整数构成的数字表

$$
 B=\left\{\sum_{i\in T}3^i:\ T\subseteq\{0,\ldots,2r-1\},\ |T|=r\right\}.
$$

这是 Sergey Norin 的第一差分最长链构造。若 $x<y$ 在最大不同位 $d$ 从 0 变为 1，则 $3^d/2<y-x<3^{d+1}/2$。间隔非递减时，相应 $d$ 序列非递减；相邻两个 $d$ 不会相等，因为第一次跳跃刚把该位从 0 改为 1。因此这些位严格递增，每次都使用起点中原本为 0 的一位。起点只有 $r$ 个零位，所以至多跳 $r$ 次。逐位取补给出关于某个中心的反射，对非递增间隔也给出同样的 $r+1$ 点上限。[最长链构造和证明](https://mathoverflow.net/a/91128)

令 $K=4\max B+1$，取 $h$ 位词的整数值

$$
 A_h=\left\{\sum_{j=0}^{h-1}b_j K^j:\ b_j\in B\right\},\qquad A_0=\{0\}.
$$

每个最高位相同的簇都是 $A_{h-1}$ 的平移。将所有点除以 $K^{h-1}$，则最高位为 $b$ 的簇落在 $[b,b+1/4)$。因此跨簇间隔严格大于任一簇内间隔。

考虑间隔非递减的非空子集。一旦跨入第二个簇，以后每个所访簇至多取一点。保留首簇的最后一点以及后来所有点，它们的间隔仍非递减。所访簇的最高位必组成 $B$ 中间隔非递减的序列：若相邻两个最高位间隔发生下降，整数性使下降量至少为 1，簇内偏移对这个差值的改动绝对值小于 $1/2$，仍会得到下降。因此至多访问 $r+1$ 个簇。

令 $C_h$ 计 $A_h$ 中非空、间隔非递减的子集。选择所访最高位子集至多有 $2^D$ 种办法。其首簇至多有 $C_{h-1}$ 种选法，最多 $r$ 个后续簇各有 $D^{h-1}$ 种选点办法。故 $C_0=1$，且

$$
 C_h\le 2^D C_{h-1}D^{r(h-1)},\qquad
 \log C_h\le hD+\tfrac12 r h(h-1)\log D.
$$

逐位取补也使 $A_h$ 关于中心对称，故 $W(A_h)\le1+2C_h$。对任意 $n$，取 $h=\lceil\log_D n\rceil$，再从 $A_h$ 任取 $n$ 个点。每个计入的子集也属于原来的 $A_h$。固定 $r$ 后取 $n\to\infty$，有

$$
 \limsup_{n\to\infty}\frac{\log W_n}{(\log n)^2}
 \le\frac{r}{2\log D}.
$$

最后由 $2^{2r}/(2r+1)\le\binom{2r}{r}\le2^{2r}$，右侧随 $r\to\infty$ 趋于 $1/4$。上下界相合。

## 可独立检查的有限计数

在此构造中还可以精确递推。记 $c_\ell$ 为 $B$ 中长度为 $\ell$ 且间隔递增的子集数。数字表中没有三项等差数列：若 $x+z=2y$，三进制逐位相加都无进位，迫使三者每一位都相等。因此相邻最高位间隔一旦递增就至少增加 1，任意簇内偏移均保持这个方向。于是每个递增的最高位子集都可以自由提升：首簇取任一非空凸子集，随后各簇独立取一点。被投影与提升的子集一一对应，因而有

$$
 C_h=C_{h-1}\sum_{\ell=1}^{r+1}c_\ell(D^{h-1})^{\ell-1}.
$$

附带的 Python 程序用独立的有序点对动态规划直接计数，核对多层构造的精确递推，并对小整数集检验下界选点。运行命令为 $\texttt{python verify.py}$。数值检查只覆盖脚本中指定的有限实例。

## 原题、已有工作与核验范围

原作者询问任意 $n$ 点实数集中有多少个这种子集，提出了三点下界和由最大长度推得的上界。2026-12-02，Stack Exchange 的问答接口显示原帖有零个回答；评论说明作者关注最坏情况。已有文献也称非递减间隔的序列为 ascending waves。针对原题标题、帖号和该术语的检索未找到上述总数常数，检索本身不能确立发表优先权。[原题](https://mathoverflow.net/questions/414211/how-many-convex-or-concave-subsets-are-contained-in-an-arbitrary-set-of-n-real) · [已有的 ascending waves 研究](https://web.math.princeton.edu/~nalon/PDFS/Publications1/Ascending%20waves.pdf)

Left to Solve 对应文件的 Lean 目标是关于四点子集的两条不等式。至少一个现有 PR 确实证明的是那个目标。这里的结果涉及所有长度并给出对数主项，证明以数学文本提供。[平台题面](https://lefttosolve.com/p/mo-414211) · [四点目标的 PR](https://github.com/lefttosolve2/open-math-agents/pull/165155)
