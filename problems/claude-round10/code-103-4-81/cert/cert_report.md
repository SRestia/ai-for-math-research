# 证书链试点报告 · [103,4,81]_5 的 m = 18 情形

执行会话（Opus 5.5，无头）写，2026-12-06 04:20 开始，约 06:35 写完。按 `task_cert.md` 工作。
全扫（CP-SAT，24 线程）没有碰；本线最多同时 6 个单线程进程。所有新文件在 `cert/`。

## 0. 一页结论

- **证书链通了。** 生成器 → OPB 文件（逐行对照）→ RoundingSat 证明 → VeriPB 3.0.2 检查（`s VERIFIED UNSATISFIABLE`）。第一个证书是 m = 18 第 262 类（满线 9 条），求解 159 秒（单线程），证明 127 MB，检查 7.8 秒。重跑一次，证明逐字节相同。
- **最要紧的发现：不需要割 A、B。** 模型只用 base + L（线 ≤ 5）+ F（满线平面 = 22），这两族都是 base 的初等推论，所以证书**不依赖 KLR Lemma 6.4(c)，也不依赖 22 点平面引理**。只有 base 的最简模型不行：第 262 类、第 0 类各 30 分钟都没出结果。
- **共有 21 个类拿到经检查的证书**（L+F 模型；另有 2 个带割模型的证书），分布：m = 8 一类，m = 13 八类（含 HiGHS 3600 秒做不出的第 77 类），m = 18 12 类（满线 5–9 条）。全部 VeriPB 通过，没有一个被拒。
- **成本（典型类）**：m = 18 满线 5–9 条的类，单线程求解中位约 210 秒，检查 6–30 秒，证明 120–390 MB。按核时算比全扫的 CP-SAT（4 线程，带割）**便宜约 5–15 倍**。m = 13 每类约 20–30 秒（最难的第 77 类 160 秒），m = 8 两秒。
- **瓶颈是难类**：m = 18 第 0 类（满线 3 条）、第 1 类（2 条）、第 4 类（4 条，CP-SAT 7200 秒也超时）各 55–60 分钟没出结果，加割也没出；第 117 类（7 条，CP-SAT 用了 2368 秒）不带割 60 分钟没出。第 121 类（7 条，CP-SAT 1117 秒）带割、不带割各 1500 秒没出；带割的第 117 类 2850 秒也没出。
- **全覆盖估计**：m = 8、13 的 178 类约 2 核时，现在就能做。m = 18 里"典型"的约 85–90% 的类约 15–20 核时（6 线程一个晚上）。剩下满线 ≤ 4 条的 28 类加上 5–9 条里的长尾（随机抽样里 9 类有 1 类（第 61 类）限时 700 秒、1200 秒两次都没出），估计 40–60 类，用现在的办法在 1 小时内做不完，要换办法（第 7 节）。证明总量约 50–60 GB，可以只留 sha256，需要时重跑（求解是确定性的）。

## 1. 证书链是什么、每一环靠什么

| 环节 | 内容 | 怎么保证 |
|---|---|---|
| ① 类代表 → 模型 | "K 是 (103,22)-弧、K∩H = S、原点 ∉ K" ⇒ OPB 里的每一行 | 第 2 节：每类约束的数学理由；第 3 节：生成器与 `p2_model.make_spec`、GPT 的 `indep_min.py` 逐行一致 |
| ② 模型 → OPB 文件 | 证书只对"这个文件"成立 | `check_opb_file.py` 直接解析 OPB 文本（不 import 生成器）再和 `make_spec` 比；保存 OPB 和 sha256 |
| ③ OPB 不可满足 | RoundingSat `--proof-log` 出 VeriPB 证明（cutting planes + RUP） | VeriPB 3.0.2 检查，输出 `s VERIFIED UNSATISFIABLE`；检查器自己有负对照（第 4 节） |

