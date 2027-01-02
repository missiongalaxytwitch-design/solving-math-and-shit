#!/usr/bin/env python3
"""Build an integer Lyapunov certificate for record survival and weighted births.
NumPy is only used for the finite candidate construction. The verifier uses
Fraction, integer square roots, and Python integer sums; no floating arithmetic.
"""
from fractions import Fraction as Q
from math import isqrt
import hashlib
import sys
import numpy as np

D=64; H=128; K=D*H; SCALE=10**6
L=3; MOD=9; RES=(1,2,4,5,7,8); RID={r:i for i,r in enumerate(RES)}
RATE=Q(953,1000); MIN=9*SCALE//10
A=(4*(3*H+1)).bit_length()-1; DEN=1<<A
PRESS=((Q(257,500),Q(997,1000),Q(9903,10000)),(Q(103,200),Q(9997,10000),Q(9933,10000)))

def tables():
    t=[[Q(0)]]
    for n in range(1,L+1):
        t.append([max([Q(0)]+[(3*t[-1][((2**a*y-1)//3)%3**(n-1)]+1)/2**a
                         for a in range(1,n+3) if (2**a*y-1)%3==0])
                  for y in range(3**n)])
    return t

def sqrt_ceil(q):
    """Smallest integer at least sqrt(q), including exact square cases."""
    n,d=q.numerator,q.denominator
    z=isqrt(n//d)
    return z if z*z*d==n else z+1

def code(k,r): return k*len(RES)+RID[r]
def ceildiv(x,y): return (x+y-1)//y

def build(t):
    shape=((K+1)*len(RES),A)
    indices=np.zeros(shape,dtype=np.int64); weights=np.zeros(shape,dtype=np.int64)
    base=np.zeros(shape[0],dtype=np.int64); possible=np.zeros(shape[0],dtype=bool)
    ir=[[((3*r+1)*pow(2,-a,27))%27 for a in range(1,A+1)] for r in RES]
    for k in range(1,K+1):
        for ri,r in enumerate(RES):
            i=code(k,r)
            if Q(k,D)<t[2][r]:continue
            possible[i]=True
            for a,R in enumerate(ir[ri],1):
                g=Q(3*k+D,D<<a)
                if g<t[3][R]:continue
                w=DEN>>a
                if g>H:base[i]+=w*(SCALE+sqrt_ceil(g*SCALE*SCALE))
                else:
                    j=ceildiv(3*k+D,1<<a)
                    indices[i,a-1]=code(j,R%MOD);weights[i,a-1]=w
    v=np.where(possible,MIN,0).astype(np.int64)
    # All intermediate int64 values are explicitly bounded. If a candidate
    # fails to settle within the cap, do not claim a certificate.
    for it in range(1,4001):
        assert 0<=int(v.min())<=int(v.max())<100*SCALE
        n=RATE.denominator*(base+(weights*v[indices]).sum(axis=1))
        d=RATE.numerator*DEN
        u=np.where(possible,np.maximum(MIN,(n+d-1)//d),0)
        assert (u>=v).all()
        if (u==v).all():break
        v=u
    else:raise AssertionError('no settled candidate')
    return list(map(int,v)),it

def verify(t,v):
    # High-state analytic certificate:
    # sqrt(3+1/H)/(2 sqrt(2)-1) < 9486/10000, by two rational squares.
    l2=Q(1414213,10**6); up=Q(9486,10000)
    assert l2*l2<2
    assert (up*(2*l2-1))**2>3+Q(1,H)
    assert RATE>up and (RATE-up)**2*H>(1-RATE)**2
    for w,tau,b in PRESS:
        assert (b*(l2-w))**2>(3+Q(1,H))*w*w
        g=w/(1-w)
        assert tau>b and g>tau and (tau-b)**2*H>(g-tau)**2
    assert len(v)==(K+1)*len(RES)
    pressmax=[Q(0) for _ in PRESS]; pressarg=[None for _ in PRESS]
    pressw=[[w.numerator**a*w.denominator**(A-a) for a in range(1,A+1)] for w,_,_ in PRESS]
    edges=high=rows=0; minv=100*SCALE;maxv=0; slack=None; maxratio=Q(0)
    for r in RES:
        last=0
        for k in range(0,K+1):
            i=code(k,r);val=v[i];hh=Q(k,D)
            if hh<t[2][r]:
                assert val==0
                continue
            rows+=1;minv=min(minv,val);maxv=max(maxv,val)
            assert val>=19*SCALE//20 and val>=last
            last=val
            lo=max(Q(k-1,D),t[2][r]);assert lo>0
            assert val<=SCALE or Q((val-SCALE)**2,SCALE*SCALE)<=lo
            if val>SCALE:maxratio=max(maxratio,Q((val-SCALE)**2,SCALE*SCALE)/lo)
            # Independent transition calculation: solve modular inverse by
            # checking the six/eighteen unit classes directly, use Fraction
            # for ceiling and probabilities, and check every allowed edge.
            total=Q(0); pnum=[0]*len(PRESS)
            assert (3*hh+1)/2**(A+1)<Q(1,4)
            for a in range(1,A+1):
                rr=[R for R in range(27) if (2**a*R-(3*r+1))%27==0]
                assert len(rr)==1;R=rr[0]
                g=(3*hh+1)/2**a
                if g<t[3][R]:continue
                edges+=1
                if g>H:
                    high+=1;decoded=SCALE+sqrt_ceil(g*SCALE*SCALE)
                else:
                    u=g*D; j=-(-u.numerator//u.denominator)
                    assert Q(j-1,D)<g<=Q(j,D)
                    decoded=v[code(j,R%MOD)]
                    assert decoded>=MIN
                total+=Q(decoded,2**a)
                for pi in range(len(PRESS)):pnum[pi]+=pressw[pi][a-1]*decoded
            for pi,(w,tau,_) in enumerate(PRESS):
                rat=Q(pnum[pi],w.denominator**A*val)
                assert rat<=tau
                if rat>pressmax[pi]:pressmax[pi]=rat;pressarg[pi]=(k,r)
            d=RATE*val-total;assert d>=0
            slack=d if slack is None else min(slack,d)
    print('verified low states',rows,'edges',edges,'high edges',high,'minimum scaled value',minv,'maximum',maxv)
    print('max squared envelope ratio',maxratio,'min drift slack in scaled units',slack)
    for (w,tau,_),rm,arg in zip(PRESS,pressmax,pressarg):print('pressure',w,'cap',tau,'low max',rm,'at',arg)
    print('sha256',hashlib.sha256(','.join(map(str,v)).encode()).hexdigest())

def potential(t,v,h,r):
    assert h>=t[2][r]>0
    if h>H: return Q(SCALE+sqrt_ceil(h*SCALE*SCALE),SCALE) # only upper enclosure
    u=h*D;j=-(-u.numerator//u.denominator)
    return Q(v[code(j,r)],SCALE)

def main():
    t=tables()
    assert t[2]==list(map(Q,['0','7/16','7/8','0','5/8','1/2','0','1/4','5/4']))
    print('H3:',','.join(map(str,t[3])),flush=True)
    v,it=build(t);print('candidate construction iterations',it,flush=True)
    verify(t,v)
    # Example conditional bounds at h2/h3 floors; all ratios rational except
    # the upper envelope for the high branch, itself integer-enclosed.
    for h in map(Q,['1/4','1/2','1','2','4','8','16','32','64','128','256']):
        print('h',h,'potentials',','.join(str(potential(t,v,h,r)) if h>=t[2][r] else '-' for r in RES))
    if len(sys.argv)>1:
        with open(sys.argv[1],'w') as f:f.write('\n'.join(map(str,v))+'\n')
    return t,v
if __name__=='__main__':main()
