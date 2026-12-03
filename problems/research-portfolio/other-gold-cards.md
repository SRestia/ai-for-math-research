# 三张尚待完成的金卡

以下路径以[研究底稿 ZIP](working-notes/README.md)的解压目录为根。工作稿保留了提出引理、发现例外、调整范围的原始顺序。

## 锦标赛中的树定向

原题问每一棵有限树能否先固定一种定向，使其在**每个**锦标赛中的归一化同态密度都至多为 1。若允许针对不同宿主重新选定向，得到的命题更弱。路径的精确翻转阈值有独立成果；这里的目标覆盖所有树形。[路径证明](proof-examples.md)

对树形的推进有两支。局部一支把树拆成路径和带根分支，先用统一的矩估计消去任意长度参数，最后少数单元格用精确有理区间封口。现已覆盖至多两个分叉点、至多七叶、分叉点共线而内部各分叉点为三度、直径至多 9、至多 21 个顶点等情形。七叶的推导在 `tournaments/seven-leaf-reduction.md`，直径界在 `tournaments/radius-nine.md`。七叶最后一格可独立复算：

~~~sh
python tournaments/audit_seven_cherry.py
~~~

本次重跑输出 243 个有理区间盒。全局一支在 `tournaments/uniform-degree-tail-proof.md` 处理度数一致可积的树列，在 `tournaments/finite-reduction.md` 推出最小反例若存在，其阶有统一上界且没有非平凡自同构。这两份仍是供审读的论证。继续此线时，可先寻找可实行的阶数上界，或消掉剩余树形的一个无限族。

## 四次有理导出多项式

平移、缩放后将临界点写为 $p,q,-p-q$，其中 $p^2+pq+q^2=3d^2$。这把四个原根的任意分母与可枚举的本原整数高度 $d$ 分开。三层筛后，在 $d\le100000$ 的 13,785 个本原形状中仅剩 $d=97,61153$，其中 97 另由纤维论证排除。61,153 是首个未排除高度。推导与例外 97 的检查见 `diophantine/result.md` 和 `diophantine/exception97.gp`。

在解压目录用已安装 SymPy 的 Python 执行以下命令。归档时重跑到 500，69 个形状中普通同余筛去 43 个，椭圆平方类筛去 25 个，剩下高度 97。把参数改为 100000 可复现 `diophantine/verify-100000.txt` 中保存的大范围运行。后续可直接研究 $d=61153,(p,q)=(8737,101281)$ 的纤维。

~~~sh
python diophantine/verify.py --max-d 500
~~~

## Roller Coaster 排列

研究把最值改写成单调三元组的加权损失。一个前缀压缩成分段线性函数后，严格超过另一些前缀的凸组合就能删去，对任意未来后缀都成立。由此得到任意 $n\ge13$ 的两个端点结论。另一个按秩放置的整数动态规划对固定长度求全局最大值及计数。两种证明的量词分别是「任意长度的端部」与「固定长度的全部排列」。证明、既有工作与运行条件见 `graph/RESULT.md`。

在解压出的 `graph` 目录运行以下复核。第一个是短证书，本次重跑到第 10 层，1,166 个状态中保留 200 个。第二个处理推出十三项结论所用的深层证书，原有运行记录在 `deep_audit.txt`。固定长度 28 至 32 的计数来自 `bidirectional.cpp`、`layered.cpp`，对应输出为 `global_counts.txt` 和 `layer_counts.txt`。下一步需要能约束任意长度中部的结构定理，或证明全阶计数递推。

~~~sh
python boundary_certificate.py boundary_verified.json
python boundary_certificate.py boundary_deep.json
~~~
