#!/usr/bin/env python3
from fractions import Fraction as Q
from math import comb
from bisect import bisect_right

# Exact power-envelope conditions from Note 175b.
assert 3**94 < 2**149
assert 149**2980 < 2**2831*94**1880*55**1100
assert 94**94 < 2**149*55**94
assert 2**19*4**20 > 7**20
assert 3**13 < 2**22

def pack(M,L=384):
    F=1<<M
    p3=[3**k for k in range(L+1)]
    N=[0]*(L+1); O=[0]*(L+1)
    for m in range(M+1,L+1):
        X=1<<m
        # Necessary survival of every shortcut prefix above F. Ignore the
        # negative additive correction, which can only strengthen the test.
        if m<=M+64:
            a=[1];b=[1]
            for i in range(1,m+1):
                a=[a[0]]+[a[k]+a[k-1] for k in range(1,len(a))]+[a[-1]]
                b=[0,1] if i==1 else [b[0]]+[b[k]+b[k-1] for k in range(1,len(b))]+[b[-1]]
                kmin=bisect_right(p3,(F<<i)//X)
                for k in range(min(kmin,len(a))):a[k]=b[k]=0
        else:
            a=[comb(m,k) for k in range(m+1)]
            b=[0]+[comb(m-1,k-1) for k in range(1,m+1)]
        A=[0]*(m+2); B=[0]*(m+2)
        for k in range(m,-1,-1):
            A[k]=A[k+1]+a[k]; B[k]=B[k+1]+b[k]
        N[m]=min(X-F,m+A[0]); O[m]=min((X-F)//2,m+B[0])
        for l in range(M,m):
            k=bisect_right(p3,1<<l)
            N[m]=min(N[m],N[l]+m+A[k])
            O[m]=min(O[m],N[l]+m+B[k])
        O[m]=min(O[m],N[m])
    assert 2**19*1000**20<1932**20
    v=sum((Q(O[m],1<<m) for m in range(M+1,L+1)), Q(0))
    t=7*Q(483,500)**(L+1)/Q(17,500)
    return v+t,v,t

SCALE=1<<40
CYCLES=((1,), (5,7), (17,25,37,55,41,61,91))
def oddstep(x):
    z=3*x-1
    e=(z&-z).bit_length()-1
    return z>>e,e

def low_bound(M):
    memo={}
    def w(x):return (SCALE+3*x-2)//(3*x-1)
    for cyc in CYCLES:
        assert tuple(oddstep(x)[0] for x in cyc)==cyc[1:]+cyc[:1]
        mass=sum(map(w,cyc))
        for x in cyc:memo[x]=mass
    for n in range(1,(1<<M)+1,2):
        x=n;path=[];seen=set()
        while x not in memo:
            assert x not in seen,(n,x)
            seen.add(x);path.append(x);x=oddstep(x)[0]
            assert len(path)<=100000
        v=memo[x]
        for y in reversed(path):
            v+=w(y);memo[y]=v
    n=max(range(1,(1<<M)+1,2),key=memo.get)
    return Q(memo[n],SCALE),n,len(memo),max(memo)

def exp_upper(x,n=32):
    # x>=0; after term n, successive ratios <= x/(n+2)<1.
    assert 0<=x<n+2
    t=Q(1);s=t
    for k in range(1,n+1):t=t*x/k;s+=t
    return s+t*x/(n+1)/(1-x/(n+2))

def catalogue(Jmax):
    pairs={}
    for J in range(1,Jmax+1,2):
        x=J;s=0;l=0;seen=set()
        # Visit D as an endpoint, but never include a repeated product site.
        while x not in seen:
            seen.add(x);x,e=oddstep(x);s+=e;l+=1
            # d>=1 and strictly smaller coefficient. 3^l is odd.
            dmax=((3**l-1)>>s).bit_length()-1
            for d in range(1,dmax+1):
                # Necessary W/2^d < 256; retain exactly.
                if x>=256*(1<<d):continue
                key=(d,-x)
                if key not in pairs or l<pairs[key][0]:pairs[key]=(l,J,s)
    return pairs

if __name__=='__main__':
    import sys
    M=16; L=384
    a,b,c=pack(M,L);u,n,count,mx=low_bound(M)
    loss=a*Q(1<<M,3*(1<<M)-1)+u
    ub=256*exp_upper(loss); Jmax=(ub.numerator-1)//ub.denominator
    assert a<Q(5912,1000) and u==Q(5,8)
    assert Jmax==3430
    print("M",M,"L",L,"mass <",Q(5912,1000),"low loss",u,"max start",n,"memo",count,"peak",mx,"Jmax",Jmax,file=sys.stderr)
    p=catalogue(Jmax)
    print("catalogue",len(p),"distinct D",len(set(D for d,D in p)),"maxD",max(-D for d,D in p),"maxd",max(d for d,D in p),"maxL",max(v[0] for v in p.values()),file=sys.stderr)
    for (d,D),(l,J,c) in sorted(p.items()):
        assert (1<<(d+c))<3**l
        x=J; cost=0
        for _ in range(l):
            x,e=oddstep(x);cost+=e
        assert x==-D and cost==c
        print(d,D,l,J,c)
