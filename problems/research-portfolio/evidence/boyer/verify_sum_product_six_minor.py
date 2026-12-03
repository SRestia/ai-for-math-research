"""Check the fixed Jacobian minor on Wróblewski's published square, supplied as JSON."""
import json
import sys
from pathlib import Path

import sympy as sp


def verify(square):
    if len(square) != 6 or any(len(row) != 6 for row in square):
        raise ValueError("expected six rows of six integers")
    flat = [value for row in square for value in row]
    assert all(type(value) is int for value in flat) and len(set(flat)) == 36
    rows = [list(range(6*i, 6*i+6)) for i in range(6)]
    columns = list(zip(*rows))
    diagonals = [list(range(0,36,7)), list(range(5,31,5))]
    for line in rows + columns + diagonals:
        assert sum(flat[j] for j in line) == 408
        assert sum(flat[j]**2 for j in line) == 36826
    other = rows[1:] + columns[:-1] + diagonals
    D = sp.Matrix([[int(j in line)-int(j in rows[0]) for j in range(36)] for line in other])
    J = D.col_join(D*sp.diag(*flat))
    det = J[:,list(range(22))+[24,25]].det(method="domain-ge")
    assert det == 472561899201660364096
    return det


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python verify_sum_product_six_minor.py square.json")
    data = sys.stdin.read() if sys.argv[1] == "-" else Path(sys.argv[1]).read_text(encoding="utf-8")
    print("Jacobian determinant", verify(json.loads(data)))
