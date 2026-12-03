"""Verify Boyer's 4b from a JSON array of six rows of integer roots."""

import json
import sys
from pathlib import Path


def verify(roots):
    if not isinstance(roots, list) or len(roots) != 6 or any(
        not isinstance(row, list) or len(row) != 6 for row in roots
    ):
        raise ValueError("expected a 6 by 6 array of roots")
    entries = [x for row in roots for x in row]
    if any(type(x) is not int or x <= 0 for x in entries):
        raise ValueError("every root must be a positive integer")
    if len(set(entries)) != 36:
        raise ValueError("the 36 roots must be distinct")
    cubes = [[x**3 for x in row] for row in roots]
    sums = [sum(row) for row in cubes] + [sum(col) for col in zip(*cubes)]
    sums += [sum(cubes[i][i] for i in range(6)), sum(cubes[i][5-i] for i in range(6))]
    if len(set(sums)) != 1:
        raise ValueError(f"unequal cube sums in row, column, diagonal order: {sums}")
    return sums[0]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python verify_six_cube_square.py roots.json")
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    print("Verified 36 distinct positive roots and all 14 cube sums:", verify(json.loads(Path(sys.argv[1]).read_text())))
