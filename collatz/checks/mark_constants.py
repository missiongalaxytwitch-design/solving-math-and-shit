"""Rational constant checks for Note 009, section 6."""
from fractions import Fraction as Q


def logarithm(r, terms=25):
    # 2 atanh((r-1)/(r+1)), positive terms with geometric tail.
    t = (r - 1) / (r + 1)
    assert 0 <= t < 1
    lo = 2 * sum(t**(2*k+1) / (2*k+1) for k in range(terms))
    return lo, lo + 2*t**(2*terms+1) / ((2*terms+1)*(1-t*t))


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    l2, u2 = logarithm(Q(2))
    l3, u3 = logarithm(Q(3))
    g = u3 - l2
    assert Q(36907, 100000) < (l3-u2)/u3 <= g/l3 < Q(36908, 100000)
    C = 2**39
    assert 2**38 * max(1, u3) < C
    eta = Q(1, 10**20)
    h = 100*eta
    assert 1 + u2 < eta * 10**21
    # e < 3, e > 8/3. All logarithms in the final check are < 50.
    assert 3 + 24*C + 4/h + 2 < Q(8, 3)**50
    assert (1/(3*eta)-1/h)/2 > 1/h + 1 + 12*C*50
    error = h*(3+12*C*50)
    assert error < Q(4, 10000)
    assert (g + Q(4, 10000))/l3 < Q(37, 100)
    print("Fixed-power error below", float(error)+1e-12)
    print("Upper frequency bound below 0.37")


if __name__ == "__main__":
    main()
