#!/usr/bin/env python3
"""Exact finite controls for Note 174p, no convergence assumption."""
from fractions import Fraction as F
from collections import defaultdict,Counter
from math import ceil
from itertools import product

def T(n): return (3*n+1)//2 if n&1 else n//2

def words(n):
    # (length, odd count, numerator offset, gain, maximum earlier gain,
    #  forward-time bits in inverse order)
    out=[]; prev=[(0,0,F(1),F(0),0)]
    for t in range(1,n+1):
        nxt=[]
        for j,c,g,mx,bits in prev:
            peak=max(g,mx)
            nxt.append((j,2*c,g/2,peak,bits))
            nxt.append((j+1,2*c+3**j,3*g/2,peak,bits|(1<<(t-1))))
        prev=nxt
        for j,c,g,mx,bits in prev:
            mod=3**j; r=c*pow(2**t,-1,mod)%mod if mod>1 else 0
            out.append((t,j,c,g,mx,bits,r,mod))
    return out
N=11
W=words(N)
record_controls=0; replay_controls=0
for t,j,c,g,mx,bits,r,mod in W:
    # Strict gain record iff every nonempty reversed prefix gain exceeds 1.
    h=F(1); survive=True
    for i in reversed(range(t)):
        h*=F(3,2) if (bits>>i)&1 else F(1,2)
        survive &= h>1
    assert h==g and survive==(g>mx)
    assert 0<=F(c,2**t)<F(3,2)**t
    record_controls+=1
    if g>mx:
        for z in (r+mod,r+2*mod):
            x=z
            for i in range(t):
                if (bits>>i)&1:
                    assert (2*x-1)%3==0
                    x=(2*x-1)//3; assert x>0 and x%2==1
                else: x*=2
            assert F(x)*g+F(c,2**t)==z
            y=x
            for i in reversed(range(t)):
                assert (y&1)==((bits>>i)&1)
                y=T(y)
            assert y==z
            replay_controls+=1

