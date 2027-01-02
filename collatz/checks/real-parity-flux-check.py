#!/usr/bin/env python3
"""Exact finite cylinder and finite injected forward-flow controls for the parity flux."""
from fractions import Fraction as F
from collections import defaultdict
from runpy import run_path
from pathlib import Path

transfer=run_path(str(Path(__file__).with_name('envelope-innovation-check.py')))['transfer']

def valuation(n):
    return (n&-n).bit_length()-1

def cyl_controls():
    prev=[F(1)]; rows=parity=marked=0
    for k in range(1,5):
        f=transfer(prev);q=len(f);p=len(prev)
        for n in range(1,q+1):
            assert 2*f[n%q]==f[(2*n)%q]+(3*prev[((2*n-1)//3)%p] if n%3==2 else 0)
            rows+=1
        # Integer and half-integer real cutoffs, including endpoints of branches.
        for R2 in range(2,8*q+3,7):
            R=F(R2,2); X=int(R); Y=int(2*R); Z=int((2*R-1)/3)
            a=lambda u,v,par:sum((u[n%len(u)]/n for n in range(1,v+1) if n%2==par),F(0))
            loss=sum((prev[n%p]/(n*(3*n+1)) for n in range(1,Z+1,2)),F(0))
            assert a(f,Y,0)-a(f,X,0)==a(f,X,1)-a(prev,Z,1)+loss
            parity+=1
            for j in range(4):
                h=lambda V,r:sum((f[n%q]/n for n in range(1,V+1) if valuation(n)==r),F(0))
                charge=sum((F(3)*prev[n%p]/(3*n+1) for n in range(1,Z+1,2)
                           if valuation(3*n+1)==j+1),F(0))
                assert h(Y,j+1)==h(X,j)-charge
                marked+=1
        prev=f
    print('exact cylinder binary recurrence rows',rows)
    print('exact cutoff parity flux comparisons',parity)
    print('exact valuation-section comparisons',marked)

def T(n):return n//2 if n%2==0 else (3*n+1)//2
def c(n):return F(1) if n%2==0 else F(3*n,3*n+1)

def source_flow(seed):
    # Exact infinite weighted occupation for each of these finite verified paths.
    seq=[];seen={};n=seed;w=F(1);weights=[]
    while n not in seen:
        assert len(seq)<10000
        seen[n]=len(seq);seq.append(n);weights.append(w)
        w*=c(n);n=T(n)
    start=seen[n];rat=w/weights[start];assert 0<rat<1
    return {x:(weights[i] if i<start else weights[i]/(1-rat)) for i,x in enumerate(seq)}

def flow_controls():
    mass=defaultdict(F);inject=defaultdict(F)
    for seed in range(1,513):
        initial=F(1,seed);inject[seed]+=initial
        for n,w in source_flow(seed).items():mass[n]+=initial*w
    incoming=defaultdict(F)
    for n,v in mass.items():incoming[T(n)]+=c(n)*v
    assert all(mass.get(n,F(0))==incoming.get(n,F(0))+inject.get(n,F(0)) for n in set(mass)|set(incoming)|set(inject))
    assert sum((v/(3*n+1) for n,v in mass.items() if n%2),F(0))==sum(inject.values())
    Rlist=[F(x,2) for x in range(2,2049,3)]+[F(n) for n in sorted(mass)[::7]]
    for R in Rlist:
        Z=(2*R-1)/3
        A=lambda C:sum((v for n,v in mass.items() if n%2 and n<=C),F(0))
        B=lambda C:sum((v for n,v in mass.items() if not n%2 and n<=C),F(0))
        L=sum((v/(3*n+1) for n,v in mass.items() if n%2 and n<=Z),F(0))
        I=sum((v for n,v in inject.items() if n<=R),F(0))
        assert B(2*R)-B(R)==A(R)-A(Z)+L-I
    # Independent exact Mellin identity with finite source defect.
    for s in range(1,5):
        A=sum((v/n**s for n,v in mass.items() if n%2),F(0))
        B=sum((v/n**s for n,v in mass.items() if not n%2),F(0))
        L=sum((v/n**s*(1-c(n)**(1+s)) for n,v in mass.items() if n%2),F(0))
        I=sum((v/n**s for n,v in inject.items()),F(0))
        a=F(2,3)**s
        assert (2**s-1)*B==(1-a)*A+a*L-I
    print('exact integer-exponent Mellin flux comparisons',4)
    # Shift-window log((3n+1)/(3n)) <= 1/(3n) <= (4/3)/(3n+1).
    for n,v in mass.items():
        if n%2:assert v/(3*n)<=F(4,3)*v/(3*n+1)
    print('finite injected source paths',len(inject),'occupation vertices',len(mass))
    print('exact source-defect cutoff flux comparisons',len(Rlist))
    print('exact total injection/leakage and shift-tail rational bounds: pass')

if __name__=='__main__':cyl_controls();flow_controls()
