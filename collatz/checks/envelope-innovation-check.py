#!/usr/bin/env python3
"""Exact finite synthetic innovation tower, not a computation of the unknown trace envelope."""
from fractions import Fraction as F

GRID=1<<56

def mean(f): return sum(f,F(0))/len(f)
def lift(f): return f*3
def add(f,h): return [x+y for x,y in zip(f,h)]
def sub(f,h): return [x-y for x,y in zip(f,h)]

def transfer(f):
    q=3*len(f); L=2*len(f)
    result=[F(0)]*q
    # Group the infinite geometric series by the exact doubling period.
    for n in range(1,q):
        if n%3==0: continue
        z=n; v=F(0)
        for a in range(1,L+1):
            z=2*z%q
            if z%3==1: v+=F(3,1<<a)*f[(z-1)//3]
        result[n]=v/(1-F(1,1<<L))
    assert mean(result)==mean(f)
    # Independent local cyclic equation; it determines a unique periodic solution.
    for n in range(q):
        z=2*n%q
        assert 2*result[n]==result[z]+(3*f[(z-1)//3] if z%3==1 else 0)
    return result

def bounds(x):
    y=x*GRID
    return y.numerator//y.denominator,-(-y.numerator//y.denominator)

def log_bounds(x):
    t=(F(x)-1)/(F(x)+1); J=80
    l=2*sum((t**(2*j+1)/F(2*j+1) for j in range(J)),F(0))
    return l,l+2*t**(2*J+1)/((2*J+1)*(1-t*t))

def finite_part(f,k,J=1024):
    # Enclose Gamma(f)-mean(f)*EulerGamma/2 using exact outward rounding.
    q=len(f); p=2*q; assert q==3**k
    beta=mean(f); al=ah=cl=ch=0
    box=[bounds(x) for x in f]
    for r in range(1,p,2):
        vl,vh=box[r%q]
        al+=vl//r;ah+=-(-vh//r)
        tl=th=0
        for j in range(1,J+1):
            d=j*(p*j+r)
            tl+=GRID*r//d;th+=-(-GRID*r//d)
        th+=-(-GRID//J) # C truncation error lies in [-1/J,0].
        cl-= -(-vh*th//GRID);ch-=vl*tl//GRID
    l2,h2=log_bounds(2);l3,h3=log_bounds(3)
    return F(al,GRID)+F(cl,GRID*p)-beta*(h2+k*h3)/2, F(ah,GRID)+F(ch,GRID*p)-beta*(l2+k*l3)/2

def leakage(f,cut=32768):
    q=len(f); box=[bounds(x) for x in f]
    lo=hi=0
    for n in range(1,cut,2):
        a,b=box[n%q];d=n*(3*n+1)
        lo+=a//d;hi+=-(-b//d)
    # Sum over all integer n>=cut bounds the omitted odd tail.
    return F(lo,GRID),F(hi,GRID)+max(f)/(3*(cut-1))

def plus(x,y): return x[0]+y[0],x[1]+y[1]
def minus(x,y): return x[0]-y[1],x[1]-y[0]
def overlap(x,y): return max(x[0],y[0])<=min(x[1],y[1])

def main():
    # Finite synthetic increasing nonnegative sequence, designed to obey f_{j+1}>=Sf_j.
    # There is no claim that its means have a limit one or that it is the arithmetic envelope.
    f=[F(0)]; pieces=[]; trans_rows=0; gl,gh=log_bounds(F(4,3))
    for j in range(5):
        sf=transfer(f); trans_rows+=len(sf)
        q=len(sf); g=[max(a,b)+(F(1,2**(j+1)) if n==1 else 0)
                       for n,(a,b) in enumerate(zip(lift(f),sf))]
        b=sub(g,sf); assert all(x>=0 for x in b)
        assert mean(b)==mean(g)-mean(f)
        pieces=[transfer(piece) for piece in pieces]+[b]
        assert all(sum((pc[n] for pc in pieces),F(0))==g[n] for n in range(q))
        assert sum((mean(pc) for pc in pieces),F(0))==mean(g)
        lhs=minus(finite_part(g,j+1),finite_part(f,j))
        loss=leakage(f)
        rhs=plus((mean(f)*gl/2-loss[1],mean(f)*gh/2-loss[0]),finite_part(b,j+1))
        assert overlap(lhs,rhs)
        # Transfer-only check for arbitrary non-unit mass seed.
        inc=minus(finite_part(sf,j+1),finite_part(f,j))
        assert overlap(inc,(mean(f)*gl/2-loss[1],mean(f)*gh/2-loss[0]))
        # Real-period head splits exactly, even at arbitrary cutoffs.
        for R in [1,2*q//3,2*q,4*q+1]:
            H=lambda p:sum((p[n%q]/n for n in range(1,R+1,2)),F(0))
            assert sum((H(pc) for pc in pieces),F(0))==H(g)
        print('stage',j+1,'q',q,'nonnegative innovations, exact means and tower, two interval identities, four head cutoffs: pass')
        f=g
    print('transfer recurrence rows (main sequence)',trans_rows)
    print('5 synthetic stages, 10 interval identities, 20 exact head decompositions')
if __name__=='__main__': main()
