"""Integer and rational identities for Note 016, Python 3.9+."""
from fractions import Fraction as F
from itertools import product
from math import prod
from targets import step


def affine(word):
    a, b, u = 1, 0, 1
    for bit in word:
        if bit == "O":
            a, b = 3*a, 3*b+u
        u *= 2
    return a, b, u


def core(x):
    """Prime-to-six part of a positive integer."""
    assert x > 0
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x


def norm_product(x):
    """Product over infinity, 2 and 3."""
    assert x
    return F(core(abs(x.numerator)), core(x.denominator))


def two_norm(x):
    assert x
    a, b = abs(x.numerator), x.denominator
    return F(b & -b, a & -a)


def realize(word):
    a, b, u = affine(word)
    x = (-b * pow(a, -1, u)) % u or u
    return x, (a*x+b)//u


def check(start, end, parts):
    # Each pair is (word, 0) for arbitrary letters, or (base, exponent).
    M = F(1)
    terms = []
    cost = F(1)
    n = 0
    for w, power in parts:
        a, b, u = affine(w)
        new = M * F(u, a)**max(1, power)
        if power:
            anchor = F(b, u-a)
            if anchor:
                terms.extend([M*anchor, -new*anchor])
                cost *= norm_product(anchor)**2
        elif b:
            terms.append(-M*F(b, a))
            cost *= core(b)
        M = new
        n += len(w)*max(1, power)
    residual = start - sum(terms, F())
    assert residual == M*end
    assert two_norm(residual) <= F(1, 2**n)
    assert prod(map(norm_product, terms)) == cost
    return n


def mixed():
    runs = 0
    for a, b in product(("O", "E", "EOO", "OOE", "OEOEEO"), repeat=2):
        for d in range(1, 7):
            for bits in product("EO", repeat=d):
                gap = "".join(bits)
                word = a*3 + gap + b*5
                x, y = realize(word)
                assert check(x, y, [(a, 3), (gap, 0), (b, 5)]) == len(word)
                runs += 1
    return runs


def record_paths(limit):
    checks = gaps = peaks = 0
    for start in range(1, limit+1):
        x = high = start
        seen = set()
        pending = []
        parts = []
        while x not in seen and len(seen) < 192:
            seen.add(x)
            pending.append("O" if x % 2 else "E")
            x = step(x, 1)
            if x <= high:
                continue
            w = "".join(pending)
            pending.clear()
            a, b, u = affine(w)
            assert a*high+b == u*x
            assert a//3 <= u//2
            assert core(b) <= b < 2**w.count("E") * a
            if x % 2 == 0:
                peaks += 1
            if len(w) > 1:
                assert w[0] == "E" and w[-1] == "O"
                parts.append((w, 0))
                gaps += 1
            elif parts and parts[-1][1]:
                parts[-1] = ("O", parts[-1][1]+1)
            else:
                parts.append(("O", 1))
            high = x
        if parts:
            check(start, high, parts)
            checks += 1
    return checks, gaps, peaks


def sharp(limit):
    rows = []
    for p in range(4, limit+1):
        d = (3**p).bit_length()-1
        if 3**(p-1) >= 2**(d-1):
            continue
        e = d-p
        w = "EO" + "E"*(e-1) + "O"*(p-1)
        a, b, u = affine(w)
        assert 2*core(b) == b == 2*3**(p-1) + 2**(e+1)*(3**(p-1)-2**(p-1))
        assert a > u and e >= 1
        # Lift to a real record gap after one step from a smaller start.
        seed, _ = realize(w)
        y = seed + u * (3**d + (2-seed-u*3**d)*pow(u, -1, 3) % 3)
        assert step((2*y-1)//3, 1) == y
        x = y
        for i, bit in enumerate(w):
            assert (x % 2 == 1) == (bit == "O")
            if i:
                assert x < y
            x = step(x, 1)
        assert x > y and u*x == a*y+b
        rows.append((p, e, d, core(b).bit_length()))
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("mixed partitions", mixed())
    print("paths, completed multi-step gaps, even records", record_paths(10000))
    rows = sharp(512)
    print("near-extremal words", len(rows), "last (p,e,d,bits)", rows[-1])
