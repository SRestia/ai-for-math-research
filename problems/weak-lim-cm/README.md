# 弱 lim Cohen–Macaulay 猜想 · 截面计数路线

> 本题保留 v1 旧评 94 · 5-high，未列入本轮重评。第五、六层现行评级见[难度标尺 v2](../../docs/scoring-v2.md)。

**否定答案的优先权归 Cristian Anghel 和 Filip Chindea。** 请引用两位作者的 [*Nonexistence of weakly lim Cohen–Macaulay sequences*](https://arxiv.org/abs/2612.22899v1)，尤其是定理 A–C。本项目公开一份可供检验的替代证明稿，对结论和个别技巧均不主张优先权。

[英文稿](candidate.pdf) · [LaTeX 源码](candidate.tex) · [独立公开库](https://github.com/SRestia/weak-lim-cm) · [分步对照](https://github.com/SRestia/weak-lim-cm/blob/5734668435539b1f990fb6a443cb4bc6f7fcb767/review/lit-final.md)

| 项目 | 记录 |
|---|---|
| 题号与历史难度 | K3-13，94/120，Layer 5-high |
| 原题 | [Hochster 猜想 13.1](https://sites.lsa.umich.edu/hochster/wp-content/uploads/sites/1337/2024/08/DSlim2.pdf#page=17)，混合特征下弱序列的存在性 |
| 范围 | 对每个素数 p 和每个维数 n ≥ 4 给出反例，剩余域为有限域 Fₚ 的代数闭包 |
| 审核 | AI 生成，已有项目内部复核。未见跨厂商独立审稿记录，尚无外部同行评议或 Lean 核验 |
| 统计 | 2026-12-16 以候选证明收录。暂不计入已验收题数和均分，不计为项目首解 |

## 两条路线在哪里分开

普通版反例并不足以解答弱版。对深度一的模，两个很大的 Koszul 同调群的长度可能在交错和中抵消。需要排除这种抵消使第一欧拉缺陷相对生成元数趋于零的可能。

两条路线都从到射影平面的有限投影出发，使用乘法矩阵的有限阶系数和斜率过滤。区别在于最后如何得到与秩成正比的缺口。

- **Anghel–Chindea** 在一系列斜率区间之间比较映射。他们用 Horrocks 判据处理接近同构的情形，估计第一上同调上映射的像，再逐段合并误差。见[引理 6.1、推论 6.2 和第 7 节](https://arxiv.org/pdf/2612.22899v1#page=19)。
- **本稿** 在第 3 节用泛扩张得到与秩无关的高斜率截面数估计，在第 4 节从平面推前层中分离出线丛直和。第 5 节只做一次 Harder–Narasimhan 上截断，在固定扭转 17 处比较截面数上下界。具体曲面上每单位平面秩的截面数差为 11/120，这个数与最终的欧拉缺陷常数要区分开。

## 复核顺序

1. 检查[定理 2](candidate.pdf#page=3)中的斜率门槛能否对任意秩统一，再看引理 3 的截面数上界。
2. 检查第 4.3 节的直和分解和[定理 5](candidate.pdf#page=8)的两个正合列。对宽度为七的斜率区间，误差项中乘生成元数的常数必须与截断长度无关。
3. 对照 [Anghel 的曲面构造](https://arxiv.org/abs/2609.15589v1)和 [Anghel–Chindea 的算术转移与升维](https://arxiv.org/abs/2611.41725v1)。原作者已给出这些步骤，本稿第 6 节保留了验算。第 7 节另述一般曲面版本。

[内部核对记录](https://github.com/SRestia/weak-lim-cm/tree/5734668435539b1f990fb6a443cb4bc6f7fcb767/review)保留了当时检查的分稿名称。本目录的正文与[公开版本](https://github.com/SRestia/weak-lim-cm/commit/5734668435539b1f990fb6a443cb4bc6f7fcb767)一致。运行两遍下列命令即可重编。PDF 指纹用于核对发布文件，重编时的时间戳可能不同。

~~~sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode candidate.tex
~~~

PDF SHA-256 `389ab25d7e2c71d338f27fe9cb6c62221f8dc23cc43929519a1c8a36765c23f3`
