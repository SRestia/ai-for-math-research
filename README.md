# Open Math Notes

本仓库收录针对公开数学问题的 AI 辅助研究笔记。每个题目保留原始出处、证明和可以复算的检查。

## 已完成的证明

| 题目 | 结论 | 验证范围 |
| --- | --- | --- |
| [MathOverflow 518117](problems/mo-518117/) | 二阶模递推生成的系统二元码，偶模最佳距离为 2，充分大的奇模最佳距离为 4 | [完整中文证明](problems/mo-518117/parity-blocks.pdf)、[Lean 证书](problems/mo-518117/Certificates.lean)、[复算程序](problems/mo-518117/verify.py) |
| [MathOverflow 414211](problems/mo-414211/) | 在 n 个实数中，相邻间隔单调的子集数的最坏情形满足 log₂ M(n) ∼ (log₂ n)²/4，严格与非严格两种定义均成立 | 一般证明及有限构造的两种计数核验 |
| [MathOverflow 518234](problems/mo-518234/) | 对所有不超过 R 的素数之积 m，指数基的最优下 Riesz 界满足 log Aₘ ∼ −8√R/log R | 基于 de Branges 采样和插值的双向估计，书面证明 |

### 二阶模递推的奇偶模式

取最小非负剩余代表，连续 20 项按行组成四行五列的校验矩阵。对所有充分大的奇数模数，每个给定的 20 位奇偶模式都能出现。对全部有序种子均匀取样，最小距离为 4 的概率趋于 1245/131072。原题作者给出了有限模数的实验，已有评论解释了偶数模约化保留奇偶性。[MathOverflow 原题及讨论](https://mathoverflow.net/questions/518117)

奇模渐近结论的书面证明使用完整指数和的有限差分及 Weyl 判据。Lean 验证了偶模三周期、对应的重量 2 码字、模 11 的最优实例和模 17 的完整上界。Python 对全部 1,048,576 个二元校验矩阵作独立枚举。当前结果未经外部同行评审。

在仓库根目录使用 Python 3.10+ 和 Lean 4.33.1 复算。

```sh
python problems/mo-518117/verify.py
lean problems/mo-518117/Certificates.lean
```
