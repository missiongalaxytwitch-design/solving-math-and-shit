"""Python 3.8+, assertions on. Only certificate() is needed for the proof."""
from itertools import combinations

N, M = 2**14, 3**9


def certificate():
    # T^14(x) = (M*x + c)/N on the word w (earliest bit first).
    words = []
    for dates in combinations(range(14), 9):
        c = sum(3**(8-i) * 2**t for i, t in enumerate(dates))
        w = ''.join('1' if t in dates else '0' for t in range(14))
        words.append((c, w))
    inv = pow(N, -1, M)
    tab = {}
    for cx, wx in words:
        for cy, wy in words:
            r = 2 + ((cy-cx)*inv-2) % M
            p, rem = divmod(N*r+cx-cy, M)
            if (rem == 0 and 0 < 7*abs(p) <= 6*r
                    and (r not in tab or abs(p) < abs(tab[r][0]))):
                tab[r] = (p, wx, wy)
    assert set(tab) == set(range(2, M+2))
    assert 7*N <= 6*M
    print(len(words), 'words,', len(tab), 'certified representatives')
    return tab


def tie(D, tab):
    # Return the initial signed difference Y-X and both parity strings.
    if abs(D) == 1:
        return D, '', ''
    if D < 0:
        sign, x, y = tie(-D, tab)
        return -sign, y, x
    k, r = divmod(D-2, M)
    p, wx, wy = tab[r+2]
    P = p+k*N
    assert 0 < 7*abs(P) <= 6*D
    sign, x, y = tie(P, tab)
    return sign, x+wx, y+wy


def build(h, repeats, tab):
    assert h >= 3 and repeats >= 0
    m, d = 2**h-3, 1
    while pow(3, d, m) != 1:
        d += 1
    D = (3**d-1)//m
    P = D
    gaps = []
    for _ in range(d):
        k = next(k for k in range(1, 5) if (2**k*P+1) % 9 in (3, 6))
        P = (2**k*P+1)//3
        gaps.append(k)
    sign, x, y = tie(P, tab)
    for k in reversed(gaps):
        x += '1'+'0'*(k-1)
        y += '0'*k
    loop = ('1'+'0'*(h-1))*repeats
    x += loop
    y += loop
    while d:
        x += '0'
        if D % 2:
            y += '1'
            d -= 1
            D = (D+3**d)//2
        else:
            y += '0'
            D //= 2
    while D > 1:
        if D % 2 == 0:
            x += '0'
            y += '0'
            D //= 2
        elif D % 4 == 1:
            x += '10'
            y += '01'
            D = (3*D+1)//4
        else:
            x += '01'
            y += '10'
            D = (3*D-1)//4
    assert D == 1
    return sign, x+'001', y+'100'


def realize_and_check(sign, x, y):
    # Determine X modulo 2^t from its parity word, then replay BOTH paths.
    assert len(x) == len(y) and abs(sign) == 1
    start = z = 0
    slope = 1
    for t, bit in enumerate(x):
        if z % 2 != int(bit):
            start += 2**t
            z += slope
        if bit == '1':
            z = 3*z+1
            slope *= 3
        z //= 2
    if min(start, start+sign) <= 0:
        start += 2**len(x)
    X, Y = start, start+sign
    assert min(X, Y) > 0
    i = j = 0
    for a, b in zip(x, y):
        assert (X, i) != (Y, j)
        assert (X % 2, Y % 2) == (int(a), int(b))
        i += X % 2
        j += Y % 2
        X = (3*X+1)//2 if X % 2 else X//2
        Y = (3*Y+1)//2 if Y % 2 else Y//2
    assert (X, i) == (Y, j)
    # Replay unshortened Collatz independently from the actual integers.
    U,V = start, start+sign
    a = b = 0
    first = None
    for t in range(len(x)+i):
        if first is None and (U,a) == (V,b):
            first = t
        a += U % 2
        b += V % 2
        U = 3*U+1 if U % 2 else U//2
        V = 3*V+1 if V % 2 else V//2
    assert first == len(x)+i-1  # The last shortcut includes a pending halving.
    assert U == V == X and a == b == i
    return min(start, start+sign), len(x), i


if __name__ == '__main__':
    table = certificate()
    x = '10'*5 + '0'*8 + '1000'*2 + '000000001'
    y = '0'*10 + '1000'*2 + '1000'*2 + '011001100'
    assert realize_and_check(-1, x, y) == (34179060736, 35, 8)
    print('Short example verified. Ordinary first counted meeting at step 42.')
    for h, repeats in ((4, 2), (10, 1000)):
        start, t, J = realize_and_check(*build(h, repeats, table))
        print('h', h, 'repeats', repeats, 't', t, 'J', J, 'ordinary', t+J-1,
              'start', start if start.bit_length() < 512 else f'({start.bit_length()} bits)')
