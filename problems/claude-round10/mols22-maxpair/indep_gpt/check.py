#!/usr/bin/env python3
import argparse
import hashlib
import itertools
import json
import sys
from functools import lru_cache
from pathlib import Path
from time import perf_counter


def read_square(path):
    rows = []
    with path.open("r", encoding="utf-8-sig") as f:
        for line_number, line in enumerate(f, 1):
            try:
                rows.append([int(s) for s in line.split()])
            except ValueError as exc:
                raise ValueError(
                    f"{path} 第 {line_number} 行含有无法解析的整数"
                ) from exc
    return rows


def is_latin(square):
    n = len(square)
    if n == 0 or any(len(row) != n for row in square):
        return False
    symbols = set(range(n))
    return (
        all(set(row) == symbols for row in square)
        and all(set(col) == symbols for col in zip(*square))
    )


def is_orthogonal(a, b):
    n = len(a)
    if n == 0 or len(b) != n:
        return False
    if any(len(row) != n for row in a) or any(len(row) != n for row in b):
        return False
    return len({
        (x, y)
        for row_a, row_b in zip(a, b)
        for x, y in zip(row_a, row_b)
    }) == n * n


def enumerate_transversals(a, b):
    """枚举所有公共横截线。调用方已验证两个方阵均为同阶拉丁方。"""
    n = len(a)
    group_count = 4 * n

    # 四类约束依次为行、列、A 符号、B 符号。
    # 每个约束有 n 个候选格。把各约束的候选位打包进同一个整数，
    # 每段占 n 个数据位和一个保护位，以便同时比较各约束的候选数。
    width = n + 1
    field = (1 << n) - 1
    units = sum(1 << (g * width) for g in range(group_count))
    guards = units << n
    all_live = units * field

    cell_at = [[-1] * n for _ in range(group_count)]
    cell_groups = []
    cell_guards = []
    group_conflicts = [0] * group_count

    for r in range(n):
        for c in range(n):
            cell = r * n + c
            groups = (r, n + c, 2 * n + a[r][c], 3 * n + b[r][c])
            # 行约束以列为段内下标，其余约束以行为段内下标。
            # 拉丁性质保证每个段内下标都恰好对应一个格子。
            slots = (c, r, r, r)
            copies = 0
            guard_bits = 0
            for g, slot in zip(groups, slots):
                cell_at[g][slot] = cell
                copies |= 1 << (g * width + slot)
                guard_bits |= 1 << (g * width + n)
            cell_groups.append(groups)
            cell_guards.append(guard_bits)
            for g in groups:
                group_conflicts[g] |= copies

    # 选择一个格子时，从四类约束的候选段中同步移除所有冲突格。
    keep = []
    for groups in cell_groups:
        conflicts = 0
        for g in groups:
            conflicts |= group_conflicts[g]
        keep.append(all_live ^ conflicts)

    result = []
    chosen = [-1] * n

    def visit(live, needed):
        if needed == 0:
            result.append(tuple(chosen))
            return

        # 每轮在每个非空段清掉最低的一个 1。最先耗尽的未覆盖段
        # 就是候选数最少的约束。保护位使减法不会跨段借位。
        scan = live
        while True:
            decremented = (scan | guards) - units
            empty = needed & ~decremented
            if empty:
                break
            scan &= decremented

        first_guard = (empty & -empty).bit_length() - 1
        group = first_guard // width
        options = (live >> (group * width)) & field
        while options:
            bit = options & -options
            options ^= bit
            cell = cell_at[group][bit.bit_length() - 1]
            r, c = divmod(cell, n)
            chosen[r] = c
            visit(live & keep[cell], needed ^ cell_guards[cell])
            # 每条到达叶节点的路径都会写入所有行，无需清空 chosen[r]。

    visit(all_live, guards)
    result.sort()
    return result


try:
    popcount = int.bit_count
except AttributeError:
    def popcount(value):
        return bin(value).count("1")


