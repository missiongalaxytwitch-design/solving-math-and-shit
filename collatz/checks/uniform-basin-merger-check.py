#!/usr/bin/env python3
"""Exact regression: finite probability cut bounds and asynchronous mergers.
All actual paths used here end at the known 1<->2 cycle. No extrapolation.
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod

def T(x):
    return x//2 if x%2==0 else (3*x+1)//2

def c(x):
    return F(1) if not x%2 else F(3*x,3*x+1)

def pred(y):
    return [2*y]+([(2*y-1)//3] if y%3==2 else [])

def path(x):
    states={}; W=F(1); q=0; v=x; p=0
    while v not in states:
        states[v]=(p,q,W)
        assert F(3**q*x,2**p)==v*W
        W*=c(v); q+=v%2; p+=1; v=T(v)
    assert v in (1,2)
    return states

def density(paths, weights, cap=None):
    a=defaultdict(F); d=defaultdict(F)
    for x,w in weights.items():
        for y,(p,q,W) in paths[x].items():
            if cap is None or p<=cap:
                a[y]+=w; d[y]+=w*W
    return a,d

def weights(N,seed):
    w={x:1+(x*seed)%17 for x in range(1,N+1)}
    z=sum(w.values())
    return {x:F(v,z) for x,v in w.items()}

def cut_tests():
    N=256; paths={x:path(x) for x in range(1,N+1)}
    p=weights(N,3); q=weights(N,11)
    a,d=density(paths,p); aa,dd=density(paths,q)
    vertices=set().union(*(set(v) for v in paths.values()))
    count=0; fact=0
    for k in (0,1,2,4,6,8,12):
        # Real nonperiodic first-hit inverse level of entry vertex 4.
        cut={4}
        for _ in range(k):
            cut={x for y in cut for x in pred(y)}
        cut={x for x in cut if a[x] or aa[x]}
        sets={x:{v for v in paths if x in paths[v]} for x in cut}
        assert sum(map(len,sets.values()))==len(set().union(*sets.values()))
        eps=max([1-sum(a[x] for x in cut)]+[a[x] for x in cut])
        da=sum(abs(a[x]-aa[x]) for x in cut)
        dw=sum(abs(d[x]-dd[x]) for x in cut)
        for y in vertices:
            Y={x for x in paths if y in paths[x]}
            assert all(not Y&B or Y<=B or B<=Y for B in sets.values())
            assert abs(a[y]-aa[y])<=eps+2*da
            assert abs(d[y]-dd[y])<=eps+da+dw
            for z,B in sets.items():
                if B and z!=y and y in path(z):
                    W=path(z)[y][2]
                    val=sum(p[x]*paths[x][y][2] for x in B)
                    assert val==W*d[z]; fact+=1
            count+=1
    return sum(len(v) for v in paths.values()),count,fact

def merger_tests():
    N=24; paths={x:path(x) for x in range(1,N+1)}
    vertices=set().union(*(set(v) for v in paths.values()))-{1,2}
    nums=[{x:1+(x*s)%9 for x in paths} for s in (2,3,5)]
    cases=[(0,0),(1,3),(5,2),(8,8),(20,4),(40,40),
           (0,2,4),(3,3,3),(5,9,12),(20,3,8),(40,40,40)]
    tests=0; samples=0
    for K in cases:
        r=len(K); at=[]; prev=[]
        for i,k in enumerate(K):
            at.append(density(paths,nums[i],k)[0])
            prev.append(density(paths,nums[i],k-1)[0])
        direct=defaultdict(int)
        for xx in product(paths,repeat=r):
            commons=set.intersection(*(set(y for y,(p,_,_) in paths[x].items()
                                          if p<=k and y not in (1,2))
                                       for x,k in zip(xx,K)))
            if commons:
                y=min(commons,key=lambda y:paths[xx[0]][y][0])
                direct[y]+=prod(nums[i][x] for i,x in enumerate(xx))
            samples+=1
        for y in vertices:
            val=prod(at[i][y] for i in range(r))-sum(
                prod(prev[i][x] for i in range(r)) for x in pred(y))
            assert val==direct[y]>=0
            tests+=1
    return samples,tests

if __name__=='__main__':
    n,t,f=cut_tests()
    m,j=merger_tests()
    print("exact affine first-hit records:",n)
    print("uniform cut/laminar cells:",t,"weighted factor cells:",f)
    print("direct pair/triple tuples:",m,"local asynchronous merger cells:",j)
    print("all exact checks passed")
