"""Check the cuts in Note 020 and compute small exact word dictionaries."""
from itertools import combinations
from math import log2, log1p
from targets import step


def dictionary(word, cap):
    """Return least distinct lengths for caps 1,...,cap. Allow unequal pieces."""
    n = len(word)
    if not n:
        return (0,)*cap
    best = n
    out = []
    for k in range(1, cap+1):
        for cuts in combinations(range(1, n), k-1):
            parts = {word[i:j] for i, j in zip((0,)+cuts, cuts+(n,))}
            best = min(best, sum(map(len, parts)))
        out.append(best)
    return tuple(out)


def check(values):
    x, y, w = values[0], values[-1], min(values)
    d = len(values)-1
    assert d > 1 and max(values[1:-1]) < x < y
    letters = "".join("EO"[z % 2] for z in values[:-1])
    a = d-len(letters.lstrip("E"))
    b = d-len(letters.rstrip("O"))
    assert 1 <= a and 1 <= b and a+b <= d
    assert x & -x == 1 << a
    z = values[d-b]
    assert (z+1) % 2**b == 0
    assert (y+1)*2**b == (z+1)*3**b
    assert 2*(y+1) <= 3*(x+1)
    # Exponentiate the change of starting height less the two end credits.
    assert (z+1)*2**a*3**b == (y+1)*2**(a+b)
    assert (z+1)*2**a*3**b*2 <= 3*(x+1)*2**(a+b)
    assert a <= values.index(w) <= d-b
    for i in range(a, d-b+1):
        assert (values[i]+1)*3**(d-i) >= (y+1)*2**(d-i)
    if x+1 > (w+1)*2**a*3**b:
        middle = letters[a:d-b]
        return (x, y, d, a, b, w, *dictionary(middle, 4))


def sample(limit):
    pairs = set()
    rows = []
    for seed in range(1, limit+1):
        path = [seed]
        past = set()
        for _ in range(256):
            if path[-1] in past:
                break
            past.add(path[-1])
            y = step(path[-1], 1)
            path.append(y)
            if y <= path[0]:
                continue
            pair = path[0], y
            if len(path) > 2 and pair not in pairs:
                pairs.add(pair)
                row = check(path)
                if row:
                    rows.append(row)
            path = [y]
    return len(pairs), sorted(rows)


def bounds():
    beta = log2(1.5)
    ceiling = log1p(beta)
    for C, r in [(2.5, .6), (3, .5), (4, .25), (5, .25), (10, .1)]:
        rate = log1p(beta*r)
        lower = (1-C*rate)/(ceiling-rate)
        assert 0 < lower <= C
        assert abs(lower*ceiling + (C-lower)*rate - 1) < 1e-12
        print(f"C={C:g}, r={r:g}, limiting coefficient={lower:.8f}")


if __name__ == "__main__":
    import sys
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert dictionary("EOEOEOEO", 4) == (8, 4, 4, 2)
    assert dictionary("", 3) == (0, 0, 0)
    assert dictionary("EOOE", 4) == (4, 4, 3, 2)
    pairs, rows = sample(50000)
    assert (pairs, len(rows)) == (14927, 30)
    if sys.argv[1:] == ["--csv"]:
        print("start,end,d,a,b,minimum,L1,L2,L3,L4")
        for row in rows:
            print(*row, sep=",")
    else:
        print("all gaps, positive adjusted drop", pairs, len(rows))
        sums = [sum(r[i] for r in rows) for i in range(6, 10)]
        assert sums == [1494, 1494, 1368, 1245]
        print("middle length sum for each cap", sums)
        print("example", next(r for r in rows if r[0] == 83042))
        bounds()
