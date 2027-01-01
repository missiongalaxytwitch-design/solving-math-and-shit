"""Exact finite checks for Note 026. Python 3.9+, assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import prod
from interruptions import affine, check, core, realize
from targets import step


def path(x, n):
    cells = [x]
    for _ in range(n):
        cells.append(step(cells[-1], 1))
    return cells


def suffix(cells):
    lows = cells[:]
    for j in reversed(range(len(cells)-1)):
        lows[j] = min(lows[j], lows[j+1])
    return lows


def periods(word, cells, P):
    """Maximal qualifying prefix per start and period, eta=1/2."""
    n = len(word)
    out = []
    for a in range(n):
        for p in range(1, min(P, n-a)+1):
            b = a+p
            while b < n and word[b] == word[b-p]:
                b += 1
            if 2**(2*(b-a)) >= cells[a]+1:
                out.append((a, b, p))
    return out


def cover(intervals):
    """Return original intervals, not their trimmed pieces."""
    result = []
    cursor = 0
    while True:
        available = [e for e in intervals if e[0] <= cursor < e[1]]
        if not available:
            later = [a for a, _, _ in intervals if a > cursor]
            if not later:
                break
            cursor = min(later)
            continue
        e = max(available, key=lambda x: (x[1], -x[2]))
        result.append(e)
        cursor = e[1]
    for left, right in zip(result, result[2:]):
        assert left[1] < right[0]
    return result


def trimmed(chosen, cells, low):
    output = []
    prev = 0
    for a, b, p in chosen:
        a = max(a, prev)
        prev = b
        good = [t for t in range(a, b) if low[t] < low[t+1]]
        if not good:
            continue
        u, v = good[0], good[-1]+1
        assert cells[u] == low[u] == low[a] < low[v] == low[b]
        assert 2*(cells[v]+1) <= 3*(low[v]+1)
        output.append((u, v, min(v-u, p)))
    return output


def contribution(low, a, b):
    return F(low[b]+1, low[a]+1)


def verify(cells, P):
    word = "".join("EO"[x % 2] for x in cells[:-1])
    low = suffix(cells)
    intervals = periods(word, cells, P)
    active = {i for a, b, _ in intervals for i in range(a, b)}
    chosen = cover(intervals)
    assert active == {i for a, b, _ in chosen for i in range(a, b)}
    kept = trimmed(chosen, cells, low)
    gain = prod(contribution(low, i, i+1) for i in active)
    assert gain == prod(contribution(low, a, b) for a, b, _ in kept)
    if not kept:
        return chosen, kept, gain

    parts = []
    charges = F(cells[kept[0][0]]+1)
    gap_cost = F(1)
    prev = None
    for a, b, p in kept:
        assert word[a:b-p] == word[a+p:b]
        assert contribution(low, a, b) <= F(3, 2)**(b-a)
        if prev is not None:
            gap = word[prev:a]
            if gap:
                parts.append((gap, 0))
            m = min(cells[prev:a+1])
            assert m >= low[prev]
            _, B, den = affine(gap)
            c = core(B) if B else 1
            assert c*(m+1) <= den*(len(gap)+1)*(cells[a]+1)
            gap_cost *= F(c, den*(len(gap)+1))
            charges *= F(cells[a]+1, low[prev]+1)
        q, r = divmod(b-a, p)
        parts.append((word[a:a+p], q))
        if r:
            parts.append((word[b-r:b], 0))
        prev = b
    start, end = kept[0][0], kept[-1][1]
    assert check(cells[start], cells[end], parts) == end-start
    assert gain*charges == low[end]+1
    assert gap_cost*(cells[start]+1) <= charges
    return chosen, kept, gain


def references(cells, end, q, p):
    """All suffixes of the longest interval certified by this endpoint."""
    if q*cells[end] == p:
        return 0
    w = p
    low = suffix(cells)
    records = 0
    for a in reversed(range(end)):
        odd = cells[a] % 2
        num = 2*w-odd*q
        if num % 3**odd:
            break
        w = num // 3**odd
        d = sum(x % 2 for x in cells[a:end])
        assert (q*cells[end]-p) % 3**d == 0
        assert 3**d*(q*cells[a]-w) == 2**(end-a)*(q*cells[end]-p)
        if low[a] == low[end]:
            continue
        good = [i for i in range(a, end) if low[i+1] > low[i]]
        u, v = good[0], good[-1]+1
        assert cells[u] == low[u] and 2*(cells[v]+1) <= 3*(low[v]+1)
        for t in (u, v):
            r = sum(x % 2 for x in cells[t:end])
            ref = F(cells[t]) - F((q*cells[end]-p)*2**(end-t), q*3**r)
            assert q % ref.denominator == 0
            A, B, den = affine("".join("EO"[x%2] for x in cells[t:end]))
            assert (A*ref+B)/den == F(p, q)
        records += 1
    return records


if __name__ == "__main__":
    x = path(27, 45)
    assert x[-1] == 4616 and suffix(x)[3:9] == [31, 47, 71, 91, 91, 91]
    for P in (1, 2, 3):
        chosen, kept, gain = verify(x, P)
        print("cap", P, "cover", chosen, "retained pieces", kept, "factor", gain)
    nonempty = multiple = 0
    for bits in product("EO", repeat=14):
        word = "".join(bits)
        z, y = realize(word)
        cells = path(z, len(word))
        assert cells[-1] == y
        _, kept, _ = verify(cells, 3)
        nonempty += int(bool(kept))
        multiple += int(len(kept) > 1)
    print("16384 words, positive covered growth", nonempty, "multiple pieces", multiple)
    for n in range(2, 257):
        cells = path(2**n-1, n)
        assert cells[-1]+1 == 3**n
        assert verify(cells, 1)[2] == F(3, 2)**n
    print("255 equality examples")
    # At date 31 the small rational is -1/4, with five matched odd steps.
    assert x[22] == 890 and 4*x[31]+1 == 7*3**5
    assert "".join("EO"[s%2] for s in x[22:31]) == "EOEEOOOEO"
    assert F(x[22]) - F(7*2**9, 4) == -6
    assert F(x[26]) - F(7*3*2**5, 4) == -1
    cases = sum(references(x, j, q, p) for j in range(1, len(x))
                for q in range(1, 9) for p in range(q-8, 9-q))
    print("Terminal congruence checks with positive growth", cases)
