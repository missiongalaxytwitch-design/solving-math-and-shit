"""Finite checks for Note 010. Python 3.9+, no dependencies, assertions on."""
from collections import Counter
from functools import lru_cache


def step(x, sign):
    return (3 * x + sign) // 2 if x % 2 else x // 2


def walk(x, length, sign):
    odds = 0
    for _ in range(length):
        odds += x % 2
        x = step(x, sign)
    return odds, x


def constants():
    # Each unit mod 27 has three lifts mod 81. Include the loop at 1
    # for the upper bound, but exclude multiples of 3 from the unit count.
    units = [r for r in range(27) if r % 3]
    weights = dict(zip(units, [1000, 328, 451, 762, 1081, 621,
                               1049, 414, 500, 726, 855, 785,
                               715, 363, 570, 520, 948, 689]))
    row = []
    for r, w in weights.items():
        totals = []
        for x in (r, r + 27, r + 54):
            children = [2 * x]
            if x % 3 == 1:
                children.append((2 * x + 1) // 3)
            assert all(step(c, -1) == x for c in children)
            total = sum(weights.get(c % 27, 0) for c in children)
            totals.append(total)
            assert 500 * total <= 689 * w
        row.append(max(totals))
    assert row == [1377, 451, 621, 1049, 1488, 855,
                   1444, 570, 689, 1000, 1176, 1081,
                   984, 500, 785, 715, 1305, 948]
    assert 689**5 * 2**4 < 500**5 * 3**4
    # (689/500) * ((2/3) * 3^(1/15))^(97/100) < 1
    assert 689**1500 * 2**1455 < 500**1500 * 3**1358
    assert 100**100 < 2**97 * 61**61 * 39**39
    assert 3**61 < 2**97
    assert 97 * 412 < 4 * 100**2
    print("Unit child weights:", row)


def hit_counts(x, budget):
    """First arrival at 1 under the minus map, or None after too many E."""
    a = ell = 0
    while x != 1:
        if x % 2:
            a += 1
        else:
            ell += 1
            if ell > budget:
                return None
        x = step(x, -1)
    return a, ell


@lru_cache(maxsize=None)
def project(s, b):
    assert b >= 1 and 0 < s < 2**b and s % 2
    p, v = walk(s, b, -1)
    allowance = p // 14
    whole = hit_counts(s, b + allowance)
    rest = hit_counts(v, p + allowance)
    assert (whole is None) == (rest is None)
    if whole is None:
        return p, v, None
    a, ell = whole
    u, e = rest
    assert (ell <= b) == (e <= p)
    assert s <= 2**ell and v <= 2**e
    if a + ell <= b:
        assert v == 1 and p == b - ell and s * 2**p <= 2**b
        return p, v, "padded"
    q, k = u + e, p - e
    assert q == a + ell - b and a == q + k and k == b - ell
    assert 26 * k >= -q and v > 1
    return p, v, "pending" if k >= 0 else "extended"


def grid():
    table = Counter()
    for b in range(1, 17):
        for s in range(1, 2**b, 2):
            p, v, kind = project(s, b)
            for n in (1, 7, 100):
                y = (n + 1) * 2**b - s
                assert walk(y, b, 1) == (p, 3**p * (n + 1) - v)
            table[kind or "outside"] += 1
    assert sum(table.values()) == 65535
    print("All odd labels through b=16:", dict(table))


def borderline():
    """Force an unfinished label with exactly 25 odd inputs in b steps."""
    for surplus in (1, 2):
        v = 2**(25 + surplus)
        x, b = v, 0
        for _ in range(25):
            while x % 3 != 1 or x % 9 == 4:
                x *= 2
                b += 1
            x = (2 * x + 1) // 3
            b += 1
        assert hit_counts(x, b + 2) == (25, b + surplus)
        assert project(x, b) == (25, v, "extended" if surplus == 1 else None)
        print("Extra even inputs, s, b:", surplus, x, b)


def first_entry(orbit, i, n, s, b, p, v, R, seen, counts):
    """Check both projection rules for a first visit to [1,R]."""
    t, a = s, 0
    for j in range(b + 11):
        if t <= R:
            if j <= b:
                M = b - j
                key = n, R, t, M, a
                assert key not in seen
                seen.add(key)
                assert orbit[i + j] == 2**M * 3**a * (n + 1) - t
                counts["early"] += 1
            else:
                assert v > R and walk(v, j - b, -1)[1] == t
                assert v <= R * 2**(j - b)
                assert v * 2**b <= 3**p * s
                counts["late"] += 1
            return
        a += t % 2
        t = step(t, -1)
    counts["outside time"] += 1


def traces():
    counts = Counter()
    best = []
    for start in range(2, 1002):
        orbit, seen = [], set()
        x = start
        while x not in seen:
            assert len(orbit) < 10000
            seen.add(x)
            orbit.append(x)
            x = step(x, 1)
        odds = 0
        dates, pairs, hits, triples = {}, set(), {}, set()
        for i, y in enumerate(orbit):
            if y % 2 == 0:
                continue
            for b in range(1, min(y.bit_length(), len(orbit) - i)):
                n = y >> b
                s = ((n + 1) << b) - y
                p, v, kind = project(s, b)
                assert orbit[i + b] == 3**p * (n + 1) - v
                assert i + b > dates.get(n, -1)
                dates[n] = i + b
                key = n, p, v
                assert key not in pairs
                pairs.add(key)
                for R in (1, 8, 32):
                    first_entry(orbit, i, n, s, b, p, v, R, triples, counts)
                counts["projected"] += 1
                if 3**odds > 2**(i + b):
                    assert start < n
                    counts["strict gain"] += 1
                if kind:
                    counts[kind] += 1
                    hits.setdefault(n, []).append((i, y, b, s, p, v))
            odds += 1
        for n, rows in hits.items():
            if len(rows) > len(best):
                best = rows
                example = start, n
    print("1,000 simple prefixes:", dict(counts))
    print("Longest list, start and n:", example)
    print("Rows (i, y, b, s, p, v):", best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions execute")
    constants()
    grid()
    borderline()
    traces()
