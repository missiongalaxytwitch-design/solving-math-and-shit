#!/usr/bin/env python3
"""Exact dyadic lower bounds on counted-pair capacity; stop on a finite frontier."""
from collections import defaultdict
from fractions import Fraction as Q
import argparse

def kids(d,I):
    q=3**d
    if I%2==0:
        a,b=(d,I//2),(d,(3*I+1-q)//2)
    elif d:
        a,b=(d+1,(3*I+1)//2),(d-1,(I-3**(d-1))//2)
    else:
        a,b=(1,(3*I+1)//2),(1,(1-3*I)//2)
    return tuple((d,abs(I) if d==0 else I) for d,I in (a,b))

def lower(h,M,n):
    powers=[3**i for i in range(h+1)]
    live={(0,1):1}
    launches=exith=exitR=absorbed=exitgap=0
    for t in range(n):
        nxt=defaultdict(int); launches*=2;exith*=2;exitR*=2;absorbed*=2;exitgap*=2
        for (d,I),w in live.items():
            if d==0 and I%2: launches+=2*w
            for a,b in kids(d,I):
                if (a,b)==(0,0):absorbed+=w
                elif a>=h:exith+=w;exitgap+=a*w
                elif abs(b)>M*(1+powers[a]):exitR+=w;exitgap+=a*w
                else:nxt[a,b]+=w
        live=nxt
        assert absorbed+exith+exitR+sum(live.values())==1<<(t+1)
        assert launches==exitgap+sum(d*w for (d,I),w in live.items())
    # Gap at all first stops plus unfinished states equals launch count.
    den=1<<n
    return len(live),Q(launches,den),Q(exith,den),Q(exitR,den),Q(sum(live.values()),den)

def steering(h):
    # Explicit word length, independent of the common affine coefficient.
    assert h>0
    n=0
    while h:
        if h%2==0: h//=2;n+=1
        else:
            a=3*h+1;k=(a&-a).bit_length()-1
            h=(a//2**k-1)//2;n+=k+1
    return n

def constants():
    s=Q(49,50)
    S0=s/(1-s);S1=s/(1-s)**2;S2=s*(1+s)/(1-s)**3
    a=1+2*(S1+3*S0);b=2*(2*S2+7*S1+3*S0)
    assert (a,b)==(5195,1004794)
    K=2*100*a;M=K*K
    assert 2*M<2**41 # exact
    assert Q(7,8)**6<Q(1,2)
    assert Q(97,100)**24<Q(1,2)
    # sqrt(3)/2 < 7/8; kappa < 97/100 via rational square bounds
    assert Q(3,4)<Q(49,64)
    assert Q(7072,10000)**2>Q(1,2)
    assert Q(12248,10000)**2>Q(3,2)
    assert (Q(7072,10000)+Q(12248,10000))/2<Q(97,100)
    m=300
    assert 6*41+44<m
    assert Q(2*(m*2**m),1)+Q(2*100*b,K)+Q(196,K)+1<2**310
    print('weighted occupation constants',a,b,'compact threshold sqrt(M)',K,'steering bits',m)
    print('coarse global first moment certificate: 2^310*(1+sqrt(R))')
    maxlen=max(steering(h) for h in range(1,100001))
    print('steering replay h=1..100000 max bits',maxlen)

def literal(h,M,n):
    # Separate actual affine-coefficient replay with no transition formula.
    out=[0,0,0,0]; den=1<<n
    for word in range(den):
        p=q=0; b=0;c=1; J=0
        for t in range(n):
            bit=(word>>t)&1
            x=3**p*bit+b;y=3**q*bit+c
            u=x%2;v=y%2
            J+=int(p==q and u!=v)
            b=(3**u*x+u)//2;c=(3**v*y+v)//2;p+=u;q+=v
            d=abs(q-p);I=c-3**d*b if q>=p else b-3**d*c
            if d==0 and I==0:break
            if d>=h:out[1]+=1;break
            if abs(I)>M*(1+3**d):out[2]+=1;break
        else:out[3]+=1
        out[0]+=J
    return tuple(Q(v,den) for v in out)

def controls():
    for h,M in ((2,1),(4,2),(5,8)):
        assert lower(h,M,12)[1:]==literal(h,M,12)
    cells=0
    for h in range(2,40):
        for k in range(1,h):
            # Killed Green function from j, zero at both endpoints.
            def g(j):return Q(2*min(j,k)*(h-max(j,k)),h)
            assert g(0)==g(h)==0
            for j in range(1,h):
                assert g(j)-(g(j-1)+g(j+1))/2==int(j==k);cells+=1
    print('literal affine replay 12288 words; killed Green cells',cells)
    # Check arithmetic in the displayed adjacent lower bound (full run below).
    assert Q(694467810545467386877810519894042779720397709165179624001327,200867255532373784442745261542645325315275374222849104412672)>Q(3457,1000)

if __name__=='__main__':
    constants();controls()
    ap=argparse.ArgumentParser();ap.add_argument('--h',type=int);ap.add_argument('--M',type=int,default=8);ap.add_argument('--n',type=int,default=120)
    a=ap.parse_args()
    if a.h:
        v=lower(a.h,a.M,a.n)
        print('h M n states',a.h,a.M,a.n,v[0])
        print('exact fractions launch lower, gap exit, offset exit, alive',*map(str,v[1:]))
        print('decimal (display only)',*[float(x) for x in v[1:]])
