#!/usr/bin/env python3
"""Finite exact checks of the growing-width TV argument and prefix transport."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from random import Random
from functools import lru_cache

def T(x):return x//2 if x%2==0 else (3*x+1)//2

def tv(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2
def conv(a,b):
    q=len(a)
    return [sum(a[j]*b[(i-j)%q] for j in range(q)) for i in range(q)]
def convolution():
    rng=Random(17616);checks=0
    for q in (3,9,27,81):
        u=[F(1,q)]*q
        for _ in range(15):
            def dist():
                w=[rng.randrange(0,20) for i in range(q)]
                return [F(x,sum(w)) for x in w]
            a,b,c=dist(),dist(),dist()
            z=conv(a,b)
            assert tv(z,u)<=2*tv(a,u)*tv(b,u)
            assert tv(conv(z,c),u)<=tv(z,u)
            # Exact identity: convolve centered signed vectors.
            assert [x-y for x,y in zip(z,u)]==conv([x-y for x,y in zip(a,u)],[x-y for x,y in zip(b,u)])
            checks+=1
    print('rational centered convolution and TV contraction cells',checks)

def census(d,b):
    q=3**b;rows=defaultdict(Counter);Krows=defaultdict(Counter)
    for x in range(1<<d,2<<d):
        y=x;k=0
        for _ in range(d):k+=y%2;y=T(y)
        rows[y,k][x%q]+=1
        Krows[k][y%3**k]+=1
    num=0; support=0
    for c in rows.values():
        n=sum(c.values())
        num+=sum(abs(q*a-n) for a in c.values())+(q-len(c))*n
        support+=(q-min(q,n))*n
    den=2*q*(1<<d)
    assert F(num,den)>=F(support,q*(1<<d))
    return F(num,den)

@lru_cache(None)
def head(x):
    start=x;i=0;best=x**8;target=x;date=0
    while (1<<i)<=start**8:
        s=(1<<i)*x**8
        if s<best:best=s;target=x;date=i
        x=T(x);i+=1
    return target,date

def prefix():
    checks=early=0
    for X,p,b in ((512,3,2),(1024,4,3),(2000,5,2)):
        q=3**b
        for r in range(1<<p):
            u0=(X-r+(1<<p)-1)//(1<<p);u1=(2*X-1-r)//(1<<p)
            c=r;j=0
            for _ in range(p):j+=c%2;c=T(c)
            a=3**j;left=a*u0+c;right=a*(u1+1)+c
            direct=Counter();mapped=Counter()
            # Separate count by CRT class of image y.
            for y in range(left,right):
                if (y-c)%a:continue
                u=(y-c)//a;s=((1<<p)*u+r)%q
                mapped[s,head(y)[0]]+=1
            for u in range(u0,u1+1):
                x=(1<<p)*u+r;y=x;k=0
                for _ in range(p):k+=y%2;y=T(y)
                assert (y,k)==(a*u+c,j)
                s=x%q
                assert (y-c-a*pow(1<<p,-1,q)*(s-r))%(a*q)==0
                w,t=head(x)
                if t>=p:assert w==head(y)[0]
                else:early+=1
                direct[s,head(y)[0]]+=1
                checks+=1
            assert direct==mapped
    print('exact prefix CRT and tilted-head transport cells',checks,'early head dates',early)

if __name__=='__main__':
    convolution()
    for d in (8,12,16):
        print('complete block physical output residue TV, d=',d, 'b=1..5:',*[str(census(d,b)) for b in range(1,6)])
    prefix()
    print('all exact finite checks passed')
