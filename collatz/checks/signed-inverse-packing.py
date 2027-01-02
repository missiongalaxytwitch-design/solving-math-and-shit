#!/usr/bin/env python3
"""Floor-aware packing on distinct reflected shortcut segments; Paper 330 audit.
All pruning/bounds and separation tests use integers or exact fractions.
"""
from fractions import Fraction as Q
from math import comb
from bisect import bisect_right
from random import Random
from functools import lru_cache

# 94/149 < log_3 2; entropy at this rational is strictly < 19/20.
assert 3**94 < 2**149
assert 149**(149*20) < 2**(19*149)*94**(94*20)*55**(55*20)
# t^alpha < 2, B=2^(19/20)> 7/4, <= 1932/1000.
assert 94**94 < 2**149*55**94
assert 2**19 * 4**20 > 7**20
assert 2**19 * 1000**20 < 1932**20
# 7/(1-2^(-1/20)) < 206.
assert 2*199**20 > 206**20

@lru_cache(None)
def precompute(L):
    p3=[3**k for k in range(L+1)]
    allcounts=[]; oddcounts=[]
    for m in range(L+1):
        t=[0]*(m+2);o=[0]*(m+2)
        for k in range(m,-1,-1):
            t[k]=t[k+1]+comb(m,k)
            o[k]=o[k+1]+(comb(m-1,k-1) if m and k else 0)
        allcounts.append(t);oddcounts.append(o)
    return p3,allcounts,oddcounts

