#!/usr/bin/env python3
"""Note 174w: generate exact residue-prefix jobs from Paper 206's pinned ZIP.

Run with the previous note's cycle-chain-certificate.py beside this file.
Output is the input for cycle-pair-search.cpp (stdout); diagnostics stderr.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from collections import Counter
from contextlib import redirect_stdout
from random import Random
import argparse
import runpy
import sys

def ceildiv(a,b):
    return -(-a//b)

def pair_gen(F,X,Y,target,rootfirst):
    """First two minimum intervals, and a necessary pair mass.
    Returns (odd steps, even steps, x, x stride, y, y stride, T).
    """
    assert target>1
    cap=(F/(target-1)).__floor__()
    X=min(X,cap)
    Y=min(Y,cap)
    for d in range(1,(X+1).bit_length()):
        P,D=3**d,2**d
        r=Q(D,P)
        maxa=(X+1)//D
        if not maxa:continue
        for b in range(1,(P*maxa//F).bit_length()):
            B=2**b
            lo=max(F+1,2*F+3) if b>=2 else F+1
            yl=max(F+1,3*F//2+1) if b%2==0 else F+1
            amin=max(ceildiv(lo+1,D),ceildiv(B*yl+1,P))
            amax=min(maxa,(Y*B+1)//P)
            # Root ordering: y-x=((P-D*B)*a+B-1)/B.
            if rootfirst:
                if P<D*B:amax=min(amax,(B-1)//(D*B-P))
            else:
                if P>D*B:continue
                amin=max(amin,ceildiv(B-1,D*B-P))
            ar=pow(P,-1,2*B)*(B+1)%(2*B)
            a=amin+(ar-amin)%(2*B)
            if a>amax:continue
            x=D*a-1
            y=(P*a-1)//B
            # Exact first weight and upper bound on second.
            if Q(F,x)*(1-r)+Q(F,y)<=target:continue
            l,h=a,amax+1
            while h-l>1:
                mid=(l+h)//2
                if Q(F,D*mid-1)*(1-r)+Q(F*B,P*mid-1)>target:l=mid
                else:h=mid
            amax=l
            yield d,b,x,2*D*B,y,2*P,(amax-a)//(2*B)

def pair_controls():
    rng=Random(174230)
    for _ in range(40):
        F=2**rng.randrange(3,7)
        X=rng.randrange(2*F,8*F)
        Y=rng.randrange(2*F,8*F)
        target=Q(rng.randrange(101,145),100)
        for rootfirst in (False,True):
            got=set()
            for d,b,x,A,y,S,T in pair_gen(F,X,Y,target,rootfirst):
                for t in range(T+1):got.add((d,b,x+A*t,y+S*t))
            expect=set()
            for x in range(F+1,X+1):
                if not x%2:continue
                y=x;d=b=0
                while y%2:y=(3*y+1)//2;d+=1
                while not y%2:y//=2;b+=1
                if y<=F or y>Y or b>=2 and x<=2*F+1 or b%2==0 and y<=3*F//2:continue
                if rootfirst and y<x or not rootfirst and y>x:continue
                if Q(F,x)*(1-Q(2,3)**d)+Q(F,y)>target:
                    expect.add((d,b,x,y))
            assert got==expect
    print("80 exhaustive initial pair controls passed",file=sys.stderr)

def jobs_from_archive(archive,scope):
    prev=runpy.run_path(str(Path(__file__).with_name("cycle-chain-certificate.py")))
    F,U,M=prev["F"],prev["U"],prev["M"]
    K,p=[6*x for x in prev["Q43"]]
    # Previous note's exact bootstrap and external-input checksum replay.
    with redirect_stdout(sys.stderr):
        _,rows=prev["load"](archive)
        prev["bootstrap"](rows)
    lamlo=p*prev["l2"]-K*prev["h3"]
    lamhi=p*prev["h2"]-K*prev["l3"]
    assert 0<lamlo<=lamhi<1
    @lru_cache(None)
    def ch(b):
        y,_=prev["chain"](rows,b,M)
        pre=[0]
        for v in y:pre.append(pre[-1]+v)
        return y,pre
    def arc(L,b,c):
        y,pre=ch(b)
        return pre[L-1]+min(y[L-1],355000*c*U)
    def floor_test(lo,good):
        # Every raised floor is independently checked, not dependent on
        # any assertion of monotonicity of this search.
        base=lo;hi=257
        while hi-lo>1:
            e=(hi+lo)//2
            if good(e):lo=e
            else:hi=e
        assert lo==base or good(lo)
        return lo
    fl=[71]
    for j in range(1,M):
        fl.append(floor_test(71,lambda e:arc(j,73,e)+arc(M-j,e,73)<K*U))
    assert [j for j,e in enumerate(fl) if e<75]==[0,1,168]
    assert sum(Q(1,2**(71 if j==0 else max(75,e))) for j,e in enumerate(fl))<lamlo
    assert arc(1,73,75)+arc(167,75,75)+arc(1,75,73)<K*U

    S=2**192; H=9
    qhi=(lamhi/(1-lamhi)*S).__ceil__()
    jobs=[]
    for marks in ([0,1],[0,168]):
        bs=[73,75]
        ls=[(marks[(i+1)%2]-marks[i])%M for i in range(2)]
        ars=[arc(ls[i],bs[i],bs[1-i]) for i in range(2)]
        total=sum(ars)
        fs=[max(75,e) if j not in marks else e for j,e in enumerate(fl)]
        for i,L in enumerate(ls):
            for h in range(1,L):
                fs[(marks[i]+h)%M]=floor_test(fs[(marks[i]+h)%M],
                    lambda e:total-ars[i]+arc(h,bs[i],e)+arc(L-h,e,bs[1-i])<K*U)
        rootfirst=(marks==[0,1])
        offset=0 if rootfirst else M-1
        fs=[fs[(offset+j)%M] for j in range(M)]
        target=F*(lamlo-sum(Q(1,2**f) for f in fs[2:]))
        assert Q("1.19347395")<target<Q("1.19347397")
        assert fs[:H+1]==[71,71,75,80,80,82,82,84,100,130]
        X=2**73-1 if rootfirst else 2**75-1
        Y=2**75-1 if rootfirst else 2**73-1
        dlo=[max(0,((lamlo-sum(Q(1,2**f) for f in fs[j:]))*S).__floor__()) for j in range(H+1)]
        for d,b,x,A,y,R,T in pair_gen(F,X,Y,target,rootfirst):
            jobs.append((int(rootfirst),d,b,x,A,y,R,T,x if rootfirst else y,A if rootfirst else R,fs[:H+1],dlo))
    assert len(jobs)==39
    assert Counter(j[0] for j in jobs)=={0:36,1:3}
    jobs.sort(key=lambda j:-j[1])
    partial=lambda j: (j[0] and j[1]==4) or (not j[0] and j[1]>=9)
    remain=[(j[0],j[1],j[2]) for j in jobs if not partial(j)]
    assert sorted(remain)==[(0,1,1),(0,3,3),(0,5,5),(0,6,5),(0,7,5),(1,2,1),(1,3,1)]
    if scope=="partial":jobs=[j for j in jobs if partial(j)]
    elif scope=="remaining":jobs=[j for j in jobs if not partial(j)]
    elif scope=="forward":jobs=[j for j in jobs if j[0]]
    elif scope=="reverse":jobs=[j for j in jobs if not j[0]]
    print("scope",scope,"jobs",len(jobs),"initial starts",sum(j[7]+1 for j in jobs),file=sys.stderr)
    print(F,S,qhi,H,len(jobs))
    for j in jobs:
        for v in (j[:-2],j[-2],j[-1]):
            print(*v)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive")
    ap.add_argument("--scope",choices=["all","partial","remaining","forward","reverse"],default="partial")
    args=ap.parse_args()
    pair_controls()
    jobs_from_archive(args.archive,args.scope)
