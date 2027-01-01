"""Replay the offset test, two forced meetings, and a boundary case of Note 005."""
from itertools import product


def data(word):
    b, k = 0, 0
    for i, bit in enumerate(word):
        if bit == "1":
            b *= 3
            k += 1
        else:
            b += 1 << i
    return b, k


def follow(n, word):
    for c in word:
        assert n % 2 == int(c)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return n


def lift(t, w, index=0):
    b, p = data(w)
    q = 1 << len(w)
    u = (-b * pow(3, -(t + p), q)) % q + index * q
    assert u % 2
    return (u << t) - 1


def words(j):
    for bits in product("01", repeat=j):
        w = "".join(bits)
        b, p = data(w)
        yield w, b, p


def census(j):
    best = {}
    for v, b, k in words(j):
        if b not in best or k > best[b][0]:
            best[b] = k, v
    forced = 0
    for w, b, p in words(j):
        if w[0] != "0":
            continue
        k, v = best[b]
        t = 3 * (j - p)
        n = lift(t, w)
        if k > p:
            m = ((n + 1) >> (k - p)) - 1
            assert 0 < m < n
            assert follow(m, "1" * (t + p - k) + v) == follow(n, "1" * t + w)
            forced += 1
    return forced, (1 << (j - 1)) - forced


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    assert data("00")[0] == data("01")[0] == 3
    assert data("01000001") == (381, 2)
    assert data("01011100") == (381, 4)
    for j in range(1, 13):
        print("length, forced, maximal:", j, *census(j))
    w, v = "0100110000010000", "0110101101111111"
    b, p = data(w)
    assert (b, p) == (67797, 4)
    assert data(v) == (b + 4 * 3**12, 12)
    same = [s for s, a, k in words(16) if a == b]
    assert same == ["0000110000010000", w]
    n = lift(24, w)
    assert n == 125007036415
    for i in (0, 1, 37, 10**20):
        x = n + (i << 40)
        y = follow(x, "1" * 24 + w)
        assert follow(x - 4, "110" * 8 + v) == y
        assert y == 2600936593352 + 3**28 * i
    print("40-step meeting:", n, n - 4, "->", follow(n, "1" * 24 + w))


if __name__ == "__main__":
    main()
