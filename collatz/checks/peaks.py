"""Ternary residues at strict shortcut records. See Note 014."""
import argparse
from collections import Counter
from targets import step


def exits(k):
    """Grow backwards up through exactly k odd inputs."""
    powers = [3**p for p in range(k+1)]
    bound = [x.bit_length()-1 for x in powers]
    mod = powers[k]
    inv = [pow(2**d, -1, mod) for d in range(bound[k]+1)]
    counts = Counter()
    stack = [(0, 0, 0)]
    while stack:
        p, d, B = stack.pop()
        if p == k:
            y = B * inv[d] % mod
            m, rem = divmod((y << d) - B, mod)
            assert rem == 0 and 1 <= m < 2**d and m < y
            counts[y] += 1
            if k <= 12:
                x, odds = m, 0
                for _ in range(d):
                    assert x < y
                    odds += x % 2
                    x = step(x, 1)
                assert x == y and odds == k
            continue
        # O preserves the surplus. An E can lose it.
        stack.append((p+1, d+1, 2*B+powers[p]))
        if d < bound[p]:
            stack.append((p, d+1, 2*B))
    return counts


def positive_graph(cap, classes):
    """All true records at most cap, regardless of the starting value."""
    best = [0] * (cap+1)
    leaders = {k: (0, 0) for k in classes}
    for start in range(1, cap+1):
        x, high, odds, seen = start, start, 0, set()
        records = []
        while x <= cap and x not in seen:
            seen.add(x)
            if x > high:
                high = x
                best[x] = max(best[x], odds)
                records.append(x)
            odds += x % 2
            x = step(x, 1)
        for k in classes:
            if start >= 3**k:
                continue
            # Every key is less than 3**k. Strict records do not repeat.
            hits = sum(y in classes[k] for y in records)
            if hits > leaders[k][0]:
                leaders[k] = hits, start
    return best, leaders


def check_finite_threshold(k, counts, best):
    mod = 3**k
    for y in range(1, len(best)):
        if y % mod in counts:
            assert best[y] >= k
        if best[y] >= k and y % mod not in counts:
            # Test the exact rational bound on exceptions for all p.
            for p in range(1, k+1):
                a = 3**p
                b = 2**a.bit_length()
                if y * (b-a) * 2**p < b * (a-2**p):
                    break
            else:
                raise AssertionError((k, y))
            assert y < mod


def max_gain_depth(y):
    """Longest history obeying every multiplicative suffix test at this y."""
    todo = [(y, 0, 0)]
    maximum = 0
    while todo:
        x, p, d = todo.pop()
        if d and 2**d >= 3**p:
            continue
        maximum = max(maximum, p)
        if x % 3 == 0:
            continue
        todo.append((2*x, p, d+1))
        if x % 3 == 2:
            todo.append(((2*x-1)//3, p+1, d+1))
    return maximum


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=16, choices=range(1, 19))
    limit = parser.parse_args().depth
    classes = {k: exits(k) for k in range(1, min(limit, 10)+1)}
    best, leaders = positive_graph(3**10-1, classes)
    exceptions = []
    for y, p in enumerate(best):
        if not p:
            continue
        q = max_gain_depth(y)
        assert p >= q
        if p > q:
            exceptions.append((y, p, q))
    assert exceptions == [(395, 19, 18), (3644, 45, 44)]
    x, high, odds = 171, 171, 0
    for _ in range(29):
        high = max(high, x)
        odds += x % 2
        x = step(x, 1)
    assert (high, x, odds) == (386, 395, 19)
    size = [1]
    print("k,words,residues,max_multiplicity,extra_below_3power,best_one_path,least_start")
    for k in range(1, limit+1):
        counts = classes[k] if k in classes else exits(k)
        assert 0 not in counts and min(counts) > k
        size.append(len(counts))
        for t in range(1, k):
            assert size[k] >= size[t]*size[k-t]
        check_finite_threshold(k, counts, best)
        extra = ""
        if k <= 10:
            extra = sum(depth >= k for depth in best[:3**k]) - len(counts)
        hits, start = leaders.get(k, ("", ""))
        print(k, sum(counts.values()), len(counts), max(counts.values()),
              extra, hits, start, sep=",")


if __name__ == "__main__":
    main()