证书**不**覆盖：类划分本身（`p2_count_check.py` 已独立核对）、"取 H 为 18 点平面并把 K∩H 变到类代表"这一步归约、以及（只对用了割 A 的 OPB）KLR Lemma 6.4(c)。**推荐路线（L+F 模型）不用割 A、B，也就不依赖 KLR Lemma 6.4(c) 和 22 点平面引理。**

## 2. 模型的约束族（变量：125 个仿射点 x1..x125，编号 25a+5b+c+1，与 `indep_min.py` 相同）

- **base**（`indep_min.py` 的最简模型）：Σx = 103 − m；x(原点) = 0；155 个平面 P ≠ H：x(P∖H) ≤ 22 − |S∩P|。
- **L 每条线 ≤ 5**：对 775 条不在 H 里的线，x(5 个仿射点) ≤ 5 − [无穷远点 ∈ S]。理由：过线 ℓ 的 6 个平面点数和 = 103 + 5|K∩ℓ| ≤ 6·22，故 |K∩ℓ| ≤ 5.8。
- **F 满线平面 = 22**：H 里含 cap = ⌊(m+7)/5⌋ 个 S 点的线 ℓ，过 ℓ 的其余 5 个平面：x(P∖H) = 22 − cap。理由：过 ℓ 的 6 个平面点数和 = 103 + 5·cap，减去 H 的 m 个，m = 18、13、8 时都等于 110 = 5·22，每个 ≤ 22，所以都 = 22。
- L、F 都是 base 的初等推论（LP 加取整），**不引入任何外部引理**。
- **A 割 A**、**B 割 B**：与 `p2_model.py` 的 `lbcut`、`holeline` 相同（证明见 `phase2_report.md` 第 2 节、`review_method/answer.md`）。割 A 依赖 KLR Lemma 6.4(c)（点数 2、7、12、17 的平面不存在）。割 B 每条线一个辅助变量 z（变量 x126 起），z = 1 表示该线无 K 点。
- 没有放进 OPB 的：CP-SAT 模型里"平面点数 ∉ {2,7,12,17}"的值域约束（不是线性的）。所以 L+F+A+B 是 CP-SAT 模型的松弛，L+F 更是。

## 3. 生成器的独立性与对照

- `cert/gen_opb.py`：本会话新写，只用标准库，从 F_5 坐标生成点、平面、线（不 import `pg.py`、`p2_model.py`）。写 OPB 和 `.rows.json`。
- `cert/compare_spec.py`：对每一类，把 gen_opb 的各族约束行与 `p2_model.make_spec(m, pts, {"holeline":1,"lbcut":1})` 推出的行逐条比（集合相等），base 行另与 GPT 的 `indep/indep_min.py` 比。**结果（`logs/compare_all.log`）：m = 8 的 13 类、m = 13 的 165 类、m = 18 的 264 类，全部 5 族（base、L、F、A、B）完全一致，0 类不符。**
- `cert/check_opb_file.py`：直接解析 OPB 文本（不 import gen_opb），检查表头计数，再与 `make_spec` 推出的行做多重集比较（割 B 按"z 的上下界两行配对、和行划分 z"重组成组再比）。本试点用到的每个 OPB 都过了（`logs/check_opb_file.log`）。
- 负对照（`neg_mutate.py`，对 m18_c262_LFAB.opb 各改一处）：改一个右端、删一个变量、删一行、改一个 z 系数——**4 个全部被判 MISMATCH/报错**。另外"拿 L+F 文件当 L+F+A 查""拿第 262 类的文件当第 257 类查"也都判 MISMATCH。
  （说明：第一次用 sed 做的两个变异其实没改到任何行（diff 为 0），检查器当然显示 OK——那是无效对照；改用 `neg_mutate.py` 重做，`logs/check_opb_file.log` 是最后一次干净重跑：39 个 OPB 全 OK，6 个负对照全部失败。）

## 4. 工具与检查器的对照