def shifted_floor_words(q,m,p3,strong=True,dist=False):
    # Count necessary floor-surviving parity words, retaining distribution
    # by total odds; strong uses minimum affine correction 3^k-2^k.
    c=[1];o=[1]
    X=1<<m
    for j in range(1,m+1):
        # first bit of the odd distribution is forced odd.
        c=[c[0]]+[c[k]+c[k-1] for k in range(1,len(c))]+[c[-1]]
        if j==1:o=[0,1]
        else:o=[o[0]]+[o[k]+o[k-1] for k in range(1,len(o))]+[o[-1]]
        # equality would give a vertex <=q, forbidden.
        if strong:
            kmin=0
            while kmin<len(c) and (X-q)*p3[kmin]+q*(1<<kmin)<=q*(1<<j):kmin+=1
        else:kmin=bisect_right(p3,q//(1<<(m-j)))
        for k in range(min(kmin,len(c))):c[k]=o[k]=0
    return (c,o) if dist else (sum(c),sum(o))

def bounds(q,L,with_prefix=True):
    assert q>=1 and q%2
    p3,ac,oc=precompute(L)
    N=[0]*(L+1);O=[0]*(L+1)
    # Any entire segment has all vertices >q. Last m sites lacking m future
    # steps are exceptional, but <=m (<=m for the odd subset as well).
    for m in range(1,L+1):
        X=1<<m
        if X<=q:continue
        N[m]=X-q;O[m]=(X-q)//2 # q is odd; X even; next odd q+2
        # For j odds the smallest possible negative affine numerator
        # correction is 3^j-2^j (all odd bits first). Combine that exact
        # endpoint bound with the survival-tail counts at every low scale.
        A=ac[m];B=oc[m]
        if with_prefix and m<=q.bit_length()+32:
            a,b=shifted_floor_words(q,m,p3,dist=True)
            A=[0]*(m+2);B=[0]*(m+2)
            for k in range(m,-1,-1):A[k]=A[k+1]+a[k];B[k]=B[k+1]+b[k]
            N[m]=min(N[m],A[0]+m);O[m]=min(O[m],B[0]+m)
        kk=0
        for l in range(m):
            while kk<=m and (X-q)*p3[kk]+q*(1<<kk)<=1<<(m+l):kk+=1
            N[m]=min(N[m],N[l]+m+A[kk])
            O[m]=min(O[m],N[l]+m+B[kk])
        O[m]=min(N[m],O[m])
    return N,O

def weighted_bound(q,L,with_prefix=True):
    N,O=bounds(q,L,with_prefix)
    # Shifted shell lower bound q for the first nonempty shell, and partial
    # summation with monotone counts. For cutoff at 2^L, replace unavailable
    # tail counts by N_m <= 7*2^(19m/20) <= 7*(1932/1000)^m.
    M=q.bit_length()-1
    # Use floor q instead of 2^M for first (q,2^(M+1)] shell:
    # sum q/p <= C_{M+1} + sum_{m>=M+2} (C_m-C_{m-1}) q/2^(m-1).
    # coefficients after telescoping: 1-q/2^(M+1) for first C, q/2^m thereafter.
    assert L>=M+1
    finite=Q((1<<(M+1))-q,1<<(M+1))*O[M+1]
    finite+=sum((Q(q*O[m],1<<m) for m in range(M+2,L+1)),Q(0))
    tail=7*q*Q(483,500)**(L+1)/Q(17,500)
    return finite+tail,finite,tail,N,O

def refl(p,q):return (3*p-q)//2 if p%2 else p//2

def direct_controls():
    rng=Random(175231);parity=0;floor=0;checks=0;segments=0;loss=0
    for q in range(1,40,2):
        p3=precompute(12)[0]
        for m in range(1,11):
            got=set();cnt=0;odd=0;scnt=0;sodd=0
            for p in range(1,2**m+1):
                n=p;word=0;k=0;ok=True;strong=True
                for j in range(1,m+1):
                    bit=n%2;word|=bit<<(j-1);k+=bit;n=refl(n,q)
                    assert n*(1<<j)<=p3[k]*p
                    if (1<<(m-j))*p3[k]<=q:ok=False
                    if ((1<<m)-q)*p3[k]+q*(1<<k)<=q*(1<<j):strong=False
                    if p>q: # verify sharpened affine bound
                        assert n*(1<<j)<=((1<<m)-q)*p3[k]+q*(1<<k)
                assert word not in got;got.add(word);parity+=1
                cnt+=ok;odd+=ok and p%2;scnt+=strong;sodd+=strong and p%2
            assert (cnt,odd)==shifted_floor_words(q,m,p3,strong=False)
            if (1<<m)>q:assert (scnt,sodd)==shifted_floor_words(q,m,p3)
            floor+=1
        N,O=bounds(q,60)
        total_bound,_,_,_,_=weighted_bound(q,60)
        for _ in range(24):
            n=rng.randrange(q+1,1<<rng.randrange(7,17));path=[];seen=set()
            for _ in range(320):
                if n<=q or n in seen:break
                path.append(n);seen.add(n);n=refl(n,q)
            if not path:continue
            segments+=1
            for m in range(1,21):
                low=[x for x in path if x<=1<<m]
                assert len(low)<=N[m] and sum(x%2 for x in low)<=O[m];checks+=2
            actual=sum((Q(q,p) for p in path if p%2),Q(0));assert actual<=total_bound;loss+=1
    print('controls: parity/affine',parity,'prefix counts',floor,'segments',segments,'count checks',checks,'weighted checks',loss)

def cycle(R):
    E=R+5;d=2
    # d=ceil((E-1)/(log2 3-1))+1, using exact powers.
    while 3**(d-1)<2**(d-1+E-1):d+=1
    S=d+E-1
    r=Q(2**d-3**d,3**d-2**S);q=r.denominator;p=-r.numerator
    assert q%2 and q%3 and p>q
    values=[p];gaps=[E]+[1]*(d-1)
    for e in gaps:
        pp=(2**e*p+q);assert pp%3==0;p=pp//3
        assert p%2 and p%3 and p>q;values.append(p)
    assert p==values[0] and len(set(values[:-1]))==d
    P=max(values)
    assert 2**S*9>4*3**d and 2**S*3<2*3**d
    return E,d,S,q,P,values[:-1]

def delta_lower(d,S):
    # Exact log2 lower enclosure for delta = log2(3)-S/d by binary powers.
    # d*delta = log2(3^d/2^S). 2^-12 fraction is enough for comparison;
    # perform integer power comparisons (no floating proof).
    n=1<<12;v=3**(d*n);vv=v.bit_length()-1-S*n
    assert 2**(S*n+vv)<=v<2**(S*n+vv+1)
    return Q(vv,n*d)

def ceil(x):return -(-x.numerator//x.denominator)

def spacing(R,L=384):
    E,d,S,q,P,vs=cycle(R)
    assert L>=q.bit_length()+2
    b,finite,tail,N,O=weighted_bound(q,L)
    delta=delta_lower(d,S);assert delta>0
    # P/q exact log upper from bit length of ceil ratio, and sharper
    # maximum excess of reference suffix vs mean over residue classes.
    lp=(ceil(Q(P,q))-1).bit_length();assert P<=q*2**lp
    # For any periodic segment of E,1,..., max S_h - mean*h
    # across any rotation/length at most E-1 (1-1/d); exact.
    overhead=Q((E-1)*(d-1),d)
    assert 3**5<2**8 # log2(3/2)<3/5, convex chord bound
    n=1+((Q(R)+overhead+lp+Q(3,5)*b)/(delta*d)).__floor__()
    K=n*d;assert K*delta>R+overhead+lp+Q(3,5)*b
    # Original paper 330 bound K1=1024*d*ceil(q^(31/32)).
    target=q**31;lo=0;hi=q
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**32>=target:hi=mid
        else:lo=mid
    old=1024*d*hi
    old0=64*d*d*3**d
    print('R',R,'d',d,'q',q,'P',P,'B floor-only sum bound',float(b),'tail',float(tail),'delta lower',float(delta),'spacing',K,'paper min',min(old,old0),'factor',float(Q(min(old,old0),K)))
    return E,d,S,q,P,K

def inv(y,a):
    z=(1<<a)*y-1
    assert z%3==0
    p=z//3;assert p>0 and p%2
    u=3*p+1;assert u>>a==y and (u&-u)==1<<a
    return p

def words(X,n,cap):
    def walk(y,w,s):
        if len(w)==n:
            yield w,s,y
            return
        for a in range(1,cap-s-(n-len(w)-1)+1):
            if ((1<<a)*y-1)%3==0:yield from walk(inv(y,a),w+(a,),s+a)
    return list(walk(X,(),0))

def source_controls():
    X=(4**44-1)//3;eligible=[]
    for n,want in ((1,1),(4,7),(6,12)):
        data=[(w,s,y) for w,s,y in words(X,n,want+1) if y%3]
        c=min(s for w,s,y in data);assert c==want
        eligible.append([w for w,s,y in data if s<=c+1])
    for i,a in enumerate(eligible):
        for b in eligible[i+1:]:assert all(v[:len(w)]!=w for w in a for v in b)
    # Independent single visit from Paper 330.
    E,d,S,q,P,vs=cycle(0);X=417056191799
    assert (q*X+vs[0])%3**24==0
    z=X
    for a in ([E]+[1]*(d-1))*3:z=inv(z,a)
    assert inv(X,1)==278037461199 and z==101476225279<139018730600
    rng=Random(175232);rows=0;leaves=0;comparisons=0
    for n in range(1,6):
        for _ in range(10):
            R=rng.randrange(3);X=rng.randrange(100,10000)|1
            if X%3==0:X+=2
            assert X>2*(Q(3,2)**n-1)
            data=words(X,n,4*n+R+2)
            for unit in (False,True):
                ds=[(s,y) for w,s,y in data if y%3 or not unit]
                c=min(s for s,y in ds);b=min(y for s,y in ds)
                assert c<=4*n and all(s==c for s,y in ds if y==b)
                for s,y in ds:
                    if y<=(1<<R)*b:assert s<=c+R
                    if s>c+R:assert y>(1<<R)*b
                    comparisons+=1
                rows+=1
            leaves+=len(data)
    print('source controls: unit probe costs and single visit reproduced;',rows,'rows',leaves,'leaf words',comparisons,'size comparisons')

if __name__=='__main__':
    direct_controls();source_controls()
    for R in (0,1,4,8,12,20,32):spacing(R,384)
