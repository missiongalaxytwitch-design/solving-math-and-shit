#!/usr/bin/env python3
"""Exact 12-state duration certificate and sharpened record-row solver."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
import random

def duration(n): return (9*n-1)//4 if n else 0

def pow2(b): return Q(1<<b) if b>=0 else Q(1,1<<-b)

def logfloor(q):
    assert q>0
    a,b=q.numerator,q.denominator
    h=a.bit_length()-b.bit_length()
    if h>=0:
        if a<b<<h:h-=1
    elif a<<-h<b:h-=1
    assert pow2(h)<=q<pow2(h+1)
    return h

def floor_table(L):
    H=[[Q(0)]]
    for i in range(1,L+1):
        prev=H[-1]; nxt=[]
        for y in range(3**i):
            opts=[Q(0)]
            for a in range(1,i+3):
                if (2**a*y-1)%3==0:
                    z=((2**a*y-1)//3)%len(prev)
                    opts.append((3*prev[z]+1)/2**a)
            nxt.append(max(opts))
        H.append(nxt)
    return H

H=floor_table(2)
assert H[1]==[Q(0),Q(1,4),Q(1,2)]
assert H[2]==list(map(Q,['0','7/16','7/8','0','5/8','1/2','0','1/4','5/4']))
INV=[pow(pow(2,e,9),-1,9) for e in range(6)]

def step(D,stage):
    # State: preceding duration mod 6, preceding endpoint mod 3.
    # Value: upper bound on next affine numerator C.
    # Virtual exponents in Z (not just positive a) are allowed to
    # obtain a monotone, exactly equivariant upper envelope.
    E={}; limits={}
    for (s,r),C in D.items():
        for e in range(6):
            R=(3*r+1)*INV[e]%9
            h=H[min(stage,2)][R%3**min(stage,2)]
            assert h>0
            t=(s+e)%6
            b=logfloor(C/h)
            b-=(b-t)%6
            assert pow2(b)*h<=C<pow2(b+6)*h
            z=3*C+pow2(b); key=t,R%3
            E[key]=max(E.get(key,0),z)
            key2=R,t
            limits[key2]=max(limits.get(key2,b),b)
    return E,limits

def shift(D,h):
    return {((s+h)%6,r):v*pow2(h) for (s,r),v in D.items()}

def cert():
    D={(0,r):Q(1) for r in range(3)}; caps=[]
    for i in range(1,6):
        D,L=step(D,i);caps.append(max(L.values()))
    assert caps==[2,4,6,8,11]
    assert len(D)==12
    A={k:v*Q(11,10) for k,v in D.items()}; B=A; cap=[]; table=[]
    for j in range(4):
        B,L=step(B,2);cap.append(max(L.values()));table.append(L)
    target=shift(A,9)
    assert B.keys()==target.keys()
    for k in sorted(B):assert B[k]<=target[k]
    assert cap==[13,15,17,20]
    print('D5 table (s,r,C6,10 F^4(A),10 shift_9(A))')
    for k in sorted(D):
        assert (10*B[k]).denominator==1 and (10*target[k]).denominator==1
        print(*k,D[k],10*B[k],10*target[k])
    print('initial caps:',caps,'four-step caps:',cap,'max ratio:',max(B[k]/target[k] for k in B))
    # Verify equivariance for a range of exact shifts independently.
    base,_=step(A,2)
    for h in range(-15,16):
        d,_=step(shift(A,h),2)
        assert d==shift(base,h)
    return table

def extract(C,n,s):
    # Recognize exact positive-gap word from intercept C, depth, duration.
    if C<=0 or C%2==0:return None
    p=3**(n-1); rem=s; w=[]
    for k in range(n-1,0,-1):
        v=C-p
        if v<=0:return None
        a=(v&-v).bit_length()-1
        if not 1<=a<rem-k+1:return None
        rem-=a;w.append(a);C=v>>a;p//=3
    if C!=1 or rem<1:return None
    return w+[rem]

def literal(x,y,k,s):
    if x<1 or x%2==0:return False
    total=0
    for _ in range(k):
        v=3*x+1; a=(v&-v).bit_length()-1
        total+=a;x=v>>a
        if total>s:return False
    return total==s and x==y

def row(y,N,new=True,method='extract',stats=None):
    assert y>0 and y%2
    p=y; old=0
    for n in range(1,N+1):
        D=duration(n) if new else 3*n
        limit=D if new else D-1
        denom=3**n<<old
        best=p<<(D-old)
        for s in range(n,limit+1):
            x=(p<<s)//denom
            if x<1 or x%2==0:continue
            if method=='extract':
                C=(y<<s)-3**n*x
                ok=extract(C,n,s) is not None
            else:ok=literal(x,y,n,s)
            if stats is not None: stats['candidate comparisons']+=1
            if ok:
                # extract implies affine identity with odd endpoints,
                # hence the exact legal positive-gap word by induction.
                best=min(best,(3**n*x)<<(D-s))
        p=best;old=D
    return Q(y)-Q(p,1<<old)

@lru_cache(None)
def direct(n,y):
    if n==0:return Q(0)
    mod=3**(n-1); vals=[Q(0)]
    for a in range(1,n+3):
        if (2**a*y-1)%3==0:
            vals.append((3*direct(n-1,((2**a*y-1)//3)%mod)+1)/2**a)
    return max(vals)

def affine(w):
    C=0;S=0
    for a in w:
        C=3*C+(1<<S);S+=a
    return C,S

def main():
    cert()
    stats=Counter()
    for n in range(1,8):
        for r in range(3**n):
            y=r if r%2 else r+3**n
            h=direct(n,r)
            assert row(y,n,True,'extract',stats)==h
            assert row(y,n,False,'literal')==h
            stats['full row comparisons']+=1
    print('all rows through depth 7:',dict(stats),flush=True)
    rng=random.Random(175)
    for _ in range(100):
        n=rng.randrange(1,21); y=rng.randrange(1,1<<130)|1
        assert row(y,n,True,'extract')==row(y,n,False,'literal')
    print('100 large odd endpoints through depth 20 agree',flush=True)
    # Candidate high-duration witnesses (no assertion of infinite
    # record behavior). Test actual records at these specified depths.
    for n in [5,9,13,17,25,41,65,101,129]:
        w=(2,2)+((1,2,4,2)*((n+3)//4))[:n-2]
        C,S=affine(w);mod=3**n; y=C*pow(2**S,-1,mod)%mod
        y=y if y%2 else y+mod
        h=row(y,n,True,'extract')
        old=row(y,n-1,True,'extract')
        assert S==duration(n)
        print('family',n,'duration',S,'record',h==Q(C,1<<S) and h>old,flush=True)
        assert h==Q(C,1<<S) and h>old
if __name__=='__main__':main()
