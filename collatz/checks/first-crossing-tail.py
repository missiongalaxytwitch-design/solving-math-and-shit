#!/usr/bin/env python3
"""Exact rational bound on all extra-depth gain crossings at H=22.
Input is a complete first-crossing-tail.cpp output (Dcap 8..12).
"""
from fractions import Fraction as F
import sys

H=22
R=14
L=512
J=32
Z=52176
# alpha=log_2(3) < 27/17.  With x=3/8, the composition tilt
# x^(1-alpha)/(3*(1-x)) is strictly less than 19/20.
assert 3**17 < 2**27
assert F(8,3)**10 < F(57,32)**17
A=[(3**i).bit_length()-1 for i in range(L+1)]

def first_cross(d,L):
    """Exact counts of first-crossing words, no root-overlap pruning.
    Retain only prefixes whose cost can still cross by horizon L.
    """
    cap=A[L]-d
    assert cap>=0
    prev=[1]+[0]*cap;out=[0]
    for i in range(1,L+1):
        hi=cap-L+i; new=[0]*(cap+1);acc=0;cross=0
        for c in range(1,hi+1):
            acc+=prev[c-1]
            if d+c<=A[i]:cross+=acc
            else:new[c]=acc
        out.append(cross);prev=new
    return out

def mass_after(d,counts):
    acc=0
    for l in range(R+1,L+1):acc=3*acc+counts[l]
    finite=F(acc,3**L)
    tail=20*F(3,8)**d*F(19,20)**(L+1)
    return min(finite+tail,F(1,4)**d),finite,tail

def ub_keys(d,qs):
    # For each binary leaf with q odds at H, -2^(H-q)2^d<D
    # <=(q/3)2^d; D is odd for d>=1.
    return sum(n*((1<<(H-q+d-1))+((q<<d)+3)//6) for q,n in qs.items())

def exact_ceil(x,scale=10**9):
    return F((x.numerator*scale+x.denominator-1)//x.denominator,scale)
def exact_floor(x,scale=10**9):
    return F(x.numerator*scale//x.denominator,scale)

def main(path):
    ns={};qs={};ext={};cover=den=None
    for l in open(path):
        a=l.split()
        if a[0]=='keys':ns[int(a[1])]=int(a[2])
        elif a[0]=='q':qs[int(a[1])]=int(a[2])
        elif a[0]=='ext':ext[int(a[1])]=tuple(map(int,a[2:]))
        elif a[0]=='finite':
            assert int(a[1])==R;cover,den=map(int,a[2:])
    D=max(ns);assert set(ns)==set(range(D+1)) and ns[0]==Z
    assert sum(qs.values())==Z and cover==127120620689 and den==Z*3**R
    # Validate finite word counts by recurrence, and first-cross tail.
    low=F(0);high=F(0);data=[]
    for d in range(J+1):
        counts=first_cross(d,L)
        if d in ext:assert sum(counts[:R+1])==ext[d][0]
        t,finite,tail=mass_after(d,counts)
        n=ns[d] if d<=D else ub_keys(d,qs)
        if d<=D:
            assert not d or n<=ub_keys(d,qs)
            low+=F(n,Z)*t
        else:high+=F(n,Z)*t
        data.append((d,n,exact_ceil(t),exact_ceil(F(n,Z)*t)))
    # Infinite suffix excess tail, using the squared-gain prefix measure
    # 4^-d and the linear-in-2^d distinct-offset count.
    K=sum(F(n,Z)*(F(1<<(H-q),2)+F(q,6)) for q,n in qs.items())
    infinite=K*F(1,2)**J+F(1,6)*F(1,4)**J
    cover_bound=F(cover,den)+low+high+infinite
    residual=1-cover_bound
    density=F(Z,1<<H)*residual
    print("D",D,"R",R,"L",L,"J",J)
    print("finite cover",exact_ceil(F(cover,den)),"small-excess tail",exact_ceil(low),"middle-excess tail",exact_ceil(high),"infinite-excess tail",exact_ceil(infinite))
    print("cover upper",exact_ceil(cover_bound),"residual lower",exact_floor(residual),"natural density lower",exact_floor(density))
    assert residual>F(1,4)
    for d,n,t,w in data:
        print("tail",d,n,t,w)
    # Coarse exact rational certificates, not decimal comparisons.
    if D>=10:assert residual>F(2,5) and density>F(1,200)
    if D>=12:assert residual>F(4509,10000) and density>F(7,1250)
    print("certificates passed")
if __name__=='__main__':main(sys.argv[1])
