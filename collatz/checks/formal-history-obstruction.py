#!/usr/bin/env python3
"""Exact negative-dyadic witness criterion, independent subset controls."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations
from random import Random
INF=10**9

@lru_cache(maxsize=500000)
def K(C,d):
    if C<0:return 0
    if C==0 or d==0 or C%3==0:return INF
    return min([INF]+[1+K((C-(1<<b))//3,b)
        for b in range(1,d) if (C-(1<<b))%3==0])

@lru_cache(maxsize=500000)
def Z(C,d):
    if C==0:return 0
    if C<0 or d==0 or C%3==0:return INF
    return min([1 if C==1 else INF]+[1+Z((C-(1<<b))//3,b)
        for b in range(1,d) if (C-(1<<b))%3==0])

def negative_word(C,d):
    # Backward gap order, minimum odd length.
    k=K(C,d)
    if k>=INF:return None
    if C<0:return ()
    for b in range(1,d):
        if (C-(1<<b))%3==0 and K((C-(1<<b))//3,b)==k-1:
            return (d-b,)+negative_word((C-(1<<b))//3,b)
    raise AssertionError

def representation(C,d,word):
    q=Q(C,1<<d)
    for a in word:
        q=(q*2**a-1)/3
        assert q.denominator&(q.denominator-1)==0
    return q

def subsets(d):
    # Independently enumerate decreasing exponent subsets and congruences.
    maxima=[{} for _ in range(d)]
    zero={}
    for k in range(d):
        for b in combinations(range(1,d),k):
            B=sum(3**i*2**v for i,v in enumerate(reversed(b)))
            if k:
                r=B%3**k
                maxima[k][r]=max(maxima[k].get(r,0),B)
            C=B+3**k
            zero[C]=min(zero.get(C,INF),k+1)
    return maxima,zero

def oddmap(x):
    y=3*x+1;a=(y&-y).bit_length()-1
    return y>>a,a

def row(y,n):
    # Independent H_n actual positive inverse recursion, capped via
    # h <= (3/2)^n -1.
    @lru_cache(None)
    def h(y,k):
        if not k or y%3==0:return Q(0)
        return max([Q(0)]+[(3*h(((y<<a)-1)//3,k-1)+1)/2**a
            for a in range(1,k+5) if ((y<<a)-1)%3==0])
    return h(y,n)

def word_pair(w):
    C=d=0
    for a in w:
        C=3*C+2**d;d+=a
    return C,d

def convergent_lift(w,R):
    C,d=word_pair(w); j=len(w);k=j+R+1;mod=3**k
    rhs=(1+3*C*pow(2,-d,mod))%mod
    a=0;o=2;m=3
    for i in range(1,k):
        m*=3
        q=[a+t*o for t in range(3) if pow(2,a+t*o,m)==rhs%m]
        assert len(q)==1;a=q[0];o*=3
    if a==0:a=o
    xnum=(2**a-1)*2**d-3*C
    if xnum<=0:
        a+=o;xnum=(2**a-1)*2**d-3*C
    x=xnum//3**(j+1)
    assert x*3**(j+1)==xnum and x>0 and x%2==1 and x%3**R==0
    y=x
    for b in w:
        y,g=oddmap(y);assert g==b
    assert oddmap(y)==(1,a)
    return x,y

def controls():
    rng=Random(1752027);nsub=0;nrow=0;nwitness=0;ntie=0;ncrt=0
    for d in range(1,14):
        mx,zero=subsets(d)
        # All numerators within a short small-q interval, plus all zero
        # representations and random larger numerators.
        xs=set(range(1,min(2**d*2,10001),2))|set(zero)|{rng.randrange(1,3**d,2) for _ in range(400)}
        for C in xs:
            kb=min([INF]+[k for k in range(1,d) if mx[k].get(C%3**k,0)>C])
            zb=zero.get(C,INF)
            assert K(C,d)==kb and Z(C,d)==zb
            nsub+=1
            if kb<INF:
                w=negative_word(C,d)
                assert len(w)==kb and sum(w)<d and representation(C,d,w)<0
                nwitness+=1
            if zb<INF and kb==INF:ntie+=1
    # Actual finite rows at random congruence lifts, using separate recursion.
    for _ in range(336):
        d=rng.randrange(1,11);C=rng.randrange(1,3**d,2)
        n=rng.randrange(0,5)
        mod=3**n;r=C*pow(2,-d,mod)%mod
        y=r+mod*rng.randrange(1,6)
        if y%2==0:y+=mod
        h=row(y,n);q=Q(C,1<<d)
        assert (h>q)==(K(C,d)<=n)
        assert (h==q)==(K(C,d)>n and Z(C,d)<=n)
        nrow+=1
    # Explicit convergent lifts for arbitrary finite words, including
    # unstable words, and check actual replay of decoded negative witness.
    for j in range(1,8):
        for _ in range(20):
            w=tuple(rng.randrange(1,5) for _ in range(j))
            R=rng.randrange(1,4)
            x,y=convergent_lift(w,R);C,d=word_pair(w);ncrt+=1
            kw=negative_word(C,d)
            if kw is not None and len(kw)<=j+R:
                z=y
                for a in kw:
                    z0=(z*2**a-1)//3
                    assert z0>0 and oddmap(z0)==(z,a)
                    z=z0
                assert Q(y)-Q(3**len(kw)*z,2**sum(kw))>Q(C,2**d)
    # An exact stable tie at unequal odd depths, also check against the
    # separate subset computation at the larger denominator.
    long=(2,1,1,1,1,1,1,2,3,3);short=(1,2,1,2,1,4,2,2,1)
    C,d=word_pair(long)
    assert (C,d)==(105071,16)==word_pair(short)
    mx,zero=subsets(d)
    assert all(mx[k].get(C%3**k,0)<=C for k in range(1,d))
    assert zero[C]==9==Z(C,d) and K(C,d)>=INF
    x=8361;y=x
    for a in long:y,b=oddmap(y);assert a==b
    z=3*x
    for a in short:z,b=oddmap(z);assert a==b
    assert z==y==7535 and x%9==0
    t=0;q=x
    while q!=1:
        q,a=oddmap(q);t+=1;assert t<100
    assert t==39
    print("exact unequal-depth tie",C,d,x,y,t)
    print("subset controls",nsub,"negative witnesses",nwitness,"stable zero rows",ntie,
        "actual row controls",nrow,"convergent lifted words",ncrt,flush=True)

def count_words():
    # All stable words, without an alphabet truncation. For a noninitial
    # positive stable intercept h>=1/4; h'=(3h+1)/2^a therefore bounds a.
    level=[(0,0)]
    for j in range(1,13):
        nxt=[];max_a=0;longest=0;minq=None;counts={}
        for C,d in level:
            N=3*C+(1<<d)
            A=(4*N).bit_length()-1-d
            for a in range(1,A+1):
                C2=N;d2=d+a
                if K(C2,d2)<INF:continue
                assert Z(C2,d2)<=j
                nxt.append((C2,d2));max_a=max(max_a,a);longest=max(longest,d2)
                q=Q(C2,1<<d2)
                minq=q if minq is None else min(minq,q)
                counts[d2]=counts.get(d2,0)+1
        # Count WORDS, not distinct intercepts, even when several paths tie.
        level=nxt
        density=sum((Q(c,1<<d) for d,c in counts.items()),Q(0))
        shorter=sum(Z(C,d)<j for C,d in level)
        print("depth",j,"stable words",len(level),"max new gap",max_a,
             "max total divisions",longest,"min intercept",float(minq),
             "odd seed cylinder weight",float(density),"shorter zero ties",shorter,flush=True)
    print("K cache",K.cache_info())

if __name__=="__main__":
    controls();count_words()
