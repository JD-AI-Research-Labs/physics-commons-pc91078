"""Small independent checks for PC-91078. Python 3.10+, standard library.

SPDX-License-Identifier: Apache-2.0
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product


def zeros(n):
    return [[Q(0)] * n for _ in range(n)]


def solve(matrix, rhs):
    """Gauss-Jordan elimination in rational arithmetic."""
    rows = [list(row) + [b] for row, b in zip(matrix, rhs, strict=True)]
    for i, current in enumerate(rows):
        if not current[i]:
            pivot = next(j for j in range(i + 1, len(rows)) if rows[j][i])
            rows[i], rows[pivot] = rows[pivot], current
        den = rows[i][i]
        normal = [x / den for x in rows[i]]
        rows[i] = normal
        for j, other in enumerate(rows):
            if j != i and other[i]:
                rows[j] = [x - other[i] * y for x, y in zip(other, normal)]
    return [row[-1] for row in rows]


def directly(h):
    """Full occupation generator. Count successful injections at the right."""
    n = len(h) - 1
    size = 1 << n
    generator, arrivals = zeros(size), zeros(size)
    for x in range(size):
        for i, length in enumerate(h):
            if i == 0:
                y = x & ~1
            elif i == n:
                y = x | (1 << (n - 1))
            else:
                different = ((x >> (i - 1)) ^ (x >> i)) & 1
                y = x ^ ((3 * different) << (i - 1))
            if y != x:
                rate = 1 / length
                generator[x][y] += rate
                generator[x][x] -= rate
                if i == n:
                    arrivals[x][y] += rate

    ones = [Q(1)] * size
    pi = solve([*zip(*generator)][:-1] + [ones], [Q(0)] * (size - 1) + [Q(1)])
    assert sum(pi) == 1 and min(pi) > 0
    assert all(sum(pi[i] * row[j] for i, row in enumerate(generator)) == 0
               for j in range(size))
    means = [sum(pi[x] for x in range(size) if x & (1 << j)) for j in range(n)]
    assert means == [sum(h[:i]) for i in range(1, n + 1)]
    intensities = [sum(row) for row in arrivals]
    rate = sum(p * k for p, k in zip(pi, intensities))
    assert rate == 1

    # Differentiate the dominant eigenpair of Q + (exp(z)-1) arrivals.
    rhs = [rate - k for k in intensities]
    v = solve(generator[:-1] + [pi], rhs[:-1] + [Q(0)])
    assert all(sum(a * b for a, b in zip(row, v)) == rhs[i]
               for i, row in enumerate(generator))
    assert sum(p * b for p, b in zip(pi, v)) == 0
    return 1 + 2 * sum(p * sum(a * b for a, b in zip(row, v))
                       for p, row in zip(pi, arrivals)) / rate


def compressed(h):
    """Build the symmetric compressed pair array directly from upper.md."""
    n = len(h) - 1
    pairs = list(combinations_with_replacement(range(1, n), 2))
    index = {pair: j for j, pair in enumerate(pairs)}
    energy = zeros(len(pairs))
    trace = [h[i] if i == j else Q(0) for i, j in pairs]
    for j in range(1, n):
        for i in range(1, n + 1):
            weight = 1 / (n * h[i - 1 + int(i > j)])
            diff = [(index.get(tuple(sorted((k, j)))), sign)
                    for k, sign in ((i, 1), (i - 1, -1))]
            for u, a in diff:
                for v, b in diff:
                    if u is not None and v is not None:
                        energy[u][v] += weight * a * b
    g = solve(energy, trace)
    maximum = sum(a * b for a, b in zip(trace, g))
    return Q(1, 3) + Q(2, 3) * sum(v**3 for v in h) + Q(2, n) * maximum


def check_profiles():
    count = 0
    for z in [Q(1, 100), Q(1, 2), Q(5, 6), Q(99, 100), Q(1)]:
        t, v = z**4, z**2
        for A, d in [(Q(1), Q(0)), (Q(0), Q(1)), (2*t, Q(3, 2))]:
            g0 = (t*d - A/4) / (1 + t*t*v)
            b0 = -v*g0
            h0 = -d/2 - t*b0
            R = (t - 1)*g0
            P = -2*(v*(b0 + t*t*g0) - t*(1+t)*h0) - R*(1 + v*t*t)
            Q1 = -2*(v*t*g0 - (1+t)*h0/2) - R*v*t
            S = (2*g0 + R)*v/4
            assert (P, Q1, S) == (-(1+t)*A/4, -(1+t)*d/2, -(1+t)*b0/4)
            for x, y, q, H in product([Q(1, 100), Q(1), Q(7)],
                                      [Q(1, 2), Q(1), Q(31)],
                                      [Q(-5), Q(0), Q(4)],
                                      [Q(-2), Q(0), Q(1)]):
                G = x*(q+g0)
                B = -v*y*G/x
                J = v*(B*B/y + G*G/x) + H*H*(1/y + t/x)
                error = (v*((B-y*b0)**2/y + (G-x*g0)**2/x)
                         + (H-y*h0)**2/y + t*(H-x*h0)**2/x)
                M = B + v*G - v*(x-y)*g0
                assert M == v*(x-y)*q
                assert error >= 2*z*abs(h0*M)
                anchor = v*(b0**2 + g0**2) + (1+t)*h0**2
                comparison = (J + y*anchor + (x-y)*(v*t*g0**2 + t*h0**2)
                              - 2*(v*(B*b0 + G*g0) + (1+t)*H*h0) - R*(B+v*G))
                assert comparison == error - R*M
                count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without the -O flag to enable the exact checks.")
    print("Rational profile substitutions", check_profiles())
    count = 0
    for n in range(1, 6):
        for lengths in [[1]*(n+1), list(range(1, n+2)),
                        [1 + (i*7+2) % 9 for i in range(n+1)], [97] + [1]*n]:
            h = [Q(i, sum(lengths)) for i in lengths]
            value = directly(h)
            assert compressed(h) == value == compressed(h[::-1])
            if len(set(h)) == 1:
                assert value == Q(1, 3) + Q(1, 3*(n+1))
            count += 1
    print("Full generator vs compressed pairs", count)
    print("PASS")


if __name__ == "__main__":
    main()
