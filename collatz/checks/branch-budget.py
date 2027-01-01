"""Finite checks of the disjoint-unused-branch identities for Collatz.

No estimate of an asymptotic predecessor density is inferred from these
counts. All orbit membership and reciprocal products use exact arithmetic.
"""
from collections import Counter
from fractions import Fraction
import argparse


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def inverse(v):
    ans = [2*v]
    if v % 3 == 2:
        ans.append((2*v-1)//3)
    return ans


def spare(y,z):
    others = [a for a in inverse(z) if a != y]
    assert len(others) <= 1 and y in inverse(z)
    return others[0] if others else None


def path_to_one(x):
    path = [x]
    seen = {x}
    while path[-1] != 1:
        v = T(path[-1])
        assert v not in seen and len(path) < 10000
        seen.add(v)
        path.append(v)
    return path


def classify(N, targets):
    bits = {v: 1 << i for i,v in enumerate(targets)}
    # Memoize the exact set of target visits under shortcuts. The known
    # cycle includes 1 and 2; both have the same future target mask.
    cyc = bits.get(1,0) | bits.get(2,0)
    memo = {1:cyc, 2:cyc}
    hist = Counter()
    for n in range(1,N+1):
        trail = []
        v=n
        while v not in memo:
            trail.append(v)
            assert len(trail) < 10000
            v=T(v)
        mask=memo[v]
        for w in reversed(trail):
            mask |= bits.get(w,0)
            memo[w]=mask
        hist[memo[n]] += 1
    counts = {v:0 for v in targets}
    for mask,number in hist.items():
        for i,v in enumerate(targets):
            if (mask >> i) & 1:
                counts[v] += number
    # Separate direct, unmemoized forward replay for a deterministic sample.
    for n in range(1,N+1,max(1,N//257)):
        mask=cyc
        for v in path_to_one(n):
            mask |= bits.get(v,0)
        assert mask==memo[n]
    return counts,hist,bits


def check(N):
    seeds=[27,703,871,6171,77031]
    paths=[path_to_one(x) for x in seeds]
    targets={1,2,4}
    for path in paths:
        targets.update(path)
        for y,z in zip(path,path[1:]):
            a=spare(y,z)
            if a is not None:
                targets.add(a)
    counts,hist,bits=classify(N,sorted(targets))
    assert counts[4]+min(N,2)==N
    # Disjoint branch test for the ordinary preperiodic prefix, and for
    # the full nonrepeating prefix through the first visit to 1.
    for seed,path in zip(seeds,paths):
        pre=path[:path.index(2)] if 2 in path else path[:-1]
        branches=[]
        S=Fraction(0)
        Z=Fraction(1)
        for y,z in zip(pre,pre[1:]):
            a=spare(y,z)
            expected=counts[y]+(counts[a] if a is not None else 0)+int(z<=N)
            assert counts[z]==expected
            if a is not None and a%3:
                branches.append(a)
            if y%2:
                assert a==3*y+1
                S+=Fraction(1,a)
                Z*=Fraction(a-1,a)
        assert 1-Z<=S
        bmask=sum(bits[a] for a in branches)
        assert bmask.bit_count()==len(branches)
        assert all((mask&bmask).bit_count()<=1 and
                   not ((mask&bmask) and (mask&bits[seed]))
                   for mask in hist)
        # Include the entry edge into the known cycle. The unused
        # predecessor 1 at 4 -> 2 is the unique on-orbit exception.
        all_spares=[spare(y,z) for y,z in zip(path,path[1:])]
        all_spares=[a for a in all_spares if a is not None and a%3]
        exceptions=[a for a in all_spares if a in path or a in (1,2)]
        assert len(exceptions)==1 and exceptions[0]==1
        off=[a for a in all_spares if a not in exceptions]
        omask=sum(bits[a] for a in off)
        assert omask.bit_count()==len(off)
        assert all((mask&omask).bit_count()<=1 for mask in hist)
        print(seed,len(pre)-1,len(branches),sum(counts[a] for a in branches),
              float(S), float(1-Z),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cutoff',type=int,default=2**16)
    args=p.parse_args()
    check(args.cutoff)
