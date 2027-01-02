#!/usr/bin/env python3
"""Exact controls for Note 175s. No float is used in the certified counts."""
from fractions import Fraction as Q
from math import comb
from itertools import product
from importlib.machinery import SourceFileLoader
from pathlib import Path

prior = SourceFileLoader("prior", str(Path(__file__).with_name("phase-transversal-packing.py"))).load_module()

def trace(x,k):
    y=x;s=0;out=[(x,0)]
    for i in range(k):
        r=3*y+1;b=r&-r;y=r//b;s+=b.bit_length()-1
        out.append((y,s))
    return out

def widths(k,J,c):
    return [J+(((1+min(i,k-i))**c)-1).bit_length() for i in range(k+1)]

def ballot(m,k,ds,fl):
    """Count odd x<=2^m whose short k-gap words meet the barrier."""
    assert k>=1 and len(ds)==k+1
    dp=[1]+[0]*(m-1)
    for i in range(1,k+1):
        cap=min(m-1,fl[i]+ds[i]+1)
        nd=[0]*m;acc=0
        for s in range(1,cap+1):
            acc+=dp[s-1];nd[s]=acc
        dp=nd
    return sum(v<<(m-s-1) for s,v in enumerate(dp))

def checks():
    L=14;ks=prior.klist(L);fl=[(3**i).bit_length()-1 for i in range(L+1)]
    N,K=prior.budget_pack(L)
    cases=classes=surv=0
    for m in range(3,L+1):
        X=1<<m
        orig=list(range(1,X,2))
        A={}
        for x in orig:
            y=x
            for _ in range(K[m]):y=prior.U(y)
            A.setdefault(y,x)
        A=set(A.values())
        for J in (1,2,4):
            if m<=J or ks[m-J]==0:continue
            k=ks[m-J]
            traces={x:trace(x,k) for x in orig}
            for c in (0,1,3,4):
                ds=widths(k,J,c);B=ballot(m,k,ds,fl)
                actual=sum(t[-1][1]<m and all(s<=fl[i]+ds[i]+1 for i,(_,s) in enumerate(t)) for t in traces.values())
                assert actual==B;cases+=1
                lo=[];bad=[];long=[];good=[]
                for x in A:
                    t=traces[x];y,s=t[-1]
                    if s>=m:assert y<=3**k<=1<<(m-J);long.append(x)
                    elif any(d<=m and z<=1<<(m-d) for (z,_),d in zip(t,ds)):lo.append(x)
                    elif (y<<s)>2*3**k*x:bad.append(x)
                    else:
                        assert all(sj<=fl[i]+ds[i]+1 for i,(_,sj) in enumerate(t))
                        good.append(x)
                assert len(long)<=N[m-J]
                for i,d in enumerate(ds):
                    if d>m:continue
                    z={traces[x][i][0] for x in A if traces[x][i][0]<=1<<(m-d)}
                    assert len(z)<=N[m-d]
                    r=set()
                    for y in z:
                        for _ in range(K[m]-i):y=prior.U(y)
                        assert y not in r;r.add(y)
                    assert K[m]-i>=K[m-d]
                assert len(lo)<=sum(N[m-d] for d in ds if d<=m)
                assert len(bad)<=k*(m+1)//2
                assert len(good)<=B
                assert len(A)==len(long)+len(lo)+len(bad)+len(good)
                classes+=1;surv+=len(good)
    print("literal short-word/barrier counts",cases,"finite-injection decompositions",classes,"remaining sample starts",surv)
    # Rational proxy for the exact change-of-measure identity. The proof uses
    # p=1/log_2(3), not this proxy; no approximation is used in the theorem.
    p=Q(5,8);beta=1/(2*(1-p));tests=0
    for k in range(1,6):
        for gaps in product(range(1,6),repeat=k):
            s=sum(gaps)
            assert Q(1,2**s)==p**k*(1-p)**(s-k)*((1-p)/p)**k*beta**s
            tests+=1
        for s in range(k,k+20):
            assert comb(s-1,k-1)*p**k*(1-p)**(s-k)==p*comb(s-1,k-1)*p**(k-1)*(1-p)**(s-k)
    print("exact rational tilt controls",tests,"negative-binomial atom controls",100)

def recurrence(L,B):
    # Unrestricted / supplied floor avoided by the entire forward orbits.
    # The finite budget sufficient for both split recurrences is K_m.
    ks=prior.klist(L);fl=[(3**i).bit_length()-1 for i in range(L+1)]
    old=[int(B<1)];new=old.copy();best=[]
    for m in range(1,L+1):
        X=1<<m
        if X<=B:old.append(0);new.append(0);continue
        triv=X//2-(B+1)//2
        counts=prior.floor_counts(m,B) if B else prior.ordinary_counts(m)
        suf=prior.suffix(counts)
        old.append(min([triv]+[old[l]+suf[ks[l]+1] for l in range(m)]))
        z=min([triv]+[new[l]+suf[ks[l]+1] for l in range(m)])
        for J in range(1,min(9,m)):
            k=ks[m-J]
            if k==0:continue
            e=0 if B and k<=2*B else k*(m+1)//2
            for c in (0,1,2,3,4):
                ds=widths(k,J,c)
                cost=new[m-J]+sum(new[m-d] for d in ds if d<=m)+e+ballot(m,k,ds,fl)
                if cost<z:z=cost;best.append((m,J,c))
        new.append(z)
        assert 0<=z<=old[m]
    # This all-l recurrence also has the same sufficient K_m budget: k_l<=k_(m-1).
    print("supplied floor",B,"strict improvements",sum(a>b for a,b in zip(old,new)),"last winning barrier",best[-1:] or None)
    for m in (16,32,64,72,80,100,128):
        if m<=L:print("height",m,"old",old[m],"new",new[m])
    return old,new

if __name__=="__main__":
    checks()
    recurrence(128,0)
    recurrence(128,1<<71)
