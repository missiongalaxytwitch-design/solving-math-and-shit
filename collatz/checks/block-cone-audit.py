#!/usr/bin/env python3
"""Independent normalized-offset tail and total-cost shallow audit."""
from fractions import Fraction as Q
import importlib
N=importlib.import_module('block-cone-certify')
R=importlib.import_module('block-prototype-reach')

def p2(d):return Q(2**d) if d>=0 else Q(1,2**(-d))

def tail(A,i,d,lo,hi):
    # Closed affine sum of normalized increments, with worst future
    # discrepancy at each reference inverse step.
    suf=A[i:];w=len(suf);G=sum(suf);prod=Q(2**G,3**w)
    lo*=prod;hi*=prod
    for j,a in enumerate(suf):
        d-=a-1
        # contribution of this step's increment to the final alpha
        weight=Q(2**sum(suf[j+1:]),3**(w-j))
        lo+=weight*(1-p2(-d));hi+=weight
    return d>=1 and lo>=0 and hi<=5*(1-p2(-d))

def audit(W,D,K=14):
    n,S,X=N.native(W);q=len(W);A=W[::-1]
    assert tail(A,0,D,Q(0),Q(5))
    finite=cuts=0
    for d0 in range(D):
        for c0 in ([0] if d0==0 else range(1,5*(2**d0-1)+1,2)):
            def go(i,d,alpha):
                nonlocal finite,cuts
                finite+=1
                if i==q:
                    c=alpha*p2(d)
                    assert d>=0 and c.denominator==1 and R.cone(d,int(c))
                    assert d0==0 or d>0;return
                y=p2(d)*(X[i]+alpha)
                assert y.denominator==1 and y>0
                y=int(y);a=A[i]
                if y%3==0:return
                b=1 if y%3==2 else 2
                while d+b-a<K:
                    dp=d+b-a
                    z=Q(2**a,3)*alpha+(1-p2(-dp))/3
                    yy=p2(dp)*(X[i+1]+z)
                    assert yy.denominator==1 and yy>0 and yy%2==1
                    go(i+1,dp,z);b+=2
                dp=d+b-a
                low=Q(2**a,3)*alpha+(1-p2(-dp))/3
                high=Q(2**a,3)*alpha+Q(1,3)
                assert tail(A,i+1,dp,low,high)
                cuts+=1
            go(0,d0,Q(c0,2**d0))
    return finite,cuts

def shallow(W,D):
    n,S,X=N.native(W);q=len(W);x=X[0]
    if q==1:return 0,0
    # Incoming-discrepancy tail holds by I_e(u)+1 >=(2/3)(u+1).
    assert 2**(q-1)*(2**D*x+1)>=3**(q-1)*(n+1)
    assert 2**(D+q-1)*3>=2**S
    nodes=words=0
    for d in range(D):
        for c in ([0] if d==0 else range(1,5*(2**d-1)+1,2)):
            y=2**d*x+c
            for r in range(1,q):
                # Since I_e(u) >= 2^(e-1)u/3 for positive u,
                # every word beyond this total cost is automatically safe.
                cap=r
                while 2**(cap-r)*y<3**r*n or 2**(d+cap)*3**(q-r)<2**S:
                    cap+=1
                def rec(i,G,v):
                    nonlocal nodes,words
                    nodes+=1
                    if i==r:
                        words+=1;assert v>=n and 2**(d+G)*3**(q-r)>=2**S
                        return
                    if v%3==0:return
                    for b in range(1 if v%3==2 else 2,cap-G-(r-i-1),2):
                        t=(2**b*v-1)//3;assert (2**b*v-1)%3==0 and t>0 and t%2
                        rec(i+1,G+b,t)
                rec(0,0,y)
    return nodes,words

if __name__=='__main__':
    # First two generators have the exact elementary (1),(2,1) cone
    # proof; 12 has equality in the crude normalized upper tail.
    for W,D,H in ((R.WLIST[2],8,2),(R.WLIST[3],5,3),(R.WLIST[4],5,3)):
        print(''.join(map(str,W)), 'matched',audit(W,D),
              'shallow',shallow(W,H))
