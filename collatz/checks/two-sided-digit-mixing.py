"""Exact finite controls for Note 174q (not a Collatz verification)."""
from fractions import Fraction
from math import gcd
from random import Random


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def iterate(x, k):
    for _ in range(k):
        x = T(x)
    return x


def order(m):
    x, d = 2 % m, 1
    while x != 1 % m:
        x = (2*x) % m
        d += 1
    return d


def modulus(m, h=1):
    d0 = order(m)
    while d0 % 3 == 0:
        h += 1
        d0 //= 3
    return 3**h*m


def loop(x, Q, D, extra=0):
    assert x % Q == 1 and order(3*Q) == 3*D
    choices = [g for g in (2, 2+D, 2+2*D)
               if pow(2, g, 3*Q)*x % (3*Q) == 4]
    assert len(choices) == 1
    g = choices[0] + 3*D*extra
    y = ((x << g)-1)//3
    assert y > 0 and y % Q == 1 and y % 2
    assert 3*y+1 == x << g
    assert T(y) == x << (g-1)
    return y


def phase(x, D):
    k = (x.bit_length()-1)//D
    return Fraction(x, 1 << (D*k))


def max_gap_ratio(phases, D):
    v = sorted(phases)
    return max([b/a for a,b in zip(v, v[1:])] +
               [(v[0]*(1 << D))/v[-1]])


def word_to_one(y):
    """Use known small sample seeds only, cap the path for reproducibility."""
    bits = []
    while y != 1 and len(bits) < 1000:
        bits.append(y % 2)
        y = T(y)
    assert y == 1
    return bits[::-1]


def inverse_word(x, bits):
    for i in bits:
        old = x
        if i:
            assert (2*x-1) % 3 == 0
            x = (2*x-1)//3
            assert x % 2 == 1
        else:
            x *= 2
        assert x > 0 and T(x) == old
    return x


def merge(forms, bits):
    # Each form is (actual odd slope, intercept).
    forms = list(forms)
    K, b = 0, 0
    def step(e):
        nonlocal forms, K, b
        nxt = []
        for a,c in forms:
            v = a*e+c
            nxt.append((3*a, (3*v+1)//2) if v % 2 else (a, v//2))
        forms = nxt
        b += e << K
        K += 1
        assert K < 20000
    for e in bits:
        step(e)
    for i in range(1, len(forms)):
        while forms[0] != forms[i]:
            a,c = forms[0]
            A,C = forms[i]
            if a != A:
                t = 1
                if a*t+c == A*t+C:
                    t += 1
                while (forms[0][1]-forms[i][1]) % 2 == 0:
                    step(t % 2)
                    t //= 2
                low = 0 if forms[0][0] < forms[i][0] else i
                step(1-forms[low][1] % 2)
                continue
            j = 0 if c < C else i
            diff = abs(c-C)
            step(forms[j][1] % 2)
            if diff % 2:
                other = i if j == 0 else 0
                # After the first bit, the form of larger original intercept
                # has three times the slope of the other.
                while (forms[j][1]-forms[other][1]) % 2 == 0:
                    step(forms[j][1] % 2)
                step(1-forms[j][1] % 2)
    assert len(set(forms)) == 1
    return K,b,forms[0]


def main():
    lifts = 0
    for m in range(1, 80, 2):
        if gcd(m, 6) != 1:
            continue
        for h in range(1, 4):
            Q = modulus(m, h)
            D = order(Q)
            assert order(3*Q) == 3*D
            for t in range(3):
                loop(1+t*Q, Q, D)
                lifts += 1
    print('exact unit-lift and inverse checks:', lifts)

    steps = covers = 0
    for m in (1,5,7,11,13,17,19):
        Q = modulus(m)
        D = order(Q)
        x = 1
        phases = [phase(x,D)]
        for k in range(1, 10001):
            x = loop(x,Q,D,extra=2)
            phases.append(phase(x,D))
            # Every sampled phase and gap is a rational number. No float log.
            if k % 10 == 0 and max_gap_ratio(phases,D) < Fraction(5,4):
                break
        else:
            raise AssertionError((m,D))
        assert max_gap_ratio(phases,D) < Fraction(5,4)
        steps += k
        covers += 1
        print('phase cover M,D,loop count:', m,D,k)

    inverse_samples = 0
    for m in (1,3,5,7,9,11,15,21,27,35,45,63):
        for r in range(m):
            y = r if r else m
            bits = word_to_one(y)
            Q = 3**sum(bits)*m
            for k in (0,1,2,133):
                x = 1+Q*k
                z = inverse_word(x,bits)
                assert z % m == r
                assert 3**sum(bits)*(z-y) == (1 << len(bits))*(x-1)
                inverse_samples += 1
    print('inverse-word progression transports:', inverse_samples)

    rng = Random(174)
    steering = replays = 0
    for _ in range(600):
        forms = [(1,0)] + [(3**rng.randrange(5), rng.randrange(-50,51))
                          for i in range(rng.randrange(1,7))]
        bits = [rng.randrange(2) for i in range(rng.randrange(8))]
        K,b,(a,c) = merge(forms,bits)
        assert all((b >> j) % 2 == e for j,e in enumerate(bits))
        for v in (100,1234,1000007):
            n = (v << K)+b
            expected = a*v+c
            for p,q in forms:
                start = p*n+q
                assert start > 0
                assert iterate(start,K) == expected
                replays += 1
        steering += 1
    print('simultaneous lists and independent forward replays:', steering,replays)

    affine = 0
    for q in (2,3,4,6,9,12,18):
        a = 0
        m = q
        while m % 2 == 0:
            m //= 2
            a += 1
        for l in range(4):
            for w in range(min(q**l, 40)):
                low = w % (1 << (a*l))
                z, j = low, 0
                for _ in range(a*l):
                    j += z % 2
                    z = T(z)
                slope = (m**l)*(3**j)
                c = z + 3**j*(w >> (a*l))
                for n in (1,19,123):
                    assert iterate(q**l*n+w,a*l) == slope*n+c
                    affine += 1
    print('base 2^a3^b suffix-affine controls:', affine)
    print('all controls passed')


if __name__ == '__main__':
    main()
