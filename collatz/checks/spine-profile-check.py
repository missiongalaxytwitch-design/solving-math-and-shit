#!/usr/bin/env python3
"""Finite interval parity/soft-energy checks and exact synthetic profile integration."""
from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
from functools import lru_cache
dep=run_path(str(Path(__file__).with_name('trace-leakage-check.py')))
G,step,exact=dep['G'],dep['interval_period'],dep['period_exact']

def divup(n,d):return -(-n//d)
def show(lo,hi,den):
    scale=10**6
    return lo*scale//den,divup(hi*scale,den)

def finite_heads():
    rows=[([G],[G])]
    for K in range(1,11):
        rows.append(step(*rows[-1],K));R=4*3**K
        dlo=dhi=0
        for lo,hi in rows[1:]:
            q=len(lo)
            for n in range(1,R+1):
                v,w=lo[n%q],hi[n%q]
                if n%2:dlo+=v//n;dhi+=divup(w,n)
                else:dlo-=divup(w,n);dhi-=v//n
        lo,hi=rows[-1];q=len(lo);elo=ehi=0
        for n in range(1,R+1,2):
            v,w=lo[n%q],hi[n%q]
            elo+=v*v//(n*(G*n+v))
            ehi+=divup(w*w,n*(G*n+w))
        assert dlo<=dhi and 0<=elo<=ehi
        print('K',K,'R',R,'parity aggregate/K^2 x1e6',*show(dlo,dhi,G*K*K),
            'soft energy/K x1e6',*show(elo,ehi,G*K))

# Independently integrate the finite-depth cutoff identity from real step functions.
@lru_cache(None)
def ln_bounds(z):
    assert z>=1
    if z==1:return F(0),F(0)
    m=0
    while z>2:z/=2;m+=1
    t=(z-1)/(z+1);J=28
    low=2*sum((t**(2*j+1)/F(2*j+1) for j in range(J)),F(0))
    high=low+2*t**(2*J+1)/((2*J+1)*(1-t*t))
    if m:
        a,b=ln_bounds(F(2));low+=m*a;high+=m*b
    # Return grid intervals to avoid enormous common denominators in later sums.
    return F((low*G).numerator//(low*G).denominator,G),F(divup((high*G).numerator,(high*G).denominator),G)

def plus(x,y):return x[0]+y[0],x[1]+y[1]
def minus(x,y):return x[0]-y[1],x[1]-y[0]
def integral(f,R,kind):
    lo=hi=F(0);q=len(f)
    for n in range(1,int(2*R)+1):
        h=f[n%q]/n
        if kind=='odd' or kind=='even':
            if n%2!=(kind=='odd'):continue
            threshold=F(n)
        else:
            if not n%2:continue
            threshold=F(3*n,2) if kind=='shift' else F(3*n+1,2)
            if kind=='loss':h/=3*n+1
        if threshold>R:continue
        a,b=ln_bounds(R/threshold);lo+=h*a;hi+=h*b
    return lo,hi

def integrated():
    f=[F(1)];cnt=0
    for k in range(1,5):
        g=exact(f,k)
        for R in [F(3**k),F(4*3**k),F(5*3**k,2)]:
            lhs=minus(minus(integral(g,2*R,'even'),integral(g,R,'even')),
                      minus(integral(f,R,'odd'),integral(f,2*R/3,'odd')))
            rhs=plus(minus(integral(g,R,'odd'),integral(f,R,'odd')),integral(f,R,'loss'))
            rhs=plus(rhs,minus(integral(f,R,'shift'),integral(f,R,'affine')))
            assert max(lhs[0],rhs[0])<=min(lhs[1],rhs[1])
            cnt+=1
        f=g
    print('rigorous integrated cutoff identities',cnt)

def synthetic():
    cases=0
    for K in range(1,39):
        for C in [F(1,7),F(3,4),F(2)]:
            for j in range(3):
                v=[F((i*i+11*j*i+3*j)% (3*K+1),K+1) for i in range(K)]
                knots=sorted({F(0),C,*[z for z in v if z<C]})
                left=sum((sum(z<=a for z in v)*(b-a) for a,b in zip(knots,knots[1:])),F(0))
                right=sum((max(F(0),C-z) for z in v),F(0))
                assert left==right;cases+=1
    print('exact synthetic step-profile area identities',cases)

if __name__=='__main__':
    finite_heads();integrated();synthetic()
