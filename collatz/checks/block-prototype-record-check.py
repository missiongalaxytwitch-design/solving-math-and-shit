#!/usr/bin/env python3
"""Independent per-prototype enumeration and all-record literal witness replay."""
from functools import lru_cache
import sys
from collections import Counter

def T(x):return (3*x+1)//2 if x%2 else x//2

@lru_cache(None)
def prefixes(J,P):
    w=J;E=l=0;out=[];seen=set()
    while True:
        if w==1 and (2**E-3**l>=P) and (2**(E+1)-3**(l+1)>=P):return out
        if w not in (1,2):
            assert w not in seen and E<100000;seen.add(w)
        l+=w%2;E+=1;w=T(w)
        out.append((l,E,w))

def per_m(P):
    out=[]
    for m in range(P+1):
        for J in range(1,m+5,2):
            for l,E,w in prefixes(J,P):
                # enumerate A from the shadow relation: m+c/A >=m.
                # The source budget gives A*2^E<3^ell+m if any comparison
                # can succeed, independent of the original M.
                delta=0
                while 2**(delta+E)<3**l+m:
                    A=2**delta;c=w-A*m;g=2**(delta+E)-3**l
                    if (g<0 or g<m-J) and (c==0 if delta==0 else
                        0<c<=5*(A-1) and c%2==1):
                        out.append((m,J,l,E,delta,c,g))
                    delta+=1
    return sorted(set(out))

def affine(W):
    S=C=0
    for e in W:C=3*C+2**S;S+=e
    return S,C

def literal_word(x,W):
    n=0
    for e in W:
        assert x%2==1
        v=3*x+1;val=(v&-v).bit_length()-1
        assert val==e
        x=v>>e;n+=e
    return x,n

def replay(cand,ws):
    words={}
    for ln in open(ws):
        d,c,W,B=ln.split()
        W=() if W=='-' else tuple(map(int,W));B=() if B=='-' else tuple(map(int,B.split(',')))
        d=int(d);c=int(c);assert len(W)==len(B)
        # Membership of forward word in the certified block language.
        gl=((1,),(1,2),(1,1,2,2),(1,1,1,1,2,1,3),(1,1,1,2,1,1,3))
        seen={0}
        for i in range(len(W)+1):
            if i in seen:
                for v in gl:
                    if W[i:i+len(v)]==v:seen.add(i+len(v))
        assert len(W) in seen
        S,C=affine(W);t,P=affine(B);q=len(W)
        assert t==S+d and (2**d*C-P)==3**q*c
        mod=2**(S+1);r=(2**S-C)*pow(3**q,-1,mod)%mod
        words[d,c]=(W,B,mod,r)
    nrows=steps=shadowsteps=0;ms=set();maxW=maxell=maxbits=0;gcnt=Counter()
    for ln in open(cand):
        m,J,l,E,d,c,g=map(int,ln.split())
        if (d,c) not in words:continue
        assert g==2**(d+E)-3**l
        W,B,mod,r=words[d,c]
        z0=((r-m)*pow(3**l,-1,mod))%mod or mod
        assert g<0 # all records in the reported range have negative gain difference
        zmin=max(1,(J-m)//(-g)+1)
        z0+=max(0,(zmin-z0+mod-1)//mod)*mod
        x=J;n=0
        for i in range(E):
            n+=x%2;x=T(x);shadowsteps+=1
        assert n==l and x==2**d*m+c
        for z in (z0,z0+37*mod):
            M=m+3**l*z;y=J+2**(d+E)*z
            assert 0<y<M and M%mod==r
            q=0;x=y
            for i in range(E):
                q+=x%2;x=T(x);steps+=1
            assert q==l and x==2**d*M+c
            v,n=literal_word(x,B);w,p=literal_word(M,W)
            steps+=n+p;assert v==w
            maxbits=max(maxbits,M.bit_length())
        nrows+=1;ms.add(m);maxW=max(maxW,len(W));maxell=max(maxell,l)
        gcnt[d]+=1
    print('replayed rows',nrows,'prototypes',len(ms),'shadow shortcuts',shadowsteps,
          'lifted shortcuts',steps,'max native odd depth',maxW,'max extra depth',maxell,
          'max input bits',maxbits,'states',len(words))
    print('rows by delta',sorted(gcnt.items()))

if __name__=='__main__':
    if sys.argv[1]=='enumerate':
        for row in per_m(int(sys.argv[2])):print(*row)
    else:replay(sys.argv[1],sys.argv[2])
