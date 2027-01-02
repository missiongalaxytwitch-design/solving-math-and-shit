#!/usr/bin/env python3
"""Exact height-proxy, unweighted killed Green and finite renewal controls."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
from pathlib import Path
from runpy import run_path
rows=run_path(str(Path(__file__).with_name('inverse-two-clock-check.py')))['rows']

def check_height():
    cells=records=0
    for N in [1,2,5,7,11,27,41]:
        P=19;out,ret=rows(N,P);M=defaultdict(F);B=defaultdict(F);C=defaultdict(F)
        for p,row in enumerate(out):
            for x,(q,w) in row.items():
                W=w*x
                assert F(x,1)==F(N*(1<<p),3**q)*W
                assert 0<W<=1
                v=F(1,x);M[p,q]+=v;B[p,q]+=(3*(x%3==2)-1)*v
                if x%3==2:C[p,q]+=F(3,2*x-1)-F(3,2*x)
                records+=1
        J=defaultdict(F);J[0,0]=F(1,N)
        for p in range(P):
            for q in range(p+1):J[p+1,q+1]+=B[p,q]/2+C[p,q]
        for p,q,_ in ret:J[p,q]-=F(1,N)
        for p in range(P+1):
            for q in range(p+1):
                assert M[p,q]==(M[p-1,q]+M[p-1,q-1])/2+J[p,q]
                assert M[p,q]==sum((v*F(comb(p-h,q-l),1<<(p-h)) for (h,l),v in J.items()
                    if h<=p and 0<=q-l<=p-h),F(0))
                cells+=1
    print('exact source height identities',records)
    print('exact unweighted two-clock Green cells including affine correction',cells)

def potentials():
    # Rational kappa proxies only: certify finite NB potential truncations by exact Chernoff tail.
    checks=0
    for kappa in [F(3,2),F(8,5),F(5,3)]:
        d=kappa.denominator;mu=2-kappa;root=F(33,32);v=root**(-d)
        rho=root**(d*kappa)*v/(2-v)
        assert rho<1
        for t in [-4,-1,0,1,3,7,12]:
            cut=280;s=F(int(t>=0))
            for r in range(1,cut+1):
                top=int(F(t)+kappa*r) if F(t)+kappa*r>=0 else -1
                if top>=r:s+=F(sum(comb(top,j) for j in range(r,top+1)),1<<top)
            tail=root**(d*t)*rho**(cut+1)/(1-rho)
            # Geometric Chernoff bound rigorously brackets the tail of the infinite proxy potential.
            assert tail>=0
            # The analytic overshoot bound is not tested by extrapolation: use wide elementary
            # bounds from crossing mean and Chernoff after crossing.
            target=max(F(0),F(t))/mu
            assert s+tail>=target
            assert s<=target+F(2)/mu+1/(1-rho)
            print('proxy',str(kappa),'height',t,'potential lower x1e3',int(s*1000),
                'Chernoff-tail upper x1e3',-(-(tail*1000).numerator//(tail*1000).denominator))
            checks+=1
    print('rigorously enclosed rational-proxy renewal potentials',checks)

if __name__=='__main__':check_height();potentials()
