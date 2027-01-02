"""Finite integer/rational checks of the fractional resolvent reductions."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache

@lru_cache(maxsize=None)
def orbit(n):
    assert n > 0
    seq, seen = [], set()
    while n not in seen:
        seen.add(n)
        seq.append(n)
        n = (3*n+1)//2 if n & 1 else n//2
    return tuple(seq), n

@lru_cache(maxsize=None)
def head(n):
    path, _ = orbit(n)
    k = min(range(len(path)), key=lambda i: (path[i]**64 << i, i))
    return path[k], k

def product(path):
    r = Fraction(1)
    for v in set(path):
        if v & 1:
            r *= Fraction(3*v, 3*v+1)
    return r

def check_segment(path, cutoffs):
    # The segment ends at an odd site, or contains a full cycle,
    # so its minimum is odd. This is not a claim about the actual minimum.
    m = min(path)
    assert m & 1
    odd = {v for v in path if v & 1}
    r = product(path)
    s = 1-r
    assert s >= Fraction(1, 3*m+1)
    for b in cutoffs:
        kept = product(v for v in odd if v <= b)
        s_b = 1-kept
        u = max(s_b, Fraction(1, 3*b+1))
        assert 0 <= s-s_b <= sum((Fraction(1, 3*v+1) for v in odd if v>b), Fraction(0))
        assert u >= Fraction(1, 3*min(m,b)+1)
        if m <= b:
            assert u == s_b <= s
    return m

def main():
    cutoffs = (4, 16, 64, 256, 1024, 4096)
    ncheck, trunc, high, maxmult, excess = 0, 0, 0, 0, 0
    # All distinct-site sets include the preperiod and a full period.
    for n in range(1, 8193):
        seq, repeat = orbit(n)
        assert repeat in seq
        counts = Counter(head(v) for v in seq)
        for (w,i), count in counts.items():
            assert head(w) == (w,0)
            assert count <= 2
            maxmult = max(maxmult, count)
            excess += count > 2
        check_segment(seq, cutoffs)
        ncheck += 1
        # A genuine finite high-segment control, stopping at the first
        # maximum odd position, and restricting to its final 12 sites.
        k = max((j for j,v in enumerate(seq) if v & 1), key=lambda j: seq[j])
        segment = seq[max(0,k-11):k+1]
        high += check_segment(segment, cutoffs) > 4
        trunc += 1
    # Independent finite binomial expansion check at rational p=1/16.
    p = Fraction(1,16)
    coeffs = [Fraction(1)]
    for k in range(1,17):
        coeffs.append(coeffs[-1]*(p+k-1)/k)
    for n in range(1,257):
        r = product(orbit(n)[0])
        partial = sum((c*r**k for k,c in enumerate(coeffs)), Fraction(0))
        assert partial**16*(1-r) <= 1
    # Exact clock-multiplicity worst case for a synthetic tail into
    # a singleton cycle. This is a generic functional graph, not Collatz.
    for i in range(101):
        # 0 -> 1 -> ... -> 100 -> 100, exactly i+1 sources at 100.
        assert sum(min(v+i,100)==100 for v in range(101)) == i+1
        assert sum(100-v==i for v in range(101)) == 1
    for period in range(1,13):
        graph = tuple(range(100+period))
        def advance(v):
            return v+1 if v+1<len(graph) else 100
        for w in graph:
            counts = Counter()
            for v in graph:
                u, t, seen = v, 0, set()
                while u not in seen and u != w:
                    seen.add(u); u=advance(u); t+=1
                if u==w:
                    counts[t]+=1
            assert max(counts.values()) <= 2
    print(f"complete paths={ncheck}; finite segments={trunc}; segments with min>4={high}")
    print(f"cutoff comparisons={(ncheck+trunc)*len(cutoffs)}; max head/time multiplicity={maxmult}; groups with multiplicity>2={excess}")
    print("fractional binomial controls=256; synthetic clock checks=101; first-hit graph targets=1278")

if __name__ == "__main__":
    main()
