"""Run the finite checks in the paper using integer and rational arithmetic."""

from fractions import Fraction
from itertools import combinations, product
from math import prod


def entropy_product(masses):
    """Return exp(total mass times entropy), with the empty product equal to 1."""
    total = sum(masses)
    return Fraction(total**total, prod(m**m for m in masses))


def overlap():
    # The row sums to 16. The prior weights have their own normalization.
    row = [1, 4, 6, 4, 1]
    count = 0
    for width in range(2, 6):
        outputs = range(width + 4)
        channel = [[row[y-i] if 0 <= y-i < 5 else 0 for y in outputs]
                   for i in range(width)]
        for size in range(2, width + 1):
            for support in combinations(range(width), size):
                common = [min(channel[i][y] for i in support) for y in outputs]
                endpoints = (support[0], support[-1])
                assert common == [min(channel[i][y] for i in endpoints) for y in outputs]
                for weights in product(range(1, 4), repeat=size):
                    columns = [[w * channel[i][y] for i, w in zip(support, weights)]
                               for y in outputs]
                    lhs = prod(map(entropy_product, columns))
                    assert lhs >= entropy_product(weights)**sum(common)
                    count += 1
    assert count == 1314
    print("Translated channels checked", count)


def grid():
    # Include negative points and points on half-open cell boundaries.
    points = [Fraction(i, 12) for i in range(-29, 30)]
    count = 0
    for n in range(2, 12):
        offsets = [Fraction(j, n) for j in range(n)]
        for x, y in combinations(points, 2):
            if y - x < 1 - Fraction(1, n):
                assert any((x - t) // 1 == (y - t) // 1 for t in offsets)
                count += 1
    assert count == 4748
    print("Nearby pairs covered by shifted grids", count)


def rigidity():
    count = 0
    for points in combinations(range(-3, 5), 4):
        d = min(y - x for x, y in zip(points, points[1:]))
        for weights in product([1, 2, 4], repeat=4):
            def variance(z):
                # Return variance times the square of the normalizing mass.
                total = sum(weights)
                first = sum(w*x for w, x in zip(weights, z))
                second = sum(w*x*x for w, x in zip(weights, z))
                return total * second - first**2

            gap = variance(points) - d*d*variance(range(4))
            residual = [x - d*i for i, x in enumerate(points)]
            assert gap >= variance(residual) >= 0
            assert (gap == 0) == (points[-1] - points[0] == 3*d)
            count += 1
    assert count == 5670
    print("Rank and variance comparisons", count)


def dust():
    # Mass 1/k is spread uniformly over n=2^k points i/(kn), i=1,...,n.
    # The sum of squares gives the exact power even for n=2^64.
    for k in (2, 4, 8, 16, 32, 64):
        n = 2**k
        p = Fraction(1, k)
        power = p * Fraction((n+1)*(2*n+1), 6*k*k*n*n)
        assert power <= p**3 and p * (n.bit_length()-1) == 1
    print("Collapsing component retains one weighted bit in all 6 cases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without optimization so assertions are active.")
    overlap()
    grid()
    rigidity()
    dust()
