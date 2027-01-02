#!/usr/bin/env python3
"""Exact finite controls for 175t. No numerical Fourier asymptotic verification."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter, defaultdict
from math import comb
from random import Random
from decimal import Decimal, localcontext

def intercept(m, pos):
    return sum(3**j * 2**(m-i) for j,i in enumerate(pos))

def prefix_checks():
    cases=words=0
    for m in range(1,15):
        E=Q(m,4)
        for n in {max(1,m//2),max(1,m//3),max(1,m*2//3)}:
            q=3**n
            # At fixed count j, distinct intercept integers.
            L=Q(0);mean=Q(0)
            for j in range(m+1):
                z=[intercept(m,pos) for pos in combinations(range(1,m+1),j)]
                assert len(z)==len(set(z))
                hist=Counter(x%q for x in z)
                L+=Q(q*sum(h*h for h in hist.values()),2**(2*m))
                mean+=Q(sum(z),2**(2*m));words+=len(z)
                for a in z:
                    tmp=a
                    for k in range(j,0,-1):
                        h=(tmp&-tmp).bit_length()-1
                        tmp-=3**(k-1)*2**h
                        assert tmp>=0
                    assert tmp==0
            assert mean==E
            assert L<=2*E+Q(q,2**m)
            cases+=1
    print('prefix collision controls',cases,'intercepts replayed',words)

def projection_checks():
    cases=words=literal=0
    for n in range(1,7):
        q=3**n;r=3**(n-1)
        for v in range(n,n+6):
            iv=pow(2**v,-1,q);hist=Counter();base=Counter()
            tuples=list(combinations(range(1,v),n-1))
            for pos in tuples:
                c0=(intercept(v,pos)*iv)%q
                c=(c0+r*iv)%q
                hist[c]+=1;base[c0%r]+=1;words+=1
            signed=Counter()
            for pos in tuples:
                c0=(intercept(v,pos)*iv)%q
                for y in range(c0%r,q,r):
                    x=(pow(2,v-1,q)*(y-c0)//r) % 3 if (y-c0)%r==0 else None
                    # r divides y-c0 as ordinary representatives.
                    assert x is not None
                    signed[y]+=3*int(x==2)-1
            for y in range(q):
                assert signed[y]==3*hist[y]-base[y%r]
                # coefficient times 3^(n-1)2^(1-v)
                assert Q(r*2,2**v)*signed[y]==Q(2*q,2**v)*(hist[y]-Q(base[y%r],3))
            # Real full affine replay, independently from modular code.
            if v<=9:
                for pos in tuples:
                    rev=set(v-i for i in pos)
                    c0=Q(intercept(v,pos),2**v)
                    for y in range(1,2*q,2):
                        x=Q(y-c0)*Q(2**(v-1),r)
                        if x.denominator!=1 or x<=0:continue
                        x=int(x);z=x;odd=0
                        for j in range(1,v):
                            p=z%2;assert p==int(j in rev)
                            odd+=p;z=(3*z+1)//2 if p else z//2
                        assert z==y and z%2==1 and odd==n-1
                        assert (x%3==2)==(y%q==(int(c0*2**v)+r)*iv%q)
                        literal+=1
            cases+=1
    print('exact ternary projection rows',cases,'words',words,'real affine replays',literal)

def suffix_checks():
    # Split the reversed fair word after a prefix at bit m, and check
    # phase-clock convolution as integer histograms on Z/3^n.
    tests=0
    for n in range(2,7):
        q=3**n
        for v in range(n,n+5):
            iv=pow(2**v,-1,q)
            direct=Counter(intercept(v,p+(v,))*iv%q for p in combinations(range(1,v),n-1))
            for m in range(1,v):
                got=Counter()
                for j in range(0,min(m,n-1)+1):
                    if n-1-j>v-1-m:continue
                    pref=Counter(intercept(m,p)*pow(2**m,-1,q)%q for p in combinations(range(1,m+1),j))
                    suffix=Counter(intercept(v-m,p+(v-m,))*pow(2**(v-m),-1,q)%q for p in combinations(range(1,v-m),n-1-j))
                    fac=3**j*pow(2**m,-1,q)
                    for a,h in pref.items():
                        for b,k in suffix.items():got[(a+fac*b)%q]+=h*k
                assert got==direct;tests+=1
    print('clock-retaining prefix/suffix convolutions',tests)

def shift(v,delta):
    a,b=delta
    return Counter({(i+a,j+b):x for (i,j),x in v.items()})
def norm(v):return sum(abs(x) for x in v.values())
def diff(a,b):
    c=Counter(a);c.subtract(b);return c

def vector_checks():
    rng=Random(17520)
    tests=0
    for _ in range(300):
        n=rng.randint(1,24);t=rng.randint(-20,20)
        # Discretized log-height only as an algebraic proxy (lambda=8/5).
        g={}
        for s in range(t-5*n,t-5*n+8*(n+2),8):
            g[s]=Counter({(rng.randrange(-5,6),rng.randrange(-5,6)):rng.randrange(0,11) for _ in range(8)})
        res=Counter();rev=Counter()
        for j in range(n+1):
            for k,v in shift(g[t-5*n+8*j],(-n,-j)).items():res[k]+=v*comb(n,j)
            for k,v in shift(g[t-5*n+8*(j+1)],(-n,-j-1)).items():rev[k]+=v*comb(n,j)
        assert norm(diff(res,rev))<=2*max(comb(n,j) for j in range(n+1))*max(map(norm,g.values()))
        # Finite supported measure on an escaping phase axis. Sum of the
        # masses of disjoint translates of a strip implies max strip <= TV/2.
        p=Counter({(0,i):rng.randrange(30) for i in range(-30,31)})
        b=rng.randrange(1,18);err=norm(diff(p,shift(p,(0,b))))
        for i in range(-40,41):assert 2*sum(p[0,j] for j in range(i,i+b))<=err
        tests+=1
    print('binomial-shift and phase-strip variation controls',tests)

def dirichlet_checks():
    with localcontext() as ctx:
        ctx.prec=70
        lam=Decimal(3).ln()/Decimal(2).ln()
        for N in (8,16,32,64,128,256,512,1024):
            # Decimal only locates the candidate. The assertions certify
            # both sides of the logarithmic inequality by exact powers.
            b=min(range(1,N+1),key=lambda i:abs(i*lam-(i*lam).to_integral_value()))
            a=int((b*lam).to_integral_value())
            assert 2**(a*N-1)<=3**(b*N)<=2**(a*N+1)
            assert 2**a!=3**b
            assert 2*3**b>=N
            print('certified Dirichlet pair',N,a,b)

if __name__=='__main__':
    prefix_checks();projection_checks();suffix_checks();vector_checks();dirichlet_checks()
