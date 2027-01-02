#!/usr/bin/env python3
"""Finite positive-shadow compiler for arbitrarily long all-odd native runs."""
import functools
import sys
from fractions import Fraction as Q

def T(x):
    return (3*x+1)//2 if x%2 else x//2

@functools.lru_cache(None)
def suffix(r,K):
    # K = sum_{i=0}^{r-1} 2^i (2/3)^j_i; j nondecreasing.
    # Return a solution with least last j, or None (complete).
    if r==0:
        return () if K==0 else None
    if not 1<=K<(1<<r): return None
    best=None
    def dfs(i,last,res,word):
        nonlocal best
        if i==r:
            if res==0 and (best is None or word[-1]<best[-1]):best=word
            return
        if res<=0:return
        j=last; ratio=Q(2,3)**j
        remain=(1<<r)-(1<<i)
        # Once all remaining terms at j cannot fill the residual,
        # larger j are impossible as well. Thus each loop is finite.
        while remain*ratio>=res and (best is None or j<=best[-1]):
            v=(1<<i)*ratio
            if v<=res:
                dfs(i+1,j,res-v,word+(j,))
            j+=1;ratio*=Q(2,3)
    dfs(0,0,Q(K),())
    return best

@functools.lru_cache(None)
def path1(J):
    x=J;a=0;path=[(x,a)]
    seen=set()
    while x!=1:
        assert x>0 and x not in seen and len(path)<100000
        seen.add(x);a+=x%2;x=T(x);path.append((x,a))
    return tuple(path)

def catalogue(m):
    # Each row: m,J,d,l,r,s_min,max_z (0 denotes unbounded),j_i
    # Enumerate first d shortcut bits of the integer prototype J.
    for J in range(1,m+1,2):
        path=path1(J); d=1
        while True:
            if d<len(path):D,a=path[d]
            else:
                t=d-(len(path)-1)
                D=1 if t%2==0 else 2
                a=path[-1][1]+(t+1)//2
            if D==1 and (1<<d)-3**a>=m and (1<<(d+1))-3**(a+1)>=m:
                break
            for l in range(1,a+1):
                gap=(1<<d)-3**l
                if gap>=m-J: continue
                r=a-l
                K=3**r*(m+1)-(D+1)
                w=suffix(r,K)
                if w is None:continue
                s=r+(w[-1] if w else 0)
                maxz=0 if gap<0 else (m-J-1)//gap
                mod=1<<max(s,1)
                z0=(-(m+1)*pow(3**l,-1,mod))%mod or mod
                if maxz and z0>maxz:continue
                # Direct replay at the least allowed positive lift; also
                # check actual suffix parity, not merely endpoint equality.
                M=m+3**l*z0; y=(1<<d)*z0+J
                assert 0<y<M and M%mod==mod-1
                x=y;num=0;bits=[]
                for i in range(d+s):
                    bits.append(x%2);num+=x%2;x=T(x)
                native=M
                for i in range(s):assert native%2;native=T(native)
                assert x==native and num==s+l
                vi=0; ev=[]
                for b in bits[d:]:
                    if b:vi+=1
                    else:ev.append(vi)
                assert tuple(ev)==w
                yield (m,J,d,l,r,s,maxz,w)
            d+=1

def main():
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 255
    out=[]
    for m in range(limit+1):
        rows=sorted(catalogue(m))
        out+=rows
        if rows:
            minl=min(row[3] for row in rows)
            mins=min(row[5] for row in rows)
            broad=sum(row[6]==0 for row in rows)
        else:minl=mins=-1;broad=0
        print(m,len(rows),broad,minl,mins)
    print("prototype rows",len(out),"protected",sum(not any(row[0]==m for row in out) for m in range(limit+1)),file=sys.stderr)
    print("suffix cache",suffix.cache_info(),"positive starts",path1.cache_info(),file=sys.stderr)
    if len(sys.argv)>2:
        with open(sys.argv[2],'w') as f:
            for m,J,d,l,r,s,maxz,w in out:
                print(m,J,d,l,r,s,maxz,*w,file=f)

if __name__=='__main__':main()
