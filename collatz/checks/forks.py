"""Exact checks for Note 015. Run with Python 3.9+ and assertions on."""
from functools import lru_cache
from itertools import product
from targets import step


@lru_cache(maxsize=None)
def coeff(word):
    """On X=x+1 return S,U,V for X'=(S X+V)/U."""
    if not word:
        return 1, 1, 0
    s, u, v = coeff(word[:-1])
    if word[-1] == "O":
        return 3*s, 2*u, 3*v
    return s, 2*u, v+u


def words(size):
    for bits in product("OE", repeat=size):
        yield "".join(bits)


def test_offsets(limit):
    count = 0
    for n in range(1, limit+1):
        bounds = {}
        for w in words(n):
            s, u, v = coeff(w)
            assert s == 3**w.count("O") and u == 2**n
            assert 0 <= v <= 3**(n-1)
            if "E" in w and "O" in w:
                assert 3*abs(u-s) < 3**n
            if "O" in w:
                assert 2*v+abs(u-s) < 3**n
            b = s+v-u
            bounds.setdefault(w.count("O"), set()).add(b)
            count += 1
        for j, bucket in bounds.items():
            assert min(bucket) == 3**j-2**j
            assert max(bucket) == (3**j-2**j)*2**(n-j)
            assert max(bucket)-min(bucket) < 3**(n-1)
        assert sum(map(len, bounds.values())) == 2**n
    return count


def test_bridge(limit):
    count = 0
    for n in range(3, limit+1):
        for w in words(n):
            for i in range(1, n-1):
                for j in range(i+1, n):
                    A, C, B = w[:i], w[i:j], w[j:]
                    if "O" not in A or "O" not in B:
                        continue
                    a, x, v = coeff(A)
                    b, y, z = coeff(B)
                    s, u, f = coeff(C)
                    det = (s*v+f*(x-a))*(y-b) - u*z*(x-a)
                    assert abs(det) < 3**(n-1)
                    if A[0] != C[0]:
                        assert det
                    count += 1
    return count


def windows(limit):
    checked = 0
    for start in range(1, limit+1):
        if start % 3 == 0:
            continue
        # First integer n >= log2(start+1). Once a set is large enough
        # it stays so, so test each k only at the required length.
        states = [start]
        for _ in range(max(start.bit_length(), 16)):
            nxt = step(states[-1], 1)
            if nxt in states:
                break
            states.append(nxt)
        for k in range(1, 17):
            n = max(k, start.bit_length())
            if len(states) <= n:
                continue
            assert len({v % 3**k for v in states[:n+1]}) >= k+1
            checked += 1
    return checked


def sharp(limit):
    for k in range(1, limit+1):
        m = 3**k
        # Formal loop and detour modulo m. They need not lift forever.
        x = m-1
        assert step_residue(x, "O", m) == x
        hits = {x}
        for letter in "E"+"O"*k:
            x = step_residue(x, letter, m)
            hits.add(x)
        assert x == m-1 and len(hits) == k+1


def step_residue(x, letter, m):
    return (3*x+1 if letter == "O" else x)*pow(2, -1, m) % m


def edge_constants(limit):
    # The empty prefix is allowed. Terminate on first strict crossing.
    todo = [""]
    rows = []
    while todo:
        w = todo.pop()
        s, u, v = coeff(w)
        if s > u:
            rows.append((len(w), w.count("O"), w, s+v-u, s-u))
        elif len(w) < limit:
            todo.extend((w+"O", w+"E"))
    print("D,words,max_odd,C_num,C_den,maximizer")
    from fractions import Fraction
    for d in range(1, limit+1):
        choices = [r for r in rows if r[0] <= d]
        c, word = max((Fraction(b, den), w) for _, _, w, b, den in choices)
        j = max(row[1] for row in choices)
        assert 3**(j-1) <= 2**(d-1)
        assert c < 3**d
        print(d, len(choices), j, c.numerator, c.denominator, word, sep=",")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("offset words", test_offsets(15))
    print("bridge triples", test_bridge(13))
    print("simple windows", windows(50_000))
    sharp(80)
    print("formal examples", 80)
    edge_constants(16)
