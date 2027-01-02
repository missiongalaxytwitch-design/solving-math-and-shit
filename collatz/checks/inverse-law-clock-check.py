#!/usr/bin/env python3
"""Finite inverse-word normalization, tilt, and clock moment intervals."""
from fractions import Fraction as Q
from math import comb
from runpy import run_path
from pathlib import Path
dep=run_path(str(Path(__file__).with_name("trace-leakage-check.py")))
step,G=dep["interval_period"],dep["G"]

def words(n,k,A):
    if k==0:
        yield n,0,()
    else:
        for a in range(1,A-k+2):
            z=(1<<a)*n-1
            if z%3:continue
            y=z//3
            if y<=0 or not y&1:continue
            for x,s,v in words(y,k-1,A-a):
                yield x,s+a,(a,)+v

def U(x):
    z=3*x+1;return z//(z&-z),(z&-z).bit_length()-1

def clockstep(lo,hi,pl,ph,k):
    q=len(lo);L=2*q//3;a=[0]*q;b=[0]*q;b[1]=2*k*q*G
    for _ in range(max(2,(90+L-1)//L+1)):
        z=1
        for _ in range(L):
            y=(z+(z&1)*q)//2;j=(z-1)//3
            u=a[z]+(3*pl[j] if z%3==1 else 0)+2*lo[y]
            v=b[z]+(3*ph[j] if z%3==1 else 0)+2*hi[y]
            a[y]=u//2;b[y]=(v+1)//2;z=y
        assert z==1
    assert all(x<=y for x,y in zip(a,b))
    assert sum(a)<=2*k*q*G<=sum(b)
    for y in range(q):
        if y%3==0:assert a[y]==b[y]==0;continue
        z=2*y%q;j=(z-1)//3
        assert 2*a[y]<=a[z]+(3*pl[j] if z%3==1 else 0)+2*lo[y]
        assert 2*b[y]>=b[z]+(3*ph[j] if z%3==1 else 0)+2*hi[y]
    return a,b
def moments(K=11):
    dens=[([G],[G])];mom=[([0],[0])];targets=(1,5,7,17,97)
    for k in range(1,K+1):
        l,h=step(*dens[-1],k);a,b=clockstep(l,h,*mom[-1],k)
        dens.append((l,h));mom.append((a,b));q=len(l);s=10**9
        print("depth",k,"mean total clock/depth x1e9",
              " ".join(f"{a[N%q]*s//(k*h[N%q])}:{-(-b[N%q]*s//(k*l[N%q]))}" for N in targets))
    print("target order",*targets)
    return dens,mom

def enumeration(dens,mom):
    c=checks=0;A=32
    for n in (1,5,7,17,97):
        for k in range(1,5):
            mass=Q(0);m=Q(0);seen=set();tiltlo=[Q(0)]*4;tilthi=tiltlo.copy()
            for x,s,v in words(n,k,A):
                assert x not in seen;seen.add(x);z=x;w=Q(1);f=[]
                for _ in range(k):
                    w*=Q(3*z,3*z+1);z,a=U(z);f.append(a)
                assert z==n and tuple(reversed(f))==v and sum(f)==s
                assert Q(3**k,1<<s)==Q(n,x)*w
                mass+=Q(3**k,1<<s);m+=s*Q(3**k,1<<s);c+=1
                for ell in range(1,4):
                    l,h=dens[ell];i=x%len(l);f=Q(3**k,1<<s)
                    tiltlo[ell]+=f*Q(l[i],G);tilthi[ell]+=f*Q(h[i],G)
            tail=Q(3**k*sum(comb(A,j) for j in range(k)),1<<A)
            l,h=dens[k];i=n%len(l)
            assert mass<=Q(h[i],G) and mass+tail>=Q(l[i],G)
            # First moment tail via E[S 1_{S>A}]=A P(S>A)+sum_{u>=A}P(S>u).
            # For binomial sums with k<=4 and u>=A, the ratio of consecutive
            # tail probabilities is at most (A+1)/(2*(A-k+2)) < 2/3.
            ratio=Q(A+1,2*(A-k+2));assert ratio<Q(2,3)
            mtail=(A+3)*tail
            a,b=mom[k]
            assert m<=Q(b[i],G) and m+mtail>=Q(a[i],G)
            for ell in range(1,4):
                l,h=dens[k+ell];i=n%len(l)
                assert tiltlo[ell]<=Q(h[i],G)
                assert tilthi[ell]+3**ell*tail>=Q(l[i],G);checks+=1
    print('enumerated unique inverse words and affine-product identities',c)
    print('finite cylinder tilt normalization interval comparisons',checks)
if __name__=='__main__':
    d,m=moments();enumeration(d,m)