- RoundingSat：官方 GitLab `gitlab.com/MIAOresearch/software/roundingsat`，commit d4edbf79（2026-03-03），g++ 13.3，Release；Boost 1.86 头文件来自 archives.boost.io；cmake 3.28.3 来自 PyPI。二进制 sha256 383fcd94…a7344661。证明格式 VeriPB 2.0。
- VeriPB：官方 GitLab `gitlab.com/MIAOresearch/software/VeriPB`，commit f3563d9d（2026-12-04），版本 3.0.2（Rust，rustup 官方安装的 rustc 1.100.1），读 2.0 格式走它自带的 legacy 解析器。二进制 sha256 88a188e5…99c2d3。
- 运行环境：WSL 发行版 `oma-claude`（与 Windows 上的全扫共用 32 线程，主机满载，时间有噪声）。
- OPB 表头：RoundingSat 记证明时要求完整表头 `#equal= E intsize= N`，每个等式占两个约束号；我们的证明头一行 `f N` 与 VeriPB 的计数一致（例如 m18_c262_LF：977 行 + 47 个等式 = `f 1024`）。
- 阳性对照：m18_c262_CONTROL23（平面 ≤ 23，只有 base）RoundingSat 0.7 秒 SAT，VeriPB 验证 `s VERIFIED SATISFIABLE`。
- 检查器负对照（RoundingSat 自带的小 UNSAT 例 bm23）：完整证明 `s VERIFIED UNSATISFIABLE`；截掉最后 3 行 → 报错；把一条 rup 的右端 90 改 91 → 报 "not implied by RUP"；把一条 pol 里的系数 3 改 4 → 报 "not contradicting"。
- 可重复性：m18_c262_LF 重跑一次，证明文件 **逐字节相同**（sha256 1f73ba5f…）。

## 5. 记录表

