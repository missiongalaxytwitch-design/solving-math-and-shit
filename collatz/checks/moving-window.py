"""Run python collatz/checks/moving-window.py with assertions enabled."""

if not __debug__:
    raise RuntimeError("Assertions required")


def step(y, sign):
    return (3*y+sign)//2 if y%2 else y//2


def positions(y, sign, cap):
    """First date, state and scaled state at each odd count."""
    assert y > 0 and y % 3
    t = 0
    for m in range(cap+1):
        yield t, y, y << (t-m)
        while y%2 == 0:
            y //= 2
            t += 1
        y = step(y, sign)
        t += 1


def keys(r, h, sign):
    """Four allowed classes for 2^(N-j), modulo 3^(h+1)."""
    q = 3**h
    result = {}
    for d in range(2):
        for v in range(3):
            lift = v*q-sign
            x_residue = (2**(h-d)*v-sign) % 3
            if x_residue:
                result[(lift*pow(r << d, -1, 3*q)) % (3*q)] = d
    assert len(result) == 4
    return result


def direct(z, odd, n, sign):
    q = 3**odd
    x = ((z << n)+(q-1 if sign < 0 else 0))//q
    if x%3 == 0:
        return False
    used = 0
    for _ in range(n):
        if x <= z:
            return False
        used += x%2
        if used > odd:
            return False
        x = step(x, sign)
    return x == z and used == odd


def audit():
    tests = 0
    for y in (1,5,7,41):
        for sign in (1,-1):
            for m,(t,z,r) in enumerate(positions(y,sign,4)):
                h = m+2
                k = keys(r,h,sign)
                mod = 3**(h+1)
                for N in range(20,20+2*3**h):
                    assert (pow(2,N-2,mod) in k) == direct(z,h,N+t,sign)
                    tests += 1
    print("direct comparisons",tests)


def longest(y, sign, j, cap):
    # At a putative last hit n the residue fixes every shorter test.
    candidates, best, checked = [], [], 0
    for n,(t,z,r) in enumerate(positions(y,sign,cap)):
        q = 3**(j+n)
        k = keys(r,j+n,sign)
        for root,d in k.items():
            hit = []
            for m,(mod,allowed,old) in enumerate(candidates):
                e = allowed.get(root%mod)
                if e is None:
                    continue
                hit.append(m)
                if sign == 1 and n >= m+2:
                    diff = (r << d)-(old << e)
                    assert 0 < diff <= (y << (n+1))
                    assert diff % (mod//3) == 0
                    checked += 1
                if y == 1 and sign == 1 and d == e:
                    assert (n-m) % (2*(mod//9)) == 0
            hit.append(n)
            if len(hit) > len(best):
                best = hit
        candidates.append((3*q,k,r))
    return best,checked


if __name__ == "__main__":
    audit()
    total = 0
    for y in (1,5,7,41,97,703,9257,837799):
        best, count = longest(y,1,2,512)
        total += count
        print("plus",y,"max",len(best),"example",best)
    print("separated hit pairs tested",total)
    for cap in (8,32,128,512):
        best,_ = longest(1,-1,2,cap)
        assert best == list(range(cap+1))
    print("minus / 1: all 513 possible at once")
