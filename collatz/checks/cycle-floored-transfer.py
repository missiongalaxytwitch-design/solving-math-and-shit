#!/usr/bin/env python3
"""Exploratory interval-state cap for Note 174u.
Finite source bins: exact congruence lifts and maximum of the permitted
local mass. Unbounded source bin uses a conservative trivial cap.
This is a relaxation; it does not certify actual longer paths.
"""
from fractions import Fraction as Q
from bisect import bisect_right
from random import Random

F=2**71
H=2**80
def ceildiv(a,b):return -(-a//b)
def v2(a):return (a&-a).bit_length()-1

def build(F,H,N):
    # Bin endpoints inclusive lower, exclusive upper, last bin unbounded.
    starts=sorted({F+1,H,*[F*N//j+1 for j in range(1,N) if F*N//j+1<H]})
    assert starts[0]==F+1 and starts[-1]==H
    m=len(starts); tail=m-1
    # Weight cap encoded as exact rational maximum; None for impossible finite source.
    mat=[[None]*m for _ in range(m)]
    winners=[[None]*m for _ in range(m)]
    dc=pc=0
    for d in range(1,H.bit_length()):
        D=1<<d; P=3**d; r=Q(D,P)
        ma=H//D
        if ma<1:break
        hiP=P*ma-1
        bmax=(hiP//(F+1)).bit_length()-1
        for b in range(1,bmax+1):
            B=1<<b; mod=B*2
            ar=pow(P,-1,mod)*(1+B)%mod
            lowx=max(F+1,2*F+3) if b>=2 else F+1
            lowy=max(F+1,3*F//2+1) if b%2==0 else F+1
            amin=max(ceildiv(lowx+1,D),ceildiv(B*lowy+1,P))
            amax=ma
            if amin>amax: continue
            first=amin+(ar-amin)%mod
            if first>amax:continue
            dc+=1
            # Partition the allowed a-progression into source & target bins.
            for i in range(bisect_right(starts,D*first-1)-1,tail):
                l=max(amin,ceildiv(starts[i]+1,D))
                u=min(amax,starts[i+1]//D)
                a=l+(ar-l)%mod
                if a>u:continue
                aa=u-(u-ar)%mod
                ymin=(P*a-1)//B
                ymax=(P*aa-1)//B
                for j in range(bisect_right(starts,ymin)-1,bisect_right(starts,ymax)):
                    v=max(l,ceildiv(starts[j]*B+1,P))
                    w=u if j==tail else min(u,((starts[j+1]-1)*B+1)//P)
                    a=v+(ar-v)%mod
                    if a>w:continue
                    x=D*a-1
                    y=(P*a-1)//B
                    assert starts[i]<=x<starts[i+1] and starts[j]<=y and (j==tail or y<starts[j+1])
                    assert v2(x+1)==d and v2(P*a-1)==b
                    val=Q(F,x)*(1-r)
                    if mat[i][j] is None or val>mat[i][j]:
                        mat[i][j]=val
                        winners[i][j]=(x,d,b,y)
                    pc+=1
    # Unbounded source tail: safe trivial bound, no feasibility claim.
    for j in range(m):mat[tail][j]=Q(F,H)
    return starts,mat,winners,dc,pc

def brute(F,H,starts):
    m=len(starts)
    mat=[[None]*m for _ in range(m)]
    for x in range(F+1,H):
        if x%2==0:continue
        d=v2(x+1);a=(x+1)>>d;P=3**d*a-1;b=v2(P);y=P>>b
        if y<=F or b>=2 and x<=2*F+1 or b%2==0 and y<=3*F//2:continue
        i=bisect_right(starts,x)-1;j=bisect_right(starts,y)-1
        val=Q(F,x)*(1-Q(2,3)**d)
        if mat[i][j] is None or val>mat[i][j]:mat[i][j]=val
    for j in range(m):mat[-1][j]=Q(F,H)
    return mat

def cluster_caps(mat,L):
    # Starts are finite bins; final edge must arrive at tail.
    # b_s maximum for s finite consecutive minima, including final W.
    n=len(mat)-1
    D=[mat[i][n] for i in range(n)]
    caps=[]
    for s in range(1,L+1):
        caps.append(max(v for v in D if v is not None))
        D=[max((mat[i][j]+D[j] for j in range(n) if mat[i][j] is not None and D[j] is not None),default=None) for i in range(n)]
    return caps

def pair_build(F,H,N):
    starts=sorted({F+1,H,*[F*N//j+1 for j in range(1,N) if F*N//j+1<H]})
    m=len(starts);tail=m-1
    mat=[[None]*m for _ in range(m)]
    win=[[None]*m for _ in range(m)]
    # Precompute individual run-pair records allowed by the size of each source.
    runs=[]
    for e in range(1,H.bit_length()):
        E=1<<e;R=3**e;ma=H//E
        if ma<1:break
        fmax=((R*ma-1)//(F+1)).bit_length()-1
        for f in range(1,fmax+1):
            G=1<<f
            low=max(F+1,2*F+3) if f>=2 else F+1
            zl=max(F+1,3*F//2+1) if f%2==0 else F+1
            lo=max(low,ceildiv(E*G*zl+E,R)-1)
            cr=pow(R,-1,2*G)*(1+G)%(2*G)
            yr=E*cr-1
            # Require at least one y in [lo,H-1].
            first=lo+(yr-lo)%(2*E*G)
            if first>=H:continue
            runs.append((e,f,E,R,G,lo,yr,2*E*G,Q(E,R)))
    calls=hits=pieces=0
    bitlimit=4*H.bit_length()+10
    invmod=1<<bitlimit
    for d,b,D,P,B,lo,xr,xmod,r in runs:
        ainv=pow(P,-1,invmod)
        # x residue already enforced by the next congruence.
        xl=lo
        yl=max(F+1,3*F//2+1) if b%2==0 else F+1
        yu=H-1
        amin=max(ceildiv(xl+1,D),ceildiv(B*yl+1,P))
        amax=min(H//D,(B*yu+1)//P)
        if amin>amax:continue
        for e,f,E,R,G,lo2,yr,ymod,r2 in runs:
            calls+=1
            l=max(amin,ceildiv(B*lo2+1,P))
            if l>amax:continue
            mod=B*ymod
            assert mod<=invmod
            ar=((1+B*yr)*ainv)&(mod-1)
            first=l+(ar-l)%mod
            if first>amax:continue
            hits+=1
            # z=(R*(P*a+B-1)-B*E)/(B*E*G).
            A=R*P;C=R*(B-1)-B*E;M=B*E*G
            for i in range(bisect_right(starts,D*first-1)-1,tail):
                l2=max(l,ceildiv(starts[i]+1,D))
                u=min(amax,starts[i+1]//D)
                a=l2+(ar-l2)%mod
                if a>u:continue
                aa=u-(u-ar)%mod
                zmin=(A*a+C)//M
                zmax=(A*aa+C)//M
                for j in range(bisect_right(starts,zmin)-1,bisect_right(starts,zmax)):
                    v=max(l2,ceildiv(starts[j]*M-C,A))
                    w=u if j==tail else min(u,((starts[j+1]-1)*M-C)//A)
                    a=v+(ar-v)%mod
                    if a>w:continue
                    x=D*a-1;y=(P*a-1)//B;z=(A*a+C)//M
                    assert starts[i]<=x<starts[i+1] and F<y<H
                    assert starts[j]<=z and (j==tail or z<starts[j+1])
                    assert v2(x+1)==d and v2(P*a-1)==b
                    assert v2(y+1)==e and v2(R*((y+1)//E)-1)==f
                    val=Q(F,x)*(1-r)+Q(F,y)*(1-r2)
                    if mat[i][j] is None or val>mat[i][j]:
                        mat[i][j]=val;win[i][j]=(x,d,b,y,e,f,z)
                    pieces+=1
    return starts,mat,win,len(runs),calls,hits,pieces

def directpair(F,H,starts):
    m=len(starts);mat=[[None]*m for _ in range(m)]
    for x in range(F+1,H):
        if x%2==0:continue
        d=v2(x+1);p=3**d*((x+1)>>d)-1;b=v2(p);y=p>>b
        if not F<y<H or b>=2 and x<=2*F+1 or b%2==0 and y<=3*F//2:continue
        e=v2(y+1);p2=3**e*((y+1)>>e)-1;f=v2(p2);z=p2>>f
        if z<=F or f>=2 and y<=2*F+1 or f%2==0 and z<=3*F//2:continue
        i=bisect_right(starts,x)-1;j=bisect_right(starts,z)-1
        val=Q(F,x)*(1-Q(2,3)**d)+Q(F,y)*(1-Q(2,3)**e)
        if mat[i][j] is None or val>mat[i][j]:mat[i][j]=val
    return mat

def pair_caps(single,pair,L):
    n=len(single)-1
    ds=[[None]*n,[single[i][n] for i in range(n)],[pair[i][n] for i in range(n)]]
    for s in range(3,L+1):
        # both block decompositions bound the same maximum from each bin
        a=[max((single[i][j]+ds[s-1][j] for j in range(n) if single[i][j] is not None and ds[s-1][j] is not None),default=None) for i in range(n)]
        b=[max((pair[i][j]+ds[s-2][j] for j in range(n) if pair[i][j] is not None and ds[s-2][j] is not None),default=None) for i in range(n)]
        ds.append([min(v,w) if v is not None and w is not None else None for v,w in zip(a,b)])
    return [max(v for v in row if v is not None) for row in ds[1:]]


if __name__=="__main__":
    import sys
    for f,h,n in [(16,256,8),(32,1024,16),(64,2048,32),(128,4096,32)]:
        starts,single,_,_,_=build(f,h,n)
        assert single==brute(f,h,starts)
        sp,pair,_,*stats=pair_build(f,h,n)
        assert sp==starts and pair==directpair(f,h,starts)
    print("four single/pair brute-force controls passed",flush=True)
    if "--quick" not in sys.argv:
        starts,single,_,d,p=build(F,H,64)
        sp,pair,_,*stats=pair_build(F,H,64)
        assert sp==starts
        assert stats==[1566,1215216,317065,6473995]
        caps=pair_caps(single,pair,13)
        bound12=caps[11]+Q(157,512)
        bound13=caps[12]+Q(156,512)
        assert Q("7.7019")<bound12<Q("7.7020")
        assert Q("8.3574")<bound13<Q("8.3575")
        print("finite bins",len(starts)-1, "pair counters",stats)
        print("12-cluster upper",float(bound12),"13-cluster upper",float(bound13))
        print("relaxation does not exclude the size-13 cluster; see stronger prefix caps")
