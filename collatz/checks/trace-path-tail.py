#!/usr/bin/env python3
from importlib.machinery import SourceFileLoader
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
prior=SourceFileLoader("prior",str(Path(__file__).with_name("phase-transversal-packing.py"))).load_module()
def U(x):return prior.U(x)
def path(x,n):
    seen=set();a=[]
    for _ in range(n):
        if x in seen:break
        seen.add(x);a.append(x);x=U(x)
    return a
def checks():
    F,K=prior.budget_pack(20)
    tests=discard=0
    # Independent explicit path endpoints at residual budgets, including
    # paths that will enter the trivial cycle and paths truncated early.
    for x in range(1,2048,2):
        for n in (5,31,250):
            a=path(x,n)
            for m in (4,8,12,16,20):
                b=[v for i,v in enumerate(a) if v<=1<<m and i+K[m]<len(a)]
                ys=[]
                for v in b:
                    y=v
                    for _ in range(K[m]):y=U(y)
                    ys.append(y)
                assert len(ys)==len(set(ys)) and len(b)<=F[m]
                d=sum(v<=1<<m for v in a)-len(b)
                assert d<=K[m];discard+=d;tests+=1
    print('finite path residual-budget controls',tests,'terminal exceptions',discard)
def tails():
    L=768
    N,_,_=prior.packing(L);_,K=prior.budget_pack(L)
    r=Q(483,500)
    for m in (20,71,80,128,256,512):
        low=sum(Q(N[i]+K[i],3*(1<<i)) for i in range(m+1,L+1))
        hi=Q(2,3)*r**(L+1)/(1-r)+Q(L*L+3*L+4,6*(1<<L))
        bound=low+hi
        t=-(-bound.numerator*10**12//bound.denominator)
        assert bound<=Q(t,10**12)
        print('finite-path high reciprocal correction above 2^',m,'ceiling (1e-12)',t)
if __name__=='__main__':checks();tails()
