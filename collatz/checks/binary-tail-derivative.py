#!/usr/bin/env python3
"""Exact controls for Note 174n. No numeric tail asymptotic is assumed."""
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F

N = 13
# Word bit i-1 encodes shortcut parity at time i, with initial odd time 0.
# Rows are (likelihood P/P_*, real offset Y, number of ones).
rows = [[(F(1), F(0), 0)]]
for m in range(1, N+1):
    prev = rows[-1]
    rows.append([(2*q, y, j) for q,y,j in prev] +
                [(2*q/3, y+2*q/9, j+1) for q,y,j in prev])
word_checks = residue_checks = affine_checks = 0
for m, rr in enumerate(rows):
    weight = sum(3**j for q,y,j in rr)
    assert weight == 4**m
    assert sum(F(3**j,4**m)*q for q,y,j in rr) == 1
    assert sum(F(3**j,4**m)*y for q,y,j in rr) == F(m,6)
    seen = set()
    for s in range(1, 2**(m+1), 2):
        x, word = s, 0
        for i in range(1, m+1):
            x = (3*x+1)//2 if x%2 else x//2
            word |= (x%2) << (i-1)
        assert word not in seen
        seen.add(word)
        q,y,j = rr[word]; w = F(1,3)+y
        assert q == F(2**m,3**j)
        assert F(3**j,4**m)*q == F(1,2**m)
        if m:
            prev_w = F(1,3)+rows[m-1][word%(2**(m-1))][1]
            assert q*x == 3**(1-x%2)*(s+prev_w)
        residue_checks += 1
    assert len(seen) == 2**m
    word_checks += len(rr)

# Replay arbitrary deterministic odd starts through 96 shortcut bits;
# W equals the sum of inverse homogeneous gain / 3 at odd departures.
for s in range(1, 2048, 2):
    x, q, w, a, h, p = s, F(1), F(1,3), s, 0, 1
    for m in range(1,97):
        prev_w = w
        x = (3*x+1)//2 if x%2 else x//2
        q *= F(2,3) if x%2 else 2
        assert q*x == 3**(1-x%2)*(s+prev_w)
        if x%2:
            t = 3*a+1; e=(t & -t).bit_length()-1
            assert t >> e == x
            h += e; p += 1; a = x
            assert h == m
            w += q/3
            # The next odd step gives the source-scaled total correction.
            t2=3*x+1; e2=(t2 & -t2).bit_length()-1
            assert w == F((t2 >> e2)*2**(h+e2),3**p)-s
        affine_checks += 1

# Independent suffix tail distributions and a direct conditioned word census.
# Strict threshold is important when equality has positive finite mass.
sorted_suffix = []
for m, rr in enumerate(rows):
    d=defaultdict(int)
    for q,y,j in rr: d[y] += 3**j
    vals=sorted(d); cum=[0]
    for y in vals: cum.append(cum[-1]+d[y])
    sorted_suffix.append((vals,cum))

def tail_num(m, r):
    vals,cum=sorted_suffix[m]
    return cum[-1]-cum[bisect_right(vals,r)]

conditional_checks=tv_checks=split_checks=0
for m in range(N+1):
    rr=rows[m]; mask=(1<<m)-1
    for r in (F(1,3),F(1,2),F(1),F(2),F(4),F(8),F(16)):
        counts=[0]*(1<<m)
        for word,(q,y,j) in enumerate(rows[N]):
            if F(1,3)+y > r: counts[word&mask] += 3**j
        den = sum(counts)
        assert den == tail_num(N,r-F(1,3))
        tv_a = tv_b = F(0)
        for word,(q,y,j) in enumerate(rr):
            # Full offset W_N = W_m + Q_m * Y_(N-m).
            suffix_num = tail_num(N-m,(r-F(1,3)-y)/q)
            assert counts[word] == 3**j*suffix_num
            d = F(2**m*counts[word],4**N)
            assert d == F(suffix_num,4**(N-m))/q
            if den:
                cond = F(counts[word],den)
                tv_a += abs(cond-F(1,2**m))/2
                tv_b += max(F(0),F(1,2**m)-cond)
            conditional_checks += 1
        if den:
            assert tv_a==tv_b
            tv_checks += 1
    # Check actual split algebra for every finite word at this cut.
    for word,(q,y,j) in enumerate(rows[N]):
        a,b,c=rr[word&mask]; d,e,f=rows[N-m][word>>m]
        assert q==a*d and y==b+a*e and j==c+f
        split_checks += 1
print(f"{word_checks} exact likelihood/mean rows; {residue_checks} binary residue controls")
print(f"{affine_checks} integer shortcut affine updates; {split_checks} word splits")
print(f"{conditional_checks} strict-tail likelihood checks; {tv_checks} TV comparisons")
print("All exact controls passed; asymptotic tail and CLT proofs are analytic, not finite tests.")
