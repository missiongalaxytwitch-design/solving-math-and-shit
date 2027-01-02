#!/usr/bin/env python3
"""Exact finite holding congruences, parity witnesses and modulo corrector."""
from fractions import Fraction as F
from collections import defaultdict

def T(x):return x//2 if x%2==0 else (3*x+1)//2

def val2(x):
    assert x!=0
    return (abs(x)&-abs(x)).bit_length()-1

def step(d,i):
    if i%2==0:return [(d,i//2),(d,(3*i+1-3**d)//2)]
    if d==0:return [(1,(3*i+1)//2),(1,(1-3*i)//2)]
    return [(d+1,(3*i+1)//2),(d-1,(i-3**(d-1))//2)]

def checks():
    # Equal parity words <=> linear congruence.  Include actual negative
    # offsets, choosing a positive lift for each source.
    cells=0; odd_launch=0
    for d in range(1,13):
        v=val2(3**d-1)
        for i in range(-36,37):
            for l in range(1,9):
                count=0
                for x in range(512,512+(1<<l)):
                    y=3**d*x+i; a,b=x,y
                    hold=True
                    for _ in range(l):
                        if a%2!=b%2:hold=False;break
                        a,b=T(a),T(b)
                    assert hold==(((3**d-1)*x+i)%(1<<l)==0)
                    count+=hold
                expected=(1<<min(v,l)) if i%(1<<min(v,l))==0 else 0
                assert count==expected;cells+=1
    for d in range(0,33,2):
        for i in range(-99,100,2):
            kids=step(d,i)
            assert all(j%2 for j,_ in kids)
            assert (kids[0][1]-kids[1][1])%2==1
            # Starting at odd gap, chance H>=l is zero for odd intercept
            # and 2^(-(l-1)) for even intercept; fair mixture is 2^(-l).
            for l in range(1,11):
                vs=sum((F(1,1<<(l-1)) if h%2==0 else F(0)) for j,h in kids)/2
                assert vs==F(1,1<<l);odd_launch+=1
    return cells,odd_launch

def nonuniform():
    cur={s:F(1,2) for s in step(4,3)}
    even=F(0);odd=F(0)
    for k in range(2):
        nxt=defaultdict(F)
        for (d,i),p in cur.items():
            if i%2:
                for e,o in step(d,i):
                    assert e in (2,4,6)
                    if o%2==0:even+=p/2
                    else:odd+=p/2
            else:
                for s in step(d,i):nxt[s]+=p/2
        cur=nxt
    assert even==F(3,4) and odd==0 and sum(cur.values())==F(1,4)
    return even,even+sum(cur.values())

def corrector():
    count=0
    for k in range(1,15):
        q=1<<k
        # q*u(r) = r*r - q*r, so all checks are integral.
        f=lambda r:(r%q)**2-q*(r%q)
        for r in range(q):
            assert 2*f(r)-f(r-1)-f(r+1)==2*(q*(r==0)-1)
            assert abs(f(r+1)-f(r))<=q
            count+=1
    return count

if __name__=='__main__':
    print("holding congruence rows, exact odd-wait mixture cells:",*checks())
    print("even-arrival nonuniform certificate probability interval:",*nonuniform())
    print("modulo Poisson corrector cells:",corrector())
    print("all exact checks passed")
