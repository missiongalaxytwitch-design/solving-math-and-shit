"""Exact checks of the fixed-context counted-padding-loop classification."""
from fractions import Fraction
from collections import Counter

def trace(r,s):
    x=r;j=0;bits=[]
    for _ in range(s):
        p=x&1;bits.append(p);j+=p
        x=(3*x+1)//2 if p else x//2
    return j,x,tuple(bits)

def record(r,s):
    j,x,bits=trace(r,s)
    D=(1<<s)*x-3**j*r
    return j,D,bits

contexts=0; recurrent=0
for s in range(1,15):
    cnt=Counter();seen=set()
    for r in range(1<<s):
        j,D,bits=record(r,s)
        assert bits not in seen;seen.add(bits)
        forms=[(1,)*j+(0,)*(s-j)]
        if 1<=j<s:forms.append((1,)*(j-1)+(0,1)+(0,)*(s-j-1))
        assert (D<3**j)==(bits in forms)
        if D<3**j:
            cnt[j]+=1;recurrent+=1
            if j==0:assert D==0 and r==0
            elif bits==forms[0]:assert D==3**j-2**j
            else:assert D==3**j-2**(j-1)
        contexts+=1
    assert cnt[0]==cnt[s]==1
    assert all(cnt[j]==2 for j in range(1,s))
    assert sum(cnt.values())==2*s
print("literal parity contexts",contexts,"recurrent contexts",recurrent)

# Exhaust all w and all contexts in the rectangle. The start value
# r itself may be zero; the affine certificate still applies to
# every positive integer in that context.
checks=0;loops=0
for s in range(1,7):
    for r in range(1<<s):
        j,D,_=record(r,s);m=3**j
        j0,y,_=trace(r,s)
        for l in range(1,9):
            for w in range(1<<l):
                x=(r<<l)+w
                if x%(1<<s)!=r:continue
                jj,yy,_=trace(x,s+l)
                actual=(jj,yy)==(j0,y)
                pred=m*w==((1<<l)-1)*D
                assert actual==pred
                if actual:
                    assert (w.bit_count()*2==l) if j else w==0
                    loops+=1
                checks+=1
print("same-context literal candidate certificates",checks,"loops",loops)

# For every j<=9 test both rational phases and full primitive period.
periods=0;phase_edges=0
for j in range(1,10):
    q=3**j;h=3**(j-1);p=2*h
    assert pow(2,h,q)==q-1
    for D in (q-2**j,q-2**(j-1)):
        w=((1<<p)-1)*D//q
        assert w*q==((1<<p)-1)*D
        assert w.bit_count()==h
        upper=w>>h;lower=w%2**h
        assert upper^lower==(1<<h)-1
        periods+=1
    # Exact two-context phase edges at s=j+1.
    s=j+1;qa=q-2**j;qb=q-2**(j-1)
    ra=(-qa*pow(q,-1,1<<s))%(1<<s)
    rb=(-qb*pow(q,-1,1<<s))%(1<<s)
    assert record(ra,s)[:2]==(j,qa)
    assert record(rb,s)[:2]==(j,qb)
    assert trace(2*rb+1,s+1)[:2]==trace(rb,s)[:2]
    l=p-1;w=((1<<l)*qa-qb)//q
    assert w*q==(1<<l)*qa-qb
    assert ((ra<<l)+w)%(1<<s)==rb
    assert trace((ra<<l)+w,s+l)[:2]==trace(ra,s)[:2]
    phase_edges+=2
print("period complement certificates",periods,"two-context phase edges",phase_edges)
print("All exact controls passed.")
