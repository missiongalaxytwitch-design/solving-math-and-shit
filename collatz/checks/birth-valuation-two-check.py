#!/usr/bin/env python3
"""Exact paths and finite controls for the all-depth one-birth obstruction."""
from itertools import combinations
from random import Random

def T(x):return x//2 if x%2==0 else (3*x+1)//2
def v2(x):return (abs(x)&-abs(x)).bit_length()-1
def trace(x,t):
    J=0
    for _ in range(t):
        J+=x%2;x=T(x)
    return x,J

def aff_step(x):
    a,b=x;assert a%2==0
    return (a//2,b//2) if b%2==0 else (3*a//2,(3*b+1)//2)
def aff_root(x):
    a,b=x
    while a%2==0:a,b=aff_step((a,b))
    return a,b

def paths():
    # Independently compute the terminal roots in n for v=6n+5.
    v=(6,5);w=(48,41);z=(32,27);target=(18,15)
    assert aff_step(z)==w
    assert aff_root((24,20))==aff_root((24,21))==aff_root(v)
    assert aff_root((128,108))==aff_root((128,109))==aff_root(z)
    assert aff_root((256,217))==aff_root(target)
    rng=Random(17614)
    vals=list(range(5,600005,6))+[6*rng.getrandbits(256)+5 for _ in range(1000)]
    for v in vals:
        z=(16*v+1)//3
        assert 3*z==16*v+1 and z%2==1
        assert v2(4*v)==v2(4*z)==2
        assert T(4*v+1)==4*T(v) and T(4*z+1)==4*T(z)
        assert T(z)==8*v+1
        assert trace(8*z+1,4)[0]==72*v+8
        assert (72*v+8)//16==T(3*v)
    print('exact symbolic endpoint roots and integer two-birth certificates',len(vals))

def classify(t,j,b,b1):
    assert b1==b+1
    def oddpos(x):
        out=[]
        for k in range(t):
            if x%2:out.append(k)
            x=T(x)
        assert x==8
        return tuple(out)
    r,s=oddpos(b),oddpos(b1)
    if j==1:
        assert (r,s)==((2,),(0,))
        kind='one odd'
    else:
        assert j==2
        if r==(0,4):
            assert s==(1,2) and t%6==3 and t>=9
            kind='odd parent'
        elif r==(1,3):
            assert s==(0,1) and t%6==2 and t>=8
            kind='valuation one'
        else:
            assert r[0]==2 and s==(0,r[1]) and r[1]>=3
            kind='valuation two'
    value,count=trace(3*b+2,t)
    assert (value,count)!=(23,j)
    if kind=='valuation one':
        assert (value,count)==(8,1)
    return kind

def inverse_census(limit=100):
    cnt={};words=0
    for t in range(limit+1):
        for j in range(3):
            values=set()
            for positions in combinations(range(t),j):
                C=sum(3**(j-1-k)*(1<<r) for k,r in enumerate(positions))
                q=(8<<t)-C;den=3**j
                if q<=0 or q%den:continue
                b=q//den
                if trace(b,t)!=(8,j):continue
                values.add(b);words+=1
            for b in values:
                if b+1 in values:
                    kind=classify(t,j,b,b+1)
                    cnt[kind]=cnt.get(kind,0)+1
    print('inverse parity words retained',words,'adjacent pairs classified',cnt)
    print('no single-birth bridge in tested prefix; analytic note handles arbitrary t')
if __name__=='__main__':
    paths();inverse_census()
