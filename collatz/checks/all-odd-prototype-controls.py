#!/usr/bin/env python3
"""Literal forward all-smaller-start controls and CRT/convergent lifts."""
import sys
from collections import defaultdict

def T(n):return (3*n+1)//2 if n%2 else n//2

def load(path):
    rows=defaultdict(list)
    for line in open(path):
        m,J,d,l,r,s,zmax,*w=map(int,line.split())
        rows[m].append((J,d,l,r,s,zmax,w))
    return rows

def crc(m,H,L,lift=0):
    q=3**L;b=2**max(H,1)
    z=((-m-1)*pow(q,-1,b))%b or b
    M=m+q*(z+b*lift)
    assert M>m and M%b==b-1 and (M-m)%q==0
    return M

def predicted(rows,m,M,H,L):
    covered=set()
    for J,d,l,r,s,zmax,w in rows[m]:
        if l>L or s>H:continue
        assert (M-m)%3**l==0
        z=(M-m)//3**l
        if not zmax or z<=zmax:
            covered.update(range(s,H+1))
    return covered

def literal(M,H,L,protect):
    x=M;end={M:0}
    for s in range(1,H+1):
        assert x%2;x=T(x);assert x not in end;end[x]=s
    cover=set();edges=witnesses=costchecks=0
    for y in range(1,M,2):
        x=y;q=even=0
        while True:
            if x in end:
                s=end[x]
                if q<=s+L:cover.add(s);witnesses+=1
                if protect:
                    # Any smaller y meeting here at any scanned depth must
                    # obey the unbounded even-cost bound from the theorem.
                    assert q>s+L and (2**(even+L)>3**L)
                    costchecks+=1
            if x%2:
                if q==H+L+4:break
                q+=1;x=(3*x+1)//2
            else:
                even+=1;x//=2
            edges+=1
    return cover,edges,witnesses,costchecks

def log4(u,n):
    assert u%3==1
    v=0;step=1
    for j in range(1,n):
        mod=3**(j+1)
        roots=[v+t*step for t in range(3) if pow(4,v+t*step,mod)==u%mod]
        assert len(roots)==1
        v=roots[0];step*=3
    assert pow(4,v,3**n)==u%3**n
    return v,step

def convergent(m,H,L):
    # x=2**b; M=2**H(2**b+1)/3**H-1.  b is odd.
    mod=3**(H+L)
    target=(3**H*(m+1)*pow(2**H,-1,mod)-1)%mod
    v,period=log4(target*pow(2,-1,mod)%mod,H+L)
    b=2*v+1
    # Increase b to guarantee M>m; keep it small for materialized checks.
    while b<=H+L+10 or b<4*(H+L+1):b+=2*period
    assert pow(2,b,mod)==target
    # (2**b+1)/3**H is integral, and 2**H times it minus one
    # agrees with m modulo 3**L. It realizes H odd shortcuts exactly.
    assert (pow(2,b,mod)+1)%3**H==0
    assert ((2**H*((pow(2,b,mod)+1)//3**H))-1-m)%3**L==0
    return b

def main():
    rows=load(sys.argv[1])
    total=edges=witnesses=costchecks=0
    for m in range(64):
        for H in range(1,7):
            for L in range(1,4):
                for lift in (0,1):
                    M=crc(m,H,L,lift)
                    expected=predicted(rows,m,M,H,L)
                    got,e,w,c=literal(M,H,L,not rows[m])
                    assert got==expected,(m,H,L,M,got,expected)
                    total+=1;edges+=e;witnesses+=w;costchecks+=c
    print("literal full cases",total,"forward steps",edges,
          "bounded-depth meetings",witnesses,
          "extra-depth cost checks",costchecks)
    pairs=material=0; maxbits=0
    for m in (0,1,3,6,7,9,19):
        assert not rows[m]
        for H in (1,2,4,8,16,32,64,128):
            L=H
            M=crc(m,H,L)
            assert 2**H-1<=M<=m+6**H
            maxbits=max(maxbits,M.bit_length())
            b=convergent(m,H,L)
            pairs+=1
            if b<=100000:
                assert (2**b+1)%3**H==0
                M=2**H*((2**b+1)//3**H)-1
                assert M>m and (M-m)%3**L==0
                x=M
                for i in range(H):assert x%2;x=T(x)
                assert x==2**b
                material+=1
    print("CRT/convergent lift pairs",pairs,
          "materialized convergent examples",material,
          "largest CRT representative bits",maxbits)

if __name__=='__main__':main()
