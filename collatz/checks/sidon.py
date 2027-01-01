"""Enumerate all pair-sum collisions of a given span on simple shortcut paths."""
from itertools import combinations, combinations_with_replacement
from sys import argv
from targets import step


def trace(start, length):
    xs = [start]
    for _ in range(length):
        xs.append(step(xs[-1], 1))
    return xs


def patterns(d):
    # 0 and d occur. The first pair contains date 0.
    for i in range(1, d):
        yield 0, 0, i, d
        yield 0, i, d, d
        yield 0, d, i, i
    for i, j in combinations(range(1, d), 2):
        yield 0, i, j, d
        yield 0, j, i, d
        yield 0, d, i, j


def census(d):
    mod = 1 << d
    tests = list(patterns(d))
    assert len(tests) == 3*d*(d-1)//2
    hits = set()
    for r in range(1, mod+1):
        xs = trace(r, d)
        scale = [mod]
        for x in xs[:-1]:
            scale.append(scale[-1]*(1+2*(x % 2))//2)
        # Moving one residue period preserves each departure parity.
        assert [a+b for a, b in zip(xs, scale)] == trace(r+mod, d)
        for _, b, c, e in tests:
            slope = mod+scale[b]-scale[c]-scale[e]
            offset = r+xs[b]-xs[c]-xs[e]
            if not slope:
                assert d == 2 and (b, c, e) == (1, 2, 2)
                assert r % 4 == 2 and offset == -1
                continue
            if offset % slope:
                continue
            q = -offset//slope
            if q < 0:
                continue
            start = r+mod*q
            ys = trace(start, d)
            assert ys == [a+q*u for a, u in zip(xs, scale)]
            assert ys[0]+ys[b] == ys[c]+ys[e]
            if len(set(ys)) == d+1:
                hits.add((start, 0, b, c, e))
    return hits


def direct(d, limit):
    out = set()
    for x in range(1, limit+1):
        xs = trace(x, d)
        if len(set(xs)) != d+1:
            continue
        other = {}
        for i in range(1, d+1):
            for j in range(i, d+1):
                other.setdefault(xs[i]+xs[j], []).append((i, j))
        for b in range(d+1):
            for c, e in other.get(x+xs[b], ()):
                if max(b, e) == d:
                    out.add((x, 0, b, c, e))
    return out


def report(d):
    hits = census(d)
    if d <= 10:
        assert {row for row in hits if row[0] <= 2048} == direct(d, 2048)
    four = sum(len(set(row[1:])) == 4 for row in hits)
    best = (0, 0, 0, 0, 0, 0)
    max_value = max_start = 0
    for x, a, b, c, e in hits:
        xs = trace(x, d)
        best = max(best, (min(xs), x, a, b, c, e))
        max_start = max(max_start, x)
        max_value = max(max_value, xs[a], xs[b], xs[c], xs[e])
    return d, len(hits)-four, four, max_start, max_value, *best


def other_checks():
    # Consecutive translations on the simple path from 27.
    xs = trace(27, 70)
    assert xs[-1] == 1 and len(set(xs)) == 71
    pairs = {}
    for i, j in combinations(range(71), 2):
        pairs.setdefault(xs[i]+xs[j], []).append((i, j))
    count = longest = 0
    for group in pairs.values():
        for (i, j), (k, l) in combinations(group, 2):
            assert len({i, j, k, l}) == 4
            count += 1
            dates = i, j, k, l
            r = 0
            while max(dates)+r+1 < len(xs):
                a, b, c, e = (xs[t+r+1] for t in dates)
                if a+b != c+e:
                    break
                assert len({xs[t+r] % 2 for t in dates}) == 1
                r += 1
            assert len({xs[t] % (2**r) for t in dates}) == 1
            longest = max(longest, r)
    assert (count, longest) == (1737, 4)
    assert all(xs[17+i]+xs[25+i] == xs[32+i]+xs[58+i] for i in range(5))
    # Odd-only examples at weights four and five.
    for n in (4, 8, 16, 32):
        start = 2**(2*n)-1
        ys = trace(start, n)
        assert min(ys) >= 2**n and all(y % 2 for y in ys)
        assert all(3*a+2*c == 5*b for a, b, c in zip(ys, ys[1:], ys[2:]))
        sums = [sum(terms) for terms in combinations_with_replacement(ys, 4)]
        assert len(set(sums)) == len(sums)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("span,progressions,four_dates,max_start,max_term,max_floor,"
          "floor_witness_start,a,b,c,e", flush=True)
    other_checks()
    for d in range(2, (int(argv[1]) if len(argv) > 1 else 16)+1):
        print(*report(d), sep=",", flush=True)