| 运行 | m | 类 | 满线数 | 模型 | OPB sha256（前 12 位） | RoundingSat 结果 | 求解秒 | 证明大小 | VeriPB 秒 | VeriPB 结论 | CP-SAT 4 线程秒（全扫日志） |
|---|---|---|---|---|---|---|---|---|---|---|---|
| m18_c262_CONTROL23 | 18 | 262 | 9 | 阳性对照：base，平面≤23 | 10d0d0a12c8d | SATISFIABLE | 1 | 4 MB | — | VERIFIED SATISFIABLE（手动跑） | 90 (割) |
| m18_c262_LF | 18 | 262 | 9 | base+L+F | b58bc48eff40 | UNSATISFIABLE | 159 | 127 MB | 7.8 | s VERIFIED UNSATISFIABLE | 90 (割) |
| m18_c198_LFAB | 18 | 198 | 7 | base+L+F+A+B | 9fb1b8c67082 | UNSATISFIABLE | 226 | 189 MB | 28.7 | s VERIFIED UNSATISFIABLE | 340 (割) |
| m18_c262_LFAB | 18 | 262 | 9 | base+L+F+A+B | 26a36c7a519e | UNSATISFIABLE | 301 | 203 MB | 11.3 | s VERIFIED UNSATISFIABLE | 90 (割) |
| m18_c198_LF | 18 | 198 | 7 | base+L+F | 4bb2380d8a7b | UNSATISFIABLE | 311 | 167 MB | 13.0 | s VERIFIED UNSATISFIABLE | 340 (割) |
| m18_c3_LF | 18 | 3 | 5 | base+L+F | 35a1e8b8b127 | UNSATISFIABLE | 671 | 385 MB | 19.4 | s VERIFIED UNSATISFIABLE | 460 (割) |
| m18_c262_LFrerun（重跑） | 18 | 262 | 9 | base+L+F | b58bc48eff40 | UNSATISFIABLE | 118 | 127 MB | 6.2 | s VERIFIED UNSATISFIABLE | 90 (割) |
| m18_c14_LF | 18 | 14 | 6 | base+L+F | a0da1229d3d4 | UNSATISFIABLE | 129 | 133 MB | 7.5 | s VERIFIED UNSATISFIABLE | 164 (割) |
| m18_c262_min | 18 | 262 | 9 | base | da8941809ba2 | 超时（限 1800 秒） | 1738 | 1211 MB | — | — | 90 (割) |
| m18_c0_min | 18 | 0 | 3 | base | 9a2cc92a13d8 | 超时（限 1800 秒） | 1738 | 1406 MB | — | — | 未跑完/没有 |
| m18_c0_LFAB | 18 | 0 | 3 | base+L+F+A+B | e43d517adf8e | 超时（限 3600 秒） | 3470 | 1007 MB | — | — | 未跑完/没有 |
| m8_c0_LF | 8 | 0 | 5 | base+L+F | e438fdd353ec | UNSATISFIABLE | 2 | 7 MB | 0.3 | s VERIFIED UNSATISFIABLE | 5 (基础) |
| m13_c0_LF | 13 | 0 | 5 | base+L+F | 6c0c28ad5eac | UNSATISFIABLE | 31 | 60 MB | 3.1 | s VERIFIED UNSATISFIABLE | 16 (割) |
| m18_c0_LF | 18 | 0 | 3 | base+L+F | de248d78c2fa | 超时（限 3600 秒） | 3468 | 1143 MB | — | — | 未跑完/没有 |
| m13_c77_LF | 13 | 77 | 3 | base+L+F | cc45edf7fe05 | UNSATISFIABLE | 160 | 173 MB | 12.8 | s VERIFIED UNSATISFIABLE | 28 (割) |
| m13_c17_LF | 13 | 17 | 5 | base+L+F | b9e8c1d619f9 | UNSATISFIABLE | 32 | 57 MB | 3.2 | s VERIFIED UNSATISFIABLE | 11 (割) |
| m13_c69_LF | 13 | 69 | 7 | base+L+F | 0f6438919754 | UNSATISFIABLE | 19 | 40 MB | 0.9 | s VERIFIED UNSATISFIABLE | 58 (基础) |
| m13_c81_LF | 13 | 81 | 6 | base+L+F | ad0c0d3cfac3 | UNSATISFIABLE | 23 | 46 MB | 2.5 | s VERIFIED UNSATISFIABLE | 14 (割) |
| m13_c89_LF | 13 | 89 | 6 | base+L+F | cf771385523b | UNSATISFIABLE | 26 | 49 MB | 2.7 | s VERIFIED UNSATISFIABLE | 10 (割) |
| m18_c117_LF | 18 | 117 | 7 | base+L+F | 817929137166 | 超时（限 3600 秒） | 3467 | 2340 MB | — | — | 2368 (割) |
| m13_c139_LF | 13 | 139 | 8 | base+L+F | 4c8846df0139 | UNSATISFIABLE | 19 | 42 MB | 2.5 | s VERIFIED UNSATISFIABLE | 76 (基础) |
| m18_c121_LF | 18 | 121 | 7 | base+L+F | ed6cfaacd734 | 手动停（让出线程） | — | 24 MB | — | — | 1117 (割) |
| m13_c152_LF | 13 | 152 | 6 | base+L+F | b11bc4661d51 | UNSATISFIABLE | 19 | 45 MB | 2.4 | s VERIFIED UNSATISFIABLE | 9 (割) |
| m18_c16_LF | 18 | 16 | 6 | base+L+F | f6293eaf4eb2 | UNSATISFIABLE | 131 | 122 MB | 7.8 | s VERIFIED UNSATISFIABLE | 371 (割) |
| m18_c124_LF | 18 | 124 | 5 | base+L+F | dd5098efbf00 | UNSATISFIABLE | 404 | 238 MB | 20.4 | s VERIFIED UNSATISFIABLE | 未跑完/没有 |
| m18_c84_LF | 18 | 84 | 7 | base+L+F | 4511a0dd5ab6 | UNSATISFIABLE | 234 | 167 MB | 12.3 | s VERIFIED UNSATISFIABLE | 367 (割) |
| m18_c141_LF | 18 | 141 | 7 | base+L+F | 127ddc01e7ec | UNSATISFIABLE | 218 | 169 MB | 9.9 | s VERIFIED UNSATISFIABLE | 380 (割) |
| m18_c46_LF | 18 | 46 | 6 | base+L+F | 8e9a553584f6 | UNSATISFIABLE | 198 | 173 MB | 11.7 | s VERIFIED UNSATISFIABLE | 未跑完/没有 |
| m18_c191_LF | 18 | 191 | 6 | base+L+F | ab8857082531 | UNSATISFIABLE | 210 | 182 MB | 9.9 | s VERIFIED UNSATISFIABLE | 未跑完/没有 |
| m18_c220_LF | 18 | 220 | 6 | base+L+F | 06841d31d53e | UNSATISFIABLE | 212 | 201 MB | 10.8 | s VERIFIED UNSATISFIABLE | 未跑完/没有 |
| m18_c1_LF | 18 | 1 | 2 | base+L+F | b614f44044c0 | 超时（限 3300 秒） | 3172 | 2364 MB | — | — | 未跑完/没有 |
| m18_c4_LF | 18 | 4 | 4 | base+L+F | 9d873966e59c | 超时（限 3300 秒） | 3170 | 2455 MB | — | — | >7200 (割) |
| m18_c4_LFAB | 18 | 4 | 4 | base+L+F+A+B | 2391674f4dd7 | 超时（限 3300 秒） | 3170 | 2390 MB | — | — | >7200 (割) |
| m18_c61_LF | 18 | 61 | 6 | base+L+F | 1ed606697bf8 | 超时（限 700 秒） | 670 | 1001 MB | — | — | 未跑完/没有 |
| m18_c240_LF | 18 | 240 | 7 | base+L+F | 9dd1a12af19a | UNSATISFIABLE | 117 | 148 MB | 6.4 | s VERIFIED UNSATISFIABLE | 480 (割) |
| m18_c121_LFAB | 18 | 121 | 7 | base+L+F+A+B | ed57791831fb | 超时（限 1500 秒） | 1436 | 1866 MB | — | — | 1117 (割) |
| m18_c121_LF2（第二次，限时见右） | 18 | 121 | 7 | base+L+F | ed6cfaacd734 | 超时（限 1500 秒） | 1436 | 2164 MB | — | — | 1117 (割) |
| m18_c117_LFAB | 18 | 117 | 7 | base+L+F+A+B | 2a3e6ec06fce | 超时（限 2850 秒） | 2730 | 2790 MB | — | — | 2368 (割) |
| m18_c61_LF2（第二次，限时见右） | 18 | 61 | 6 | base+L+F | 1ed606697bf8 | 超时（限 1200 秒） | 1148 | 1646 MB | — | — | 未跑完/没有 |

