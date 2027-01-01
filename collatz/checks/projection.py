"""Rational checks for Note 027, Python 3.9+, assertions on.

First run parity.cs as in Note 025, verifying the maximum scaled ceiling.
"""
from fractions import Fraction as F
from itertools import product

from targets import step


def constants():
    assert 3**1636 < 2**2593
    assert 13**2507 > 2**9277
    assert 3452463**1681 < 10**(6*1681)*2**3005
    assert 271**(485*37) < 171**(306*37)*100**(179*37)*2**(460*37+27)
    assert F(306, 485)*F(2593, 1636) < 1
    c = F(2593, 1636)/F(1756, 2507)
    L = F(3005, 1681)
    assert c*(L-1) < 2
    return c, L


def rounds(h, e, expected, margin, w=F(0)):
    c, L = constants()
    H = e/h
    fixed = e+(2+2/c-L)*H
    assert w <= 1-H
    threshold = c*(L+w)/(1+c+(2+2/c-L)/h)
    z = c*(L+w-e)
    assert threshold < e and z < fixed
    for j in range(1, expected+1):
        assert z >= 2*H or j == expected
        print(f"round {j}: upper bound minus 2H = {float(z-2*H):+.9f}")
        if j < expected:
            nxt = (1+c)*z-(2+2*c-c*L)*H-c*e
            assert nxt-fixed == (1+c)*(z-fixed)
            z = nxt
    assert z < 2*H-margin


def projection(x, d):
    # Return the odd count, slope, offset and the least prefix slope.
    p = 0
    y = x
    floor = F(1)
    add = F(0)
    for i in range(d):
        if y % 2:
            add += F(2**i, 3**(p+1))
            p += 1
        y = step(y, 1)
        floor = min(floor, F(3**p, 2**(i+1)))
    slope = F(3**p, 2**d)
    error = slope*add
    assert y == slope*x + error
    assert 0 <= error <= d*slope/(3*floor)
    return y, p, slope, error, floor


def identities():
    total = swaps = 0
    for d in range(1, 7):
        for k in range(4):
            # For each (p, q), all pairs retain one transformed sum range.
            # Widths are measured by real diameters here, not cardinalities.
            Y = 2**d
            X = 3**k * Y
            groups = {}
            for x, y in product(range(1, X+1), range(1, Y+1)):
                if not X <= x+3**k*y <= X+Y:
                    continue
                u, p, a, ex, fx = projection(x, d)
                v, q, b, ey, fy = projection(y, d)
                j = k+p-q
                rhs = a*(x+3**k*y)+ex+F(3)**j*ey
                assert u+F(3)**j*v == rhs
                assert a*X == F(3)**j*b*Y
                if j < 0:
                    assert v+3**(-j)*u == rhs*3**(-j)
                    swaps += 1
                new_sum = u+3**j*v if j >= 0 else v+3**(-j)*u
                groups.setdefault((p, q), []).append((u, v, new_sum, fx*X, fy*Y))
                total += 1
            for (p, q), pairs in groups.items():
                A, B = F(X*3**p, 2**d), F(Y*3**q, 2**d)
                # Choose an effective lower width T. Ensure Y <= X/T.
                T = min(F(X, Y), min(min(r[3], r[4]) for r in pairs))
                for i, diameter in enumerate((A*(1+d/(3*T)), B*(1+d/(3*T)),
                                              max(A, B)*(1+F(2*d, 3))/T)):
                    values = [r[i] for r in pairs]
                    assert max(values)-min(values) <= diameter
    assert 0 < swaps < total
    print("projected pairs", total, "swapped pairs", swaps)


if __name__ == "__main__":
    rounds(F(460*37+27, 485*37), F(91584, 100000), 9, F(26, 1000))
    rounds(F(905947, 1000000), F(90437, 100000), 5, F(28, 10000))
    rounds(F(460*37+27, 485*37), F(92609, 100000), 8, F(39, 1000), F(1, 50))
    identities()
