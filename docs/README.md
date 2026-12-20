# 研究方法与记录

当前使用 **[v3-anti-layer6](v3-anti-layer6.md)**。[为什么换方法](../GOAL.md#为什么换方法)记录了从第 3、4 层到第 6 层的两次调整。

| 版本与使用时间 | 当时的做法 | 图与说明 |
|---|---|---|
| v1 · 2026 年 12 月 4–6 日 | 第 3、4 层。多题并行，开题前独立查新，交稿后分开找错和复算 | [完整图](ai-for-math-pipeline.png) · [SVG](ai-for-math-pipeline.svg) · [源码](ai-for-math-pipeline.dot) · [第一周记录](weekly/2026-12-02_12-07.md) |
| v2 · 12 月 7–17 日 | 从第 5 层开始。集中做一道题，拆解证明，只在关键引理上增派人手。12 月 10 日按 LPW 的经验修订 | [说明与审稿记录](ai-for-math-pipeline-v2.md) · [完整图](ai-for-math-pipeline-v2.png) · [SVG](ai-for-math-pipeline-v2.svg) · [源码](ai-for-math-pipeline-v2.dot) |
| **v3-anti-layer6** · 12 月 18 日起 | 第 6 层。先查在先结果与剩余难点，再并行试攻，由非作者判断进展，每小时复盘 | [分工图](v3-coordination.svg) · [交接说明](v3-coordination.md) · [现行方法与验收](v3-anti-layer6.md) · [完整图 SVG](v3-anti-layer6-full.svg) · [PNG](v3-anti-layer6-full.png) · [源码](v3-anti-layer6-full.dot) · [简图](v3-anti-layer6.svg) |

**12 月 20 日修订**　[现行 v3](v3-anti-layer6.md) 将归属初查提前到派题前，分开计算准备和主攻时间，加入运行巡检，并在评级时保留值得再试的具体问题。当晚把试攻与候选核验交给两组并行处理，由总协调每小时分别查看进度。

三版完整图均提供 Graphviz 的 `.dot` 源码和 SVG、PNG 两种格式。v3 的[首页插画](layer6-library.png)由 AI 生成，原来的[四步简图](v3-anti-layer6.svg)也保留在这里。

## 相关记录

- [第一周复盘](what-the-framework-optimizes.md)整理了哪些方法解出了题、哪些地方仍然卡住，以及为什么决定调整第五层的研究方式。
- [周记录](weekly/README.md)按时间收录项目进展、图稿和经验。
