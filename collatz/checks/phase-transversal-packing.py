#!/usr/bin/env python3
"""Exact dyadic packing for odd-clock synchronously distinct sets.
No forward closure is assumed. The floor-aware version is conditional on the
supplied cutoff being avoided by every forward integer in the collection.
"""
from fractions import Fraction as Q
from math import comb
import random
from collections import Counter

def U(x):
    t=3*x+1;return t//(t&-t)
def step(x):return (3*x+1)//2 if x%2 else x//2

def powers3(L):
    p=[1]
    while p[-1]<=1<<L:p.append(3*p[-1])
    return p

def klist(L):
    p=powers3(L);out=[];k=0
    for l in range(L+1):
        while p[k+1]<=1<<l:k+=1
        out.append(k)
    return out

def suffix(a):
    s=[0]*(len(a)+1)
    for j in range(len(a)-1,-1,-1):s[j]=s[j+1]+a[j]
    return s

def ordinary_counts(m):return [0]+[comb(m-1,j-1) for j in range(1,m+1)]

def floor_counts(m,B):
    """Number of necessary parity words from odd x<=2^m, all states>B.
    In a t-bit prefix with j odds the intercept numerator is at most
    2^(t-j)(3^j-2^j). Use exact integer comparisons at every prefix.
    """
    X=1<<m;pow3=[3**j for j in range(m+1)];dp=[1]
    for t in range(1,m+1):
        nd=[0]*(t+1)
        if t==1:nd[1]=1
        else:
            for j,v in enumerate(dp):nd[j]+=v;nd[j+1]+=v
        # The threshold is monotone in j; zero all impossible counts.
        for j in range(t+1):
            if X*pow3[j]+((pow3[j]-(1<<j))<<(t-j))>(B<<t):break
            nd[j]=0
        dp=nd
    return dp

def packing(L,B=0,filtered=0):
    ks=klist(L);N=[int(B<1)];chosen=[None]
    for m in range(1,L+1):
        X=1<<m
        if X<=B:N.append(0);chosen.append(None);continue
        a=floor_counts(m,B) if m<=filtered else ordinary_counts(m)
        A=suffix(a);triv=(X-B+int(B%2==0))//2 # may overcount by one, never undercount
        # Exact count of odds in (B,X], X even.
        triv=X//2-(B+1)//2
        if triv<0:triv=0
        vals=[(N[l]+A[ks[l]+1],l) for l in range(m)]
        z,l=min(vals);N.append(min(triv,z));chosen.append(l if z<triv else None)
    return N,chosen,ks

def budget_pack(L):
    """Explicit finite-injectivity sufficient budget, no optimization needed."""
    ks=klist(L);K=[0];N=[1]
    for m in range(1,L+1):
        k=ks[m-1];K.append(K[-1]+k)
        N.append(min(1<<(m-1),N[-1]+suffix(ordinary_counts(m))[k+1]))
    return N,K

def tail(N,m,L):
    assert 0<=m<=L<len(N)
    # For the universal 2*2^(19m/20) envelope use 483/500 > 2^(-1/20).
    r=Q(483,500)
    return sum(Q(N[i],3*(1<<i)) for i in range(m+1,L+1))+Q(2,3)*r**(L+1)/(1-r)

def analytic_checks():
    # Exact entropy/tilt arithmetic from the earlier occupation bound.
    assert 3**94<2**149
    assert 149**2980<2**2831*94**1880*55**1100
    # 2*(2^(19/20)-1)>94/55
    assert 102**20<2**19*55**20
    # The analytic dyadic tail constant 2r/(3(1-r))<19.
    assert 2*57**20>59**20
    assert 2*483**20>500**20
    # The arbitrary height coefficient 19*2^(1/20)<20.
    assert 2*19**20<20**20