def find_exact_cover(n, transversals):
    """Algorithm X。列为格子，行为横截线。返回所选横截线下标及节点数。"""
    count = len(transversals)
    area = n * n
    byte_width = (count + 7) // 8

    # owners[cell] 的第 k 位表示第 k 条横截线覆盖 cell。
    packed = [bytearray(byte_width) for _ in range(area)]
    cells_by_transversal = []
    coverage = []
    for k, transversal in enumerate(transversals):
        cells = tuple(r * n + c for r, c in enumerate(transversal))
        cells_by_transversal.append(cells)
        coverage.append(sum(1 << cell for cell in cells))
        byte_index, bit_index = divmod(k, 8)
        flag = 1 << bit_index
        for cell in cells:
            packed[cell][byte_index] |= flag
    owners = [int.from_bytes(bits, "little") for bits in packed]
    del packed

    # 按需缓存与给定横截线相交的所有横截线，避免总是建立平方大小的表。
    cache_limit = max(1, (32 * 1024 * 1024) // (byte_width + 160))

    @lru_cache(maxsize=min(count, cache_limit))
    def intersecting(k):
        mask = 0
        for cell in cells_by_transversal[k]:
            mask |= owners[cell]
        return mask

    path = []
    nodes = 0

    def search(uncovered, available):
        nonlocal nodes
        nodes += 1
        if uncovered == 0:
            return tuple(path)

        if not path:
            # 固定根约束 (0,0)，逐一尝试覆盖它的每条横截线。
            options = available & owners[0]
        else:
            remaining = uncovered
            best_size = count + 1
            options = 0
            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                cell = bit.bit_length() - 1
                candidates = available & owners[cell]
                if not candidates:
                    return None
                size = popcount(candidates)
                if size < best_size:
                    best_size = size
                    options = candidates
                    if size == 1:
                        break

        while options:
            bit = options & -options
            options ^= bit
            k = bit.bit_length() - 1
            path.append(k)
            answer = search(
                uncovered ^ coverage[k],
                available & ~intersecting(k),
            )
            path.pop()
            if answer is not None:
                return answer
        return None

    answer = search((1 << area) - 1, (1 << count) - 1)
    intersecting.cache_clear()
    return answer, nodes


def make_and_verify_third(a, b, transversals, cover):
    n = len(a)
    if len(cover) != n:
        raise RuntimeError("内部校验失败：精确覆盖的横截线数有误")
    third = [[-1] * n for _ in range(n)]
    for symbol, k in enumerate(cover):
        for r, c in enumerate(transversals[k]):
            if third[r][c] != -1:
                raise RuntimeError("内部校验失败：所选横截线相交")
            third[r][c] = symbol
    if not (
        is_latin(third)
        and is_orthogonal(a, third)
        and is_orthogonal(b, third)
    ):
        raise RuntimeError("内部校验失败：第三个方阵未通过拉丁或正交检查")
    return third


def self_test():
    # 5 阶的 i+3j 给出已知扩充。3 阶时，任意两格若行、列都不同，
    # 它们的行差与列差在模 3 下互为相反数或相等，
    # 因而在 i+j 或 i+2j 中必有一个符号相同。
    for n, expected_cover in ((5, True), (3, False)):
        a = [[(r + c) % n for c in range(n)] for r in range(n)]
        b = [[(r + 2 * c) % n for c in range(n)] for r in range(n)]
        if not (is_latin(a) and is_latin(b) and is_orthogonal(a, b)):
            raise RuntimeError(f"{n} 阶自检输入校验失败")

        # 用独立的全排列穷举核对内容、顺序和重数。
        reference = [
            p for p in itertools.permutations(range(n))
            if len({a[r][p[r]] for r in range(n)}) == n
            and len({b[r][p[r]] for r in range(n)}) == n
        ]
        found = enumerate_transversals(a, b)
        if found != reference:
            raise RuntimeError(f"{n} 阶自检的横截线清单不匹配")

        cover, nodes = find_exact_cover(n, found)
        if (cover is not None) != expected_cover:
            raise RuntimeError(f"{n} 阶自检的精确覆盖结论错误")
        verdict = "可扩充" if expected_cover else "不可扩充"
        print(f"自检 n={n}：{len(found)} 条横截线，{nodes} 个节点，{verdict}")
        if cover is not None:
            third = make_and_verify_third(a, b, found, cover)
            for row in third:
                print(*row)


def write_transversals(path, transversals):
    digest = hashlib.sha256()
    with path.open("wb") as f:
        for transversal in transversals:
            line = (" ".join(map(str, transversal)) + "\n").encode("ascii")
            f.write(line)
            digest.update(line)
    return digest.hexdigest()


def run(l_path, m_path, prefix):
    started = perf_counter()
    a = read_square(l_path)
    b = read_square(m_path)
    n = len(a)
    latin_a = is_latin(a)
    latin_b = is_latin(b)
    orthogonal = is_orthogonal(a, b)
    valid = latin_a and latin_b and orthogonal

    list_path = Path(str(prefix) + ".transversals.txt")
    summary_path = Path(str(prefix) + ".summary.json")
    for out in (list_path, summary_path):
        if out.exists() and any(out.samefile(src) for src in (l_path, m_path)):
            raise ValueError(f"输出路径与输入文件重合：{out}")
    if list_path.exists() and summary_path.exists() and list_path.samefile(summary_path):
        raise ValueError("两个输出路径指向同一个文件")

    summary = {
        "n": n,
        "M_row_count": len(b),
        "L_latin": latin_a,
        "M_latin": latin_b,
        "pairwise_distinct_ordered_pairs": orthogonal,
        "orthogonal_latin_squares": valid,
        "transversal_count": None,
        "transversals_sha256": None,
        "exact_cover_exists": None,
        "exact_cover_nodes": 0,
        "third_square": None,
        "third_square_verified": None,
        "enumeration_seconds": None,
        "exact_cover_seconds": None,
    }

    print(f"主任务 n={n}，L 拉丁={latin_a}，M 拉丁={latin_b}，正交拉丁方对={valid}")
    if valid:
        t = perf_counter()
        transversals = enumerate_transversals(a, b)
        summary["enumeration_seconds"] = perf_counter() - t
        summary["transversal_count"] = len(transversals)
        summary["transversals_sha256"] = write_transversals(list_path, transversals)
        print(f"公共横截线总数：{len(transversals)}", flush=True)

        t = perf_counter()
        cover, nodes = find_exact_cover(n, transversals)
        summary["exact_cover_seconds"] = perf_counter() - t
        summary["exact_cover_nodes"] = nodes
        summary["exact_cover_exists"] = cover is not None
        print(f"精确覆盖搜索节点数：{nodes}")
        if cover is None:
            print("不可扩充")
        else:
            third = make_and_verify_third(a, b, transversals, cover)
            summary["third_square"] = third
            summary["third_square_verified"] = True
            print("可扩充。已验证的第三个方阵为")
            for row in third:
                print(*row)
    else:
        # 无效输入的清单为空。JSON 中的 null 表示没有执行该项搜索。
        summary["transversals_sha256"] = write_transversals(list_path, ())
        print("输入未通过检查，跳过横截线枚举与精确覆盖搜索。")

    summary["elapsed_seconds"] = perf_counter() - started
    with summary_path.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False, allow_nan=False)
        f.write("\n")
    return 0 if valid else 1


def main():
    parser = argparse.ArgumentParser(description="枚举两个正交拉丁方的公共横截线并判定可扩充性")
    parser.add_argument("L", type=Path)
    parser.add_argument("M", type=Path)
    parser.add_argument("OUT_PREFIX")
    args = parser.parse_args()

    self_test()
    try:
        return run(args.L, args.M, args.OUT_PREFIX)
    except (OSError, ValueError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
