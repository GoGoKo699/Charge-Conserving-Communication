#!/usr/bin/env python3
"""Compare sorted-prefix bounds and explicit schedules with direct propagation."""
from itertools import accumulate, product
from math import comb

from verify import rank_vector


def prefix_bounds(K, q):
    """Return U_0 through U_K, followed by the total mass bound."""
    m = K - 1
    row = [0] + [1] * m
    for a in range(q):
        row.append(min(1 << a, row[m] + 1))
        row = [0] + [row[k - 1] + row[k + 1] for k in range(1, m + 1)]
    return row + [min(1 << q, row[m] + 1), 1 << q]


def schedule(K, j, q, orientation):
    """Return the initial B charge and direction tuple for the requested j."""
    target = min(j, K - j)
    tail = K - 2 * target
    if q < K + tail:
        b = target + q // 2
        word = (-1,) * q
    else:
        b = 0
        middle = tuple(orientation * (-1) ** i for i in range(q - K - tail))
        word = (1,) * K + middle + (-1,) * tail
    if j != target:
        return K - b, tuple(-s for s in word)
    return b, word


def exhaustive():
    """No schedule formula is used to select words or evaluate their ranks."""
    count = 0
    for K in range(3, 9):
        for q in range(12):
            bound = prefix_bounds(K, q)
            best = [0] * (K - 1)
            for word in product((-1, 1), repeat=q):
                for b in range(K + 1):
                    vector = rank_vector(K, b, word)
                    sums = accumulate(sorted(vector, reverse=True))
                    for k, total in enumerate(sums, 1):
                        assert total <= bound[k], (K, q, b, word, k, total, bound)
                    best = list(map(max, best, vector[1:-1]))
                    count += 1
            assert best == [bound[1]] * (K - 1), (K, q, best, bound)
    assert count == 159705
    return count


def witnesses():
    count = 0
    for K in range(3, 17):
        for q in range(42):
            optimum = prefix_bounds(K, q)[1]
            for j in range(1, K):
                for sign in (-1, 1):
                    b, word = schedule(K, j, q, sign)
                    assert 0 <= b <= K and len(word) == q
                    value = rank_vector(K, b, word)[j]
                    assert value == optimum, (K, j, q, b, word, value, optimum)
                    count += 1
    assert count == 9996
    return count


def controls():
    # With neither endpoint caps nor spatial cutoffs the peak is binomial.
    assert comb(6, 3) == 20 and prefix_bounds(3, 6)[1] == 17
    # Alternating at the center need not maximize an off-center sector.
    assert rank_vector(6, 0, (1,) * 7 + (-1,))[1] == 28
    assert rank_vector(6, 5, (-1,) * 8)[1] == prefix_bounds(6, 8)[1] == 70


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so assertions remain enabled.")
    print(f"Checked all prefixes and sector maxima over {exhaustive():,} cases.")
    print(f"Checked {witnesses():,} schedules at their requested sectors.")
    controls()
    print("Controls passed (20 vs 17, 28 vs 70).")
