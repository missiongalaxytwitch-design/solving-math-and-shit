#!/usr/bin/env python3
"""Exact finite controls for the capacity-prefix/last-launch deduction.
These do not test the analytic integer pair law or an infinite component."""
from collections import Counter, defaultdict
from fractions import Fraction as F

def T(x):
    return (3*x+1)//2 if x & 1 else x//2

def run(a,c,b,e,r,N):
    # Independently replay actual integers at two unread quotients, allowing
    # signed low representatives exactly as in the parity affine identity.
    x,y=3**a*r+c,3**b*r+e
    xx,yy=x+3**a*2**N,y+3**b*2**N
    D=[b-a]; J=[0]; launches=[]
    for t in range(1,N+1):
        s,u=x&1,y&1
        assert (xx&1,yy&1)==(s,u)
        a+=s; b+=u
        x,y,xx,yy=map(T,(x,y,xx,yy))
        assert xx-x==3**a*2**(N-t)
        assert yy-y==3**b*2**(N-t)
        D.append(b-a)
        launch=(D[-2]==0 and D[-1]!=0)
        J.append(J[-1]+launch)
        if launch: launches.append(t)
        if D[-1]==0 and x==y: assert xx==yy
    return D,J,launches

def finite(a,c,b,e,N):
    records=[run(a,c,b,e,r,N) for r in range(2**N)]
    total=sum(abs(D[-1]) for D,J,L in records)
    assert total==abs(b-a)*2**N+sum(J[-1] for D,J,L in records)
    pref=0; selections=Counter(); fair=Counter(); signs=Counter()
    # Terminal size-bias = choose an initial or launched surviving
    # excursion; stopped signed-gap martingale validates weights.
    for D,J,L in records:
        for k in range(1,len(L)+1): fair[k]+=1
        if D[-1]:
            k=len(L)
            selections[k]+=abs(D[-1])
            signs[1 if D[-1]>0 else -1]+=abs(D[-1])
    assert selections.pop(0,0)==abs(b-a)*2**N
    assert selections==fair
    assert signs[1]-signs[-1]==(b-a)*2**N
    for p in range(N+1):
        mass=Counter(); ongoing=Counter(); future=Counter()
        last_late=0
        for r,(D,J,L) in enumerate(records):
            v=r%(2**p); mass[v]+=abs(D[-1])
            ongoing[v]+=abs(D[p]); future[v]+=J[-1]-J[p]
            if D[-1] and L and L[-1]>p: last_late+=abs(D[-1])
        assert mass==ongoing+future
        assert last_late==sum(future.values())
        pref+=len(mass)
    # Barrier stopped prefix: exact finite size-biased mass on hit words.
    barrier=0
    for H in (2,3,4,5):
        if H<=abs(b-a): continue
        rows=defaultdict(lambda:[0,0])
        for r,(D,J,L) in enumerate(records):
            t=next((t for t,x in enumerate(D) if abs(x)==H),None)
            if t is not None:
                v=(t,r%2**t)
                rows[v][0]+=1; rows[v][1]+=abs(D[-1])
        if not rows: continue
        P=sum(q[0] for q in rows.values()); W=sum(q[1] for q in rows.values())
        assert all(w>=H*z for z,w in rows.values())
        assert W>=H*P
        if W:
            tv=sum(abs(F(w,W)-F(z,P)) for z,w in rows.values())/2
            assert tv<=1-F(H*P,W)
        barrier+=len(rows)
    return 2**N*N,pref,barrier,total

def green():
    cells=0
    # finite half-line approximations: Doob transform killed at 0
    # and stopped at H has G_h(a,k)*k/a.
    for H in range(3,35):
        for k in range(1,H):
            def g(a):
                if not 0<a<H: return F(0)
                return F(2*min(a,k)*(H-max(a,k))*k,H*a)
            for a in range(1,H):
                p=F(a+1,2*a); q=F(a-1,2*a)
                assert p+q==1
                assert g(a)-p*g(a+1)-q*g(a-1)==int(a==k)
                assert g(a)<=F(2*k*min(a,k),a)
                cells+=1
    return cells

def crt():
    cells=0
    for a,c,b,e in [(0,0,0,1),(0,17,3,-89),(2,-5,1,19),(1,0,1,9)]:
        for p in range(8):
            for r in range(2**p):
                ends=[3**a*r+c,3**b*r+e]
                exps=[a,b]
                for j in range(p):
                    for k in range(2):
                        exps[k]+=ends[k]&1; ends[k]=T(ends[k])
                k=min(range(2),key=lambda k:exps[k])
                A,C=exps[k],ends[k]
                X=10**6+37
                lo=1 if r==0 else 0
                hi=(X-r)//2**p
                for w in range(5):
                    q=3**w
                    for z in range(q):
                        u0=(pow(2**p,-1,q)*(z-r))%q if q>1 else 0
                        mod=3**A*q; v=(C+3**A*u0)%mod
                        first=lo+(u0-lo)%q
                        if first>hi: continue
                        last=hi-(hi-u0)%q
                        for u in (first,last,first+((last-first)//(2*q))*q):
                            n=2**p*u+r
                            x=3**([a,b][k])*n+[c,e][k]
                            for j in range(p): x=T(x)
                            assert x==3**A*u+C
                            assert x%mod==v and n%q==z
                            cells+=1
                        # progression count in exactly mapped source interval
                        L=3**A*lo+C; R=3**A*hi+C
                        assert (R-v)//mod-(L-1-v)//mod==(last-first)//q+1
    return cells

if __name__=='__main__':
    for pair,N in [((0,0,0,1),13),((0,0,1,0),13),((0,5,0,29),12),((2,15,0,0),12),((1,-4,1,33),12)]:
        steps,prefix,barrier,total=finite(*pair,N)
        print('pair',pair,'bits',N,'affine steps',steps,'prefix cells',prefix,'barrier prefixes',barrier,'terminal gap mass',total)
    print('exact transformed killed Green recurrence cells',green())
    print('CRT source/affine replay cells',crt())
    print('PASS; finite identities only, no analytic pair-law or Collatz verification')
