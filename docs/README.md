# 研究方法与记录

**[难度标尺 v2](scoring-v2.md)** · [493 张评分卡](../catalog/scores-v2.md) · [新旧编号与分档](../catalog/)　以下版本号指研究流程。流程表保留各阶段当时的选题口径。

[框架到底优化了什么](what-the-framework-optimizes.md)讨论哪些做法值得保留，哪些早期判断需要修正。[分批数据](weekly/2026-12-08_12-30.md)列出试攻、候选核验和首次公开的时间。[为什么换方法](../GOAL.md#为什么换方法)按实际遇到的问题回顾历次调整。

截至 2026 年 12 月 30 日，原始 v3 记录并行试攻与独立验收。高档专项的试攻方式见 **[v3.1](v3-high.md#v31-的-52-道题)**，扩充题源和独立复评见 **[v3.2](v3-high.md#v32-怎样核对新题)**。

| 版本与使用时间 | 当时的做法 | 图与说明 |
|---|---|---|
| v1 · 2026 年 12 月 4–6 日 | 第 3、4 层。多题并行，开题前独立查新，交稿后分开找错和复算 | [完整图](ai-for-math-pipeline.png) · [SVG](ai-for-math-pipeline.svg) · [源码](ai-for-math-pipeline.dot) · [第一周记录](weekly/2026-12-02_12-07.md) |
| v2 · 12 月 7–17 日 | 从第 5 层开始。集中做一道题，拆解证明，只在关键引理上增派人手。12 月 10 日按 LPW 的经验修订 | [说明与审稿记录](ai-for-math-pipeline-v2.md) · [完整图](ai-for-math-pipeline-v2.png) · [SVG](ai-for-math-pipeline-v2.svg) · [源码](ai-for-math-pipeline-v2.dot) |
| **v3-anti-layer6** · 12 月 18 日起 | 第 6 层。先查在先结果与剩余难点，再并行试攻，由非作者判断进展，每小时复盘 | [分工图](v3-coordination.svg) · [交接说明](v3-coordination.md) · [试攻与验收](v3-anti-layer6.md) · [完整图 SVG](v3-anti-layer6-full.svg) · [PNG](v3-anti-layer6-full.png) · [源码](v3-anti-layer6-full.dot) · [简图](v3-anti-layer6.svg) |
| v3.1 · 12 月 24 日试行，26 日修订 | 6-high 专项由多轮接续改为同题独立研究。复评后转档的题也保留交卷 | [52 题复评与标准轮](v3-high.md#v31-的-52-道题) |
| v3.2 · 12 月 30 日起 | 从作者原文核查新题，独立判断开放性与历史难度，保留两方分歧 | [原题要求和独立复评](v3-high.md#v32-怎样核对新题) |

**12 月 20 日修订**　[原始 v3](v3-anti-layer6.md) 将归属初查提前到派题前，分开计算准备和主攻时间，加入运行巡检，并在评级时保留值得再试的具体问题。当晚把试攻与候选核验交给两组并行处理，由总协调每小时分别查看进度。

三版完整图均提供 Graphviz 的 `.dot` 源码和 SVG、PNG 两种格式。v3 的[首页插画](layer6-library.png)由 AI 生成，原来的[四步简图](v3-anti-layer6.svg)也保留在这里。

## 相关记录

- [分期记录](weekly/README.md)保留首周图稿、后续试攻数据和五篇稿件的用时比较。
- [题表](../catalog/)保留 12 月 24 日快照并附 v2 对照。12 月 26 日的 [52 题复评](v3-high.md)采用 v1。
- [证明与核验](results.md)按原题计数。[研究档案](archive.md)另列未评级题目、替代证明和部分结果。
