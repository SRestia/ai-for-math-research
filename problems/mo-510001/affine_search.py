"""Explore odd spectral moments of two point stabilizers in affine groups."""

import argparse
import numpy as np
from sympy import divisors, primerange, primitive_root


def spectrum(p, size):
    generator = int(primitive_root(p))
    index = (p - 1) // size
    steps = np.array([pow(generator, index * j, p) for j in range(size)])
    member = np.zeros(p, dtype=np.int8)
    member[steps] = 1
    shifts = np.arange(p)
    enter = member[(steps[:, None] - shifts) % p]
    leave = member[(steps[:, None] + shifts) % p]
    eigenvalues = []
    weights = []
    for char, mult in [(0, 1)] + [(pow(generator, j, p), size) for j in range(index)]:
        phase = np.exp(2j * np.pi * ((char * shifts) % p) / p)
        block = (enter * phase) @ leave.T
        assert np.max(np.abs(block - block.conj().T)) < 1e-8
        vals = np.linalg.eigvalsh(block)
        if char == 0:
            degree = int(np.rint(block[0].real.sum()))
            assert abs(vals[-1] - degree) < 1e-7
            vals = vals[:-1]
        eigenvalues.extend(vals)
        weights.extend([mult] * len(vals))
    return degree, np.array(eigenvalues), np.array(weights)


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--limit", type=int, default=100)
    args = arg.parse_args()
    worst = (float("inf"), None)
    counts = 0
    for p in primerange(3, args.limit + 1):
        for h in divisors(p - 1):
            if h < 2:
                continue
            degree, vals, multiplicities = spectrum(p, h)
            vals = vals / np.max(np.abs(vals))
            for r in [*range(3, 40, 2), 51, 101, 201, 501, 1001, 2001]:
                pos = np.sum(multiplicities[vals > 0] * vals[vals > 0] ** r)
                neg = np.sum(multiplicities[vals < 0] * (-vals[vals < 0]) ** r)
                margin = (pos - neg) / (pos + neg)
                if margin < worst[0]:
                    worst = (margin, (p, h, r, degree))
                if margin < -1e-7:
                    print("candidate", p, h, r, margin, degree, flush=True)
            counts += 1
    print("groups", counts, "smallest relative spectral margin", worst)


if __name__ == "__main__":
    main()
