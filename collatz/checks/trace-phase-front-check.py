#!/usr/bin/env python3
"""Exact finite controls for 175v. No test assumes the existence of escape."""
from fractions import Fraction as Q
from math import comb
from runpy import run_path
from pathlib import Path
_dep=run_path(str(Path(__file__).with_name("trace-leakage-check.py")))
interval_period,G=_dep["interval_period"],_dep["G"]

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def first(x,N):
    """For this finite sample only: stop at the target or actual repeat."""
    p=x;seen=set();k=s=0
    while p!=N:
        if p in seen:
            return None
        seen.add(p);k+=p&1;s+=1;p=T(p)
    # weight divided by original x (telescoped affine multiplier).
    return k,Q(3**k,N*(1<<s))

def first_hit_control():
    cases=root_returns=0
    for N in (1,2,4,3,5,7,10,16,17,27,54,97):
        for x in range(1,8193):
            y=T(x);a=first(x,N);b=first(y,N)
            if x==N:
                assert a==(0,Q(1,N))
                if b is not None:
                    # Root removal is a return only, and the spurious
                    # contribution is beta/N (label full odd-cycle length).
                    r=b[0]+(x&1)
                    beta=(Q(3,2) if x&1 else Q(1,2))*b[1]*N
                    assert r>=1 and 0<beta<1
                    root_returns+=1
                continue
            assert (a is None)==(b is None)
            if a is not None:
                assert a[0]==b[0]+(x&1)
                assert a[1]==b[1]*(Q(3,2) if x&1 else Q(1,2))
            cases+=1
        for y in range(1,4097):
            if y%3==2:
                x=(2*y-1)//3
                assert x>0 and x&1 and T(x)==y
    print('first-hit edge/weight identities',cases,'root cycle corrections',root_returns)

def ceil_log2_ratio(a,b):
    l=a.bit_length()-b.bit_length()
    def ge(j):
        return b*(1<<j)>=a if j>=0 else b>=a*(1<<-j)
    while not ge(l):l+=1
    while ge(l-1):l-=1
    return l

def path(x,k):
    y=x;s=0;word=0
    for _ in range(k):
        z=3*y+1;a=(z&-z).bit_length()-1
        word|=1<<s;s+=a;y=z>>a
    return y,s,word

def cp(l,k,upper):
    if l<0:return Q(0)
    return Q(sum(comb(l,j) for j in range(l+1) if (j>=k if upper else j<=k)),1<<l)

def front_control():
    checks=low_mis=high_mis=loss_controls=0
    for k in range(1,9):
        p=3**k;four=4**k
        # Non-dyadic R/3^k included.
        for m in range(15):
            rows=[(x,*path(x,k)) for x in range((1<<m)|1,1<<(m+1),2)]
            ell=(m+2*k)//2
            if m>=2*k:
                for x,y,s,word in rows:
                    if s<ell:
                        w=Q(3**k*x,(1<<s)*y)
                        assert 0<=1-w<=Q(k,3*(1<<(m-ell)))
                        loss_controls+=1
                    else:
                        assert (word&((1<<ell)-1)).bit_count()<=k
            for R in (p,p+1,2*p,3*p+1,7*p):
                # log2 cutoff Y=log2(R*4^k/p).
                llo=ceil_log2_ratio((1<<(m+1))*p,R)
                lhi=ceil_log2_ratio((1<<m)*p,R)
                nlo=nhi=0
                for x,y,s,word in rows:
                    assert 0<=y*(1<<s)-p*x<=((p-(1<<k))*(1<<s))//(1<<k)
                    a=x*p<=R*four;b=y<=R
                    if a and not b:
                        assert 1<=s<=llo<=m+1
                        assert (word&((1<<llo)-1)).bit_count()>=k
                        nlo+=1
                    elif b and not a:
                        assert s>=lhi and 0<=lhi<=m
                        assert (word&((1<<lhi)-1)).bit_count()<=k
                        nhi+=1
                    checks+=1
                if nlo: assert Q(nlo,1<<m)<=2*cp(llo,k,True)
                if nhi: assert Q(nhi,1<<m)<=cp(lhi,k,False)
                low_mis+=nlo;high_mis+=nhi
    print('affine head comparisons',checks,'lower/upper mismatches',low_mis,high_mis)
    print('high-source short-clock loss controls',loss_controls)

def trace_table():
    lo=hi=[G];last1lo=last1hi=G
    # 1 is periodic with beta=3/4, every other selected target is verified
    # nonperiodic (their explicitly finite orbits enter the 1 cycle).
    for N in (3,5,7,17,27,97):
        assert N!=1 and first(N,1) is not None
    qs=(1,3,5,7,17,27,97)
    scale=10**9
    def floor(a):return a.numerator*scale//a.denominator
    def ceil(a):return -((-a.numerator*scale)//a.denominator)
    for k in range(11):
        if k:
            lo,hi=interval_period(lo,hi,k)
        q=len(lo);s=[]
        for N in qs:
            a,b=Q(lo[N%q],G*N),Q(hi[N%q],G*N)
            if N==1 and k:
                # a_k(1)=rho_k(1)-(3/4)rho_(k-1)(1).
                a,b=max(Q(0),a-Q(3*last1hi,4*G)),b-Q(3*last1lo,4*G)
            assert a<=b
            s.append(f'{floor(a)}:{ceil(b)}')
        print('depth',k,'a_k(N)/N intervals x1e9',' '.join(s))
        last1lo,last1hi=lo[1%q],hi[1%q]
    print('target order:',*qs)

if __name__=='__main__':
    first_hit_control()
    front_control()
    trace_table()
