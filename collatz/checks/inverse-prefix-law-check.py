#!/usr/bin/env python3
"""Finite-horizon prefix TV controls; abstract rare-delay countermodel tests."""
from fractions import Fraction as Q
from itertools import product
from math import comb,isqrt
from runpy import run_path
from pathlib import Path
dep=run_path(str(Path(__file__).with_name("trace-leakage-check.py")))
step,G=dep["interval_period"],dep["G"]
words=run_path(str(Path(__file__).with_name("inverse-law-clock-check.py")))["words"]

def prefix_tv():
    d=[([G],[G])]
    for k in range(1,8):d.append(step(*d[-1],k))
    scale=10**9;A=32;cases=0;wordcount=0
    for n in (1,5,7,17,97):
        for k in range(1,5):
            W=list(words(n,k,A));wordcount+=len(W)
            assert len({y for y,_,_ in W})==len(W)
            tail=Q(3**k*sum(comb(A,j) for j in range(k)),1<<A)
            for ell,m in ((0,1),(1,2),(2,3)):
                bounds=[]
                for ell0 in (ell,m):
                    Dlo,Dhi=d[k+ell0];root=n%len(Dlo)
                    lo,hi=d[ell0]
                    assert Dlo[root]>0
                    p=[(Q(3**k,1<<s)*Q(lo[y%len(lo)],Dhi[root]),
                        Q(3**k,1<<s)*Q(hi[y%len(hi)],Dlo[root])) for y,s,_ in W]
                    rem=tail*3**ell0*G/Dlo[root]
                    assert sum(a for a,b in p)<=1<=sum(b for a,b in p)+rem
                    bounds.append((p,rem))
                p,pr=bounds[0];q,qr=bounds[1]
                lower=upper=Q(0)
                for (a,b),(c,e) in zip(p,q):
                    lower+=max(Q(0),a-e,c-b)
                    upper+=max(abs(a-e),abs(b-c))
                lower/=2;upper=min(Q(1),(upper+pr+qr)/2)
                assert 0<=lower<=upper<=1
                print("root",n,"prefix",k,"terminal depths",ell,m,"TV x1e9",
                      lower.numerator*scale//lower.denominator,
                      -(-upper.numerator*scale//upper.denominator));cases+=1
    print("prefix normalization / finite TV controls",cases,"literal words",wordcount)

def base(t):
    t+=12
    return 2*((4**t+3**t-1)//3**t)+1

def delay():
    J=7;t=[2**(j+3) for j in range(J)]
    R=[base(v) for v in t];L=[isqrt(r) for r in R]
    p=[Q(1,(j+2)**2) for j in range(J)]
    for j in range(J):
        assert R[j]+2*L[j]<base(t[j]+1)
        if j:assert L[j]>=2*L[j-1]
        print("delay stage",j+1,"base index",t[j],"length decimal digits",len(str(L[j])),
              "expected visits >= ",str(p[j]*L[j])[:50])
    checks=0
    for K in (10,40,100,300,1000,10000,100000):
        S=[v for v in L if v*v<=K]
        assert sum(S)<=2*isqrt(K)
        for bits in product((0,1),repeat=J):
            # Determine depth-K source: no explicit enumeration of the huge
            # stalls. Coupled full and suppressed-prefix processes.
            def point(i,filter):
                passed=0
                for T0,N,l,b in zip(t,R,L,bits):
                    if not b or (filter and l*l>K):continue
                    enter=T0+passed
                    if i<=enter:return base(i-passed)
                    if i<=enter+l:return N+2*(i-enter)
                    passed+=l
                return base(i-passed)
            y=point(K,True)
            assert base(max(0,K-2*isqrt(K)-1))<=y<=base(K+1)
            if not any(b and l*l>K for b,l in zip(bits,L)):
                for i in (0,K//2,K):assert point(i,False)==point(i,True)
            checks+=1
        risk=1-Q(1)
        stay=Q(1)
        for v,prob in zip(L,p):
            if v*v>K:stay*=1-prob
        risk=1-stay
        assert risk<=sum(prob for v,prob in zip(L,p) if v*v>K)
    print("rare-delay deterministic/coupling controls",checks)
if __name__=='__main__':
    prefix_tv();delay()
