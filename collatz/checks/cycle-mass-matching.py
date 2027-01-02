#!/usr/bin/env python3
"""Exact controls for Note 174t. No third-party dependencies.

The source verification below F and the published C29/C30 case reduction
are NOT reproduced here. The analytic bounds in the note are independent
of those production tables; the checker only exercises their arithmetic.
"""
from fractions import Fraction as Q
from random import Random

F = 1 << 71
K = 77692117359936589403
P = 123139092617126647266


def log_interval(u, n=100):
    # ln((u+1)/(u-1)): n terms, with a geometric upper tail.
    lo = sum((Q(2, j * u**j) for j in range(1, 2*n, 2)), Q(0))
    hi = lo + Q(2, (2*n+1) * u**(2*n+1)) / (1-Q(1, u*u))
    return lo, hi


def pair_cap(A, B, floor, next_floor):
    # A=F/floor, B=F/next_floor. In each branch use the corresponding
    # upper bound, then intersect with trivial and uniform caps.
    assert A == Q(F, floor) and B == Q(F, next_floor)
    assert 0 < A <= 1 and 0 < B <= 1
    return min(A+B, Q(3, 2), max(
        min(A, Q(1, 2)) + B,
        min(A/3, Q(F, 4*next_floor-1)) + B,
        A + min(B/2, 4*A/9),
    ))


def path_match(savings):
    prev, cur = Q(0), Q(0)
    for w in savings:
        prev, cur = cur, max(cur, prev + w)
    return cur


def cycle_match(savings):
    # m >= 3. Edge i joins i to i+1 (mod m).
    assert len(savings) >= 3
    return max(path_match(savings[:-1]),
               savings[-1]+path_match(savings[1:-2]))


def brute_match(savings):
    m = len(savings)
    return max(sum((savings[i] for i in range(m) if mask >> i & 1), Q(0))
               for mask in range(1<<m)
               if not mask & ((mask << 1 | mask >> (m-1)) & ((1<<m)-1)))


def floored_bound(floors):
    A = [Q(F, v) for v in floors]
    m = len(A)
    s = [A[i]+A[(i+1)%m] - pair_cap(A[i], A[(i+1)%m],
                                  floors[i], floors[(i+1)%m])
         for i in range(m)]
    assert all(v >= 0 for v in s)
    return sum(A) - cycle_match(s), s


def v2(n):
    assert n > 0
    return (n & -n).bit_length()-1


def shortcut(n):
    return (3*n+1)//2 if n%2 else n//2


def block(x):
    d = v2(x+1)
    p = 3**d * ((x+1)>>d) - 1
    b = v2(p)
    y = p >> b
    return d, b, p, y


def weight(x, d):
    return Q(F,x)*(1-Q(2,3)**d)


def main():
    l2,u2 = log_interval(3)
    l3,u3 = log_interval(2)
    lo,hi = F*(P*l2-K*u3), F*(P*u2-K*l3)
    assert Q("8.0384") < lo <= hi < Q("8.0386")
    assert lo > Q(117,16)
    print("certified interval: 8.0384 < 2^71 Lambda(q41) < 8.0386")

    rng = Random(17420)
    checked = 0
    branches = [0,0,0]
    alt = 0
    # Actual positive shortcut blocks near F and at greater scales; keep
    # only the necessary floor and predecessor tests used in the proof.
    for _ in range(16000):
        x = rng.randrange(F+1, 1<<rng.randrange(73,94)) | 1
        d,b,p,y = block(x)
        if y <= F:
            continue
        if b >= 2:
            z = (x-1)//2
            for _ in range(d-1):
                assert z%2 == 1
                z = shortcut(z)
            assert z == (p-2)//3 and z%2 == 0
            z = shortcut(z)
            assert z == (p-2)//6 and z%2 == 1
            assert shortcut(z) == p//4
            alt += 1
            if (x-1)//2 <= F:
                continue
        dy = v2(y+1)
        a,c = weight(x,d), weight(y,dy)
        assert a+c < Q(3,2)
        Lx = rng.randrange(F,x+1)
        Ly = rng.randrange(F,y+1)
        assert a+c <= pair_cap(Q(F,Lx), Q(F,Ly),Lx,Ly)
        # Also check sharper input floors x,y themselves.
        assert a+c <= pair_cap(Q(F,x), Q(F,y),x,y)
        checked += 1
        branches[0 if b>=2 else (1 if d==1 else 2)] += 1
    assert all(branches)
    print(f"actual block controls={checked}; branches={branches}; alternate joins={alt}")

    for m in range(3,12):
        for _ in range(30):
            floors = [rng.choice([F, 2*F, 3*F, 5*F, 1<<80,
                                  rng.randrange(F,1<<81)]) for _ in range(m)]
            bound,s = floored_bound(floors)
            assert cycle_match(s) == brute_match(s)
            assert bound <= sum(Q(F,v) for v in floors)
    print("270 exact floor arrays: cycle matching equals exhaustive edge subsets")

    M = 169
    for start in range(M):
        floors = [F if (i-start)%M < 9 else 1<<80 for i in range(M)]
        bound,_ = floored_bound(floors)
        assert bound <= Q(117,16) < lo
    print("all 169 cyclic placements of a contiguous 9-cluster excluded")
    for s in range(1,11):
        simple = Q(s)-Q(s//2,2)+Q(M-s,512)
        assert simple < lo
    print("all single clusters of size <=10 excluded by the simple cap")
    assert Q(9) - Q(3,2) + Q(160,512) < lo
    assert Q(8) - Q(1,2) + Q(161,512) < lo
    assert Q(7) + Q(162,512) < lo
    print("also: s=9 with >=3 disjoint low pairs; s=8 with >=1; s<=7")

if __name__ == "__main__":
    main()