def test_translate():
    total=0; rng=random.Random(17518)
    for m in range(1,13):
        X=1<<m
        for x in range(1,X,2):
            y=x;z=x-X;j=0
            for _ in range(m):
                assert y%2==z%2;j+=y%2;y=step(y);z=step(z)
            assert y-z==3**j and z<=0 and y<=3**j
            kmax= min(10,m+2);u=x;s=0
            for k in range(1,kmax+1):
                a=3*u+1;b=a&-a;u=a//b;s+=b.bit_length()-1
                if s>=m:assert u<=3**k;total+=1
    for _ in range(1000):
        m=rng.randrange(1,161);x=rng.randrange(1,1<<m)|1
        u=x;s=0
        for k in range(1,61):
            a=3*u+1;b=a&-a;u=a//b;s+=b.bit_length()-1
            if s>=m:assert u<=3**k;total+=1
    print('exact odd-clock translated bound',total,'cases')

def test_floor():
    count=0
    for m in range(1,11):
        X=1<<m
        for B in (0,1,X//4,X//2,3*X//4):
            dp=floor_counts(m,B);actual=[0]*(m+1)
            necessary=[0]*(m+1)
            for x in range(1,X,2):
                if x<=B:continue
                y=x;j=0;ok=True;possible=True
                for t in range(1,m+1):
                    j+=y%2;y=step(y)
                    if y<=B:ok=False
                    if X*3**j+((3**j-2**j)<<(t-j))<=B<<t:possible=False
                if ok:actual[j]+=1;assert possible
                if possible:necessary[j]+=1
            assert all(a<=b<=c for a,b,c in zip(actual,necessary,dp));count+=1
    print('floor-prefix count controls',count)

def test_finite():
    rng=random.Random(177);N,K=budget_pack(14)
    # Synchronous equivalence at finite horizon: choose one arbitrary odd
    # origin per image, not necessarily a ray or a minimum representative.
    count=0;nonclosure=0
    for m in range(1,15):
        X=1<<m
        for n in (0,1,3,K[m],K[m]+3):
            A={};orig=list(range(1,X,2));rng.shuffle(orig)
            for x in orig:
                y=x
                for _ in range(n):y=U(y)
                A.setdefault(y,x)
            S=set(A.values());assert len(S)==len(A)
            if any(U(x) not in S for x in S):nonclosure+=1
            if n>=K[m]:assert len(S)<=N[m]
            # For any l<m and n>=k_l check the actual high/low split,
            # and that propagated low images have the residual injectivity.
            ks=klist(m)
            for l in range(m):
                k=ks[l]
                if k>n:continue
                low=[];high=0
                for x in S:
                    y=x;s=0
                    for _ in range(k):
                        a=3*y+1;b=a&-a;y=a//b;s+=b.bit_length()-1
                    if s>=m:assert y<=3**k<=1<<l;low.append(y)
                    else:high+=1
                assert len(low)==len(set(low));assert high<=suffix(ordinary_counts(m))[k+1]
                assert len(low)+high==len(S)
                img=set()
                for y in low:
                    for _ in range(n-k):y=U(y)
                    assert y not in img;img.add(y)
                if n-k>=K[l]:assert len(low)<=N[l]
                count+=1
    print('finite injectivity splits',count,'non-forward-closed collections',nonclosure)

def main():
    analytic_checks();test_translate();test_floor();test_finite()
    N,K=budget_pack(160)
    for m in (8,16,32,64,71,100,128,160):print('budget',m,K[m],N[m])
    L=768;B=1<<71
    plain,_,_=packing(L);floor,_,_=packing(L,B,71+128)
    for m in (0,16,32,64,71,72,80,100,128,160,256,512,768):
        assert plain[m]**20<=2**(20+19*m)
        assert floor[m]<=plain[m]
        print('height',m,'unrestricted count',plain[m],'floor count',floor[m])
    for m in (71,80,128,256,512):
        q=tail(floor,m,L)
        print('floor-aware high-mass upper',m,f'{float(q):.12g}')
    # Machine-readable exact rational tail bounds, plus simple certified decimals.
    for m in (71,80,128,256,512):
        q=tail(floor,m,L);t=-(-q.numerator*10**12//q.denominator)
        assert q<=Q(t,10**12)
        print('rational ceiling (1e12)',m,t)
if __name__=='__main__':main()
