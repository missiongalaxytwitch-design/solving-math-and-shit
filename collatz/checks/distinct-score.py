"""Exact certificate for the distinct-visit reciprocal-product gap.

The all-start gap also uses the published verification below 2**71.
This checker does not reproduce that large computation. Its own orbit
controls use only the explicit cutoffs given below.
"""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
import argparse

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def cert(M=71,L=512):
    powers=[1]
    while powers[-1]<=2**L:
        powers.append(powers[-1]*3)
    N=[1]; O=[1]
    row=[1]
    for m in range(1,L+1):
        prev=row
        row=[1]+[a+b for a,b in zip(prev,prev[1:])]+[1]
        assert len(row)==m+1
        n=2**m; o=2**(m-1)
        for r in range(1,min(3,m)+1):
            j=bisect_right(powers,2**(m-r))
            a=sum(row[j:])
            b=sum(prev[j-1:])
            # Independent binomial formula.
            jj=next(k for k in range(m+1) if 3**k>2**(m-r))
            assert jj==j
            assert a==sum(comb(m,k) for k in range(j,m+1))
            assert b==sum(comb(m-1,k-1) for k in range(j,m+1))
            if m<=12:
                words=[w for w in product((0,1),repeat=m) if 3**sum(w)>2**(m-r)]
                assert a==len(words) and b==sum(w[0] for w in words)
            n=min(n,N[m-r]+m+a)
            o=min(o,N[m-r]+m+b)
        N.append(n); O.append(o)
    rho=F(39,40); q=2*rho
    assert 3**5<2**8 and F(3,2)**8<32*rho**8
    # Use the all-site bound N_m <= 8*(2*rho)**m for dates > L.
    assert 1+3*q/(q-1)<8 and q>F(3,2)
    finite=sum((F(O[m],3*2**m) for m in range(M+1,L+1)),F(0))
    tail=F(8,3)*rho**(L+1)/(1-rho)
    bound=finite+tail
    # ln(5/4) > 1/4-(1/4)**2/2 = 7/32.
    assert bound<F(107,500)<F(7,32)
    print("summed levels",M+1,L,"finite",float(finite),
          "analytic tail upper",float(tail),"total upper",float(bound),flush=True)
    return N,O

def path(x):
    out=[]; seen=set()
    while x not in seen:
        assert len(out)<10000
        seen.add(x); out.append(x); x=T(x)
    return out,x

def controls(N,O):
    for v in (1,2,3,27,703,871,6171,77031,837799,2**127-1):
        p,repeat=path(v)
        assert 1 in p and 2 in p and repeat in (1,2)
        S=F(1); S1=F(1)
        for x in p:
            if x&1:
                S*=F(3*x,3*x+1)
        for x in p[:p.index(1)]:
            if x&1:
                S1*=F(3*x,3*x+1)
        assert S==S1*F(3,4) and S<=F(3,4)
        for m in range(min(len(N),max(p).bit_length()+1)):
            assert sum(x<=2**m for x in p)<=N[m]
            assert sum(x<=2**m and x&1 for x in p)<=O[m]
    print("distinct-site controls passed on ten complete paths",flush=True)

def census(X,Y):
    targets=list(range(1,Y+1,2))
    bits={v:1<<i for i,v in enumerate(targets)}
    memo={1:(1,1),2:(1,1)}
    def hit(x):
        p=[]; seen=set()
        while x not in memo:
            assert x not in seen and len(p)<10000
            seen.add(x); p.append(x); x=T(x)
        first,mask=memo[x]
        for v in reversed(p):
            if v in bits:
                first=v; mask|=bits[v]
            memo[v]=(first,mask)
        return first,mask
    first=Counter(); hist=Counter()
    for x in range(1,X+1):
        v,mask=hit(x)
        first[v]+=1; hist[mask]+=1
    counts={v:sum(n for m,n in hist.items() if m&bits[v]) for v in targets}
    incoming=defaultdict(list)
    for v in targets:
        w=hit(T(v))[0]
        if w!=v:
            incoming[w].append(v)
        else:
            assert v==1
    for v in targets:
        assert counts[v]-sum(counts[w] for w in incoming[v])==first[v]
    # Direct replay independently of the memo and the forest.
    for x in range(1,X+1,max(1,X//257)):
        p,_=path(x)
        hits=[v for v in p if v in bits]
        assert hits and hit(x)==(hits[0],sum(bits[v] for v in hits))
    assert sum(first.values())==X
    # Exact first moment of the additive reciprocal loss budget.
    weight={v:F(1,3*v+1) for v in targets}
    raw=sum((weight[v]*counts[v] for v in targets),F(0))
    atom=F(0)
    for v,n in first.items():
        m=hit(v)[1]
        atom+=n*sum((weight[w] for w in targets if m&bits[w]),F(0))
    assert raw==atom
    # Exact product law in two independent ways: per membership pattern,
    # and per first arrival in the finite target set.
    def score(m):
        z=F(1)
        for v in targets:
            if m&bits[v]:
                z*=F(3*v,3*v+1)
        return z
    h1=Counter();h2=Counter()
    for m,n in hist.items():
        h1[score(m)]+=n
    for v,n in first.items():
        h2[score(hit(v)[1])]+=n
    assert h1==h2
    print("sample",X,"target ceiling",Y,"positive first-hit atoms",len(first),
          "distinct products",len(h1),"mean reciprocal loss",float(raw/X),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cutoff",type=int,default=65536)
    args=p.parse_args()
    N,O=cert()
    controls(N,O)
    census(args.cutoff,255)
    census(args.cutoff,1023)