m=8 L+F 已验证 1 类：求解秒 中位 2（2–2），检查秒 中位 0.3（最大 0.3），证明 中位 7 MB（最大 7）
m=13 L+F 已验证 8 类：求解秒 中位 25（19–160），检查秒 中位 2.6（最大 12.8），证明 中位 47 MB（最大 173）
m=18 L+F 已验证 12 类：求解秒 中位 211（117–671），检查秒 中位 10.3（最大 20.4），证明 中位 168 MB（最大 385）

说明：CP-SAT 一列取自全扫日志（只读）；"(割)" 是带割 A、B 的 4 线程运行，"(基础)" 是不带割的；"未跑完/没有" 表示全扫还没跑到这类。超时运行的部分证明已删（sha256 和大小留在 `runlogs/runs_clean.jsonl`）；已验证的证明原文保留在 WSL `~/certtools/work/`（共约 3 GB），`cert/proofs/` 只放了第 262 类一份 gzip（34 MB，sha256 bfd71252…）。每个运行用的 OPB 都与 `cert/opb/` 里保存的文件 sha256 一致（`make_table.py` 里有断言）。

## 6. 成本与全覆盖估计

选类与抽样：第一批按任务书挑（CP-SAT 最快的第 262 类，中等的第 198 类，再加第 3、14 类覆盖满线 5、6 条）；难类挑 CP-SAT 最慢或超时的（第 117、121、4 类）和满线最少的（第 0、1 类）。为了估计成本不被挑选偏倚，在看结果之前用固定种子抽了两批随机样本（`sample_classes.py` 种子 20261206：m = 13 六类、m = 18 满线 5–8 条六类；`sample_classes2.py` 种子 20261207：m = 18 再三类），抽中的全部跑了，结果都列在表里（包括超时的）。

