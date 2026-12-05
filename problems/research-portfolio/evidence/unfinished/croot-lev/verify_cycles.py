"""Independent certificate checker; never searches for a tour."""
import json
from itertools import combinations
from math import comb, gcd
from pathlib import Path


def check():
    by_size = {m: {} for m in range(4, 25)}
    count = 0
    for line in Path(__file__).with_name("cycles.jsonl").read_text().splitlines():
        m, sums, tour = json.loads(line)
        assert len(set(sums)) == 4 and sorted(tour) == list(range(m))
        orbit = set()
        for u in range(1, m):
            if gcd(u, m) != 1:
                continue
            for t in range(m):
                image = frozenset((u*s + 2*t) % m for s in sums)
                if image in orbit:
                    continue
                orbit.add(image)
                walk = [(u*x + t) % m for x in tour]
                assert sorted(walk) == list(range(m))
                assert all((v+w) % m in image for v, w in zip(walk, walk[1:] + walk[:1]))
                assert image not in by_size[m]
                by_size[m][image] = True
        count += 1
    covered = 0
    total = 0
    for m, checked in by_size.items():
        for sums in combinations(range(m), 4):
            # Every two-step word gives a translation by a difference of sums.
            # The component of zero contains the difference subgroup and its
            # translate by the first sum. These cosets exhaust the component.
            index = gcd(m, *(x-sums[0] for x in sums[1:]))
            is_connected = index == 1 or (index == 2 and sums[0] % 2 == 1)
            assert (frozenset(sums) in checked) == is_connected
        covered += len(checked)
        total += comb(m, 4)
    print(f"orders=4..24; four-sets={total}; connected={covered}; "
          f"disconnected={total-covered}; certified affine orbits={count}")


if __name__ == "__main__":
    check()
