#!/usr/bin/env python3
"""Exact finite checks for 176z; no claim of asymptotic proof from data."""
from collections import Counter
from fractions import Fraction
from itertools import product

EDGES = [(c,x,(3*x+c)%2,(3*x+c)//2) for c in range(3) for x in range(2)]
assert EDGES == [(0,0,0,0),(0,1,1,1),(1,0,1,0),(1,1,0,2),(2,0,0,1),(2,1,1,2)]

# Each loop phase and the two-edge cycle constrain rational phases;
# check the resulting necessary congruences exhaustively.
pairs = 0
for m in range(2, 33):
    for a,b in product(range(m), repeat=2):
        eig = 0  # (c=0,x=0) loop
        if (a+b-eig)%m:  # (c=2,x=1) loop
            assert (a,b)!=(0,0)
        else:
            # v1 = exp(-i(a+b-eig))v0; edge 1->0 forces b=0.
            assert ((b-eig + a+b-eig)%m==0) == (a==b==0)
        pairs += 1
print("finite phase-pair necessary conditions:", pairs)

def dp(m, t):
    state=Counter({(0,0,0):1})
    for _ in range(t):
        new=Counter()
        for (p,q,c),count in state.items():
            for x in (0,1):
                v=3*x+c
                new[((p+x)%m,(q+v%2)%m,v//2)]+=count
        state=new
    assert sum(state.values())==2**t
    return state

def brute(m,t):
    return Counter((n.bit_count()%m, ((3*n)%(2**t)).bit_count()%m,
                    (3*n)//2**t) for n in range(2**t))

checks=0
for m in range(2,9):
    for t in range(0,10):
        assert dp(m,t)==brute(m,t)
        checks+=1
print("DP/exhaustive agreements:", checks)
for m in (2,3,5,7):
    for t in (16,64,256):
        state=dp(m,t)
        k=3*m*m
        tv=Fraction(sum(abs(k*state[p,q,c]-2**t) for p,q,c in
                        product(range(m),range(m),range(3))),2*k*2**t)
        print(f"m={m} t={t:3d} TV={float(tv):.9g}")

# Exact boundary and root-of-unity examples.
extra={0:(1,1),1:(2,0),2:(2,1)}
boundaries=0
for t in range(1,13):
    for u in range(2**t):
        n=2**t+u
        lo=(3*u)%2**t
        c=(3*u)//2**t
        h,e=extra[c]
        a,b=t-lo.bit_count(),lo.bit_count()
        full=bin(3*n)[3:]
        assert len(full)==t+h and full.count('1')==b+e
        assert full.count('0')==a+h-e and (3*n)%(2**t)==lo
        assert len(full)-2*full.count('1')==a-b+h-2*e
        # Integer phase encoding for z=i, g=-i (mod 4).
        assert (len(full)-full.count('1'))%4 == (t+h-b-e)%4
        boundaries+=1
print("canonical output phase/imbalance checks:",boundaries)

# Two equally fast top terms cancel identically in the odd-b
# component, leaving a lower term. A second example compares
# tied mu, different nu, equal polynomial magnitudes.
nc=nd=0
for t in range(1,65):
    for b in range(t+1):
        a=t-b
        top=3**t+3**a*(-3)**b
        score=top+(-1)**b
        assert (top==0)==(b%2==1)
        assert (score>0)==(b%2==0)
        nc+=1
        if a!=b:
            assert (2**a*(t+1)-2**b*(t+1)>0)==(a>b)
            nd+=1
print("exact component cancellation / tied-growth controls:",nc,nd)
