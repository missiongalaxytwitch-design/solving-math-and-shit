#!/usr/bin/env python3
"""Exact diagnostics for Note 174l. Reuse prior exact rref and Bareiss controls."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random
from collections import Counter
from pathlib import Path
import runpy

old=runpy.run_path(str(Path(__file__).with_name("odd-rank-growth.py")))
observe=old["observe"]
fit=old["fit"]
hankel_rank=old["hankel_rank"]
primitive=old["primitive"]
bareiss_det=old["bareiss_det"]


def sampled(x,gaps):
    ts=[0]
    for g in gaps:
        assert g>=1
        ts.append(ts[-1]+g)
    ys,es=observe(x,ts[-1])
    ws=[tuple(es[a:b]) for a,b in zip(ts,ts[1:])]
    return [ys[t] for t in ts],ws,ts


def C(x,d,b):
    return factorial(d)*(x+1)**d*F(3,2)**(b*d*d)


def cap(x,d,b):
    val=2*d*4**b*C(x,d,b)*F(3,2)**(b*(d-1))
    return (val.numerator//val.denominator).bit_length()-1


def alphabet(B,b):
    return sum(comb(B,r) for r in range(1,min(B,b)+1))


def verify_sample_fit(y,ws,d,b):
    c,l,z=fit(y,d)
    N=len(ws)
    a=next(i for i,v in enumerate(c) if v)
    assert a<l
    mins=[]
    for skip in range(l+1):
        mat=[[y[i+j] for j in range(l+1) if j!=skip] for i in range(l)]
        mins.append((-1)**skip*bareiss_det(mat))
    assert primitive(list(map(F,mins)))==c
    assert max(map(abs,mins))<=C(y[0],l,b)<=C(y[0],d,b)
    B=cap(y[0],d,b)
    local=2*4**b*sum(abs(c[a+r])*F(3,2)**(b*(r-1))
                      for r in range(1,l-a+1))/abs(c[a])
    terms=0
    for i in range(a,min(N,N-d+a+1)):
        assert (1<<sum(ws[i]))<=local
        assert sum(ws[i])<=B
        terms+=1
    return terms


def common_tail_controls(y,ws,d):
    N=len(ws)
    M=N//2
    h=d-1
    R=N-d+1-M
    if d>M or M+h>N-d+1 or M>N-d:
        return 0
    groups={}
    for i in range(d,M+1):
        groups.setdefault(tuple(ws[i:i+h]),[]).append(i)
    checked=0
    for starts in groups.values():
        if len(starts)<2 or len({y[s] for s in starts})!=len(starts):
            continue
        if any(len({ws[s+r] for s in starts})==len(starts) for r in range(R)):
            continue
        for r in range(R):
            w=next(w for w,c in Counter(ws[s+r] for s in starts).items() if c>=2)
            assert all(act(y[s+r],w)==y[s+r+1] for s in starts)
            checked+=len(starts)
        assert all((y[s]-y[starts[0]])%(1<<R)==0 for s in starts)
    return checked


def sample_controls():
    rng=Random(174)
    fits,terms,tests,tail=0,0,0,0
    for x in range(1,128,2):
        for gaps in ([2]*24,[3]*24,[1,2,1,4]*6,
                     [rng.randint(1,5) for _ in range(24)]):
            y,ws,ts=sampled(x,gaps)
            N=len(ws)
            d=hankel_rank(y,N//2)
            tests+=1
            if 2*d<=N:
                fits+=1
                terms+=verify_sample_fit(y,ws,d,max(gaps))
                tail+=common_tail_controls(y,ws,d)
    # Very long increasing dyadic valuation-one prefixes, then observe unevenly.
    distinct=0
    for b in range(1,6):
        for fixed in (False,True):
            gaps=[b if fixed else rng.randint(1,b) for _ in range(40)]
            x=(1<<(sum(gaps)+1))-1
            y,ws,ts=sampled(x,gaps)
            assert len(set(y))==len(y)
            assert all(set(w)=={1} for w in ws)
            d=hankel_rank(y,len(ws)//2)
            if fixed:
                assert d==2
            if 2*d<=len(ws):
                terms+=verify_sample_fit(y,ws,d,b)
                tail+=common_tail_controls(y,ws,d)
                distinct+=1
    print(f"sample-rank checks: {tests}; qualifying fits: {fits}; "
          f"distinct lifted fits: {distinct}; interior block bounds: {terms}; "
          f"common-tail outputs: {tail}")


def compositions(n):
    if n==0:
        yield ()
    else:
        for r in range(1,n+1):
            for w in compositions(n-r):
                yield (r,)+w


def word_minimum(q):
    """Cost of the q cheapest distinct nonempty valuation words."""
    count=0
    cost=0
    e=1
    while count<q:
        add=min(q-count,1<<(e-1))
        count+=add
        cost+=add*e
        e+=1
    return cost


def composition_controls():
    words=[w for t in range(1,11) for w in compositions(t)]
    assert len(words)==2**10-1 and len(set(words))==len(words)
    costs=sorted(map(sum,words))
    acc=0
    for q,c in enumerate(costs,1):
        acc+=c
        assert word_minimum(q)==acc
        # S(q) >= q*(log2(q)-2), checked without transcendental arithmetic.
        assert (1<<(acc+2*q))>=q**q
    tests=0
    for B in range(1,11):
        for b in range(1,6):
            assert alphabet(B,b)==sum(sum(w)<=B and len(w)<=b for w in words)
            tests+=1
    print(f"distinct-word budget checks: {len(costs)}; bounded alphabet counts: {tests}")


def count_dialog(h,T,b=None):
    """Exact h ordered nonempty blocks of total cost <=T by DP."""
    # dp[t] = number at exact accumulated cost t
    dp=[1]+[0]*T
    for _ in range(h):
        nd=[0]*(T+1)
        for s,c in enumerate(dp):
            if not c: continue
            for t in range(1,T-s+1):
                k=2**(t-1) if b is None else sum(comb(t-1,r-1) for r in range(1,min(t,b)+1))
                nd[s+t]+=c*k
        dp=nd
    return sum(dp)


def counting_controls():
    cases=0
    for h in range(0,5):
        for T in range(h,13):
            for b in (None,1,2,4):
                W=count_dialog(h,T,b)
                if b is None:
                    W2=1 if h==0 else sum(2**(s-h)*comb(s-1,h-1) for s in range(h,T+1))
                    assert W==W2
                if b==1:
                    assert W==comb(T,h)
                for z in (F(1,5),F(1,3),F(2,5)):
                    A=z/(1-2*z) if b is None else sum((z/(1-z))**r for r in range(1,b+1))
                    assert W<=z**(-T)*A**h
                    cases+=1
    rng=Random(2027)
    windows=0
    for _ in range(500):
        ws=[tuple(rng.randint(1,6) for _ in range(rng.randint(1,4))) for j in range(60)]
        h=rng.randint(0,5); K=rng.randint(2,30); start=rng.randint(0,5)
        M=start+K-1
        H=sum(sum(w) for w in ws[:M+h])
        T=rng.randint(h,18)
        good=[tuple(ws[i:i+h]) for i in range(start,M+1) if sum(sum(w) for w in ws[i:i+h])<=T]
        G=max(0,K-h*H//(T+1))
        assert len(good)>=G
        W=count_dialog(h,T,4)
        assert len(set(good))<=W
        if G:
            assert max(Counter(good).values())*W>=G
        windows+=1
    print(f"generating-function controls: {cases}; window-count controls: {windows}")


def act(x,w):
    for e in w:
        x=(3*F(x)+1)/2**e
    return x


def formal_affine_controls():
    words=((1,),(2,),(3,),(1,1),(1,2),(2,1),(2,2),(1,1,1))
    xs=[F(1),F(3),F(5),F(9)]
    tests,dup=0,0
    for choices in product(words,repeat=len(xs)):
        ys=[act(x,w) for x,w in zip(xs,choices)]
        aligned=all((ys[j]-ys[0])*(xs[1]-xs[0])==(ys[1]-ys[0])*(xs[j]-xs[0])
                    for j in range(2,len(xs)))
        if aligned:
            for w,c in Counter(choices).items():
                if c>=2:
                    assert all(y==act(x,w) for x,y in zip(xs,ys))
                    dup+=1
        tests+=1
    print(f"formal variable-word assignments: {tests}; aligned duplicate controls: {dup}")


def finite_controls():
    # Replay certificates on sample prefixes with actual repeats.
    # For d=1 the h-word is empty and every one of K starts is in the group.
    bounded,unbounded=0,0
    for b in (1,2,3):
        N=8192
        gaps=[1+(i%b) for i in range(N)]
        y,ws,ts=sampled(1,gaps)
        d=1; h=0; M=N//(2*b); K=M; R=N-d+1-M
        assert hankel_rank(y,1)==1
        assert (1<<R)>2*F(3,2)**ts[M]
        assert K>alphabet(cap(1,d,b),b)
        assert len(set(y))<len(y)
        bounded+=1
    for pattern in ((1,),(1,2,3),(1,1,1,4,12)):
        N=65536
        gaps=[pattern[i%len(pattern)] for i in range(N)]
        y,ws,ts=sampled(1,gaps)
        # Allow large gaps and use only the integrated cost cap. Size test
        # can use two early states (equal here; proof of distinctness fails).
        q=N//2
        H=sum(map(sum,ws))
        if word_minimum(q)>H:
            assert hankel_rank(y,1)==1 and len(set(y))<len(y)
            unbounded+=1
    print(f"finite-repeat controls: {bounded} bounded-gap and {unbounded} total-cost certificates")


if __name__=="__main__":
    sample_controls()
    composition_controls()
    counting_controls()
    formal_affine_controls()
    finite_controls()
