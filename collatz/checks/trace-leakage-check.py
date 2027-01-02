#!/usr/bin/env python3
"""Certified finite-depth Syracuse cylinder leakage and finite telescoping controls."""
from fractions import Fraction as Q
from math import gcd

G=1<<56

def period_exact(prev,k):
    q=3**k;L=2*(q//3)
    # Exact full geometric sum grouped by period for each unit root.
    out=[Q(0)]*q
    for y in range(1,q):
        if y%3==0:continue
        p=Q(0);z=y
        for a in range(1,L+1):
            z=2*z%q
            if z%3==1:p+=Q(3,1<<a)*prev[(z-1)//3]
        out[y]=p/(1-Q(1,1<<L))
    assert sum(out)==q
    return out

def interval_period(lo,hi,k):
    q=3**k;L=2*(q//3)
    cyc=[1]
    for _ in range(1,L):cyc.append(2*cyc[-1]%q)
    assert 2*cyc[-1]%q==1 and len(set(cyc))==L
    assert all(y%3 for y in cyc)
    low=[0]*q;high=[0]*q
    # Recurrence rho(y)=rho(2y)/2 + 3*rho_prev((2y-1)/3)/2 if 2y=1 mod3.
    # Backwards passes, with extra passes on short cycles. At the first pass the uncomputed next state
    # 1 uses [0,q]; at later passes all previous bounds are valid.
    high[1]=q*G
    for _ in range(max(2,(80+L-1)//L+1)):
        for y in reversed(cyc):
            z=2*y%q;j=(z-1)//3
            l=3*lo[j] if z%3==1 else 0
            h=3*hi[j] if z%3==1 else 0
            low[y]=(low[z]+l)//2
            high[y]=(high[z]+h+1)//2
    assert sum(low)<=q*G<=sum(high)
    assert all(a<=b for a,b in zip(low,high))
    # Direct invariant interval check round the complete cycle (bounds
    # may be non-fixed, but each is a lower/upper solution).
    for y in cyc:
        z=2*y%q;j=(z-1)//3
        l=3*lo[j] if z%3==1 else 0
        h=3*hi[j] if z%3==1 else 0
        assert 2*low[y]<=low[z]+l
        assert 2*high[y]>=high[z]+h
    return low,high

def leakage_bounds(lo,hi,min_cut):
    q=len(lo);J=max(1,(min_cut+2*q-1)//(2*q));cut=2*q*J
    a=b=0
    for N in range(1,cut,2):
        d=N*(3*N+1);i=N%q
        a+=lo[i]//d;b+=(hi[i]+d-1)//d
    tail=Q(J+1,12*q*J*J)
    return Q(a,G),Q(b,G)+tail,cut

def U(x):
    n=3*x+1;b=n&-n
    return n//b,b.bit_length()-1

def telescoping_controls():
    # Literal finite source set: affine weight equals 3^k 2^-A / endpoint.
    # For escaping finite prefixes we do not assert actual escape.
    case=0
    for x in range(1,2048,2):
        y=x;w=Q(1);s=0;loss=Q(0)
        for k in range(12):
            assert w/x==Q(3**k,(1<<s)*y)
            loss+=w/Q(3*y+1)
            w*=Q(3*y,3*y+1)
            y,a=U(y);s+=a
            assert 1-w==loss;case+=1
    print('exact finite source telescoping and affine checks',case)

def main():
    telescoping_controls()
    lo=hi=[G];ex=[Q(1)];slo=shi=Q(0);tables=[]
    for k in range(13):
        if k:
            lo,hi=interval_period(lo,hi,k)
            if k<=4:
                ex=period_exact(ex,k)
                assert all(Q(a,G)<=e<=Q(b,G) for a,e,b in zip(lo,ex,hi))
        a,b,cut=leakage_bounds(lo,hi,262144);slo+=a;shi+=b
        # decimal output only, enclosures certified by integer ceilings.
        scale=10**9
        floor=lambda r:r.numerator*scale//r.denominator
        ceil=lambda r:-(-r.numerator*scale//r.denominator)
        print('depth',k,'q',len(lo),'cut',cut,'L lower/upper (1e-9)',floor(a),ceil(b),
              'Cesaro lower/upper (1e-9)',floor(slo/(k+1)),ceil(shi/(k+1)),
              'max cylinder interval width/grid',max(y-x for x,y in zip(lo,hi)))
        tables.append((a,b))
    increases=sum(tables[k][0]>tables[k-1][1] for k in range(1,len(tables)))
    decreases=sum(tables[k][1]<tables[k-1][0] for k in range(1,len(tables)))
    print('certified step increases',increases,'decreases',decreases)

if __name__=='__main__':main()