按满线条数分层估计 m = 18（单线程秒；"已知"指本试点实测）：

| 满线条数 | 类数 | 本试点实测（L+F） | 估计 |
|---|---|---|---|
| 9、8 | 14 | 第 262 类 159 秒 | 每类 2–5 分钟 |
| 7 | 65 | 第 198 类 311，第 84 类 234，第 141 类 218，第 240 类 117；第 117 类 >3600，第 121 类 >1500（带割也 >1500） | 多数 2–6 分钟；有长尾（CP-SAT 最慢的那几类） |
| 6 | 97 | 第 14 类 129，第 16 类 131，第 191 类 210，第 220 类 212，第 46 类 198；第 61 类 >1200（两次：700、1200 秒都没出；全扫里 CP-SAT 还没跑到它） | 多数 2–4 分钟，有长尾 |
| 5 | 60 | 第 3 类 671，第 124 类 404 | 每类 5–15 分钟 |
| 4、3、2 | 28 | 第 4 类 >3300，第 0 类 >3600，第 1 类 >3300 | 现在的办法做不完 |

- 检查：VeriPB 每类 6–30 秒，约为求解时间的 3–7%；内存 < 120 MB。证明 120–390 MB/类（超时的运行写到 1–2.4 GB 时被停）。
- m = 8、13 共 178 类：按样本（m = 13 中位 25 秒、最慢 160 秒；m = 8 两秒）约 1.5–2 核时，证明约 10 GB。
- m = 18 满线 5–9 条的 236 类：假设 85–90% 在 900 秒内出（随机样本 m = 18 九类里八类 ≤ 404 秒出，一类 1200 秒没出），约 15–20 核时；其余 25–35 类加上满线 ≤ 4 条的 28 类，约 40–60 类，需要第 7 节的办法。
- 对比：全扫的 CP-SAT（4 线程，带割）到现在 86 类用了约 44 核时，中位每类 354 秒 × 4 线程 ≈ 1400 核秒；同一批类上 RoundingSat（L+F）单线程 117–311 秒，核时便宜约 5–15 倍。CP-SAT 在难类上反而强（第 117 类 2368 秒 × 4 判出，RoundingSat 单线程 3600 秒没出）。
- 时间噪声：主机同时跑 24 线程的全扫，WSL 里的墙钟受影响；同一个 OPB 的两次运行 159 秒和 118 秒。

## 7. 推荐路线

