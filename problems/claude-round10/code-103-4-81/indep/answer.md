规格中的“30 个”应为 **31 个**。过任一仿射点的平面由法向量 \([c_1,c_2,c_3]\in PG(2,5)\) 唯一确定，共 \((5^3-1)/(5-1)=31\) 个。代码对每个仿射点都检查这个次数，并检查总关联数 \(125\times31=155\times25\)。  
保存为 `indep_min.py` 即可。按要求未运行命令或读取文件。

```python
#!/usr/bin/env python3
"""从 F_5 坐标生成固定 K ∩ H = S 的 (103,22)-弧可行性模型。"""

import argparse
import json
from collections import Counter
from itertools import product
from pathlib import Path

Q = 5
SIZE = 103
CAP = 22
H = (1, 0, 0, 0)       # 平面系数
ORIGIN = (0, 0, 0)     # 仿射点坐标


def projective_reps(dim):
    """按字典序枚举 F_5^dim 中第一个非零坐标为 1 的向量。"""
    return [
        v for v in product(range(Q), repeat=dim)
        if next((t for t in v if t != 0), 0) == 1
    ]


def incident(coef, point):
    return sum(c * x for c, x in zip(coef, point, strict=True)) % Q == 0


def load_class(path, m, class_index):
    with path.open(encoding="utf-8") as source:
        classes = json.load(source)["classes"]

    assert isinstance(classes, list)
    assert 0 <= class_index < len(classes), "CLASS_INDEX 越界"
    raw = classes[class_index]["points"]
    assert isinstance(raw, list) and len(raw) == m, "类的点数与 M 不符"

    selected = set()
    for p in raw:
        assert isinstance(p, list) and len(p) == 3, f"需要坐标三元组：{p!r}"
        assert all(type(t) is int and 0 <= t < Q for t in p), f"坐标越界：{p!r}"
        assert next((t for t in p if t), 0) == 1, f"非规范坐标：{p!r}"
        triple = tuple(p)
        assert triple not in selected, f"重复点：{p!r}"
        selected.add(triple)
    return selected


def build_rows(m, class_index, selected):
    affine = list(product(range(Q), repeat=3))
    infinity = projective_reps(3)
    points = projective_reps(4)
    planes = projective_reps(4)

    assert len(affine) == 125 and len(infinity) == 31
    assert len(points) == len(set(points)) == 156
    assert len(planes) == len(set(planes)) == 156
    assert H in planes and selected <= set(infinity)
    assert points == [(0, *p) for p in infinity] + [(1, *p) for p in affine]

    rows = []
    affine_degree = Counter()
    infinity_degree = Counter()

    for coef in planes:
        on_plane = [p for p in points if incident(coef, p)]
        assert len(on_plane) == 31
        aff = [p[1:] for p in on_plane if p[0] == 1]
        inf = [p[1:] for p in on_plane if p[0] == 0]

        if coef == H:
            assert not aff and inf == infinity
            continue

        assert len(aff) == 25 and len(inf) == 6
        assert aff == sorted(aff)
        affine_degree.update(aff)
        infinity_degree.update(inf)
        s_count = len(selected.intersection(inf))
        rows.append({
            "coef": coef,
            "points": aff,
            "s_count": s_count,
            "rhs": CAP - s_count,
        })

    assert len(rows) == 155
    assert [row["coef"] for row in rows] == sorted(set(planes) - {H})
    assert all(affine_degree[p] == 31 for p in affine)
    assert all(infinity_degree[p] == 30 for p in infinity)  # 另有 H 本身
    assert sum(affine_degree.values()) == 125 * 31 == 155 * 25
    assert sum(row["s_count"] for row in rows) == 30 * m

    model = {
        "m": m,
        "class": class_index,
        "card": SIZE - m,
        "fixed_zero": [ORIGIN],
        "planes": rows,
    }
    return affine, model


def lp_var(p):
    a, b, c = p
    return f"x_{a}_{b}_{c}"


def opb_var(p):
    a, b, c = p
    return f"x{25 * a + 5 * b + c + 1}"


def lp_row(out, name, points, relation, rhs):
    """在完整的项之间折行，续行保留加号。"""
    line = f" {name}:"
    for i, p in enumerate(points):
        term = lp_var(p) if i == 0 else "+ " + lp_var(p)
        if len(line) + 1 + len(term) > 180:
            out.write(line + "\n")
            line = "   " + term
        else:
            line += " " + term
    # 给关系符和右端留出的空间足以使整行短于 200 字符。
    out.write(f"{line} {relation} {rhs}\n")


def write_lp(path, affine, model):
    with path.open("w", encoding="ascii", newline="\n") as out:
        out.write("Minimize\n obj: 0 x_0_0_0\nSubject To\n")
        lp_row(out, "card", affine, "=", model["card"])
        lp_row(out, "orig", model["fixed_zero"], "=", 0)
        for row in model["planes"]:
            name = "p_" + "_".join(map(str, row["coef"]))
            lp_row(out, name, row["points"], "<=", row["rhs"])
        out.write("Binary\n")
        for p in affine:
            out.write(f" {lp_var(p)}\n")
        out.write("End\n")


def write_opb(path, affine, model):
    assert [opb_var(p) for p in affine] == [f"x{i}" for i in range(1, 126)]
    n_constraints = 2 + len(model["planes"])
    assert n_constraints == 157

    with path.open("w", encoding="ascii", newline="\n") as out:
        out.write(f"* #variable= {len(affine)} #constraint= {n_constraints}\n")
        terms = " ".join(f"+1 {opb_var(p)}" for p in affine)
        out.write(f"{terms} = {model['card']} ;\n")
        (origin,) = model["fixed_zero"]
        out.write(f"+1 {opb_var(origin)} = 0 ;\n")
        for row in model["planes"]:
            terms = " ".join(f"-1 {opb_var(p)}" for p in row["points"])
            out.write(f"{terms} >= {-row['rhs']} ;\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("classes_json", metavar="CLASSES_JSON", type=Path)
    parser.add_argument("m", metavar="M", type=int)
    parser.add_argument("class_index", metavar="CLASS_INDEX", type=int)
    parser.add_argument("out_prefix", metavar="OUT_PREFIX")
    args = parser.parse_args()

    selected = load_class(args.classes_json, args.m, args.class_index)
    affine, model = build_rows(args.m, args.class_index, selected)

    prefix = args.out_prefix
    with Path(prefix + ".rows.json").open("w", encoding="utf-8", newline="\n") as out:
        json.dump(model, out, indent=2)
        out.write("\n")
    write_lp(Path(prefix + ".lp"), affine, model)
    write_opb(Path(prefix + ".opb"), affine, model)


if __name__ == "__main__":
    main()
```