#!/usr/bin/env python3
"""Independent trajectory-index compiler: derive the unique m from each prefix.
Uses integer residuals rather than rational arithmetic for the even positions.
"""
from functools import lru_cache
import sys

@lru_cache(None)
def last_even(r,K):
    if r==0:return () if K==0 else None
    if not 1<=K<2**r:return None
    # At most 2^r-1 total initial weight and positions nondecreasing.
    # res = num/3**prev, the unused weight.
    @lru_cache(None)
    def go(i,prev,num):
        if i==r:return () if num==0 else None
        if num<=0:return None
        best=None
        j=prev; n=num
        while n <= ((1<<r)-(1<<i))*(1<<j):
            sub=n-(1<<(i+j))
            if sub>=0:
                rest=go(i+1,j,sub)
                if rest is not None:
                    candidate=(j,)+rest
                    if best is None or (candidate[-1],candidate)<(best[-1],best):best=candidate
            j+=1;n*=3
        return best
    return go(0,0,K)

def generate(P):
    rows=[]; sites=edges=0; maxprefix=0
    for J in range(1,P+1,2):
        D=J; d=a=0; seen=set()
        while True:
            # Stop only after reaching 1 and both parity phases are
            # provably beyond the difference limit, forever.
            if D==1 and 2**d-3**a>=P and 2**(d+1)-3**(a+1)>=P:break
            if D not in (1,2):
                assert D not in seen and d<100000
                seen.add(D)
            odd=D%2; a+=odd; d+=1
            D=(3*D+1)//2 if odd else D//2
            sites+=1
            for l in range(1,a+1):
                r=a-l
                if r==0:m=D;K=0
                else:
                    # K is an integer in [1,2^r-1]. Hence
                    # D+2 <=3^r(m+1)<= D+2^r; <3^r wide.
                    z3=3**r
                    m=(D+2+z3-1)//z3-1
                    K=z3*(m+1)-D-1
                    if not 1<=K<2**r:continue
                if not J<=m<=P:continue
                gap=2**d-3**l
                if gap>=m-J:continue
                w=last_even(r,K)
                if w is None:continue
                s=r+(w[-1] if w else 0)
                zcap=0 if gap<0 else (m-J-1)//gap
                mod=2**max(s,1)
                z0=((-m-1)*pow(3**l,-1,mod))%mod
                if not z0:z0=mod
                if zcap and z0>zcap:continue
                # Literal replay on z0 and a second large congruent z
                # whenever the smaller-source inequality permits it.
                for z in (z0,z0+mod*37):
                    if zcap and z>zcap:continue
                    M=m+3**l*z;y=2**d*z+J
                    assert y<M and y>0 and (M+1)%mod==0
                    x=M
                    for i in range(s):assert x%2;x=(3*x+1)//2
                    n=y;q=0
                    for i in range(s+d):
                        if n%2:q+=1;n=(3*n+1)//2
                        else:n//=2
                        edges+=1
                    assert n==x and q==s+l
                rows.append((m,J,d,l,r,s,zcap,*w))
            maxprefix=max(maxprefix,d)
    return sorted(rows),sites,edges,maxprefix

if __name__=='__main__':
    P=int(sys.argv[1]) if len(sys.argv)>1 else 511
    rows,sites,edges,maxprefix=generate(P)
    for row in rows:print(*row)
    matched={r[0] for r in rows}
    print('P',P,'rows',len(rows),'protected',P+1-len(matched),
          'protected-units',sum(m%3!=0 and m not in matched for m in range(P+1)),
          'prefix-visits',sites,'replayed-steps',edges,'max-prefix',maxprefix,
          'max-r',max((r[4] for r in rows),default=0),
          'max-s',max((r[5] for r in rows),default=0),
          'max-l',max((r[3] for r in rows),default=0),
          'finite-z',sum(r[6]>0 for r in rows),file=sys.stderr)
