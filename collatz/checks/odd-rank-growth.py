#!/usr/bin/env python3
"""Exact finite diagnostics for Note 174k (Python standard library only)."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from itertools import product
from collections import Counter
from random import Random


def step(x):
    assert x > 0 and x % 2
    n = 3*x+1
    e = (n & -n).bit_length()-1
    return n >> e, e


def observe(x, N):
    y, es = [x], []
    for _ in range(N):
        z,e = step(y[-1])
        y.append(z)
        es.append(e)
    return y, es


def rref(rows, width):
    piv = {}
    for row in rows:
        row = list(map(F,row))
        for j in sorted(piv):
            if row[j]:
                z = row[j]
                row = [a-z*b for a,b in zip(row,piv[j])]
        j = next((j for j,x in enumerate(row) if x), None)
        if j is None:
            continue
        z = row[j]
        row = [a/z for a in row]
        for i,b in list(piv.items()):
            if b[j]:
                piv[i] = [c-b[j]*a for c,a in zip(b,row)]
        piv[j]=row
        if len(piv)==width:
            break
    return piv


def kernel(rows,width):
    piv = rref(rows,width)
    if len(piv)==width:
        return None,len(piv)
    j=next(i for i in range(width) if i not in piv)
    v=[F(0)]*width
    v[j]=F(1)
    for i,r in piv.items():
        v[i]=-r[j]
    return v,len(piv)


def hankel(y,w):
    return (y[i:i+w+1] for i in range(len(y)-w))


def hankel_rank(y,w):
    return len(rref(hankel(y,w),w+1))


def trim(v):
    while len(v)>1 and not v[-1]:
        v.pop()
    return v


def primitive(v):
    den=lcm(*(a.denominator for a in v))
    res=[int(x*den) for x in v]
    div=gcd(*res)
    res=[a//div for a in res]
    if res[-1]<0:
        res=[-a for a in res]
    return res


def fit(y,d):
    """Recover a finite continuation, then minimal recurrence independently."""
    N=len(y)-1
    rel,rank=kernel(hankel(y,d),d+1)
    assert rank<=d and rel is not None
    p=trim(rel)
    h=len(p)-1
    assert h>=1
    z=list(map(F,y[:h]))
    for _ in range(max(N+1,2*h+1)-h):
        z.append(-sum(p[j]*z[-h+j] for j in range(h))/p[-1])
    assert z[:N-d+h+1] == list(map(F,y[:N-d+h+1]))
    l=hankel_rank(z[:2*h+1],h)
    c,rank=kernel(hankel(z[:2*h+1],l),l+1)
    assert rank==l and c and c[-1]
    c=primitive(c)
    assert hankel_rank(z[:2*l-1],l-1)==l
    assert all(sum(c[j]*z[i+j] for j in range(l+1))==0
               for i in range(len(z)-l))
    assert z[:N-d+l+1] == list(map(F,y[:N-d+l+1]))
    return c,l,z


def coeff_cap(x,d):
    return F(factorial(d)*(x+1)**d*3**(d*d),2**(d*d))


def exponent_cap(x,d):
    cap=8*d*coeff_cap(x,d)*F(3,2)**(d-1)
    # exact floor(log2(cap)), cap >= 1
    return (cap.numerator//cap.denominator).bit_length()-1


def local_cap(c):
    a=next(i for i,b in enumerate(c) if b)
    cap=8*sum(abs(c[a+r])*F(3,2)**(r-1)
              for r in range(1,len(c)-a))/abs(c[a])
    return (cap.numerator//cap.denominator).bit_length()-1


def bareiss_det(matrix):
    """Independent fraction-free determinant for an integral square."""
    a=[list(map(int,row)) for row in matrix]
    n=len(a)
    sign,old=1,1
    for j in range(n-1):
        if not a[j][j]:
            r=next((r for r in range(j+1,n) if a[r][j]),None)
            if r is None:
                return 0
            a[j],a[r]=a[r],a[j]
            sign=-sign
        pivot=a[j][j]
        for r in range(j+1,n):
            for k in range(j+1,n):
                num=a[r][k]*pivot-a[r][j]*a[j][k]
                assert num%old==0
                a[r][k]=num//old
            a[r][j]=0
        old=pivot
    return sign*a[-1][-1]


def verify_cofactors(y,c,l):
    mins=[]
    for skip in range(l+1):
        mat=[[y[i+j] for j in range(l+1) if j!=skip] for i in range(l)]
        mins.append((-1)**skip*bareiss_det(mat))
    assert mins[-1]
    assert primitive(list(map(F,mins))) == c
    assert max(map(abs,mins))<=coeff_cap(y[0],l)


def verify_fit(y,es,d):
    x,N=y[0],len(es)
    c,l,z=fit(y,d)
    verify_cofactors(y,c,l)
    a=next(i for i,b in enumerate(c) if b)
    assert 0<=a<l
    assert max(map(abs,c))<=coeff_cap(x,l)<=coeff_cap(x,d)
    E=exponent_cap(x,d)
    B=local_cap(c)
    assert B<=E
    terms=0
    for i in range(a,min(N,N-d+a+1)):
        assert es[i] <= B <= E
        terms+=1
    return terms,c


def least_seed_affine(word):
    x,H,j,C=1,0,0,0
    for e in word:
        # state = (3**j*x+C)/2**H, integer and odd for current residue.
        cur=(3**j*x+C)//(1<<H)
        assert (3**j*x+C)%(1<<H)==0 and cur%2
        mod=1<<e
        # At source x+2**(H+1)*t, 3*state+1 changes by
        # 2*3**(j+1)*t. Divide the congruence by 2.
        t=((1<<(e-1))-(3*cur+1)//2)*pow(3**(j+1),-1,mod)%mod
        x+= (1<<(H+1))*t
        C=3*C+(1<<H)
        H+=e
        j+=1
        assert 0<x<1<<(H+1)
    return x


def check_count(es,d,K,T):
    h=d-1
    end=2*d+K-2
    assert end<=len(es)
    H=sum(es[:end])
    windows=[tuple(es[i:i+h]) for i in range(d,d+K)]
    good=[w for w in windows if sum(w)<=T]
    G=max(0,K-h*H//(T+1))
    W=comb(T,h)
    assert len(good)>=G
    counts=Counter(good)
    assert len(counts)<=W
    if G:
        assert max(counts.values())*W>=G
    return G,W


def finite_predicate(x,N,d,K,T,H):
    h=d-1
    if N<2*d or K<2 or T<h or 2*d+K-2>N-d+1 or d+K-1>N-d:
        return False
    if (1<<(N-d+1)) <= (x+1)*3**(d+K-1):
        return False
    E=exponent_cap(x,d)
    return K-h*H//(T+1)>E*comb(T,h)


def orbit_controls():
    tests, fits, terms=0,0,0
    for x in range(1,256,2):
        for N in (4,8,12,20,32):
            y,es=observe(x,N)
            d=hankel_rank(y,N//2)
            tests+=1
            if 2*d>N:
                continue
            t,c=verify_fit(y,es,d)
            terms+=t
            fits+=1
    print(f"central-rank checks: {tests}; fitted prefixes: {fits}; "
          f"interior valuation bounds: {terms}")


def periodic_word_controls():
    # Long distinct prefixes with exact low-order recurrences and huge starts.
    # These are NOT periodic integer orbits.
    rng=Random(174)
    cases,terms,distinct,cofactor_small,blocked=0,0,0,0,0
    for q in range(1,5):
        for _ in range(12):
            w=tuple(rng.randint(1,5) for _ in range(q))
            es=w*16
            N=len(es)
            seed=least_seed_affine(es)
            y,actual=observe(seed,N)
            assert actual==list(es)
            d=hankel_rank(y,N//2)
            assert d<=2*q and N>=2*d
            t,c=verify_fit(y,actual,d)
            cases+=1
            terms+=t
            if len(set(y))==len(y):
                distinct+=1
                # Adaptive local exponent cap stays small compared with the
                # coefficient-height bound based on the enormous source.
                B=local_cap(c)
                cofactor_small+=B<exponent_cap(seed,d)
                K=N//2
                h=d-1
                if 2*d+K-2<=N-d+1 and d+K-1<=N-d:
                    if (1<<(N-d+1)) <= (seed+1)*3**(d+K-1):
                        blocked+=1
    print(f"periodic-word prefixes: {cases}; distinct: {distinct}; "
          f"interior bounds: {terms}; adaptive cap smaller: {cofactor_small}; "
          f"source-size test fails: {blocked}")


def rank_two_source_controls():
    for N in range(3,129):
        x=(1<<(N+1))-1
        y,es=observe(x,N)
        assert es==[1]*N
        assert y==[3**i*2**(N+1-i)-1 for i in range(N+1)]
        assert all(a<b for a,b in zip(y,y[1:]))
        assert hankel_rank(y,N//2)==2
    print("arbitrarily-long-family controls: 126 rank-two distinct prefixes")


def affine_controls():
    tests,distinct_alignment=0,0
    for E in ((1,2),(1,3,7),(1,2,4,6),(1,2,3,5,8)):
        for q in range(2, min(6,len(E)+2)):
            xs=[F(2*j*j+1,2**(j%3)) for j in range(1,q+1)]
            assert len(set(xs))==q
            for choices in product(E,repeat=q):
                ys=[(3*x+1)/2**e for x,e in zip(xs,choices)]
                aligned=all((ys[j]-ys[0])*(xs[1]-xs[0])==
                            (ys[1]-ys[0])*(xs[j]-xs[0]) for j in range(2,q))
                if aligned:
                    assert len(set(choices)) in (1,q)
                    distinct_alignment+=len(set(choices))==q
                tests+=1
    print(f"affine splitting assignments: {tests}; all-distinct aligned: {distinct_alignment}")


def count_and_budget_controls():
    rng=Random(2027)
    count=budget=0
    for _ in range(2500):
        d=rng.randint(1,15)
        K=rng.randint(2,100)
        es=[rng.randint(1,9) for _ in range(2*d+K+10)]
        T=rng.randint(d-1,9*d)
        check_count(es,d,K,T)
        count+=1
    for x in range(1,512,2):
        y,es=observe(x,100)
        H=0
        corr=F(1)
        recip=F(0)
        for i,e in enumerate(es):
            if y[i] in y[:i]:
                break
            H+=e
            corr*=F(3*y[i]+1,3*y[i])
            recip+=F(1,y[i])
            assert (1<<H)*y[i+1]==3**(i+1)*x*corr
            assert recip<=sum(F(1,2*j+1) for j in range(i+1))
            budget+=1
    print(f"window-count controls: {count}; distinct-prefix budget identities: {budget}")


def criterion_controls():
    # Use known finite first-return data only to avoid a huge central matrix.
    qualified=0
    for x in range(1,64,2):
        y,es=observe(x,500)
        try:
            a=y.index(1)
        except ValueError:
            continue
        d=a+1
        if d>7:
            continue
        for N in (64,128,256,512,1024,2048,4096,8192):
            K=N//2
            h=d-1
            if 2*d+K-2>N-d+1 or d+K-1>N-d:
                continue
            y,es=observe(x,N)
            H=sum(es[:2*d+K-2])
            T=3*h
            if finite_predicate(x,N,d,K,T,H):
                assert hankel_rank(y,d-1)==d
                assert hankel_rank(y,d)==d
                assert len(set(y))<len(y)
                check_count(es,d,K,T)
                qualified+=1
                break
    print(f"finite-criterion replay qualifying prefixes: {qualified}")


if __name__=="__main__":
    orbit_controls()
    periodic_word_controls()
    rank_two_source_controls()
    affine_controls()
    count_and_budget_controls()
    criterion_controls()
