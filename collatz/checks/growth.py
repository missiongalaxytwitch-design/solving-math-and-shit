"""Finite arithmetic for Note 013. Assertions required, no third-party code."""
from collections import Counter
from align import trace, strip
from targets import step


def cycle_minima():
    """Every positive even candidate for a minimum descends on step one."""
    cycles = {}
    steps, longest = 0, (0, 0)
    for m in range(1, 1000001, 2):
        v, p = m, 0
        for d in range(1, 2001):
            p += v % 2
            v = step(v, -1)
            if v <= m:
                break
        else:
            raise AssertionError(("inconclusive at", m))
        if v == m:
            cycles[m] = (d, p)
        steps += d
        longest = max(longest, (d, m))
    assert cycles == {1: (1, 1), 5: (3, 2), 17: (11, 7)}
    print("Cycles by minimum (period, odd count):", cycles)
    print("Steps and longest test (length, seed):", steps, longest)


def replay(xs, j, c, h):
    """Pull back through exactly c odd inputs, then replay from the cut."""
    v, k, left = h, j, c
    while left:
        k -= 1
        assert k >= 0
        if xs[k] % 2:
            assert v % 3 == 2
            v = (2*v - 1)//3
            left -= 1
        else:
            v *= 2
        assert v % 2 == xs[k] % 2
    assert (xs[k] - v) * 3**c == (xs[j] - h) * 2**(j-k)
    first, seen = None, set()
    for t in range(k, j+1):
        if first is None:
            assert v not in seen
            seen.add(v)
            if v == h:
                first = t
        if t != j:
            assert v % 2 == xs[t] % 2
            v = step(v, 1)
    assert v == h and first is not None
    if h == -1:
        assert all(x % 2 for x in xs[first:j])
        if k < first:
            assert xs[first-1] % 2 == 0
    return k, first


def tests():
    stats = Counter()
    for m in range(2, 502):
        xs, odds = trace(m)
        for j, x in enumerate(xs):
            if not odds[j]:
                continue
            for h in range(-32, 33):
                if h == 0 or h == x or (x-h) % 3:
                    continue
                c, q = strip(x-h, 3)
                c = min(c, odds[j])
                i, first = replay(xs, j, c, h)
                stats["total"] += 1
                if first < j:
                    stats["cycle suffix"] += 1
                if h == -1 and q * 3**c == x+1:
                    L = j - i
                    assert 1 <= (q << L)-xs[i] <= 2**(L-c)
                    assert (xs[first]+1)*3**(j-first) == (x+1)*2**(j-first)
                    stats["full -1"] += 1
    print("500 prefixes:", dict(stats))
    for d in (1, 2, 3, 8, 32, 128, 512):
        x = 2**(3*d) - 5
        for parity in (1, 1, 0) * d:
            assert x % 2 == parity
            x = step(x, 1)
        assert x == 3**(2*d) - 5
    print("Seven repeated OOE examples passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cycle_minima()
    tests()
