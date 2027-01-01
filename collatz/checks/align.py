"""Replay the finite correspondences of Note 011 using integers only."""
from collections import Counter, defaultdict
from fractions import Fraction
from targets import step, walk, hit_counts


def strip(x, p):
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a, x


def split(x):
    t, u = strip(x, 2)
    k, q = strip(u, 3)
    return t, k, q


def trace(m):
    xs, odds, seen = [], [0], set()
    x = m
    while x not in seen:
        assert len(xs) < 10000
        seen.add(x)
        xs.append(x)
        odds.append(odds[-1] + x % 2)
        x = step(x, 1)
    return xs, odds


def forward(xs):
    """Select labels directly, without taking a reverse branch."""
    result = set()
    for i, y in enumerate(xs):
        if y % 2 == 0:
            continue
        for b in range(1, y.bit_length()):
            N = (y >> b) + 1
            t, k, q = split(N)
            j = i + b + t
            if j >= len(xs):
                continue
            s = N * 2**b - y
            hit = hit_counts(s, b)
            if not hit or sum(hit) > t + b:
                continue
            a, ell = hit
            A = k + t + b - ell
            assert xs[j] + 1 == q * 3**A
            assert walk(y, a + ell, 1)[1] + 1 == 3**(a + k) * 2**(t + b - a - ell) * q
            result.add((i, j, N, b, s))
    return result


def reverse(xs, odds, counts):
    """Independently generate the entire table from every even endpoint."""
    result = set()
    for j, x in enumerate(xs):
        if x % 2:
            continue
        A, q = strip(x + 1, 3)
        p, s = 0, 1
        for i in range(j - 1, -1, -1):
            if p == A:
                break
            if xs[i] % 2 == 0:
                s *= 2
                continue
            assert s % 3 == 1
            s = (2 * s + 1) // 3
            p += 1
            k, L = A - p, j - i
            assert xs[i] + s == 2**L * 3**k * q
            assert walk(s, L, -1) == (p, 1)
            for t in range(min(p, L - 1) + 1):
                N = 2**t * 3**k * q
                if N < 2:
                    continue
                b = L - t
                assert 0 < s < 2**b and s % 2
                # Compare the normalized gain from m at i with the endpoint.
                gain = Fraction(3**odds[i], 2**(i + b))
                B = Fraction((x + 1) * 2**j, 3**odds[j])
                assert gain == N / B
                if gain > 1:
                    assert xs[0] < N - 1
                    counts["wins"] += 1
                if gain == 1:
                    counts["ties"] += 1
                if t == p:
                    counts["boundary"] += 1
                result.add((i, j, N, b, s))
    return result


def main():
    counts = Counter()
    best = []
    for m in range(1, 1025):
        xs, odds = trace(m)
        table = forward(xs)
        assert table == reverse(xs, odds, counts)
        counts["labels"] += len(table)
        groups = defaultdict(list)
        for i, j, N, b, s in sorted(table):
            groups[N].append((i, j, b, s, Fraction(3**odds[i], 2**(i+b))))
        for N, rows in groups.items():
            assert len({b - hit_counts(s, b)[1] for i, j, b, s, g in rows}) == len(rows)
            for prev, nxt in zip(rows, rows[1:]):
                assert prev[1] < nxt[1] and prev[4] > nxt[4]
                counts["ordered pairs"] += 1
            if len(rows) > len(best):
                best = rows
                example = (m, N - 1)
    print("1,024 simple prefixes:", dict(counts))
    print("Longest list, start and n:", example)
    print("Rows (i, j, b, s, gain / 2^b):", best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
