# 研究底稿快照

[下载 2026 年 12 月 4 日的底稿 ZIP](2026-12-04.zip)。其中保留研究中间稿、证明、证书生成器、独立验算器、否定结果和阶段日志的原有目录。读最终结论请从[全线总览](../README.md)进入；底稿包含早于更正的判断，以及只用于提出猜测的计算。此快照形成于撤回 Chen–Lin 6.2 建题提案前。Chen 和 Lin 解出本题时已完成自己的 Lean 证明。本项目在不知情时独立得到同一结论，并自行编写了另一份 Lean 证明。[归属及时间线](../proof-examples.md) · [撤回记录](https://github.com/lefttosolve2/open-math-agents/pull/185716)

**3,432 个源文件，18,045,618 字节。** ZIP 的 SHA-256 为 `7e92eeb70dcc5f9618aac28b13bd9bdc68a3d8766a5785e92f65f104b1236f7a`。其中赏金题 1,855 份、锦标赛 1,483 份、排列 66 份、丢番图 18 份，两个 Lean 工作目录分别有 6 份和 4 份；校验清单单列。

| 解压后的路径 | 用途 |
|---|---|
| `prize/2026-12-03-赏金题进度对照.md` | 带日期的进度表、各轮增量及 Boyer #4b 暂停记录；同时保留旧估计的适用时间。 |
| `prize/erdos-csv-dec03/`、`prize/erdos30-dec03/`、`prize/erdos64-class-*/` | Erdős 分题的出价核对、证明与局部穷举。 |
| `prize/boyer-bimagic/`、`prize/boyer-products/` | 幻方的构造、公式、下降及排除。交叉研究还见 `prize/scott-dec03/`。 |
| `prize/hou-zeng-dec03/`、`prize/sun-dec03/`、`prize/althofer-game/` | 三条非 Erdős 研究线的证书、实验和论证草稿。 |
| `prize/big-dyadic-certificate.py` 及同名 JSON | 重建并独立验证 18,005 位本原怪数的完整整数证书。 |
| `tournaments/`、`asymptotic-lean/`、`tournament-kernel-lean/` | 一般树定向、路径翻转、解析估计与 Lean 辅助引理。 |
| `diophantine/`、`graph/` | 四次有理导出多项式、Roller Coaster 排列的有限证书与计数日志。 |

## 核对文件

压缩包内的 `SHA256SUMS.txt` 列出每个原始文件的 SHA-256。创建时逐文件读回 ZIP，与工作区源文件逐字节核对。使用仍保留原始工作区的机器，可以从本仓库根目录运行：

~~~sh
python problems/research-portfolio/working-notes/pack.py ../gold-research problems/research-portfolio/working-notes/2026-12-04.zip --check
~~~

只有压缩包时，可在解压目录中运行 `sha256sum -c SHA256SUMS.txt`。Windows 下也可用 `Get-FileHash -Algorithm SHA256` 核对整个 ZIP。文件哈希验证保存的内容；每题的数学复算、依赖版本和此次重跑的范围见三份专题和[金卡复算说明](../other-gold-cards.md)。

## 取材范围

私有仓库的 ZIP 取自上述六个数学工作目录，保留原文件字节。操作交接、会话导出、个人通信、临时构建和下载的论文在本机保管。部分探索脚本嵌有其他作者的整张参考方阵，GitHub 快照略去这些脚本。旧草稿里有些相对路径通向这些材料或本机的历史输出；专题页指向可独立取得的证据，第三方数据按题页所引的原出处取用。[Boyer 七题的来源及证书](../boyer.md) · [Erdős 与其他赏金题](../erdos-and-other-bounties.md)
