#!/usr/bin/env python3
"""Exact killed binary inverse rows and signed-source Green algebra."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

def T(n):return n//2 if n%2==0 else (3*n+1)//2
def c(n):return F(1) if n%2==0 else F(3*n,3*n+1)
def rows(N,P):
    out=[{N:(0,F(1,N))}]
    defects=[]
    for p in range(1,P+1):
        cur={}
        for y,(q,w) in out[-1].items():
            pre=[(2*y,q,w/2)]
            if y%3==2:pre.append(((2*y-1)//3,q+1,3*w/2))
            for x,r,v in pre:
                if x==N: defects.append((p,r,v));continue
                assert x>0 and x not in cur and T(x)==y
                assert v==c(x)*w*y/x
                cur[x]=(r,v)
        out.append(cur)
    return out,defects

def bcoef(p,q):return F(comb(p,q),1<<p) if 0<=q<=p else F(0)

def checks():
    counts=0;green=0;mark=0;returnrows=[]
    for N in [1,2,5,7,11,27,41]:
        P=19;out,defects=rows(N,P);returnrows.extend((N,*d) for d in defects)
        M=defaultdict(F);B=defaultdict(F);E=defaultdict(F);E[0,0]=F(1,N)
        for p,row in enumerate(out):
            for x,(q,w) in row.items():
                M[p,q]+=w;B[p,q]+=(3*(x%3==2)-1)*w;counts+=1
        for (p,q),w in B.items():
            if p<P:E[p+1,q+1]+=w/2
        for p,q,w in defects:E[p,q]-=w
        for p in range(P+1):
            for q in range(p+1):
                assert M[p,q]==(M[p-1,q]+M[p-1,q-1])/2+E[p,q]
                explicit=sum((w*bcoef(p-j,q-r) for (j,r),w in E.items() if j<=p),F(0))
                assert explicit==M[p,q];green+=1
        # Fixed binary prefixes and ternary marks: inverse of exact affine map,
        # with finite deletion of roots crossed in prefix.
        for a in [1,2,3,4]:
            for u in range(1,1<<a,2):
                v=u;G=F(1);C=F(0);r=0
                for _ in range(a):
                    if v%2:r+=1;G*=F(3,2);C=F(3,2)*C+F(1,2)
                    else:G/=2;C/=2
                    v=T(v)
                for p in [a,a+1,8,12,19]:
                    direct=defaultdict(F);inv=defaultdict(F)
                    for x,(q,w) in out[p].items():
                        if x%(1<<a)==u:direct[q,x%9]+=w
                    for y,(q,w) in out[p-a].items():
                        x=(F(y)-C)/G
                        if x.denominator!=1 or x<=0:continue
                        x=int(x)
                        if x%(1<<a)!=u:continue
                        z=x;hit=False
                        for i in range(a):
                            if z==N:hit=True
                            z=T(z)
                        assert z==y
                        if not hit:inv[q+r,x%9]+=G*w
                    assert direct==inv;mark+=1
    print('exact killed inverse source records',counts)
    print('exact two-clock recurrence and explicit Green coefficients',green)
    print('exact binary prefix and marked inverse row comparisons',mark)
    print('cycle-return corrections',[(N,p,q,str(v)) for N,p,q,v in returnrows])

def synthetic():
    # finite signed forcing; compare full binomial row with total charge times canonical law
    E={(0,0):F(1),(2,1):F(-1,7),(4,3):F(2,7),(7,2):F(1,13)}
    mu=sum(E.values())
    for p in [20,50,100,250,500]:
        arr=[sum((w*bcoef(p-j,q-r) for (j,r),w in E.items()),F(0)) for q in range(p+1)]
        assert sum(arr)==mu
        err=sum((abs(x-mu*bcoef(p,q)) for q,x in enumerate(arr)),F(0))
        # Unimodality bounds fixed shifts; a length-j lag is convolution of j Bernoulli bits.
        # Shift q-r vs original may cost at most r+j adjacent shifts.
        bound=2*sum((abs(w)*(r+j)*bcoef(p-j,(p-j)//2) for (j,r),w in E.items()),F(0))
        assert err<=bound
        print('synthetic signed forcing p',p,'l1 error upper x1e6',-(-(err*10**6).numerator//(err*10**6).denominator))
    # Exact geometric resolvent: shifted-geometric kernel convolution formula.
    for q in range(1,9):
        for p in range(q,39):
            lhs=sum((F(1,1<<j)*F(comb(p-j-1,q-2),1<<(p-j))
                     for j in range(1,p-q+2)),F(0)) if q>=2 else F(1,1<<p)
            assert lhs==F(comb(p-1,q-1),1<<p)
    print('exact negative-binomial convolution coefficients 276')

if __name__=='__main__':checks();synthetic()
