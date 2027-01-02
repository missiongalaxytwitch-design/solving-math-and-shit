#!/usr/bin/env python3
"""Exact finite controls for Note 177a: integer paths and signed chains."""
from itertools import product, combinations
from collections import defaultdict
from random import Random

def red(a):
    b=[]
    for x in a:
        if not b or b[-1]!=x: b.append(x)
    if len(b)<3: return tuple(b)
    return (b[0],)+tuple(b[i] for i in range(1,len(b)-1)
                        if (b[i]-b[i-1])*(b[i+1]-b[i])<0)+(b[-1],)

def F(a,w):
    best=[0]*len(a)
    for d in w:
        m=best[0]
        out=[]
        for i,v in enumerate(a):
            m=max(m,best[i])
            out.append(m+v*d)
        best=out
    return max(best)

def subseq(a,b):
    p=0
    for x in b:
        if p<len(a) and x==a[p]: p+=1
    return p==len(a)

rng=Random(17701)
paths=list(product((-1,1),repeat=4))+[tuple(rng.randrange(-5,6) for _ in range(12)) for _ in range(8)]
nr=ns=0
reduced=set()
for length in range(1,6):
    for a in product(range(-2,3), repeat=length):
        b=red(a)
        assert red(b)==b
        if length<=4: reduced.add(b)
        for w in paths:
            assert F(a,w)==F(b,w)
            nr+=1
        w=paths[sum(x+2 for x in a)%len(paths)]
        for mask in range(1,1<<length):
            sub=tuple(a[i] for i in range(length) if mask>>i&1)
            assert subseq(sub,a) and F(sub,w)<=F(a,w)
            ns+=1
print("exact monotone reduction comparisons:",nr)
print("exact subsequence comparisons:",ns)

# Test whether different short reduced lists have distinct discrete signatures.
# A finite set of signatures is not the Brownian theorem.
classes=[sorted(reduced)]
for k in range(128):
    w=tuple(rng.randrange(-20,21) for _ in range(8+2*k))
    new=[]
    for cls in classes:
        if len(cls)==1:
            new.append(cls); continue
        z=defaultdict(list)
        for a in cls:z[F(a,w)].append(a)
        new.extend(z.values())
    classes=new
    if all(len(q)==1 for q in classes):
        break
print("reduced lists:",len(reduced),"distinct signatures:",len(classes),"integer paths used:",k+1)

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def chains(mats):
    d=len(mats[0])
    for n in range(1,d+1):
        for pi in combinations(range(d),n):
            signs=[]
            for i,j in zip(pi,pi[1:]):
                s={1 if A[i][j]>0 else -1 for A in mats if A[i][j]}
                if not s:break
                assert len(s)==1
                signs+=list(s)
            else:
                sig=1
                for s in signs:sig*=s
                yield pi,sig

def chainval(pi,w,mats):
    p=[1]+[0]*(len(pi)-1)
    for b in w:
        A=mats[b]
        p=[p[k]*A[i][i] + (p[k-1]*abs(A[pi[k-1]][i]) if k else 0)
           for k,i in enumerate(pi)]
    return p[-1]

A0=[[4,-2,0,1],[0,8,3,0],[0,0,2,-1],[0,0,0,4]]
A1=[[8,0,-2,0],[0,4,0,2],[0,0,8,-3],[0,0,0,4]]
mats=[A0,A1]
cc=list(chains(mats))
cells=0
for t in range(0,9):
    for w in product((0,1),repeat=t):
        P=eye(4)
        for b in w:P=mul(P,mats[b])
        Q=[[0]*4 for _ in range(4)]
        for pi,s in cc:Q[pi[0]][pi[-1]]+=s*chainval(pi,w,mats)
        assert P==Q
        cells+=16
print("signed sparse chains:",len(cc),"literal matrix entry comparisons:",cells)

# Two bidiagonal blocks with identical endpoint slopes but genuinely
# different reduced lists, and opposite readout signs.
mu=[5]*6
nu=[0,2,0,3,1,2]
mats=[]
for b in (0,1):
    A=[[0]*6 for _ in range(6)]
    for i in range(6):A[i][i]=1<<(mu[i]+(1-2*b)*nu[i])
    for i in (0,2,3,4):A[i][i+1]=1
    A[2][5]=1  # shortcut ties the other block but is dominated by the reversal
    mats.append(A)
x=[1,0,1,0,0,0]
v=[0,1,0,0,0,-1]
cc=list(chains(mats))
for prefix in ((),(1,),(0,0),(0,1)):
    y=[x]
    for b in prefix:y=mul(y,mats[b])
    y=y[0]
    entries=[]
    for pi,s in cc:
        coef=y[pi[0]]*v[pi[-1]]*s
        if coef:
            M=max(mu[i] for i in pi)
            a=tuple(nu[i] for i in pi if mu[i]==M)
            entries.append((M,a,coef))
    M=max(e[0] for e in entries)
    groups=defaultdict(list)
    for m,a,c in entries:
        if m==M:groups[red(a)].append((a,c))
    sinks=[a for a in groups if not any(a!=b and any(subseq(a,h) for h,c in groups[b]) for b in groups)]
    mixed=[a for a,q in groups.items() if min(c for h,c in q)<0<max(c for h,c in q)]
    assert (0,2) in mixed and not any(a in sinks for a in mixed)
    assert sinks==[(0,3,1,2)]
    assert all(c<0 for h,c in groups[sinks[0]])
    print("prefix",''.join(map(str,prefix)) or 'empty',"groups",len(groups),"dominated mixed",len(mixed),"sink",sinks[0],"sign -")
