#!/usr/bin/env python3
"""Finite rational regression of basin-merger algebra.

Copies of finite killed inverse trees have synthetic leaf masses and formal
separate labels; they do NOT represent different actual Collatz components.
The actual 1<->2 shortcut cycle is checked with its entry vertex 4.
"""
from collections import defaultdict
from fractions import Fraction as F

def T(x):
    return x//2 if x%2==0 else (3*x+1)//2

def c(x):
    return F(1) if x%2==0 else F(3*x,3*x+1)

def pred(y):
    return [2*y]+([(2*y-1)//3] if y%3==2 else [])

def tree(N,L,mass):
    rows=[{N}]
    seen={N}
    for _ in range(L):
        row={x for y in rows[-1] for x in pred(y) if x not in seen}
        rows.append(row); seen.update(row)
    a=defaultdict(F); d=defaultdict(F)
    Z=sum(1+x%17 for x in rows[-1])
    for x in rows[-1]:
        a[x]=d[x]=mass*F(1+x%17,Z)
    for row in rows[-2::-1]:
        for y in row:
            a[y]=sum(a[x] for x in pred(y))
            d[y]=sum(c(x)*d[x] for x in pred(y))
    assert a[N]==mass
    return rows,a,d

def phi(y,a,r):
    e=2*y; o=(2*y-1)//3 if y%3==2 else None
    A=a[y]-a[e]; B=a[y]-(a[o] if o is not None else 0)
    assert A>=0 and B>=0
    return (A+B)**r-A**r-B**r

def check(N,L,mass):
    rows,a,d=tree(N,L,mass)
    allnodes=set().union(*rows); internal=set().union(*rows[:-1])
    assert sum(a[x] for x in rows[-1])==mass
    cells=cuts=0
    for r in (2,3,4):
        V={y:phi(y,a,r) for y in internal}
        D={y:d[y]**r-sum((c(x)*d[x])**r for x in pred(y)) for y in internal}
        for y in internal:
            assert V[y]==a[y]**r-sum(a[x]**r for x in pred(y))>=0
            assert D[y]>=0
            cells+=1
        assert sum(V.values())==mass**r-sum(a[x]**r for x in rows[-1])
        loss=sum((1-c(x)**r)*d[x]**r for x in allnodes-{N})
        assert sum(D.values())==d[N]**r-sum(d[x]**r for x in rows[-1])+loss
        # Small-mass region is backwards closed. Charge maximal small subtrees.
        for eps in [mass/F(t) for t in (1,2,3,5,10,20,50)]:
            small={x for x in allnodes if a[x]<=eps}
            boundary={x for x in small if x==N or T(x) not in small}
            boundarymass=sum(a[x] for x in boundary)
            assert boundarymass<=mass
            smallflux=sum(V[y] for y in small&internal)
            assert smallflux<=sum(a[x]**r for x in boundary)<=eps**(r-1)*mass
            cuts+=1
        # All vertices after a cut along a leaf-to-root path: potential decreases
        # telescope, and sibling products are no larger than that increase.
        x=max(rows[-1]); path=[x]
        for _ in range(L): path.append(T(path[-1]))
        assert path[-1]==N
        for k in (0,1,L//2,L-1):
            assert sum(V[y] for y in path[k+1:])<=mass**r-a[path[k]]**r
            cuts+=1
    if N==4:
        # Extend a to the real period-two shortcut cycle. The naive sibling
        # product at y=2 equals 2*mass**2; projected merger is zero.
        a[1]=a[2]=mass
        for r in (2,3,4):
            assert phi(1,a,r)==phi(2,a,r)==0
        assert a[1]*a[4]==mass**2
    return len(allnodes),cells,cuts

if __name__=='__main__':
    total=[0,0,0]
    masses=[F(1,2),F(1,4),F(1,8),F(1,16),F(1,16)]
    for N,m in zip((4,5,7,11,41),masses):
        rec=check(N,14,m)
        print(N,*rec)
        total=[x+y for x,y in zip(total,rec)]
    assert sum(masses)==1
    for r in (2,3,4):
        assert sum(m**r for m in masses)<1
        assert 1-sum(m**r for m in masses)<=r*(1-masses[0])
    print("nodes, local moment checks, cutoff checks:",*total)
    print("cycle projection, weighted loss, tree moment totals and cut bounds passed")
