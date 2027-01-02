#!/usr/bin/env python3
"""Exact certificate for cone-preserving and shallow-rigid native blocks.
Finite literal inverse exploration; rational bounds close high-discrepancy tails.
"""
from fractions import Fraction as F
from itertools import product
import sys

def affine(W):
    S=C=0
    for a in W:C=3*C+(1<<S);S+=a
    return S,C

def native(W):
    S,C=affine(W);q=len(W)
    n=(-C*pow(3**q,-1,1<<S))%(1<<S)
    assert n>0 and n%2
    x=n
    for e in W:
        assert x%2
        num=3*x+1;assert num%2**e==0
        x=num//2**e
    assert x*(1<<S)==3**q*n+C
    R=[x]
    for a in W[::-1]:
        v=2**a*R[-1]-1;assert v%3==0 and v//3%2
        R.append(v//3)
    assert R[-1]==n
    return n,S,R

def pow2(d):return F(2**d) if d>=0 else F(1,2**(-d))
def cone(d,c):
    return (d==0 and c==0) or (d>=1 and c.denominator==1 and 1<=c<=5*(2**d-1) and c%2==1)

def cert(W,K=14):
    n,S,X=native(W);q=len(W);A=W[::-1]
    # Tail certificate: starting alpha interval and minimum discrepancy,
    # use recurrence after arbitrary subsequent exponents >=1.
    def tail(i,d,lo,hi):
        for a in A[i:]:
            d-=a-1
            lo=2**a*lo/3+(1-pow2(-d))/3
            hi=2**a*hi/3+F(1,3)
        return d>=1 and lo>=0 and hi<=5*(1-pow2(-d))
    D=1
    while not tail(0,D,F(0),F(5)):
        D+=1
        if D>40:return False,('high-input-tail',),0,0
    nodes=tails=0
    for d0 in range(D):
        for c0 in ([0] if d0==0 else range(1,5*(2**d0-1)+1,2)):
            # Actual positive representative for block entry, legality
            # independent of native target within the mod 3^q cylinder.
            y0=2**d0*X[0]+c0
            def walk(i,d,y,B):
                nonlocal nodes,tails
                nodes+=1
                if i==q:
                    c=F(y)-pow2(d)*n
                    if not cone(d,c) or (d0>0 and d==0):
                        return ('matched-failure',d0,c0,B,d,c)
                    return None
                if y%3==0:return None
                a=A[i];b=1 if y%3==2 else 2
                while True:
                    dp=d+b-a
                    if dp>=K:
                        # alpha = y/2^d - X_i; one-step tail interval.
                        alpha=F(y)/pow2(d)-X[i]
                        lo=2**a*alpha/3+(1-pow2(-dp))/3
                        hi=2**a*alpha/3+F(1,3)
                        if tail(i+1,dp,lo,hi):
                            tails+=1;return None
                        return ('uncertified-tail',d0,c0,B,b,dp,lo,hi)
                    num=2**b*y-1;assert num%3==0
                    yp=num//3;assert yp>0 and yp%2
                    fail=walk(i+1,dp,yp,B+(b,))
                    if fail:return fail
                    b+=2
            fail=walk(0,d0,y0,())
            if fail:return False,fail,nodes,tails
    return True,D,nodes,tails

def shallow(W):
    n,S,X=native(W);q=len(W);x=X[0]
    if q==1:return True,0,0,0
    def bound(d,G,i,y):
        # Cover every remaining depth in [i,q-1] by the weakest
        # positive inverse inequality and the smallest possible slope.
        rem=q-1-i
        return ((2**rem)*(y+1)>=(3**rem)*(n+1)
                and 2**(d+G+rem)*3>=2**S)
    D=0
    while not bound(D,0,0,2**D*x):D+=1
    nodes=tails=0
    for d0 in range(D):
        for c in ([0] if d0==0 else range(1,5*(2**d0-1)+1,2)):
            y0=2**d0*x+c
            def go(i,G,y,B):
                nonlocal nodes,tails
                nodes+=1
                if i>0:
                    if y<n or 2**(d0+G)*3**(q-i)<2**S:
                        return ('shallow-failure',d0,c,B,y,n,d0+G,q-i,S)
                    if i==q-1:return None
                if y%3==0:return None
                b=1 if y%3==2 else 2
                while True:
                    v=(2**b*y-1)//3;assert (2**b*y-1)%3==0
                    if bound(d0,G+b,i+1,v):
                        tails+=1;return None
                    fail=go(i+1,G+b,v,B+(b,))
                    if fail:return fail
                    b+=2
            fail=go(0,0,y0,())
            if fail:return False,fail,nodes,tails
    return True,D,nodes,tails

def safe(W):return W[0]==1 and all(e<=2 for e in W) and all(a+b<4 for a,b in zip(W,W[1:]))
def expand(W):
    S=0
    for j,a in enumerate(W,1):
        S+=a
        if 3**j<=2**S:return False
    return True
def words(N):
    for q in range(2,N+1):
        for p in product((1,2),repeat=q-2):
            pre=(1,)+p
            if not safe(pre):continue
            d=2 if pre[-1]==2 else 3
            W=pre+(d,)
            if expand(W):yield W
if __name__=='__main__':
    for W in words(int(sys.argv[1]) if len(sys.argv)>1 else 8):
        a=cert(W)
        if a[0]:
            b=shallow(W)
            print(''.join(map(str,W)),a,b,flush=True)
