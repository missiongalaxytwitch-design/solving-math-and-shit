#!/usr/bin/env python3
"""Exact controls for the higher-ternary projection and binary source mark."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter

def projection():
    rows=words=checks=0
    for n in range(1,6):
        B=3**(n-1)
        for v in range(n,n+5):
            for b in range(1,4):
                M=3**b;q=B*M;hist=Counter();base=Counter();cs=[]
                iv=pow(2**v,-1,q)
                for pos in combinations(range(1,v),n-1):
                    c0=sum(3**j*2**(v-i) for j,i in enumerate(pos))*iv%q
                    cn=(c0+B*iv)%q
                    cs.append(c0);hist[cn]+=1;base[c0%B]+=1
                for a in sorted({0,1,M//2,M-1}):
                    signed=Counter()
                    for c0 in cs:
                        for y in range(c0%B,q,B):
                            x=((y-c0)//B)*pow(2,v-1,M)%M
                            signed[y]+=M*int(x==a)-1
                    shift=B*(2*iv*a-iv)%q
                    for y in range(q):
                        assert signed[y]==M*hist[(y-shift)%q]-base[y%B]
                        checks+=1
                rows+=1;words+=len(cs)
    print('higher-ternary projection rows',rows,'words',words,'exact residue identities',checks)

def T(x):
    return x//2 if x%2==0 else (3*x+1)//2
def binary_prefix():
    cases=0;inverse=0
    for a in range(1,10):
        mod=1<<a
        for z in range(1,mod,2):
            y=z;r=0;w=Q(1)
            for _ in range(a):
                if y&1:w*=Q(3*y,3*y+1);r+=1
                y=T(y)
            G=Q(3**r,mod);C=Q(y)-G*z
            assert w/z==G/y
            for b in range(4):
                M=3**b;q=3**(r+b)
                for x in (z,z+mod,z+13*mod,z+127*mod):
                    Y=x
                    for _ in range(a):Y=T(Y)
                    assert Q(Y)==G*x+C
                    yc=(C+G*(x%M))
                    assert ((int(yc*mod)*pow(mod,-1,q))-Y)%q==0
                    back=(Q(Y)-C)/G
                    assert back==x
                    cases+=1
            # Positivity and unique word reconstruction for each eligible y.
            q=3**r;res=int(C*mod)*pow(mod,-1,q)%q
            for Y in (res+q,res+2*q,res+3*q):
                x=(Q(Y)-C)/G
                if x>0:
                    assert x.denominator==1 and int(x)%mod==z
                    X=int(x)
                    for _ in range(a):X=T(X)
                    assert X==Y;inverse+=1
    print('binary-prefix CRT and weight controls',cases,'inverse positivity/parity replays',inverse)

G=1<<58
def step(lo,hi):
    q=len(lo)*3;L=2*q//3
    a=[0]*q;b=[0]*q;b[1]=3*max(hi)
    for _ in range(max(2,(90+L-1)//L+1)):
        z=1
        for _ in range(L):
            y=(z+(z&1)*q)//2;j=(z-1)//3
            u=a[z]+(3*lo[j] if z%3==1 else 0)
            v=b[z]+(3*hi[j] if z%3==1 else 0)
            a[y]=u//2;b[y]=(v+1)//2;z=y
        assert z==1
    assert all(x<=y for x,y in zip(a,b))
    for y in range(q):
        if y%3==0:assert a[y]==b[y]==0;continue
        z=2*y%q;j=(z-1)//3
        assert 2*a[y]<=a[z]+(3*lo[j] if z%3==1 else 0)
        assert 2*b[y]>=b[z]+(3*hi[j] if z%3==1 else 0)
    return a,b
def marked_table():
    # Marking source residue s mod 3 gives a seed density indicator at
    # conductor 1; exact interval affine iteration increases conductor.
    marks=[([G*int(i==s) for i in range(3)],[G*int(i==s) for i in range(3)]) for s in range(3)]
    lo=hi=[G];targets=(1,5,7,17,97);scale=10**9
    for k in range(1,10):
        lo,hi=step(lo,hi);marks=[step(*p) for p in marks]
        q=len(lo)
        for a,b in marks:
            assert sum(a)<=q*G<=sum(b)
        # Sum marked cylinders at higher conductor reproduces unmarked one
        # at each of its 3 lifts.
        for i in range(3*q):
            assert sum(p[0][i] for p in marks)<=hi[i%q]
            assert sum(p[1][i] for p in marks)>=lo[i%q]
        print('depth',k,'target mark-0 fraction x1e9',
             ' '.join(f'{marks[0][0][N%(3*q)]*scale//hi[N%q]}:{-(-marks[0][1][N%(3*q)]*scale//lo[N%q])}' for N in targets))
    print('target order',*targets)

if __name__=='__main__':
    projection();binary_prefix();marked_table()
