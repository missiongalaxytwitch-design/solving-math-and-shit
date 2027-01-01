"""Run python collatz/checks/image-times.py. Standard library only."""
from fractions import Fraction as F
from functools import cache
from collections import defaultdict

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


def entropy(x):
    a, b = bits(1/x)
    c, d = bits(1/(1-x))
    return x*a+(1-x)*c, x*b+(1-x)*d


def parameters():
    theta_lo, theta_hi = bits(3)
    samples = (609089767923819, 624170976744987, 628698849265652,
               630179457176245, 630675877837653, 630843675851809,
               630900548526551, 630919842380966)
    sl = sh = 1
    tl = th = 0
    for i, mid in enumerate(samples,1):
        p, q = F(mid-5, 10**15), F(mid+5, 10**15)
        assert F('.60') < p < q < 1/theta_hi
        assert entropy(p)[0] > sh*theta_hi*p
        assert entropy(q)[1] < sl*theta_lo*q
        sl, sh = entropy(q)[0], entropy(p)[1]
        tl, th = 1+theta_lo*p*tl, 1+theta_hi*q*th
        assert sh-sl < F(1,10**12) and th-tl < F(1,10**12)
        print(i, "s x 1e9 floor/ceil", int(sl*10**9), -((-sh*10**9)//1),
              "time x 1e9 floor/ceil", int(tl*10**9), -((-th*10**9)//1))


def step(x):
    return (3*x+1)//2 if x%2 else x//2


@cache
def restart(m,t,j):
    # Test an example barrier with delta=1/32 and A=2, using integer powers.
    return 2**(32*t) >= (2**(m+64)) * 3**(32*j) * (1+min(t,m-t))**128


def survey(start, m):
    layers = [set() for _ in range(4)]
    words = set()
    bounds = defaultdict(list)
    survivors = 0
    for x in range(start,start+2**m):
        y, j, word, first = x, 0, 0, None
        for t in range(1,4*m+1):
            if t <= m:
                word = 2*word+y%2
            j += y%2
            y = step(y)
            if t <= m and first is None and restart(m,t,j):
                first = (t,j)
                bounds[first].append(y)
            if t%m == 0:
                layers[t//m-1].add((y,j))
        words.add(word)
        survivors += first is None
    assert len(words) == 2**m
    counts = list(map(len,layers))
    assert counts == sorted(counts,reverse=True)
    total = survivors
    for (t,j), images in bounds.items():
        child = m-t+(3**j-1).bit_length()+1
        assert 0 <= child < m
        assert max(images)-min(images) < 2**child
        total += len(set(images))
    assert counts[0] <= total
    return counts, len(bounds)


def window(start,m):
    # Note 171 gives >=3 distinct starts per full window at j=8,L=21,h=23.
    end = start+2**m
    scale, q, width = 2**23, 3**8, 2**21
    targets = {y:0 for y in range((start*q+width+scale-1)//scale,
                                  end*q//scale+1) if y%3}
    for x in range(start,end):
        if x%3 == 0:
            continue
        y, odd, low = x, 0, x
        for _ in range(23):
            low = min(low,y)
            odd += y%2
            y = step(y)
        if y in targets and odd == 8 and low > y and 0 < scale*y-q*x < width:
            targets[y] += 1
    assert targets and min(targets.values()) >= 3
    return len(targets), sum(targets.values())


if __name__ == "__main__":
    parameters()
    events = words = 0
    for m in range(1,15):
        for start in (1,2**m+3,10**30+11):
            row, branches = survey(start,m)
            events += branches
            words += 2**m
            if m in (8,12,14):
                print("m",m,"start",start,"pair counts",row)
    print("starts",words,"populated restart groups",events)
    for start in (1,250001,10**30+11):
        print("start",start,"complete unit windows and arrivals",window(start,16))
