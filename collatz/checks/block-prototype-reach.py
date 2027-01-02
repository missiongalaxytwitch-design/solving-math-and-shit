#!/usr/bin/env python3
"""Upper/lower closure for concatenations of independently certified blocks."""
from collections import deque
from functools import lru_cache
from fractions import Fraction as F
import sys
import importlib
N=importlib.import_module('block-cone-certify')
WLIST=((1,),(1,2),(1,1,2,2),(1,1,1,1,2,1,3),(1,1,1,2,1,1,3))
DATA=[]
for W in WLIST:
    n,S,X=N.native(W);DATA.append((W,n,S,X))
def cone(d,c):
    return c==0 if d==0 else d>0 and 0<c<=5*((1<<d)-1) and c%2==1

@lru_cache(None)
def transitions(p,idx,D,method='literal'):
    d,c=p;W,n,S,X=DATA[idx];q=len(W);Bmax=S+D-d
    if Bmax<q:return ()
    ans=[]
    if method=='literal':
        def walk(i,G,y,B):
            if i==q:
                dd=d+G-S;cc=y-(1<<dd)*n if dd>=0 else None
                assert dd>=0 and cone(dd,cc),(p,W,B,dd,cc)
                ans.append(((dd,cc),tuple(reversed(B))));return
            if y%3==0:return
            for b in range(1 if y%3==2 else 2,Bmax-G-(q-i-1)+1,2):
                v=(2**b*y-1)//3;assert v>0 and v%2
                walk(i+1,G+b,v,B+(b,))
        walk(0,0,2**d*X[0]+c,())
    else:
        A=W[::-1]
        def walk(i,G,dd,cc,B):
            if i==q:
                assert dd>=0 and cc.denominator==1 and cone(dd,int(cc))
                ans.append(((dd,int(cc)),tuple(reversed(B))));return
            x=X[i];y=N.pow2(dd)*x+cc
            assert y.denominator==1 and y>0
            y=int(y)
            if y%3==0:return
            for b in range(1 if y%3==2 else 2,Bmax-G-(q-i-1)+1,2):
                dp=dd+b-A[i]
                cp=(N.pow2(dp)+2**b*cc-1)/3
                v=N.pow2(dp)*X[i+1]+cp
                assert v.denominator==1 and v>0 and int(v)%2
                walk(i+1,G+b,dp,cp,B+(b,))
        walk(0,0,d,F(c),())
    # Multiple rival words for the same state: choose a deterministic witness.
    best={}
    for v,B in ans:
        if v not in best or B<best[v]:best[v]=B
    return tuple(sorted(best.items()))

def close(D,seeds,method):
    vis={p:None for p in seeds};q=deque(vis);edges=0
    while q:
        p=q.popleft()
        for idx,(W,n,S,X) in enumerate(DATA):
            for u,B in transitions(p,idx,D,method):
                edges+=1
                if u not in vis:vis[u]=(p,W,B);q.append(u)
    return vis,edges

def incoming(D,method):
    out=set()
    for idx,(W,n,S,X) in enumerate(DATA):
        for d in range(D+1,D+(S-len(W))+1):
            for c in range(1,5*((1<<d)-1)+1,2):
                for u,_ in transitions((d,c),idx,D,method):out.add(u)
    return out

def word(p,lower):
    W=[];B=[]
    while p!=(0,0):
        p,w,b=lower[p];W+=w;B+=b
    return W,B

if __name__=='__main__':
    rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
    query={r[4:6] for r in rows};D=int(sys.argv[2]);assert all(d<=D for d,c in query)
    method=sys.argv[3] if len(sys.argv)>3 else 'literal'
    I=incoming(D,method);L,le=close(D,[(0,0)],method);U,ue=close(D,[(0,0),*I],method)
    assert L.keys()<=U.keys()
    print('D',D,'method',method,'lower',len(L),'upper',len(U),'incoming',len(I),
          'edges',le,ue,'queries',len(query),'yes',len(query&L.keys()),'no',len(query-U.keys()),
          'ambig',len((query&U.keys())-L.keys()))
    rl=[r for r in rows if r[4:6] in L];ru=[r for r in rows if r[4:6] in U]
    yes={r[0] for r in rl};maybe={r[0] for r in ru}
    print('realizable rows',len(rl),'possible rows',len(ru),'yes prototypes',len(yes),
          'protected',8192-len(maybe),'ambiguous',len(maybe-yes),
          'protected units',sum(m%3!=0 and m not in maybe for m in range(8192)))
    if len(sys.argv)>4:
        with open(sys.argv[4],'w') as f:
            for p in sorted(query&L.keys()):
                W,B=word(p,L)
                print(*p,''.join(map(str,W)) if W else '-',
                      ','.join(map(str,B)) if B else '-',file=f)
        with open(sys.argv[4]+'.sets','w') as f:
            for label,ST in (('L',L),('U',U),('I',I)):
                for p in sorted(ST):print(label,*p,file=f)
