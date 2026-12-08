"""Finite exact checks for the constructions in the accompanying paper.

Run with Python 3. No external packages or network access are needed.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def outer(vector):
    return tuple(tuple(x * y for y in vector) for x in vector)


def vector_scale(factor, vector):
    return tuple(factor * x for x in vector)


def projection(vector):
    norm_sq = dot(vector, vector)
    return tuple(vector_scale(1 / norm_sq, row) for row in outer(vector))


def check_mass_tails():
    for bound in range(1, 15):
        # The first N terms of sum 2^-j are 2(1-2^-N).
        side = sum((F(1, 2**j) for j in range(bound)), F(0))
        omitted = F(1, 4) - side * side / 16
        assert omitted == F(1, 2 ** (bound + 1)) - F(1, 2 ** (2 * bound + 2))
        assert 2 * omitted <= F(1, 2**bound)
    return 14


def check_diagonal_codes():
    count = 0
    # -1 is a negative event, 0 an unused direction, 1 a positive event.
    for signs in product((-1, 0, 1), repeat=4):
        for free in (F(0), F(1, 3), F(1, 2), F(2, 3), F(1)):
            success_gain = F(0)
            positive_trace = F(0)
            for n, sign in enumerate(signs):
                mass = F(1, 2 ** (n + 4))
                first = F(1) if sign > 0 else F(0) if sign < 0 else free
                second = F(0) if sign > 0 else F(1) if sign < 0 else 1 - free
                # Either open test is a valid decoder when both succeed.
                bits = [b for b, holds in ((1, first > F(1, 3)), (0, first < F(2, 3))) if holds]
                assert bits and all(sign == 0 or b == int(sign > 0) for b in bits)
                success_gain += sign * mass * (first - second)
                positive_trace += abs(sign) * mass
            assert success_gain == positive_trace
            count += 1
    return count


def check_moving_columns():
    # One origin and four possible target positions in each block.
    count = 0
    for first_marks in product(range(-1, 4), repeat=3):
        total = F(0)
        for n, t in enumerate(first_marks):
            if t < 0:
                # A legal nonprojective kernel choice with an off-diagonal entry.
                column = (F(1, 2), F(1, 6), F(0), F(0), F(0))
            else:
                plus = [F(int(i == 0 or i == t + 1)) for i in range(5)]
                minus = plus.copy()
                minus[t + 1] = -1
                e = projection(plus)
                assert matvec(e, plus) == tuple(plus)
                assert matvec(e, minus) == (0,) * 5
                assert dot(plus, minus) == 0
                column = matvec(e, (1, 0, 0, 0, 0))
                assert column[t + 1] == F(1, 2)
                total += F(1, 2 ** (n + t + 4))
            # Adversarial approximants may keep or discard small coordinates.
            for mask in range(16):
                approx = tuple(x if i == 0 or (mask >> (i - 1)) & 1 else F(0)
                               for i, x in enumerate(column))
                delta = tuple(x - y for x, y in zip(approx, column))
                if dot(delta, delta) >= F(1, 16):
                    continue
                possible = [j for j in range(4) if approx[j + 1]]
                read_through = max(possible, default=-1)
                assert (0 <= t <= read_through) == (t >= 0)
                count += 1
        assert 0 <= total <= F(1, 4)
    return count


def check_faithful_blocks():
    count = 0
    for n, t in product(range(8), range(9)):
        for eta in (F(1, 2), F(1, 17), F(3, 4096)):
            # Distinct basis indices within and across the eight finite blocks.
            j, k = 10 * n, 10 * n + 1 + t
            q, r = F(1, 2 ** (j + 1)), F(1, 2 ** (k + 1))
            amplitude = eta * F(1, 2 ** (n + t + 4)) * q * r
            # The two form bounds follow from positive diagonals and determinants.
            assert eta**2 * q * r - amplitude**2 > 0
            assert q * r - amplitude**2 > 0
            diff = ((0, amplitude), (amplitude, 0))
            assert matvec(diff, (1, 1)) == (amplitude, amplitude)
            assert matvec(diff, (1, -1)) == (-amplitude, amplitude)
            count += 1
    return count


def check_projections():
    count = 0
    for vector in product(range(-2, 3), repeat=3):
        if vector == (0, 0, 0):
            continue
        p = projection(vector)
        for j in range(3):
            column = tuple(row[j] for row in p)
            assert matvec(p, column) == column
            assert dot(column, column) == p[j][j]
            for size in range(4):
                assert p[j][j] - dot(column[:size], column[:size]) == dot(column[size:], column[size:])
            count += 1
    return count


def check_luders():
    count = 0
    for v in ((1, 0), (0, 1), (3, 4), (4, -3), (5, 12)):
        p = projection(v)
        for s, t in product((F(0), F(1, 13), F(1, 2), F(1)), repeat=2):
            a = tuple(tuple(s * int(i == j) + (t - s) * p[i][j] for j in range(2))
                      for i in range(2))
            for u in ((1, 0), (0, 1), (F(3, 5), F(-4, 5))):
                au = matvec(a, u)
                r = outer(au)
                trace = r[0][0] + r[1][1]
                ru = matvec(r, u)
                b = dot(u, ru)
                assert trace == dot(au, au) and b == dot(u, au)**2
                if b:
                    root = F(isqrt(b.numerator), isqrt(b.denominator))
                    assert root**2 == b and vector_scale(1 / root, ru) == au
                else:
                    assert trace == 0 and au == (0, 0)
                count += 1
    return count


if __name__ == "__main__":
    for label, check in (
        ("Geometric tail identities", check_mass_tails),
        ("Diagonal separators and optimal scores", check_diagonal_codes),
        ("Finite moving-column decodings", check_moving_columns),
        ("Faithful relative-order blocks", check_faithful_blocks),
        ("Projection column and tail identities", check_projections),
        ("Luders reconstructions including zero outputs", check_luders),
    ):
        print(f"{label}: {check()} passed")
