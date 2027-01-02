#!/usr/bin/env python3
"""Exact border/period tests for shortcut bits and arbitrary positive odd gaps."""
from itertools import product
from math import gcd
from collections import Counter
import random

def borders(w):
    # All positive borders, including the full word.
    pi=[0]*len(w)
    for i in range(1,len(w)):
        j=pi[i-1]
        while j and w[j]!=w[i]: j=pi[j-1]
        if w[j]==w[i]: j+=1
        pi[i]=j
    ans=[]; j=len(w)
    while j:
        ans.append(j); j=pi[j-1]
    return ans

def aff(w,odd):
    H,J,C=0,0,0
    for v in w:
        if odd or v:
            J+=1; C=3*C+(1<<H)
        H+=v if odd else 1
    return H,J,C

def realize(w,odd,d=1,lift=0,signed=False):
    H,J,C=aff(w,odd); mod=1<<(H+int(odd))
    target=(1<<H) if odd else 0
    a=(target*d-C*d)*pow(3**J,-1,mod)%mod
    a=(a if signed else a or mod)+lift*mod
    return replay(w,odd,a,d)

def replay(w,odd,a,d=1):
    st=[a]
    for v in w:
        if odd:
            assert a%2==1
            n=3*a+d
            assert n%(1<<v)==0 and (n>>v)%2==1
            a=n>>v
        else:
            assert a%2==v
            a=(3*a+d)//2 if v else a//2
        st.append(a)
    return st

def period(w,p):
    return all(w[i]==w[i-p] for i in range(p,len(w)))

def check(w,odd,st,stats,d=1):
    n=len(w); B=borders(w)
    # Direct independent factor comparison.
    assert B==[b for b in range(n,0,-1) if w[:b]==w[n-b:]]
    S=abs(st[0])+d
    h=(S-1).bit_length() # ceil(log2(S))
    cost=[0]
    for v in w: cost.append(cost[-1]+(v if odd else 1))
    stats['words']+=1; stats['borders']+=len(B)-1
    # Every pair, not only consecutive links.
    for i,b in enumerate(B):
        for c in B[i+1:]:
            t=b-c
            assert w[:c]==w[t:b] and cost[b]==cost[t]+cost[c]
            H,J,C=aff(w[:t],odd)
            D=(3**J-(1<<H))*st[0]+d*C
            assert D==(st[t]-st[0])*(1<<H)
            assert D%(1<<(cost[b]+int(odd)))==0
            stats['nested pairs']+=1
            if not D:
                assert st[t]==st[0]
                stats['zero pairs']+=1
            else:
                assert (1<<(cost[b]+int(odd)))<=abs(D)
                if min(st[0],st[t])>0:
                    # Shortcut and odd clock have the same all-up envelope.
                    assert (1<<(cost[c]+int(odd)+t))<=3**t*S
                    assert (1<<(b+int(odd)))<=3**t*S
                    assert 8*(c-h+int(odd))<=3*(b-h+int(odd))
                    if odd:
                        assert 8*(cost[c]-h+1)<=3*(cost[b]-h+1)
                    stats['positive bounds']+=1
                else:
                    assert (1<<(cost[c]+int(odd)+t))<=2*3**t*S
                stats['nonzero pairs']+=1
    # Deduce difference periods and gcd, for every pivot border and
    # every nonempty bounded-spread cluster of later periods.
    P=[n-b for b in B[1:]]+[n]
    for i,p in enumerate(P):
        m=n-p
        ds=[q-p for q in P[i+1:] if 2*(q-p)<=m]
        if not ds: continue
        g=0
        for t in ds:
            assert period(w[:m],t)
            g=gcd(g,t)
        assert g and period(w[:m],g)
        assert ds==list(range(g,m//2+1,g))
        if len(ds)>=3:
            sparse=ds[-2:]
            g2=gcd(*sparse)
            assert period(w[:m],g2)
            if g2<min(sparse): stats['strict gcd on sparse selection']+=1
        H,J,C=aff(w[:g],odd)
        q=(1<<H)-3**J
        D=q*st[0]-d*C
        assert D%(1<<(cost[m]+int(odd)))==0
        stats['gcd clusters']+=1
        if len(ds)>1: stats['multiple differences']+=1
        assert g==min(ds)
        if D:
            assert (1<<(cost[m]+int(odd)))<=abs(D)
            stats['nonzero gcd tests']+=1
        else:
            assert st[g]==st[0]
            stats['zero gcd tests']+=1

def actual(seed,odd,N):
    w=[]; st=[seed]; x=seed
    for i in range(N):
        if odd:
            n=3*x+1; a=(n & -n).bit_length()-1; x=n>>a
        else:
            a=x%2; x=(3*x+1)//2 if a else x//2
        w.append(a); st.append(x)
    return tuple(w),st

def main():
    a=Counter()
    for n in range(1,15):
        for w in product(range(2),repeat=n):
            check(w,False,realize(w,False),a)
    print('all binary words:',dict(a),flush=True)
    b=Counter()
    for n in range(1,10):
        for w in product(range(1,4),repeat=n):
            check(w,True,realize(w,True),b)
    print('all gap words on 1,2,3:',dict(b),flush=True)
    c=Counter()
    # Real orbits: use every prefix through first repeat, plus longer
    # windows to test exact equalities in known cycle.
    for seed in range(1,4097):
        for odd in [False,True]:
            if odd and seed%2==0: continue
            w,st=actual(seed,odd,100)
            seen=set()
            first=next((i for i,x in enumerate(st) if x in seen or seen.add(x)),len(st))
            for n in sorted({min(first-1,100),min(first,100),50,100}):
                if n>0: check(w[:n],odd,st[:n+1],c)
    print('literal integer orbit windows:',dict(c),flush=True)
    # Long periodic and perturbed-period fixtures, including unbounded
    # positive gaps and signed rational numerators on the shortcut clock.
    rng=random.Random(1750); f=Counter(); s=Counter()
    fixtures=[(1,)*20+(0,)+(1,)*79,(1,1,0)*24+(0,1)+(1,1,0)*24,(1,)*120,(0,1)*60]
    for _ in range(60):
        p=tuple(rng.randrange(2) for _ in range(rng.randrange(1,12)))
        fixtures.append(p*rng.randrange(5,20)+tuple(rng.randrange(2) for _ in range(9))+p*rng.randrange(5,20))
    for i,w in enumerate(fixtures):
        check(w,False,realize(w,False,lift=i%3),f)
        for d in [3,5,7]:
            check(w,False,realize(w,False,d=d,lift=-1,signed=True),s,d)
        g=tuple(1+v*(1+i%61) for v in w)
        check(g,True,realize(g,True,lift=i%3),f)
    print('long binary and arbitrary-gap fixtures:',dict(f),flush=True)
    print('signed rational shortcut fixtures:',dict(s),flush=True)
    # A height-only separation fixture: no individual full-period
    # exact absolute-size bound vetoes x=1, but the shorter period does.
    w=fixtures[0]; n=len(w); x=1
    P=[n-b for b in borders(w)[1:]]
    assert P==list(range(80,100))
    for p in P:
        H,J,C=aff(w[:p],False)
        assert abs(((1<<H)-3**J)*x-C)>=1<<n
    H,J,C=aff(w[:1],False)
    assert 0<abs(((1<<H)-3**J)*x-C)<1<<20
    print('height-only separation: 1^20 0 1^79, x=1, all 20 full-period heights pass; difference period 1 at prefix length 20 vetoes',flush=True)

if __name__=='__main__': main()