1. **主路线：L+F 模型 + RoundingSat（单线程）+ VeriPB。** 不加割 A、B：割在第 262 类上反而变慢（301 对 159 秒），在第 198 类上快一些（226 对 311 秒），在难类上也没救回来（第 0、4 类带割照样超时，第 117 类带割 2850 秒、第 121 类带割 1500 秒也没出），却会让证书依赖两条手推引理。
2. **先扫 m = 8、13 全部 178 类**（约 2 核时），再扫 m = 18 全部 264 类，第一轮每类限时 900 秒，每类跑完立刻用 VeriPB 检查，只留 OPB、sha256、日志，证明可删（确定性，需要时重跑）。驱动可以照抄 `run_one.sh`；这样"可检查的不可行"能覆盖绝大多数类，也给全扫的 CP-SAT 结论提供一套独立的求解器和模型。
3. **难类（预计 40–60 类）要换办法**，按代价从低到高：
   - (a) 更长限时（2–8 小时单线程）——便宜，但不知道够不够；可以先挑 2–3 个难类试；
   - (b) 立方体拆分：选 k 个仿射变量，2^k 个子问题各自在 OPB 里加单位约束出证书，"2^k 个立方体覆盖全部赋值"由一个几行的脚本检查（多一个要信任的小环节，但非常简单）；子问题可以并行；
   - (c) 拆分改用有几何意义的量（例如一条 4 点线的 5 个平面点数向量，`p2_model` 的 `split`）：每个子问题更"平衡"，但覆盖性要另外证明（涉及对称性约化），比 (b) 难核对；
   - (d) 换带证明输出的其它 PB 求解器，或 CNF 路线（CaDiCaL + LRAT），需要另行验证基数编码。
4. **想要更强的保证**：VeriPB 的 `--elaborate` 输出能交给形式化验证的 CakePB 检查（第 262 类试过：展开 9.8 秒，得到 124 MB 的 3.0 格式证明，VeriPB 复查通过）。CakePB 要从 CakeML 源码编译，本次没做。

## 8. 遇到的问题

- RoundingSat 的 CMake 用 FindBoost，cmake 4.x 已去掉该模块；改用 PyPI 的 cmake 3.28.3。机器上没有 libboost-dev 且无 sudo，用官方 Boost 1.86 源码包的头文件（只需要头文件）。
- `python3 -m venv` 在 WSL 里不可用（缺 ensurepip），cmake 改用 `pip3 install --user --break-system-packages`。
- RoundingSat 记证明时 OPB 表头必须带 `#equal= … intsize= …`，否则报 "Invalid opb header"；gen_opb 已改为写完整表头。
- 超时的运行，`/usr/bin/time` 输出两行，`runs.jsonl` 里那两条的 rs_sec 字段坏了；`collect.sh` 从 `.rs.time` 重读，结果在 `runlogs/runs_clean.jsonl`。超时运行的墙钟读数 1738 秒小于 `timeout 1800`，是 WSL 时钟跟主机同步造成的跳变，所以墙钟时间有百分之几的误差。
- 形式化验证的检查器 CakePB（VeriPB `--elaborate` 的输出交给它）没有官方预编译包，从 CakeML 源码编译需要 HOL4，本次没做。

## 9. 文件

- `gen_opb.py`（生成器）、`compare_spec.py`（442 类逐族对照）、`check_opb_file.py`（OPB 文本对照）、`neg_mutate.py`（变异负对照）
- `run_one.sh`（WSL 里跑一类：RoundingSat → VeriPB → 记一行）、`collect.sh`（收日志、修超时记录）、`make_table.py`（本报告第 5 节的表）
- `sample_classes.py`、`sample_classes2.py`（预先固定种子的随机抽样）
- `opb/`：所有用过的 OPB 和 `.rows.json`；`proofs/m18_c262_LF.pbp.gz`
- `runlogs/`：`runs_raw.jsonl`、`runs_clean.jsonl`、每次运行的 `.rs.out` `.vp.out` `.rs.time` `.vp.time`
- `logs/`：`compare_all.log`、`check_opb_file.log`、`gen_opb_round1.log`、`sample_classes*.txt`、`table.md`
- 工具在 WSL `oma-claude` 的 `~/certtools/`（RoundingSat 源码与构建、VeriPB 源码，`veripb` 在 `~/.cargo/bin/`）

复现一类：`python cert/gen_opb.py classes_m18.json 18 <类> cert/opb/m18_c<类>_LF --fam LF`，复制到 WSL `~/certtools/work/`，`./run_one.sh m18_c<类>_LF 900`。
