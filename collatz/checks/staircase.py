"""Odd density bounds and shifted identities in Note 032. Python 3.9+."""
from fractions import Fraction as F
from itertools import product
from ceiling import trace
from interruptions import affine

A = F(3, 2)


def jump(p, q):
    den = 3**p - 2**(p+q)
    if den <= 0:
        return None
    num = sum((1 << (k+p*k//q))*3**(p-p*k//q) for k in range(1,q+1))
    return F(num, den), F(num+(1 << (p+q-1)), den)


def slope(H):
    """Stern-Brocot search beginning with 1/1 and infinity."""
    assert isinstance(H, int) and H >= 2
    a, b, c, d = 1, 1, 1, 0
    while True:
        p, q = a+c, b+d
        pair = jump(p, q)
        if not pair or pair[0] > H-1:
            a, b = p, q
        elif pair[1] < H-1:
            c, d = p, q
        else:
            return p, q, *pair


def check_slope(H):
    p, q, low, high = slope(H)
    h = H-1
    t = F(2**(p+q), 3**p)
    assert low <= h <= high and high-low == t/(2*(1-t))
    assert (h == low) == (H == 9)
    assert (h == high) == (H == 13)
    assert h != low+t/2
    gaps = [(j+1)*p//q-j*p//q for j in range(q)]
    values = []
    for j in range(q):
        b, u = F(0), F(1)
        for k in range(q):
            u *= 2/A**gaps[(j+k) % q]
            b += u
        assert u == t
        values.append(b/(1-t))
    assert values[0] == max(values) == low
    for j in range(q):
        assert values[j] == 2*(1+values[(j+1) % q])/A**gaps[j]
    print(H, F(p,q), F(p,p+q), "separated" if h < low+t/2 else "flexible",
          round(float(low),6), round(float(high),6))
    return "".join("E"+"O"*r for r in gaps)


def shifted(W):
    from interruptions import realize
    a, b, den = affine(W)
    assert a > den and b > 0
    s = a-den
    count = 0
    for parts in product(("O", "E", W), repeat=5):
        w = "".join(parts)
        x, end = realize(w)
        states, gains, bits = trace(x, len(w))
        assert bits == w and states[-1] == end
        pos = i = j = k = 0
        total = F(s*x+b)
        for part in parts:
            if part == W:
                j += 1
            else:
                odd = int(part == "O")
                c = odd*s+(2-3**odd)*b
                total += c*F(2**i,3**(k+odd))*F(den,a)**j
                i += 1
                k += odd
            pos += len(part)
            assert total == (s*states[pos]+b)/gains[pos]
            assert total >= s*x
        count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    print("H, slope, odd proportion, case, lower and upper jump values")
    words = [check_slope(h) for h in range(2,41)]
    assert words[0] == "EOOO"+"EOOOO"*3
    assert words[7:12] == ["EOO"]*5
    print("shifted identities", sum(shifted(w) for w in sorted(set(words[:12]))))
