#!/usr/bin/env python3
"""Independent literal-block verifier for low discrepancy reachability."""
import sys
from collections import deque

def allowed(p):
    d,c=p
    if d==0:return c==0
    return 0<c<=5*(2**d-1) and c%2==1 and (d!=1 or c==1)

def inverse(x,e):
    v=2**e*x-1
    if v%3:return None
    y=v//3
    return y if y>0 and y%2 else None

def trial(p,W,B):
    d,c=p
    # 5 has legal exponent 1; 13 has legal inverse block (2,1).
    x=5 if W==(1,) else 13
    y=2**d*x+c
    for a,b in zip(W,B):
        x=inverse(x,a);assert x is not None
        y=inverse(y,b)
        if y is None:return None
        d+=b-a
        if d<0:return None
    off=y-2**d*x
    return (d,off) if allowed((d,off)) else None

def closure(D,seeds):
    vis=set(seeds);q=deque(seeds)
    while q:
        u=q.popleft();d,c=u
        for W in ((1,),(2,1)):
            maxsum=D-d+sum(W)
            if len(W)==1:Bvec=((x,) for x in range(1,maxsum+1))
            else:Bvec=((x,y) for x in range(1,maxsum) for y in range(1,maxsum-x+1))
            for B in Bvec:
                v=trial(u,W,B)
                if v is not None and v not in vis:
                    assert v[0]<=D
                    vis.add(v);q.append(v)
    return vis

def allsets(D):
    low=closure(D,[(0,0)])
    incoming=set()
    for c in range(1,5*(2**(D+1)-1)+1,2):
        u=(D+1,c)
        if allowed(u):
            v=trial(u,(2,1),(1,1))
            if v is not None:
                assert v[0]==D;incoming.add(v)
    high=closure(D,[(0,0),*incoming])
    return low,high,incoming

if __name__=='__main__':
    D=int(sys.argv[1]);L,U,I=allsets(D)
    for label,S in (('L',L),('U',U),('I',I)):
        for d,c in sorted(S):print(label,d,c)
    print('literal closure D',D,'lower',len(L),'upper',len(U),'incoming',len(I),file=sys.stderr)
