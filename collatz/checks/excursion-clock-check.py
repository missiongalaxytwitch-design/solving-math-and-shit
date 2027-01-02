#!/usr/bin/env python3
"""Exact controls for counted affine synchronization and excursion algebra."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict

def T(x): return x//2 if x%2==0 else (3*x+1)//2

def affine_checks():
    N=13; total=0
    for p,q,b,c in [(0,0,0,1),(0,0,1,16),(0,1,1,2),(2,0,5,9),(0,3,2,1)]:
        sa=sj=sd=0
        for word in range(1<<N):
            a,z=b,c; i,j=p,q; J=0
            x=3**p*(word+(1<<N))+b
            y=3**q*(word+(1<<N))+c
            for t in range(N):
                bit=(word>>t)&1
                assert x==3**i*((word+(1<<N))>>t)+a
                assert y==3**j*((word+(1<<N))>>t)+z
                X=a+3**i*bit; Y=z+3**j*bit
                u,v=X%2,Y%2
                assert (u,v)==(x%2,y%2)
                if i==j and u!=v: J+=1
                a,z=T(X),T(Y); i+=u; j+=v
                x,y=T(x),T(y); total+=1
            assert x==3**i+a and y==3**j+z
            sa+=abs(j-i); sd+=j-i; sj+=J
        assert sd==(q-p)*(1<<N)
        assert sa==abs(q-p)*(1<<N)+sj
    return total

def p(n,k):
    return comb(n,(n+k)//2) if abs(k)<=n and (n+k)%2==0 else 0

def reflection():
    tests=0
    for a in range(1,9):
        dist={a:1}
        for n in range(61):
            for j in range(1,a+n+1):
                assert dist.get(j,0)==p(n,j-a)-p(n,j+a)
                tests+=1
            for m in (1,2,3,5,10,20):
                j0=m+((a+n-m)%2)
                assert sum(v for j,v in dist.items() if j>=m)==sum(p(n,j0-a+2*h) for h in range(a))
                tests+=1
            nxt=defaultdict(int)
            for j,k in dist.items():
                for z in (j-1,j+1):
                    if z>0:nxt[z]+=k
            dist=nxt
    return tests

def capped_hit(a,K):
    # Distribution of min(first zero time,K), exact fair walk.
    live={a:F(1)}; out=defaultdict(F)
    for k in range(1,K+1):
        nxt=defaultdict(F)
        for x,w in live.items():
            for y in (x-1,x+1):
                if y==0 or k==K:out[k]+=w/2
                else:nxt[y]+=w/2
        live=nxt
    assert sum(out.values())==1
    return out

def adaptive():
    checks=0
    # Bounded synthetic durations, continuation decisions depend on past
    # duration; test the generating function without independence of J.
    for a in (1,2,3):
        init=capped_hit(a,7); unit={1+k:w for k,w in capped_hit(1,7).items()}
        for z in (F(1,2),F(4,5),F(9,10)):
            terminal=F(0); launches=F(0)
            def branch(S,k,w):
                nonlocal terminal,launches
                if k==4 or (S+k)%5==0:
                    terminal+=w*z**S;return
                launches+=w*z**S
                for L,v in unit.items():
                    branch(S+L,k+1,w*v)
            for h,w in init.items():branch(h,0,w)
            hin=sum(w*z**h for h,w in init.items())
            hunit=sum(w*z**h for h,w in unit.items())
            assert 1-terminal==(1-hin)+(1-hunit)*launches
            checks+=1
    return checks
if __name__=='__main__':
    print("affine replay steps and exact Tanaka identities:",affine_checks())
    print("killed walk reflection and tail cells:",reflection())
    print("adaptive excursion generating-function comparisons:",adaptive())
    print("all exact checks passed")
