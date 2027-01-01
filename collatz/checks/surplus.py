"""Note 007. Finite exceptions and sharp nonmatching-suffix constructions."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from offsets import data, follow, words


def threshold(delta):
    """First integer h with (3/2)^h greater than the forced slope."""
    if delta < 0:
        raise ValueError("Require t >= 3r")
    d = 6 + delta // 2
    h = 0
    while 3**h <= 1 << (h + d):
        h += 1
    return h


def small_paths():
    for w in (1, 3, 5, 7, 9):
        x, b = w, 0
        for a in range(1, 8):
            while x % 2 == 0:
                b += 1
                x //= 2
            x = (3 * x + 1) // 2
            if a == 5 and b < 4:
                assert x >= 8
            if a == 6:
                assert b >= 4
            if a == 7:
                assert b >= 6 and x == 2
    for w in range(3, 14, 2):
        x, a = w, 0
        while x not in (1, 5, 7, 10):
            if x % 2:
                x = (3 * x - 1) // 2
                a += 1
            else:
                x //= 2
            assert a <= 3
    # Square the three cut constants away from the exceptional cases.
    factor2 = Q(49, 50)
    assert factor2 * 15**2 * 2**6 / 2**2 > 32**2
    assert factor2 * 15**2 * 2**9 / 7**2 > 32**2
    assert factor2 * 5**2 * 2**12 / 7**2 > 32**2
    assert factor2 * 5**2 * 2**15 / 10**2 > 32**2


def impossible_offsets():
    """For a cycle magnitude s derive each possible B(W)=M*3^(j-J)."""
    pairs = set()
    # Every h_i <= 3 in the three exceptional cases, as shown in Note 007.
    for e, s in ((3, 5), (3, 7), (4, 10)):
        for counts in combinations_with_replacement(range(4), e):
            if (counts[0] == 0) != (s % 2 == 1):
                continue
            a = counts[-1]
            M = sum(2**(i + h) * 3**(a - h) for i, h in enumerate(counts))
            M -= (s - 1) * 3**a
            if M > 0:
                J = e + a
                while M % 3 == 0:
                    M //= 3
                    J -= 1
                pairs.add((M, J))
    assert pairs == {(1, 3), (1, 4), (1, 5), (1, 2), (5, 4), (7, 5), (5, 6)}
    checked = 0
    for M, J in sorted(pairs):
        a = -1
        while M * Q(3, 2)**a < 2**J:
            x = 1 + M * Q(3)**a
            if x >= 2:
                checked += 1
                used, seen = 0, set()
                while x > 1 and used <= J + a and x not in seen:
                    seen.add(x)
                    assert x.denominator % 2
                    if x.numerator % 2:
                        x = (3 * x - 1) / 2
                    else:
                        x /= 2
                        used += 1
                assert x != 1 or used != J + a, (M, J, a)
            a += 1
    return len(pairs), checked


def example(delta, index=0):
    if delta % 2:
        W, V, z = "01010000", "00101011", -7
    else:
        W, V, z = "01100", "00001", -5
    B, p = data(W)
    C, k = data(V)
    j, r = len(W), W.count("0")
    assert (B - C) == (z + 1) * 3**k
    matches = {q for _, b, q in words(j) if b == B}
    assert matches == {p - 1, p}
    t = 3 * r + delta
    L, h = t + p - k, threshold(delta)
    D = 1 << (6 + delta // 2)
    assert D == 1 << (p - k + L // 2)
    # u is fixed modulo 2^j by W, and modulo 3^h by the extra initial odds.
    u0 = -B * pow(3, -(t + p), 1 << j) % (1 << j)
    v = 4 * pow(D << t, -1, 3**h) % 3**h
    u = u0 + (1 << j) * (((v - u0) * pow(2, -j, 3**h)) % 3**h + index * 3**h)
    n = (u << t) - 1
    A = D * (n + 1) - 5
    assert (A + 1) % 3**h == 0
    m = ((A + 1) // 3**h << h) - 1
    path = "110" * (L // 2) + "1" * (L % 2)
    assert 0 < m < n and follow(m, "1" * h) == A
    assert follow(A, path) == 3**L * u + z
    left, right = "1" * t + W, "1" * h + path + V
    assert right.count("1") == left.count("1") + h
    y = follow(n, left)
    assert follow(m, right) == y
    return n, m, h, len(left), len(right), y


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    small_paths()
    print("Offset pairs, signed starts:", *impossible_offsets())
    for delta in range(65):
        record = example(delta)
        example(delta, 1)
        if delta < 6:
            print(delta, *record)
    print("Direct replay passed for 130 pairs")
