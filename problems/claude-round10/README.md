# Claude 线第十轮（2026-12-05 至 12-06）

> 本目录的历史材料按当时的难度口径阅读（早期百分制及 v1）。原审稿记录和进度不随重评改变。第五、六层现行评级见[难度标尺 v2](../../docs/scoring-v2.md)。

本目录收录 Claude 主持的第十轮后半段工作：五道题的证明稿、核查记录、计算证书和复算程序。完整交接（题表范围、难度门槛、开题审查规范、100% 的判定、全部题目的进度与思路）见 [HANDOFF.md](HANDOFF.md)。HANDOFF.md 里的路径是本机工区路径，对应的副本就在本目录各子目录下。

全项目已完成题目的总表（领域、难度、结论、Lean 与对外状态）和难度尺子（2026 年 12 月 6 日起为 1–120）的分档与例子，见 [solved-table.md](solved-table.md)。

## 进度一览

| 题 | 进度 | 结论或现状 | 本目录 |
|---|---|---|---|
| Ball 弧界表 m_9(2,11) | 项目 100%（GPT 终审接受；**无 Lean**） | PG(2,11) 中不存在 (90,9)-弧，等价于不存在 43 点三重阻塞集，所以 m_9(2,11) = 89。唯一外部输入是 Ball 1996 的 43 点下界。已发布为独立公开仓库 [ball-m9-pg2-11](https://github.com/SRestia/ball-m9-pg2-11)。 | [ball-m9-pg2-11/](ball-m9-pg2-11/)：`proof.md`（正式稿）、`verify/`、`review90/`、`final/` |
| 22 阶极大正交拉丁方对 2-maxMOLS(22) | **100%**（GPT 终审接受，2026-12-06；无 Lean） | 给出一对 22 阶正交拉丁方，没有拉丁方与两者都正交（Danziger–Wanless–Webb 2011 的例外阶）。精确覆盖不存在有 drat-trim 检查过的 DRUP 证明；清单完备性证书 968 个立方体全部经 drat-trim 检查通过（见 `complete/report.md`）。发布时重建了全部 968 个分支及精确覆盖证书。[公开论文与复算包](https://github.com/SRestia/maximal-mols-22)。终审前重查"开放"，GPT 终审接受。 | [mols22-maxpair/](mols22-maxpair/)：`proof.md`、`FOUND_*.txt`、`cert/`、`verify2/`、`complete/` |
| Ball 弧界表 m_10(2,11) | 50% | **31 点二重阻塞集不存在**（经对抗式核查），所以 m_10(2,11) ≤ 101，表中原为 100…102。32 点归约为 210 个 SAT 分支，已判 78 支不可行，没有可行解。 | [ball-m10-pg2-11/](ball-m10-pg2-11/)：`gpt_theory_1.md`、`核查_工作流摘要.md`、`verify/`、`sat/` |
| 五元码 [103,4,81]_5（n_5(4,81) = 103 还是 104） | 50% | PG(3,5) 中 (103,22)-弧的 3、8、13 点平面情形全部排除；18 点情形 264 类中 179 类不可行、0 类可行。伪布尔证书（RoundingSat + VeriPB）已覆盖 364 类。 | [code-103-4-81/](code-103-4-81/)：两份阶段报告、模型、`logs/`、`cert/`、`proof/` |
| Kourovka 17.78 | **100%**（GPT 终审接受，2026-12-06；无 Lean） | 肯定答案：C_p wr H，H 取 17.79 的群。终审前重查"开放"。已据 1985 年俄文原刊第 50–51 页核对定理 1 与推论 1。[公开论文与证明](https://github.com/SRestia/kourovka-17-78)。 | [kourovka-17-78/](kourovka-17-78/) |
| Gasarch–Gezalyan–Parker 6.16(1)：R³ 单色单位正方形 | 10%，暂缓 | 候选模被周期 7 的代数染色否定；没有证书。 | [unit-square-d2/](unit-square-d2/) |

## 核查与复算的口径

- "项目 100%"指 GPT 终审接受。按交接包的完整标准还要求 Lean 4 原题形式化，m_9 尚缺。
- 计算的不可行结论只以可机检证书为准（DRAT/DRUP 用 drat-trim，伪布尔用 VeriPB）。浮点 MIP 的结论只作交叉参考。
- 这些结果都**未经外部同行评审**。m_9(2,11)、Kourovka 17.78 和 22 阶极大正交对已作为独立公开仓库发布；其余仍未对外。对外由项目负责人决定。

## 复算入口

- m_9：`python ball-m9-pg2-11/verify/writeup_checks.py`，核对正文各表；`verify/` 里还有局部型穷举、点局部表和引理对照脚本。
- m_10：`python ball-m10-pg2-11/verify/c1_table.py`（型表）、`c1_sections.py`（全部有限算术）。SAT 模型为 `sat/model.py`，结果见 `sat/runs.jsonl`，需要 OR-Tools。
- MOLS：`bash mols22-maxpair/verify_found.sh`；drat-trim 检查方法见 `cert/log_drattrim.txt`（CNF 为 `cert/FOUND_cover.cnf.gz` 解压后的文件，证明为 `cert/FOUND_cover.drup`）。
- [103,4,81]_5：`code-103-4-81/cert/gen_opb.py classes_m18.json 18 <类号> <输出> --fam LF` 生成实例，再用 `cert/run_one.sh` 跑 RoundingSat 与 VeriPB。
