"""Exact tests for Note 008. Run from the repository root with Python 3.9+."""
from offsets import data, follow, words, lift
from shift_bounds import roots, tables
from surplus import threshold, example


def separation():
    """Check the finite cases in the strict-gain lemma."""
    for a in range(1, 257):
        q = 3**a
        b = q.bit_length()
        t0 = 3 + 2 * max(0, b - a - 6)
        scale = 81 if a <= 10 else 1 << t0
        assert ((1 << b) - q) * scale >= (a - 2) << b
    # a >= 257. It suffices to dominate 484*a^15 by 2^(a-9).
    assert (1 << (257 - 9)) > 484 * 257**15
    assert 258**15 < 2 * 257**15
    assert 3**2 > 2**3
    # The smaller source is the last visited value below n.
    cases = 0
    for n in range(7, 81, 8):
        for m in range(1, n, 2):
            x, a, f = m, 0, 0
            while a <= 10 and f < 10:
                if x % 2:
                    x, a = (3 * x + 1) // 2, a + 1
                else:
                    x //= 2
                    f += 1
                if x < n or a > 10 or f >= 10:
                    break
                # A target in [2^j*n,2^j*(n+1)) requires 2^j < (3/2)^10.
                for j in range(6):
                    if n << j <= x < (n + 1) << j:
                        cases += 1
                        assert 3**a > 1 << (a + f + j)
    return cases


def cuts(t, shifts, H):
    max_height = (3**H).bit_length() - 1 - H
    return sorted({(d + f, s) for s, f, a in roots(max_height)
                   for d in shifts if d + f <= max_height and a <= t + d})


def inverse(z, budget, height, gain=1):
    """Return the first reverse word beating the threshold, or None."""
    if budget == 0 or z % 3 == 0:
        return None
    # Use i-1 even inverses before the next odd one. The first legal i
    # is determined modulo 2. Even all remaining odds must be able to win.
    i = 1 if z % 3 == 2 else 2
    while gain * 3**budget > 1 << (height + i - 1 + budget):
        u = ((z << i) - 1) // 3
        if 3 * gain > 1 << (height + i):
            return "0" * (i - 1) + "1"
        tail = inverse(u, budget - 1, height + i, 3 * gain)
        if tail is not None:
            return "0" * (i - 1) + "1" + tail
        i += 2
    return None


def decision(t, W, n, H):
    """Return (smaller visitor, forward word) or None in the theorem range.

    Word enumeration is exponential in len(W). Intended for short suffixes.
    """
    B, p = data(W)
    r = len(W) - p
    if not W.startswith("0") or t < 3 * r or n < 2 or not 0 <= H < threshold(t - 3 * r):
        raise ValueError("Outside the stated range")
    y = follow(n, "1" * t + W)
    by_shift = {p - k: v for v, b, k in words(len(W)) if b == B}
    d = min(by_shift)
    if d < 0:
        source = ((n + 1) >> -d) - 1
        path = "1" * (t + d) + by_shift[d]
        assert 0 < source < n and follow(source, path) == y
        return source, path
    for h, s in cuts(t, by_shift, H):
        Z = ((n + 1) << h) - s
        inv = inverse(Z, H, h)
        if inv is None:
            continue
        source = Z
        for bit in inv:
            source = 2 * source if bit == "0" else (2 * source - 1) // 3
        f = a = 0
        x = s
        minus = ""
        while x != 1:
            minus += str(x % 2)
            if x % 2:
                x, a = (3 * x - 1) // 2, a + 1
            else:
                x, f = x // 2, f + 1
        d = h - f
        path = inv[::-1] + minus + "1" * (t + d - a) + by_shift[d]
        assert 0 < source < n and follow(source, path) == y
        assert path.count("1") <= t + p + H
        return source, path
    return None


def brute(y, n, budget):
    """Physical inverse search with a remaining-odds shifted growth bound."""
    stack = [(y, budget)]
    while stack:
        x, a = stack.pop()
        if x < n:
            return True
        if (x + 1) << a > n * 3**a:
            continue
        stack.append((2 * x, a))
        if a and x % 3 == 2:
            stack.append(((2 * x - 1) // 3, a - 1))
    return False


def cross_check():
    count = successes = 0
    for t, W in ((3, "0"), (3, "01"), (6, "00"), (6, "010"), (6, "0110"),
                 (9, "01100"), (18, "01011100")):
        for i in range(31):
            n = lift(t, W, i)
            y = follow(n, "1" * t + W)
            for H in (0, 4, 7, 10):
                ok = decision(t, W, n, H) is not None
                assert ok == brute(y, n, t + W.count("1") + H)
                count += 1
                successes += ok
    return count, successes


def classes(H):
    M, _ = tables(H)
    q = 3**H
    rows = []
    for shifts in ([0], [0, 1], list(range(6))):
        tests = cuts(3, shifts, H)
        assert tests == cuts(30, shifts, H)
        hits = sum(any(M[(((x + 1) << h) - s) % q] > 1 << (2 * H + h)
                       for h, s in tests) for x in range(q))
        rows.append(hits)
    return q, *rows


def first_examples():
    # Here the first forbidden excess itself is checked on matched suffixes.
    for delta in range(6):
        n, m, H, k, _, target = example(delta)
        x, p = n, 0
        for i in range(k + 1):
            assert brute(x, n, p + H) == (i == k)
            if i < k:
                p += x % 2
                x = (3 * x + 1) // 2 if x % 2 else x // 2
        assert x == target
        t = (18 if delta % 2 else 9) + delta
        for a in range(1, H + 1):
            b = (3**a).bit_length()
            assert ((1 << b) - 3**a) * (1 << t) >= (a - 2) << b
        for h, s in cuts(t, [0, 1], H):
            Z = ((n + 1) << h) - s
            assert inverse(Z, H, h) is None
        assert decision(t, "01010000" if delta % 2 else "01100", n, H - 1) is None
        print("First through this allowance:", delta, n, m, H)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    print("Small target checks:", separation())
    print("Physical comparisons, positives:", *cross_check())
    for H in range(1, 11):
        print(H, *classes(H))
    assert {7 - k for _, b, k in words(14) if b == 24591} == set(range(6))
    assert data("01011011100100") == (24591, 7)
    first_examples()
