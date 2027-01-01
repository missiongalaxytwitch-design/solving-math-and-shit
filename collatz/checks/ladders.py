"""Finite prefix and 3-adic cover checks for Note 028. Python 3.9+."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

from interruptions import affine, realize
from targets import step


def parse(word):
    """Read right to left, cutting at first positive log gain."""
    cut = len(word)
    a = b = 1
    pieces = []
    for i in reversed(range(cut)):
        a *= 3 if word[i] == 'O' else 1
        b *= 2
        if a > b:
            pieces.append(word[i:cut])
            cut = i
            a = b = 1
    if cut:
        return ()
    return tuple(reversed(pieces))


def low_positions(word):
    gains = [F(1)]
    for bit in word:
        gains.append(gains[-1]*F(3 if bit == 'O' else 1, 2))
    return [i for i, g in enumerate(gains[:-1]) if g < min(gains[i+1:])]


def windows(limit):
    for n in range(1, limit+1):
        for bits in product("OE", repeat=n):
            w = "".join(bits)
            cuts, lows = parse(w), low_positions(w)
            assert bool(cuts) == (0 in lows)
            if not cuts:
                continue
            assert lows == [sum(map(len, cuts[:j])) for j in range(len(cuts))]
            mul, off, den = affine(w)
            assert mul > den and 3*off >= len(cuts)*den
            yield w, len(cuts), mul, off, den


def mass(classes):
    """Disjointize cosets by deleting each strict subcoset already covered."""
    bigger = []
    total = F(0)
    for modulus, residues in sorted(classes.items()):
        keep = {x for x in residues if all(x % m not in s for m, s in bigger)}
        bigger.append((modulus, keep))
        total += F(len(keep), modulus)
    return total


def collect(words, K):
    per_level = defaultdict(lambda: defaultdict(set))
    hits = set()
    for w, R, a, c, den in words:
        mod_c = c*pow(den, -1, a) % a
        first, last = c//den+1, K*a//den
        if first > last:
            continue
        residues = per_level[R][a]
        residues.update((t-mod_c) % a for t in range(first, last+1))
        for t in range(first+(mod_c-first) % a, last+1, a):
            x, y = realize(w)
            z = (den*t-c)//a
            assert 1 <= z < K and z % den == x % den
            assert t == y + a*((z-x)//den)
            hits.add((z, w, R))
    return per_level, hits


def direct(K, limit):
    hits = set()
    for x in range(1, K):
        y, w, a = x, "", 1
        for n in range(1, limit+1):
            a *= 3 if y % 2 else 1
            w += "EO"[y % 2]
            y = step(y, 1)
            if a <= 2**n:
                break
            if 2**n*y > K*a:
                break
            hits.add((x, w, len(low_positions(w))))
    return hits


def cases(limit):
    words = list(windows(limit))
    letters = [w for w, R, *_ in words if R == 1]
    kraft = sum(F(1, 2**len(w)) for w in letters)
    assert kraft <= F(3, 4)
    print("words, single letters, truncated Kraft sum", len(words), len(letters), kraft)
    for K in (2, 7, 32):
        covers, hits = collect(words, K)
        assert hits == direct(K, limit)
        levels = {r for _, _, r in hits}
        print("K, total witnesses, ranks containing 0", K, len(hits), sorted(levels))
        for R in range(1, limit+1):
            classes = covers[R]
            assert (R in levels) == any(0 in s for s in classes.values())
            mu = mass(classes)
            assert mu <= K*kraft**R
            if K == 2:
                print("rank", R, "Haar mass", mu, "hit", R in levels)


def first_hits(K, cap):
    """Least normalized height at each rank up to K, with no word cap."""
    assert K >= 2 and cap >= 1
    first = {}
    for x in range(1, K, 2):
        y, a, n = x, 1, 0
        stack = [(1, 0)]
        while True:
            a *= 3 if y % 2 else 1
            n += 1
            y = step(y, 1)
            assert (n-1)*2**(cap-1) < 6*K*3**(cap-1)
            if a <= 2**n or y*2**n > a*K:
                break
            while stack[-1][0]*2**n > a*2**stack[-1][1]:
                stack.pop()
            R = len(stack)
            stack.append((a, n))
            candidate = (F(y*2**n, a), x, n, y)
            if R not in first or candidate < first[R]:
                first[R] = candidate
            if R == cap:
                break
    assert sorted(first) == list(range(1, len(first)+1))
    return first


def backward_check(K, limit):
    """Recompute each rank from scratch, scanning the past in reverse."""
    best = {}
    for x in range(1, K+1):
        y, g, h = x, 1, 1
        gains = [(1, 1)]
        while True:
            if y % 2:
                g *= 3
            y = step(y, 1)
            h *= 2
            if g <= h or h*y > g*K:
                break
            a, b = g, h
            R = 0
            for c, d in reversed(gains):
                if c*b < a*d:
                    R += 1
                    a, b = c, d
            if R not in best or best[R][0]*g >= h*y:
                row = (F(h*y, g), x, len(gains), y)
                best[R] = min(best.get(R, row), row)
            if R == limit:
                break
            gains.append((g, h))
    return best


def records():
    assert 3**63 < 2**100 and 3**50 > 2**79
    assert 37**29*50**21 < 42**50
    words = [w for w, r, a, c, d in windows(11)
             if r == 1 and len(w) == 11 and w.count("O") == 7]
    assert len(words) == len({affine(w)[1] % 3**7 for w in words}) == 30
    assert all((3**k << 11) > (3**7 << n) for n in range(1, 11)
               for k in range(1, n+1) if 3**k > 2**n)
    for K in (2, 7, 32, 100, 1000, 10000, 100000):
        maximum = 64
        runs = first_hits(K, maximum)
        R = max(runs)
        assert R < maximum
        cost, x, n, y = runs[R]
        word = ""
        z = x
        for _ in range(n):
            word += "EO"[z % 2]
            z = step(z, 1)
        assert z == y and len(parse(word)) == R
        print("K, last rank, minimizing witness", K, R, runs[R])
    assert runs == backward_check(100000, maximum)
    print("Backward scan agrees on all", len(runs), "rows")
    print("rank,threshold,seed,steps,value")
    for i, (cost, x, n, y) in runs.items():
        if i > 1:
            assert cost-runs[i-1][0] >= F(2, 3)**(i-1)/3
        print(i, cost, x, n, y, sep=",")


if __name__ == "__main__":
    cases(14)
    records()
