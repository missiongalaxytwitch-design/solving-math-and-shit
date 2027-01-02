#!/usr/bin/env python3
"""Literal all-smaller-start controls on safe native words incl. even endpoints."""
import sys
from collections import defaultdict

def words(q):
    if q==1:return [(1,)]
    return [p+(a,) for p in words(q-1) for a in (1,2) if p[-1]+a<4]

def affine(W):
    S=C=0
    for a in W:C=3*C+2**S;S+=a
    return S,C

def T(x):return (3*x+1)//2 if x%2 else x//2

def Mlift(m,W,L,lift):
    S,C=affine(W);q=len(W);mod=2**(S+1)
    r=(2**S-C)*pow(3**q,-1,mod)%mod
    z=((r-m)*pow(3**L,-1,mod))%mod or mod
    return m+3**L*(z+lift*mod)

def literal(M,W,L):
    native=defaultdict(list);x=M;s=q=b=0
    native[x].append((q,b))
    for e in W:
        assert x%2 and (3*x+1)&((1<<e)-1)==0
        assert ((3*x+1)>>e)%2
        x=T(x);q+=1;s+=1;native[x].append((q,b))
        for _ in range(e-1):
            assert x%2==0;x=T(x);b+=1;s+=1;native[x].append((q,b))
        assert x%2
    maxq=q+L+3;steps=deep=0
    for y in range(1,M,2):
        x=y;q=b=0
        while True:
            for qn,bn in native.get(x,()):
                assert q>qn+L,(M,W,L,y,x,q,qn)
                # Unlimited-odd-depth resource bound from final native block.
                assert 2**(b+L)*(M+5)>=2**bn*3**L*(M+1)
                deep+=1
            if x%2:
                if q==maxq:break
                x=T(x);q+=1
            else:x=T(x);b+=1
            steps+=1
    return steps,deep

if __name__=='__main__':
    Wstates={tuple(map(int,l.split()[:2])) for l in open(sys.argv[1])}
    matched={int(l.split()[0]) for l in open(sys.argv[2]) if tuple(map(int,l.split()[4:6])) in Wstates}
    prot=[m for m in range(64) if m not in matched]
    count=steps=deep=0;maxM=0
    for m in prot:
        for q in range(1,6):
            for W in words(q):
                for L in (1,2):
                    for lift in (0,1):
                        M=Mlift(m,W,L,lift);a,b=literal(M,W,L)
                        count+=1;steps+=a;deep+=b;maxM=max(maxM,M)
    print('protected prototypes',len(prot),'full literal cases',count,
          'forward steps',steps,'deeper meetings',deep,'largest M',maxM)
