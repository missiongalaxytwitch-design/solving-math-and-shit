"""Near-extremal record gaps for Note 017. Python 3.10+, no dependencies."""
from math import isqrt
from interruptions import affine, core, realize
from targets import step


def lengths(total, h, stride):
    bits = [stride*(i.bit_count() % 2) for i in range(h)]
    base, rem = divmod(total-sum(bits), h)
    out = [base+t+(i >= h-rem) for i, t in enumerate(bits)]
    assert min(out) >= 2 and sum(out) == total
    return out


def example(p, budget=2, stride=2):
    a = 3**p
    d = a.bit_length()-1
    if 2*a*a >= 3*4**d:
        return None
    m = isqrt(d//budget)
    h = p//m
    down = lengths(d-p-h, h, stride)
    up = lengths(p-h, h, stride)
    U = "".join("E"*v+"O" for v in down)
    V = "".join("E"+"O"*v for v in up)
    w = U+V
    assert len(w) == d and w.count("O") == p
    return w, len(U), max(down+up), up[-1]


def witness(w, k, copies):
    """Exact realization with k odds before the first high."""
    d = len(w)
    start, _ = realize(w*copies)
    mod = 3**k
    shift = 2**(copies*d)
    q = 1 + ((-1-start)*pow(shift, -1, mod)-1) % mod
    y = start+q*shift
    assert y % mod == mod-1 and shift <= y <= (mod+1)*shift
    x = (y+1)//mod * 2**k - 1
    for _ in range(k):
        assert 0 < x < y and x % 2 == 1
        x = step(x, 1)
    assert x == y
    for _ in range(copies):
        old = x
        for i, bit in enumerate(w):
            assert (x % 2 == 1) == (bit == "O")
            if i:
                assert x < old
            x = step(x, 1)
        assert x > old and x % mod == mod-1


def optimal(w, boundary, M, cap=4, periods=4, stride=2):
    """Minimize the product of charged cores over at most cap pieces."""
    n = len(w)
    best = [[None]*(n+1) for _ in range(cap+1)]
    best[0][0] = 1
    for i in range(n):
        b, u, weight = 0, 1, 1
        valid = list(range(1, periods+1))
        mixed = False
        for j in range(i, n):
            mixed |= w[j] != w[i]
            if w[j] == "O":
                b = 3*b+u
            u *= 2
            if j < boundary:
                weight *= 2
            elif w[j] == "O":
                weight *= 3
            valid = [p for p in valid if j-i < p or w[j] == w[j-p]]
            # B is a unit at 3 if nonzero.
            score = b//(b & -b) if b else 1
            assert score % 3 and weight <= score << (2*M+1)
            if valid:
                assert not mixed or j+1-i < (16//stride)*min(valid)
                score = 1
            for k in range(1, cap+1):
                prev = best[k-1][i]
                if prev is None:
                    continue
                value = prev*score
                if best[k][j+1] is None or value < best[k][j+1]:
                    best[k][j+1] = value
    return min(row[n] for row in best if row[n] is not None)


def upper(w, b):
    """Check the two alternatives in the universal cutting rule."""
    n = len(w)
    p = w.count("O")
    e = n-p
    I = isqrt(b*n)
    if p < I:
        return
    runs = []
    last = 0
    for i, letter in enumerate(w):
        if letter == "O":
            runs.append((i-last, last))
            last = i+1
            if len(runs) == I:
                break
    if 2*sum(v for v, _ in runs) < e:
        offset = affine(w)[1]
        # Replace e/2 by its ceiling to keep this check integral.
        assert offset <= 3**p*2**((e+1)//2) + 2**(e+I)*3**(p-I)
        return
    longest = sorted(runs, reverse=True)[:b-1]
    removed = sum(v for v, _ in longest)
    cuts = sorted({0, n} | {i for v, i in longest if v})
    assert 2*I*removed >= (b-1)*e and len(cuts) <= b+1
    score = 1
    for i, j in zip(cuts, cuts[1:]):
        B = affine(w[i:j])[1]
        score *= core(B) if B else 1
    assert score <= 2**(e-removed)*3**p


def crosscheck():
    """Brute force through length nine, with three pieces and period cap two."""
    from itertools import product, combinations
    from math import prod

    def score(w):
        if any(w[p:] == w[:-p] for p in (1, 2)):
            return 1
        b = affine(w)[1]
        return core(b) if b else 1

    count = 0
    for d in range(1, 10):
        for letters in product("EO", repeat=d):
            w = "".join(letters)
            value = optimal(w, 0, d, cap=3, periods=2)
            best = score(w)
            for split in (1, 2):
                for cuts in combinations(range(1, d), split):
                    pairs = zip((0,)+cuts, cuts+(d,))
                    best = min(best, prod(score(w[i:j]) for i, j in pairs))
            assert value == best
            count += 1
    assert count == 1022


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    crosscheck()
    print("stride,odds,steps,max_run,matched_digits,core_bits,best_4_piece_bits")
    for stride in (1, 2):
        for low in (128, 256, 512, 1024, 2048, 4096, 8192):
            p = low
            while (result := example(p, stride=stride)) is None:
                p += 1
            w, boundary, M, k = result
            witness(w, k, 1)
            witness(w, k, 3)
            single = core(affine(w)[1])
            best = ""
            if low <= 512:
                best = optimal(w, boundary, M, stride=stride).bit_length()
                assert best <= single.bit_length()
            for b in (2, 4, 8):
                upper(w, b)
                upper(w[::-1], b)
            print(stride, p, len(w), M, k, single.bit_length(), best, sep=",")


if __name__ == "__main__":
    main()
