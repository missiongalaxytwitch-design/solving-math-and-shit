"""Integer certificate for the aligned case of Note 023. Python 3.9+."""
from functools import lru_cache
from itertools import product
from interruptions import affine
from targets import step

Q = 25605199656417336413383685835
P = 40583281278899710574680154882
B = 10**90


@lru_cache(None)
def low(a, b):
    """Lower bound on B ln(a/b) with absolute error less than 1000."""
    assert b <= a <= 2*b
    x, y = a-b, a+b
    t = B*x//y
    out = 0
    for i in range(100):
        out += 2*t//(2*i+1)
        t = t*x*x//(y*y)
    return out


def check_q(n, den):
    # Multiply w=n/den by a power of two to put it in [1,2).
    # Q is integral, so the fractional part of Q log2(w) is unchanged.
    shift = den.bit_length()-n.bit_length()
    n <<= shift
    if n < den:
        n *= 2
    a = low(n, den)
    b = low(2, 1)
    t = Q*a//(b+1000)
    assert Q*a > t*(b+1000)
    assert Q*(a+1000)*10**8 < (t*10**8+10**8-1)*b
    return ((t+1)*b-Q*(a+1000))*10**10//b


def aligned():
    a, b = low(3, 2), low(2, 1)
    assert Q*a > (P-Q)*(b+1000)
    assert (Q*(a+1000)-(P-Q)*b)*10**28 < b
    count = 0
    best = 10**10
    sols = []
    for d in range(2, 61):
        for r in range(1, d):
            if 3**r >= 2**d:
                break
            for s in range(r+1, d+1):
                if 3**s <= 2**d:
                    continue
                n = 3**(s-r)*(2**d-3**r)
                den = 2**d*(3**(s-r)-1)
                assert n < den <= (1 << d)*n
                best = min(best, check_q(n, den))
                count += 1
                for k in range(2**(d-1), 200):
                    u, rem = divmod(n*(3**k-1), den)
                    if rem == 0 and u & (u+1) == 0 and u.bit_length() >= k:
                        sols.append((d,r,s,u.bit_length(),k))
    assert count == 17412 and best > 100
    assert sols == [(2, 1, 2, 2, 2)]
    print("triples checked", count)
    print("lower bound on distance up to next integer, in 1e-10 units", best)
    print("surviving slope tuples (d,r,s,e,k)", sols)


def offsets():
    # In the only slope tuple, the last two X steps are even.
    # At the middle hit F must be both (3*Bx + By)/8 and Bz/8.
    for word in ("EO", "OE"):
        bx = affine(word)[1]
        by = bz = affine("OO")[1]
        assert 3*bx+by != bz
    print("compatible offsets", 0)


def example():
    xs = [373075]
    for _ in range(115):
        xs.append(step(xs[-1], 1))
    assert len(set(xs)) == len(xs)
    intervals = (range(7), range(108, 116))
    s = 479670
    hits = [(i, j) for i, j in product(*intervals) if xs[i]+xs[j] == s]
    assert hits == [(0, 108), (3, 112), (6, 115)]
    p, q = (sum(xs[t] % 2 for t in r[:-1]) for r in intervals)
    d = sum(len(r)-1 for r in intervals)
    bound = 4 * 2**(d-p-q) * 3**(p+q)
    assert (p, q) == (4, 2) and s > bound == 373248
    print("single path, sum and threshold", s, bound)
    for i, j in hits:
        print(i, j, xs[i], xs[j])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    aligned()
    offsets()
    example()
