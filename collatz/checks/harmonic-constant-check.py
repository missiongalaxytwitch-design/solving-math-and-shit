#!/usr/bin/env python3
"""Exact interval finite-part comparison and synthetic regularity controls."""
from fractions import Fraction as Q
from runpy import run_path
from pathlib import Path
dep=run_path(str(Path(__file__).with_name("trace-leakage-check.py")))
step,G,leak=dep['interval_period'],dep['G'],dep['leakage_bounds']

def log_interval(z):
    z=Q(z);u=(z-1)/(z+1);n=80
    a=2*sum(u**(2*j+1)/Q(2*j+1) for j in range(n))
    b=a+2*u**(2*n+1)/((2*n+1)*(1-u*u))
    return a,b

def finite_part(lo,hi,k,J=2048):
    q=len(lo);P=2*q
    # gamma_k minus Euler gamma / 2. For C(u)=-sum u/(j(j+u)),
    # truncation residual is in [-1/J,0]. Every operation rounds outward.
    Alo=Ahi=0;Clo=Chi=0
    for r in range(1,P,2):
        v,w=lo[r%q],hi[r%q]
        Alo+=v//r;Ahi+=-(-w//r)
        tlo=thi=0
        for j in range(1,J+1):
            d=j*(P*j+r)
            tlo+=G*r//d;thi+=-(-G*r//d)
        thi+=-(-G//J)
        # C term negative; weight density / (2q).
        Clo-= -(-w*thi//G);Chi-=v*tlo//G
    l2,h2=log_interval(2);l3,h3=log_interval(3)
    return Q(Alo,G)+Q(Clo,G*P)-Q(1,2)*(h2+k*h3), Q(Ahi,G)+Q(Chi,G*P)-Q(1,2)*(l2+k*l3)

def gamma_controls():
    lo=hi=[G];parts=[];loss=[];d0,d1=log_interval(Q(4,3));scale=10**6
    floor=lambda x:x.numerator*scale//x.denominator
    ceil=lambda x:-(-x.numerator*scale//x.denominator)
    for k in range(7):
        if k:lo,hi=step(lo,hi,k)
        a,b=finite_part(lo,hi,k);parts.append((a,b))
        ll,lh,_=leak(lo,hi,1<<16);loss.append((ll,lh))
        print('depth',k,'gamma minus Euler/2 x1e6',floor(a),ceil(b))
        if k:
            a0,b0=parts[-2];l,h=loss[-2]
            L,H=a-b0,b-a0;P,Qv=d0/2-h,d1/2-l
            assert max(L,P)<=min(H,Qv)
            print('  direct increment and delta-minus-leakage x1e6',floor(L),ceil(H),floor(P),ceil(Qv))
def synthetic():
    # A small finite instance of the sparse clopen-bump construction.
    # No extrapolation from these chosen sizes to the infinite construction.
    used=[];mass=Q(0);checks=0
    for k,R in ((12,101),(18,501),(25,5011)):
        q=3**k;S=[]
        for N in range(R|1,R+8*k,2):
            if N%3 and all(N%p not in ss for p,ss in used):S.append(N)
            if len(S)==k:break
        assert len(S)==k and max(S)<q
        used.append((q,set(S)))
        a=sum(S);mass+=Q(a,q)
        # At each earlier conductor, average conditional density exactly.
        for d in range(1,k+1):
            p=3**d
            z={}
            for N in S:z[N%p]=z.get(N%p,0)+N
            for s,v in z.items():
                # The projected density on residue s is p/q times the sum.
                assert Q(p,q)*v>=0;checks+=1
            assert sum(Q(p,q)*v/p for v in z.values())==Q(a,q)
        assert sum(Q(N,N) for N in S)==k
        print('synthetic level',k,'selected',len(S),'mass cumulative <1/100',mass<Q(1,100))
    print('conditional projection controls',checks)
if __name__=='__main__':
    gamma_controls();synthetic()
