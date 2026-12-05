# Christian Boyer 幻方题研究归档

**出资人 Christian Boyer 已宣布第 4b 题于 2026 年 10 月解决。** 项目于 2026 年 12 月 4 日核对到这条公告后停止求点。公告当时尚未给出解题人、解法或奖金支付情况。以下保存本项目独立得到的论证与部分成果，不主张首解或奖金。核对时，首页新闻框的正文是判断 4b 状态的依据，旧题面仍可用来核对数学要求。[出资人首页公告](http://www.multimagie.com/Init.htm) · [原题清单](http://www.multimagie.com/English/Enigmas.htm)

## 第 4b 题：六阶正立方幻方

12 月 4 日读取首页新闻框 `Init.htm`，页面字节的 SHA-256 为 `dd368d98bdd046b0ddd0c44587cdf5e0f8d46fd33ad49aa442d0d92f034065c7`，HTTP 修改日期为 2026-11-10 13:12:38 GMT。解题月份依据正文的 “October 2026”，两处英文题面当时的 HTTP 修改日期仍为 2020-06-02。[新闻框](http://www.multimagie.com/Init.htm) · [英文立方幻方题面](http://www.multimagie.com/English/SquaresOfCubes.htm)

题目要求 36 个互异正整数的立方排成六阶方阵，六行、六列、两条主对角线共 14 条线的和相同。本项目给出一条依赖外部预印本定理的存在性论证，尚未得到这一论证所用的非挠有理点，也没有可供验算的 36 个具体整数根。此论证待外部独立审阅。[完整论证](evidence/boyer/4b/fixed-fiber-existence-and-construction.md) · [出资人的立方幻方说明](http://www.multimagie.com/English/SquaresOfCubes.htm)

| 环节 | 数学结论及复核范围 |
|---|---|
| 从数对到曲线 | 三个数对 \((315,525),(560,70),(552,198)\) 的立方和均为 \(175959000\)。按构造有理缩放后，所需曲线是 \(x^3+y^3=D\)，其中 \(D=195531948127362286622\)。[公式和缩放](evidence/boyer/4b/fixed-fiber-existence-and-construction.md) |
| 三次下降 | 枚举 \(3^8=6561\) 个有标号的素因子分配，有 9 个通过必要局部检验。结合两条 3-同源曲线的 Tamagawa 数之积 \(13122,1458\) 和同源正合列，得到原曲线的完整 3-Selmer 群阶为 3，3-主 Selmer 余秩为 1。[下降证明](evidence/boyer/4b/boyer-six-three-selmer.md) · [有限枚举](evidence/boyer/4b/boyer_six_three_selmer.py) · [局部因子证书](evidence/boyer/4b/verify_local_factors.gp) |
| 从余秩到有理秩 | 此曲线具有 \(\mathbf Q(\sqrt{-3})\) 的极大整环复乘，3 是分歧素数。论证在这里调用 Daniel Kriz 预印本定理 1.1 得到有理秩 1。独立审阅时须单独核查这一步的定理版本、假设及适用性。[Kriz 定理 1.1](https://arxiv.org/pdf/2002.04767#page=3) |
| 从点到整数方阵 | 非挠点的倍点在连通实椭圆群中稠密。乘子同时为正的开弧中只有有限个乘积碰撞点，因而可取 36 个不同正有理根，统一清分母后得到整数根。程序的内置样例只检查 14 条线的恒等式。[构造程序](evidence/boyer/4b/sixth_cube_weighted_constructor.py) · [独立整数方阵验证器](evidence/boyer/4b/verify_six_cube_square.py) |

归档保留精确证明、有限枚举和给定点后的恢复公式。先前对二次、三次、六次覆盖的有界搜索没有给这一曲线提供坐标。若出资人发布的是不可能性证明，应按同一题面逐项比对正性、互异性、两条对角线、下降及秩定理。[出资人公告](http://www.multimagie.com/Init.htm)

## 其他六题的项目成果

下列各项说明本项目实际证明到哪一步。题号和题目要求可在出资人的原始清单中核对。[Boyer 题面](http://www.multimagie.com/English/Enigmas.htm)

| 题目 | 已得结果 | 原题所缺 |
|---|---|---|
| 三阶七平方幻方 | 用九个一次式表示格值，证明七格为平方且九格互异时，任何一格均不能为零。在任一固定光滑参数三次曲线上，Riemann–Hurwitz 公式和 Faltings 定理给出至多有限个射影有理解。[证明与 Bremner 已知例出处](evidence/boyer/seven-square-sections.md) | 未找到与 Bremner 例不等价的第二例，也未证明其全局唯一。 |
| 三阶正立方半幻方 | 固定 \((1,9,10,12)\) 这一四根种子，非挠椭圆点的倍点给出无穷多个八格为互异正立方的例子。固定两个不同立方差后，同时满足三个立方条件落在一条属 10 曲线上。[构造及证明](evidence/boyer/order-three-cubes.md) | 九格须同时为立方，行列和须相同。 |
| 五阶正立方幻方 | 完整排除根可写为两个赋权拉丁方之和的有理模板。证明用到五阶正交拉丁方对的有限分类与傅里叶约束。[证明](evidence/boyer/fifth-order-cubes.md) · [分类核验](evidence/boyer/latin_pair.py) | 一般有理根阵列没有这种模板限制。 |
| 五阶双幻方 | 显式构造 \(\mathbf Q(\sqrt{880193})\) 中 25 个互异正代数整数，逐条精确验证 12 条线的一次和及平方和相等。[完整矩阵及验证](evidence/boyer/real_quadratic_square.py) | 仍缺有理数解；有理数解经统一平移和清分母才会给出正整数解。 |
| 五阶和积幻方 | 椭圆曲线构造给出 25 个互异正整数，十条行列的和与积均相同；另一证书给出全部 12 条线合格的正实代数解。[十线整数构造](evidence/boyer/elliptic-five.md) · [有限验证](evidence/boyer/elliptic_five.py) · [实数存在性证明](evidence/boyer/orders-five-six-sum-product.md) · [收缩证书](evidence/boyer/certify_five.py) | 同一个整数阵列的两个对角积仍待满足。 |
| 六阶和积幻方 | 在 Wróblewski 已发表的双幻方上作变形，24 阶雅可比子式非零，得到全正互异实代数解及每个 \(\mathbf Q_p\) 上的互异局部解。[证明和数据出处](evidence/boyer/orders-five-six-sum-product.md) · [给定原矩阵后的子式验证](evidence/boyer/verify_sum_product_six_minor.py) | 各局部解还未给出同一组有理坐标。 |

## 小型复核

在本目录执行以下命令即可复算第 4b 题的两项 Python 证书。它们只使用 Python 标准库。第三条命令单独使用 PARI/GP，运行 Tate 算法并核对最小模型的缩放因子。

```sh
python evidence/boyer/4b/boyer_six_three_selmer.py
python evidence/boyer/4b/sixth_cube_weighted_constructor.py
gp -q -f evidence/boyer/4b/verify_local_factors.gp
```

12 月 5 日补记：Claude 对五阶和积幻方另做了固定乘积的搜索。该次试跑留下的 350 个半幻方已逐个验算，完整解为 0 个。[试跑范围、整数方阵及验方器](unfinished-problems.md)

将来如有公开的整数根数组，可将六行六列的 JSON 文件交给独立验证器。它逐一检查严格正整数、36 个互异根以及 14 个立方和。其他六题的 Python 证书可直接运行；五阶收缩证书和六阶和积子式验证使用 SymPy。六阶子式验证另需按原文顺序提供 Wróblewski 矩阵的 JSON 文件。[整数根验证器](evidence/boyer/4b/verify_six_cube_square.py) · [Wróblewski 矩阵出处](https://plus.maths.org/comment/8496)
