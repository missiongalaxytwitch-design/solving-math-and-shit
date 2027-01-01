"""python collatz/checks/arrival-window.py  (Python 3.10+, standard library)."""
from collections import Counter
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def columns(j, length):
    """Each eligible correction contributes to two unit residues."""
    power = 3**j
    coeff = set()
    hist = Counter()
    for pos in combinations(range(length), j):
        # pos lists the powers of 2 in the opposite order to the proof.
        b = 0
        for s in pos:
            b = 3*b + (1 << s)
        if b >= (1 << length):
            continue
        assert b % 3 and b not in coeff
        coeff.add(b)
        for k in (1, 2):
            hist[(b+k*power) % (3*power)] += 1
    assert sum(hist.values()) == 2*len(coeff)
    return coeff, hist


def by_residues(length):
    """Independent forward enumeration, grouped by departure count."""
    out = [set() for _ in range(length+1)]
    for x in range(1 << length):
        z, j = x, 0
        for _ in range(length):
            j += z % 2
            z = step(z)
        b = (z << length) - 3**j*x
        if j and b < (1 << length):
            assert b > 0 and b not in out[j]
            out[j].add(b)
    return out


def by_actual_hits(y, n, j, length):
    """Test every integer in the open interval, before filtering the path."""
    q = 3**j
    right = y << n
    hits = 0
    for x in range((right-(1 << length))//q+1, (right-1)//q+1):
        if x % 3 == 0:
            continue
        v, odds, low = x, 0, x
        for _ in range(n):
            low = min(low, v)
            odds += v % 2
            if odds > j:
                break
            v = step(v)
        if (v, odds) == (y, j):
            assert low > y
            hits += 1
    return hits


def main():
    tested, clocks = 0, 0
    for length in range(1, 17):
        out = by_residues(length)
        for j in range(1, length+1):
            if (1 << length) <= 3**j:
                continue
            c, hist = columns(j, length)
            assert c == out[j]
            tested += 1
    print("coefficient tables", tested, "forward words", 2**17-2)
    # Actual integers, with N ranging over the full period twice.
    for j in range(1, 5):
        q = 3**j
        for length in sorted({q.bit_length(), 2*j, 2*j+2}):
            c, hist = columns(j, length)
            for y in (1, 2, 5, 7, 127):
                seen = set()
                for n in range(length+2, length+2+4*q):
                    r = (y << n) % (3*q)
                    seen.add(r)
                    assert hist[r] == by_actual_hits(y, n, j, length)
                    clocks += 1
                assert len(seen) == 2*q
    print("exact date comparisons", clocks)
    print("j L period words eligible nonempty min max")
    for j, length in ((3,5), (4,8), (5,10), (6,12), (8,13),
                      (8,16), (8,20), (8,21), (8,22), (10,16), (10,20), (12,20)):
        c, hist = columns(j, length)
        period = 2*3**j
        lo = min(hist.values()) if len(hist) == period else 0
        print(j, length, period, comb(length, j), len(c),
              len(hist), lo, max(hist.values(), default=0))
    _, h = columns(8, 20)
    misses = [n for n in range(22,22+2*3**8) if h[pow(2,n,3**9)] == 0]
    assert len(misses) == 6
    assert all(by_actual_hits(1,n,8,20)==0 for n in misses)
    print("Six missing dates for y=1, j=8, L=20", misses)
    print("y=1, j=3, L=5, counts for dates 7..60")
    print("".join(str(by_actual_hits(1, n, 3, 5)) for n in range(7,61)))


if __name__ == "__main__":
    main()
