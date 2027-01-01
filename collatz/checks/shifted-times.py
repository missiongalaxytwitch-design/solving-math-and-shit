"""Run python collatz/checks/shifted-times.py with assertions enabled."""
from itertools import combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions required")


def table(j, bound, sign):
    """Histogram keyed by 2^N y mod 3^(j+1). Only b < bound."""
    power = 3**j
    out, eligible = Counter(), set()
    for poses in combinations(range((bound-1).bit_length()), j):
        b = 0
        for t in poses:
            b = 3*b + (1 << t)
        if b < bound:
            assert b not in eligible
            eligible.add(b)
            for u in (1, 2):
                out[(sign*b + u*power) % (3*power)] += 1
    return out, eligible


def hit(y, j, n, sign):
    """Check the only candidate in the open interval of width one."""
    q = 3**j
    x = ((y << n) + (q-1 if sign < 0 else 0)) // q
    if x % 3 == 0:
        return False
    odd = 0
    for _ in range(n):
        if x <= y:
            return False
        if x % 2:
            odd += 1
            if odd > j:
                return False
            x = (3*x + sign)//2
        else:
            x //= 2
    return x == y and odd == j


def first(j, sign):
    if sign == 1:
        return j + 3**(j-1) - (1-j%2)
    return j + 2*3**(j-1) - j%2


def main():
    shifts = replay = 0
    for j in range(2, 10):
        q, period = 3**j, 2*3**j
        threshold = q.bit_length()+2
        assert pow(2, q, 3*q) == 3*q-1
        for bound in (q, 2**q.bit_length(), 4**j):
            plus, b = table(j, bound, 1)
            minus, b2 = table(j, bound, -1)
            assert b == b2
            assert minus == Counter({(-k) % (3*q): v for k,v in plus.items()})
            if bound == q:
                assert b == {q-2**j, q-2**(j-1)}
                assert not (plus.keys() & minus.keys())
                assert len(plus) == len(minus) == 4
                assert sum(plus.values()) == sum(minus.values()) == 4
            for n in range(threshold, threshold+period):
                assert minus[pow(2,n,3*q)] == plus[pow(2,n+q,3*q)]
                shifts += 1
        dates = {}
        for sign in (1, -1):
            h, _ = table(j, q, sign)
            dates[sign] = [n for n in range(threshold, threshold+period)
                           if h[pow(2,n,3*q)]]
            if j >= 3:
                assert min(dates[sign]) == first(j, sign)
            if j <= 5:
                for y in (1, 2, 5, 7, 13):
                    for n in range(threshold, threshold+period):
                        assert hit(y,j,n,sign) == bool(h[(y << n) % (3*q)])
                        replay += 1
        print("j", j, "plus", dates[1], "minus", dates[-1])
    print("shift comparisons", shifts, "direct trajectories", replay)
    pairs = 0
    units = [i for i in range(1, 101) if i%3]
    j = 6
    q = 3**j
    assert q > 3*max(units)
    for sign in (1, -1):
        keys = table(j, q, sign)[0].keys()
        supports = {y: {(k * pow(y,-1,3*q)) % (3*q) for k in keys}
                    for y in units}
        for y in units:
            for z in units:
                assert bool(supports[y] & supports[z]) == (z in (y,2*y) or y==2*z)
                pairs += 1
    print("simultaneous tests", pairs)


if __name__ == "__main__":
    main()