# Independent direct inverse gain through a fixed finite clock.
def max_gain(z,n):
    best=F(1); q=[(z,F(1))]
    for _ in range(n):
        new=[]
        for x,g in q:
            new.append((2*x,g/2))
            if (2*x-1)%3==0:
                new.append(((2*x-1)//3,3*g/2))
        q=new
        best=max(best,max(g for x,g in q))
    return best

# Disjoint interval-cylinder pieces in ancestor-first order.
def pieces(M,D,n,delta):
    X=M*D; hi=2*X; ends={}
    for t,j,c,g,mx,bits,r,mod in W:
        if t>n or g<=mx or not D/2<g<=3*D: continue
        end=min(hi,M*g+delta)
        if end>X: ends[j,r]=max(end,ends.get((j,r),X))
    pp=[]
    for (j,r),end in sorted(ends.items()):
        lo=max([X]+[ends.get((k,r%(3**k)),X) for k in range(j)])
        if lo<end: pp.append((j,r,lo,end))
    return pp

def count_progression(lo,hi,r,q):
    return max(0,ceil((hi-r)/q)-ceil((lo-r)/q))

shell_cases=point_checks=crt_checks=rounding_checks=interval_checks=0
for M,D,n in product((16,31,64),(F(2),F(3),F(5,2),F(4),F(8)),(5,7,9,11)):
    X=M*D; hi=2*X; delta=F(3,2)**n
    if delta>X/2: continue
    Z=range(ceil(X),ceil(hi)); gtab={z:max_gain(z,n) for z in Z}
    early=set()
    for s in range(1,M+1):
        z=s
        for t in range(n+1):
            if X<=z<hi: early.add(z)
            z=T(z)
    lower={z for z,g in gtab.items() if M*g>z}
    upper={z for z,g in gtab.items() if M*g+delta>z}
    assert lower<=early<=upper
    for shift,goal in ((F(0),lower),(delta,upper)):
        pp=pieces(M,D,n,shift)
        # Direct finite shell replay verifies all disjoint pieces.
        for z in Z:
            score=sum(lo<=z<end and z%3**j==r for j,r,lo,end in pp)
            assert score==int(z in goal)
            point_checks+=1
        for j,r,lo,end in pp:
            assert X<=lo<end<=hi
            for k,s,a,b in pp:
                if (j,r,lo,end)==(k,s,a,b): continue
                if r%(3**min(j,k))==s%(3**min(j,k)):
                    assert end<=a or b<=lo
                interval_checks+=1
        # Joint binary / ternary residue vector and rectangle rounding.
        for b in (0,1,2,4):
            Q=2**b
            for p in range(0,3):
                if any(j<p for j,r,lo,end in pp): continue
                P=3**p; expect=defaultdict(F); calc=Counter()
                for j,r,lo,end in pp:
                    mod=3**j; v=r%P
                    for u in range(Q):
                        z0=r+mod*((u-r)*pow(mod,-1,Q)%Q) if Q>1 else r
                        expect[u,v]+=(end-lo)/(Q*mod)
                        calc[u,v]+=count_progression(lo,end,z0,Q*mod)
                brute=Counter((z%Q,z%P) for z in goal)
                assert calc==brute
                err=sum(abs(calc[k]-expect[k]) for k in set(calc)|set(expect))
                assert err<=Q*len(pp)
                crt_checks+=sum(1 for k in set(calc)|set(expect));rounding_checks+=1
    shell_cases+=1

# Last exits from small sources: no use of infinite termination.
last_exit_checks=source_counts=0
for M in (31,64,127,256,511):
    m=(M-1).bit_length(); X=3*M
    for n in (m//2,m):
        root_set=set()
        for s in range(1,M+1):
            x=s; j=0; ok=True
            for k in range(1,n+1):
                j+=x&1; x=T(x)
                ok &= x>M
                assert x<=3**j*2**(m-k)
            if ok: root_set.add(s)
        # Independent flat-boundary word count (binary parity cylinders).
        B=0
        for bits in range(1<<n):
            j=0; good=True
            for k in range(1,n+1):
                j+=(bits>>(k-1))&1
                good &= 3**j*2>=2**k
            B+=good
        assert len(root_set)<=((M+2**n-1)//(2**n))*B
        source_counts+=len(root_set)
        for s in range(1,M+1):
            x=s; last=s; lag=0; seen=set()
            for t in range(200):
                if x in seen: break
                seen.add(x)
                if x<=M: last=x;lag=0
                if X<=x<2*X and lag>n:
                    assert last in root_set
                    last_exit_checks+=1
                x=T(x);lag+=1

# Finite common-image roots: explicit decomposition by disjoint new pieces.
union_checks=0
for M in (8,16,32,64,128):
    universe=set(); parts=[]
    for s in range(1,M+1):
        x=s; path=[]; ix={}
        while x not in universe and x not in ix:
            ix[x]=len(path);path.append(x);x=T(x)
        if x in ix:
            parts.append((path[:ix[x]],False));parts.append((path[ix[x]:],True))
        else: parts.append((path,False))
        universe.update(path)
    for H in (4,8,16):
        for X in (32,64,128,256,512):
            live=[]
            for path,cycle in parts:
                live.extend(v for v in (path if cycle else path[:max(0,len(path)-H)]) if v<=X)
            def advance(v):
                for _ in range(H):v=T(v)
                return v
            images=[advance(v) for v in live]
            assert len(images)==len(set(images))
            assert set(images)<={advance(v) for v in range(1,X+1)}
            assert sum(v<=X for v in universe)<=len(set(images))+M*H
            union_checks+=1
print(f'{record_controls:,} reverse word/strict record identities; {replay_controls:,} legal inverse/forward replays')
print(f'{shell_cases:,} finite shells; {point_checks:,} interval point checks; {interval_checks:,} nested/disjoint-piece comparisons')
print(f'{crt_checks:,} joint CRT cells; {rounding_checks:,} L1 rounding inequalities')
print(f'{source_counts:,} finite late-source candidates; {last_exit_checks:,} late arrival records; {union_checks:,} orbit-union injection checks')
print('All finite controls passed. No assertion of the infinite Collatz conjecture.')

# Exact return-clock sandwich (deterministic, before any fair-bit law).
return_controls=0
for M,D,b in product((8,17,64,127),(2,3,5,8),(5,10,16,24)):
    for z in range(M*D,2*M*D):
        x=z; inv=F(1); peak=F(1); descended=False
        cap=2*D*F(3*M+1,3*M)**b
        for k in range(1,b+1):
            inv*=F(2,3) if x%2 else 2
            peak=max(peak,inv);x=T(x)
            descended |= x<M
            if descended: assert peak>D
            if peak>cap: assert descended
            return_controls+=1
print(f'{return_controls:,} exact return-clock sandwich checks passed.')
