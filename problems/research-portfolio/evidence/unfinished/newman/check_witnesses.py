"""Multiply the signed partition factors exactly through each witness's cutoff."""

import json
from pathlib import Path


def check(path):
    witness = json.loads(path.read_text(encoding="utf-8"))
    cutoff, rows = witness["H"], witness["rows"]
    assert len(rows) == cutoff
    coefficients = [1] + [0] * cutoff
    for k, row in enumerate(rows, start=1):
        assert len(row) == cutoff // k and set(row) <= {"+", "-"}
        product = coefficients.copy()
        for j, sign in enumerate(row, start=1):
            shift = j * k
            multiplier = 1 if sign == "+" else -1
            for degree in range(shift, cutoff + 1):
                product[degree] += multiplier * coefficients[degree - shift]
        coefficients = product
    assert all(abs(value) <= 1 for value in coefficients)
    print(f"{path.name}: {sum(map(len, rows))} signs, degrees 0 through {cutoff} verified")


if __name__ == "__main__":
    for prefix in (64, 72):
        check(Path(__file__).with_name(f"witness-{prefix}-120.json"))
