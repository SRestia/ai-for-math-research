# 研究目标

目前最想给收藏册添的是一道 **6-medium** 的题。希望能完整解出原题，也能有充分的依据说，这是我们最先做出来的。

选题时，6-low 和 6-high 也照常尝试。哪道题先有了实质突破，就先做哪道。两道题解出的希望差不多时，优先选难度更高的那道。

## 收藏册里怎么记

我希望过几年再翻开收藏册，还能看明白一道题是谁提的，当时别人已经做到了哪里，我们又补上了哪一步。

- [Rayleigh 夹持板猜想](https://github.com/SRestia/rayleigh-clamped-plate)。我们独立得到了全维证明。Dai–Sun–Zhang [提交在先](https://arxiv.org/abs/2612.19965)，优先权归他们。这道题在收藏册里记作独立重新发现。
- [蜂窝格自避游走端距](https://github.com/SRestia/honeycomb-endpoint)。此前的结果允许有例外长度，我们把结论推广到了全部长度。截至 2026 年 12 月 17 日发布前，三家独立检索均未发现更早的全长度解答。证明依赖 OpenAI 尚未经同行评审的 Uniform 预印本定理 1.1，具体依赖和补证见[核验记录](https://github.com/SRestia/honeycomb-endpoint/blob/main/verification/README.md)。

[已完成的证明](README.md#已完成的证明)记录完整答案与归属。[待外审的替代证明](README.md#待外审的替代证明)和[推进中的题目](README.md#推进中的题目)单列。收藏册的总数和首解数分开看。

## 为什么换方法

做 LPW 和 Levin–Luczak–Peres 时，我们用的是 [v2](docs/ai-for-math-pipeline-v2.md)，先选定一道题，再集中时间研究。到了第六层，我们发现，光看题面和已有文献，很难判断哪道题最值得花时间。

[哥德巴赫那次尝试](https://github.com/SRestia/goldbach-attempt-2026-12)花了约 30 小时。我们弄清了证明还缺哪个估计，却始终没能证出它。Rayleigh 在初筛时也看不出从哪儿入手，动手后却很快找到了证明。

从 2026 年 12 月 18 日起，我们改用 [v3-anti-layer6](docs/v3-anti-layer6.md)。几道题同时试，每道先做一小时，再根据实际进展决定接下来把时间花在哪儿。复盘时有个问题很管用。

> 假设手上正在做的几件事全都成功，离解出原题还差什么？

如果最难的那一步仍完整地留在那里，就把已经得到的定理写清楚，给下一道题机会。等有新工具、新构造或新证据，再回来。

[执行方法与验收](docs/v3-anti-layer6.md) · [难度分档](README.md#难度尺子与进度刻度) · [周记录](docs/weekly/README.md) · [换版前的任务表与优先权记录](https://github.com/SRestia/ai-for-math-research/blob/a7b74b73acec7db3f8f78db0638ec25ae2fb6aa9/GOAL.md)

## 目标的演变

| 时间 | 目标 | 结果 |
|---|---|---|
| 12 月 2 日起 | 从 Left to Solve 题库至少完整解决一道原题（"抽到一张卡"），Codex 主攻 | Elizalde 6.2 的单文件证明在本地通过题库官方检查器，解答投稿仍在审；Chen–Lin 6.2 为独立再发现 |
| 12 月 4 日 | 难度 ≥ 50；一度以 500 美元以上的赏金题为目标 | 查新发现候选赏金题已被解决或过于拥挤，转回按难度选题。Kourovka 9.71、8.23、18.105 完成 |
| 12 月 5 日 | 难度 ≥ 55，随后提到 ≥ 61；题源多样化 | Kourovka 11.63、孙智伟 4.8(i) 与 5.1(ii)(iii) 在 12 月 5 日至 6 日完成 |
| 12 月 6 日起 | 新题难度 ≥ 68 | Ball 弧界表 m_9(2,11) = 89、Kourovka 17.78、22 阶极大正交拉丁方对完成 |
| 12 月 7 日起 | 新题难度 ≥ 81（第 5 层），只做终局结果；流水线换成 v2 | 12 月 10 日完成第一道：[LPW §26.1 问题 4](https://github.com/SRestia/lpw-q4-ising-transitive)（86），从开题到 100% 不到一天；v2 依实战修订。12 月 12 日第二道 [Levin–Luczak–Peres 猜想 1](https://github.com/SRestia/peres-cutoff-ising-transitive)（94）当天到 100%：先以证明稿公开，再补整稿复核与清单（同一厂商不带作者上下文的新会话也算独立核验），未同行评审 |
| 12 月 13 日至 17 日 | 第六层的完整解答与归属核查 | Rayleigh 全维证明归为独立重新发现。蜂窝格端距全长度结果发布，查新未见在先全解，依赖未评审预印本 |
| 12 月 18 日起 | 启用 [v3-anti-layer6](docs/v3-anti-layer6.md)，争取第一张 6-medium | 从第六层题库并行试攻，按实际突破决定集中方向 |
