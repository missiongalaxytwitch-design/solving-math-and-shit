#!/usr/bin/env python3
"""Finite exact algebra checks for fixed ternary blocks and signed birth regrouping."""
from fractions import Fraction as F
from random import Random
from collections import defaultdict

def T(x):return x//2 if x%2==0 else (3*x+1)//2

def num(bits):
    p=0;k=0
    for i,b in enumerate(bits):
        if b:p=3*p+(1<<i);k+=1
    return p,k

def blocks():
    rng=Random(17615);checks=0;prediction=0
    for _ in range(3000):
        words=[[rng.randrange(2) for _ in range(rng.randrange(0,24))] for _ in range(4)]
        n=sum(map(len,words));P,K=num(sum(words,[]))
        for b in (1,2,3,5):
            q=3**b;mod=3**K*q
            U=P*pow(2**n,-1,mod)%mod
            lower=0;upper=0;prefix=0
            for h,w in enumerate(words):
                p,k=num(w);ell=sum(map(len,words[h+1:]))
                r=prefix+k;m=3**r
                local=p*pow(2**len(w),-1,m*q)%(m*q)
                unit=pow(2**ell,-1,mod)
                lower=(lower+3**(K-r)*unit*(local%m))%mod
                upper=(upper+unit*(local//m))%q
                prefix=r
            assert U==(lower+3**K*upper)%mod
            assert U//3**K==(lower//3**K+upper)%q
            checks+=1
    # Direct source residue recovery, given true output, via only next b digits.
    for x in range(1,10001):
        n=13;bits=[];y=x
        for _ in range(n):bits.append(y%2);y=T(y)
        P,K=num(bits)
        for q in (9,27):
            m=3**K;U=P*pow(2**n,-1,m*q)%(m*q)
            assert (y-U)%m==0
            assert ((y-U)//m*2**n)%q==x%q
            prediction+=1
    print('exact retained digit block decompositions',checks,'source residue recovery cells',prediction)

def harmonic():
    rng=Random(14);checks=0
    for mode in range(20):
        v={1:rng.randrange(2)}
        for y in range(2,10001):
            v[y]=v[y//2] if y%2==0 else rng.randrange(2)
        def g(x):return v[x]
        def mask(y):return 9*(y%9==2)-1
        for X in (1,3,7,15,63,127,200):
            U=9*X+2
            L=sum(F(g(9*x+2)-g(x),x) for x in range(1,X+1,2))
            residue=sum(F(mask(y)*g(y),y) for y in range(1,U+1,2))
            window=sum(F(g(y),y) for y in range(X+1,U+1) if y%2)
            correction=sum(F(18*g(y),y*(y-2)) for y in range(3,U+1,2) if y%9==2)
            assert L==residue+window+correction
            odd=residue
            full=sum(F(mask(y)*g(y),y) for y in range(1,U+1))
            even=sum(F(mask(2*y)*g(y),2*y) for y in range(1,U//2+1))
            assert odd==full-even
            checks+=1
    print('exact signed harmonic, odd-mask and clipping cells',checks)

def minima(H):
    m={}
    for x in range(1,H+1):
        if x in m:continue
        seen={};path=[];y=x
        while y<=H and y not in m and y not in seen:
            seen[y]=len(path);path.append(y);y=T(y)
        if y in seen:
            k=seen[y];c=min(path[k:])
            for v in path[k:]:m[v]=c
            path=path[:k]
        else:c=m.get(y,y)
        for v in reversed(path):
            c=min(c,v);m[v]=c
    return m

def thresholds():
    H=40000;X=H//16;m=minima(H);cells=nonzero=early=0
    for Y in (1,2,5,11,31,127,257,509,1000,2000,4000):
        def g(x):return int(m[x]>=Y)
        for x in range(1,X+1,2):
            a,c=g(4*x),g(4*x+1);mid=g(8*x+1)
            beta=int(a==c==0 and mid==1)-int(a==c==1 and mid==0)
            delta=g(9*x+2)-g(x)
            if x>=Y: assert beta==delta
            else:
                assert abs(beta-delta)<=g(9*x+2)
                if beta!=delta:early+=1
            if beta:nonzero+=1
            cells+=1
    print('finite stopped-minimum threshold cells',cells,'nonzero signed births',nonzero,'early corrections',early)

if __name__=='__main__':
    blocks();harmonic();thresholds()
    print('all exact finite checks passed')
