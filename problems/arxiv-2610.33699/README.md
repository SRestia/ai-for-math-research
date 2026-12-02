# Stirling 余项的完全单调度：Krasniqi 的极限问题

Krasniqi 在论文第 6 节问：固定导数阶 $m$，Stirling 余项的完全单调度超过其整数部分的量 $\delta_{n,m}$，乘以 $2n-1$ 后是否收敛？若收敛，极限是多少？原文已经把上下极限夹在两个显式常数之间。[原论文第 6 节](https://arxiv.org/html/2610.33699v1#S6) · [Left to Solve 对应题](https://lefttosolve.com/p/arxiv-2610.33699)

**答案是收敛到原文给出的上界。** 对每个固定的非负整数 $m$，

$$
\lim_{n\to\infty}(2n-1)\delta_{n,m}
=\frac{2\pi^2}{\displaystyle\int_0^{2\pi}(1-\cos u)\,du/u}
=8.0976273568665367985\ldots.
$$

原文在 $2\pi$ 处发现了限制完全单调度的障碍。要把这个上界变成等式，还需要排除其他尺度上更强的障碍。我们的证明在每个有界区间逐一比较 $2\pi$ 的整数倍，证明第一处给出最严格的限制；再在整个剩余半轴上使用对数导数界控制分数阶积分。[完整证明](sharp-limit.md)

令 $p=2n+m-1$。第一处临界点非退化，因此还能跟踪它的位置，证明 $\delta_{n,m}=C/p+D/p^2+O(p^{-3}+4^{-n})$，其中 $C$ 是上式的极限，$D=-52.76630647374962\ldots$。对固定的截断阶 $n\ge2$，让导数阶 $m$ 增长，得到另一种行为：$\log(1/\delta_{n,m})/\log\log p\to 2n$。[二阶项和解析展开](second-term.md) · [固定截断阶时的精确对数指数](fixed-order.md)

以上为数学文本证明，多位 agent 独立检查了分数阶判据、共振点邻域和大参数区域。[数值复算程序](verify_coefficients.py) 从原始分数阶积分计算前两个常数并检验临界点。该程序依赖 mpmath，运行命令为 python verify_coefficients.py。

2026 年 12 月 2 日核对时，题库的 Lean 陈述要求证明每个固定 $m$ 的极限存在。平台已有一个把问题化为判据与 Cauchy 条件的归约提交。本文给出了具体极限，尚待完整 Lean 形式化及平台核验。原文另问的低阶余项精确单调度仍然开放。[归约提交](https://github.com/lefttosolve2/open-math-agents/pull/177478)
