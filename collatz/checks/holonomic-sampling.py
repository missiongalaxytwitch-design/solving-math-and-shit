#!/usr/bin/env python3
"""Exact local controls for the irregular holonomic-rigidity argument."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm,isqrt
from random import Random
from pathlib import Path
from collections import Counter
import runpy
import sympy as sp

old=runpy.run_path(str(Path(__file__).with_name("sampled-rank-obstruction.py")))
sampled=old["sampled"]
compositions=old["compositions"]
act=old["act"]


def affine_prefixes(ws):
    """Slope, intercept, total denominator exponent at sample boundaries."""
    a,b,E=F(1),F(0),0
    out=[(a,b,E)]
    for w in ws:
        for e in w:
            a=3*a/2**e
            b=(3*b+1)/2**e
            E+=e
        out.append((a,b,E))
    return out


def polynomial_evaluate(poly,n):
    return sum(a*n**j for j,a in enumerate(poly))


def polynomial_linear_combination(polys,weights):
    D=max(map(len,polys))
    return tuple(sum((p[i] if i<len(p) else 0)*w for p,w in zip(polys,weights))
                 for i in range(D))


def clear_vector(v):
    m=lcm(*(z.denominator for z in v))
    return [int(m*z) for z in v]


def verify_polynomial_window(y,ws,n,polys,expected):
    """Check a recurrence at one actual observation index, not an infinite one."""
    pref=affine_prefixes(ws)
    al=[a for a,b,E in pref]
    be=[b for a,b,E in pref]
    E=pref[-1][2]
    assert len(y)==len(polys)==len(pref)
    assert all(y[j]==al[j]*y[0]+be[j] for j in range(len(y)))
    for a,b,s in pref:
        assert (a*(1<<E)).denominator==1
        assert (b*(1<<E)).denominator==1
        assert a>0 and b>=0 and a<=F(3,2)**s and b+1<=F(3,2)**s
    assert sum(polynomial_evaluate(p,n)*v for p,v in zip(polys,y))==0
    A=polynomial_linear_combination(polys,al)
    B=polynomial_linear_combination(polys,be)
    av=polynomial_evaluate(A,n)
    bv=polynomial_evaluate(B,n)
    assert av*y[0]+bv==0
    D=max(map(len,polys))-1
    leading=[p[D] if len(p)>D else 0 for p in polys]
    R=sum(c*v for c,v in zip(leading,y))
    if any(A) or any(B):
        if av:
            assert expected=="nonzero"
            assert abs(av)>=F(1,1<<E)
            norm=sum(sum(abs(z) for z in p) for p in polys)
            assert y[0]<=norm*(n+1)**D*3**E
            assert abs(R)<=norm*(y[0]+1)*F(3,2)**E
        else:
            assert expected=="root" and bv==0
    else:
        assert expected=="identity"
        assert sum(c*a for c,a in zip(leading,al))==0
        assert sum(c*b for c,b in zip(leading,be))==0
        assert R==0


def residual_controls():
    rng=Random(174)
    counts=Counter()
    for x in range(1,128,2):
        y,ws,ts=sampled(x,[rng.randint(1,5) for _ in range(24)])
        for n in (0,3,7,13,20):
            # Construct local polynomial relations that hold at n; the checks
            # exercise the exact algebra, not an infinite holonomic claim.
            suby=y[n:n+3]; subw=ws[n:n+2]
            al,be,_=zip(*affine_prefixes(subw))
            # Nonidentity with A(n)!=0; relation based on first endpoint.
            pol=[(suby[1]-n,1),(-suby[0],), (0,)]
            verify_polynomial_window(suby,subw,n,pol,"nonzero")
            counts["nonzero"]+=1
            # Orthogonality to both affine coordinates, then multiply by t+1.
            v=clear_vector([al[1]*be[2]-al[2]*be[1],-be[2],be[1]])
            assert any(v)
            pol=[(c,c) for c in v]
            verify_polynomial_window(suby,subw,n,pol,"identity")
            counts["identity"]+=1
            # Common root of A and B at the occurrence but not identically.
            pol=[(v[0]-n,v[0]+1),(v[1],v[1]),(v[2],v[2])]
            verify_polynomial_window(suby,subw,n,pol,"root")
            counts["root"]+=1
        # Genuine eventual polynomial relation on the constant tail.
        if 1 in y:
            a=y.index(1)
            pol=[(1,0,1),(-1,0,-1)]
            for n in range(a,len(ws)):
                verify_polynomial_window(y[n:n+2],ws[n:n+1],n,pol,"nonzero")
                counts["constant-tail"]+=1
    print("residual case controls:",dict(counts))


def marked_count_controls():
    checks=0
    for d in range(1,5):
        dp=[1]+[0]*11
        for j in range(d):
            new=[0]*12
            for a,c in enumerate(dp):
                for E in range(1,12-a):
                    new[a+E]+=c*2**(E-1)
            dp=new
        for E in range(d,12):
            assert dp[E]==2**(E-d)*comb(E-1,d-1)
            checks+=1
    # Distinct schedule cost-budget controls with gaps about sqrt(log n).
    windows=0
    for N in (128,512,2048):
        gaps=[max(1,isqrt((i+2).bit_length()))+
              (i//4 if i>0 and not i&(i-1) else 0) for i in range(N+4)]
        y,ws,ts=sampled(7,gaps)
        costs=list(map(sum,ws))
        for d in (1,2,4):
            hs=[sum(costs[i:i+d]) for i in range(N+1)]
            assert sum(hs)<=d*sum(costs[:N+d])
            # Uniform integer form of low-cost cutoff for the latter half.
            threshold=(N+2).bit_length()//2
            low=sum(h<=threshold for h in hs)
            assert N+1-low<=sum(hs)//(threshold+1)
            good={tuple(ws[i:i+d]) for i,h in enumerate(hs) if h<=threshold}
            bound=sum(2**(s-d)*comb(s-1,d-1) for s in range(d,threshold+1))
            assert len(good)<=bound
            windows+=len(hs)
    print(f"marked-composition counts: {checks}; schedule-budget windows: {windows}")


def legality_controls():
    trials,legal=0,0
    for x in range(1,128,2):
        for ell in range(1,5):
            for w in product(range(1,5),repeat=ell):
                out=act(x,w)
                trials+=1
                if out.denominator==1 and out.numerator%2:
                    y,ws,ts=sampled(x,[ell])
                    assert ws[0]==w and out==y[-1]
                    legal+=1
    print(f"formal word endpoint controls: {trials}; odd integral outputs: {legal}")


def decimation_controls():
    # Independent exact symbolic example with multiple roots and multiplicities.
    # These sequences are NOT asserted to be Collatz trajectories.
    I=sp.I
    n,j=sp.symbols("n j",integer=True)
    terms=[(2,2*n+3),(-2,n+1),(1,5),(-1,n+2),(I,1),( -I,1)]
    f=lambda z: sp.expand(sum(sp.sympify(p).subs(n,z)*r**z for r,p in terms))
    tests,identities=0,0
    words=[w for D in range(1,5) for w in compositions(D)]
    for w in words:
        a,b,E=affine_prefixes([w])[-1]
        C=b*(1<<E)
        assert C.denominator==1
        # polynomial-exponential coefficient representation of residual
        part=[(r,sp.expand(2**E*r*sp.sympify(p).subs(n,n+1)-3**len(w)*p))
              for r,p in terms]
        part.append((1,-int(C)))
        for r0 in range(4):
            groups={}
            for root,p in part:
                R=sp.expand(root**4)
                coef=sp.expand(sp.sympify(p).subs(n,4*j+r0)*root**r0)
                groups[R]=sp.expand(groups.get(R,0)+coef)
            assert set(groups)<={1,16}
            if all(p==0 for p in groups.values()):
                identities+=1
            for j0 in range(7):
                k=4*j0+r0
                direct=2**E*f(k+1)-3**len(w)*f(k)-int(C)
                grouped=sum(R**j0*p.subs(j,j0) for R,p in groups.items())
                assert sp.simplify(direct-grouped)==0
                tests+=1
    # A genuine constant sample at 1 with a periodically varying gap length.
    y,ws,ts=sampled(1,[1,3,2]*16)
    assert all(act(1,w)==1 for w in ws)
    assert len(set(y))==1 and all(ws[i]==ws[i%3] for i in range(len(ws)))
    print(f"torsion-decimation identities checked: {tests}; periodic sample transitions: {len(ws)}")


def multiplicity_controls():
    # Minimum total cost with each distinct word allowed at most Z copies.
    words=[w for E in range(1,9) for w in compositions(E)]
    costs=sorted(map(sum,words))
    cases=0
    for Z in (1,2,3,7):
        acc=0
        for q,cost in enumerate([e for e in costs for _ in range(Z)],1):
            acc+=cost
            # cost = ceil(log2(1+q/Z)) in the sorted multiset
            assert Z*((1<<(cost-1))-1)<q<=Z*((1<<cost)-1)
            assert (1<<(acc+2*q))*Z**q>=q**q
            cases+=1
    print(f"uniform-zero-cap cost arithmetic: {cases}")


if __name__=="__main__":
    residual_controls()
    marked_count_controls()
    legality_controls()
    decimation_controls()
    multiplicity_controls()
