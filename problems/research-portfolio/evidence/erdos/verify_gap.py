"""Verify an explicit interval Sidon set. Only the Python standard library is used."""

from math import gcd, isqrt


def certificate(p, root, multiplier, left, right, removed, span, lower_hundredths):
    order = p - 1
    modulus = p * order
    assert all(p % d != 0 for d in range(2, isqrt(p) + 1))
    assert gcd(order, multiplier) == 1
    h = pow(root, multiplier, p)
    values = []
    powers = set()
    power = 1
    for index in range(order):
        assert power not in powers
        powers.add(power)
        value = power + p * ((index - power) % order)
        assert value % order == index and value % p == power
        values.append(value)
        power = power * h % p
    assert power == 1
    assert left in values and right in values
    retained = [v for v in values if not left < v < right]
    assert len(values) - len(retained) == removed
    shifted = [(v - right) % modulus + 1 for v in retained]
    size = len(set(shifted))
    assert size == p-1-removed and min(shifted) == 1 and max(shifted) == span
    assert 100*size > lower_hundredths
    assert (100*size - lower_hundredths)**2 > 10000*span
    print(f"{size} marks in [1,{span}]; excess > {lower_hundredths}/100")


if __name__ == "__main__":
    certificate(65521, 17, 17191, 3263068256, 3264501626, 0, 4291502551, 1043)
    certificate(147457, 10, 7771, 800705875, 807168655, 8, 21736956613, 1341)
