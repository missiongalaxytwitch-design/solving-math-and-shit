"""Run python collatz/checks/tilt-count.py. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb

if not __debug__:
    raise RuntimeError("Assertions are required")


# Enclose ln(x) by the odd-power series at y=(x-1)/(x+1).
@cache
def ln(x):
    assert 1 <= x <= 4
    y = F(x - 1, x + 1)
    n = 32
    lo = 2 * sum(y ** (2*i+1) / (2*i+1) for i in range(n))
    return lo, lo + 2*y**(2*n+1) / ((2*n+1)*(1-y*y))


def bits(x):
    a, b = ln(x)
    c, d = ln(2)
    return a/d, b/c


def upper_root(x, r):
    den = 10**12
    a, b = 0, den
    while F(b, den)**r < x:
        b *= 2
    while b-a > 1:
        h = (a+b)//2
        if F(h, den)**r >= x:
            b = h
        else:
            a = h
    assert F(b-1, den)**r < x <= F(b, den)**r
    return F(b, den)


def up9(x):
    return -((-10**9*x)//1)


theta_lo, theta_hi = bits(3)
K0 = F("1.6418")
assert bits(K0)[0] + (K0-1)*bits(K0/(K0-1))[0] > theta_hi
assert K0*(1-F(".03462")) < theta_lo


def verify(a, q, z, f, target):
    lam = 1-1/q
    u, v = q.numerator, q.denominator
    first = bits(1+upper_root(z**u, v))[1]/q
    second = bits(1+z*upper_root(F(1, 3**(u-v)), u))[1]
    assert f > max(first, second)
    g = bits(z)[0]/theta_hi
    print("a", a, "f tests rounded up / 1e9", up9(first), up9(second))
    # d_new=f-(1-a)(log_3 z-lam*d), increasing in d.
    # For all d>=0 bound A_new by f+a log_3 z.
    assert f+a*bits(z)[1]/theta_lo < F("1.35")
    assert g > lam*F("1.35") and bits(z)[1]/theta_lo < 1
    d = F(1)
    for i in range(6):
        d = f-(1-a)*(g-lam*d)
        assert 0 < d < 1
        print(i+1, "d upper / 1e9", up9(d))
    assert d < target


verify(F(1, 16), F(5, 4), F("1.651"), F("1.217434"), F(".97181"))
verify(F(1, 64), F(8, 7), F("1.619"), F("1.269803"), F(".95570"))
verify(F(".03462"), F(7, 6), F("1.626"), F("1.256906"), F(".96249"))
assert 36*(1-F(".97181")) > 1 and 23*(1-F(".95570")) > 1
assert F("1.0375")+F(".96249") < 2


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


@cache
def tilt(x, h):
    best, site, y = x**h, x, x
    for t in range(1, 5001):
        if 1 << t >= best:
            return best, site
        y = step(y)
        score = (y**h) << t
        if score < best:
            best, site = score, y
        if y == 1:
            return best, site
    raise ArithmeticError("search budget")


def check(n):
    rows = Counter()
    for x in range(1, 2**n+1):
        j, y = 0, x
        for _ in range(n):
            j += y % 2
            y = step(y)
        assert 1 <= y <= 3**j
        rows[j, y] += 1
        for h in (16, 64):
            d = tilt(x, h)[0]
            assert d <= (tilt(y, h)[0] << n)
            assert d <= ((3**j)**h << n)
    # Reverse the bits. The congruence picks a single y in [1,3^j].
    reverse = Counter()
    for mask in range(2**n):
        c, k = 0, 0
        for i in range(1, n+1):
            if mask >> (i-1) & 1:
                c += 3**k << (n-i)
                k += 1
        mod = 3**k
        y = c * pow(2**n, -1, mod) % mod or mod
        x = ((y << n)-c)//mod
        assert 1 <= x <= 2**n and mod*x+c == y << n
        reverse[k, y] += 1
    assert reverse == rows
    for j in range(n+1):
        assert sum(v for (r, y), v in rows.items() if r == j) == comb(n, j)
    return len(rows), max(rows.values())


total = 0
for n in range(1, 15):
    result = check(n)
    total += 2**n
    if n in (6, 10, 14):
        print("steps, occupied pairs, max multiplicity", n, *result)
for x in (1, 704623, 837799):
    assert tilt(x, 16)[1] == x
print("word comparisons", total, "tilt comparisons", 2*total)
