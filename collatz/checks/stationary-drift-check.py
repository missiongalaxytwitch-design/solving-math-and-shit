#!/usr/bin/env python3
"""Finite synthetic binary-inverse laws: exact signed-drift Green and transform checks."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

def run(N,P,kappa):
    b=kappa-1;h=lambda p,q:F(p)-kappa*q
    row={N:(0,F(1))};M=defaultdict(F);C=defaultdict(F);term=defaultdict(F)
    for p in range(P+1):
        nxt={}
        for y,(q,w) in row.items():
            M[p,q]+=w
            # Synthetic law, not actual canonical g. Always respect eligibility.
            ep=F(1) if y%3!=2 else F((y%7)+1,9)
            d=1-2*ep
            if p==P:
                term[p+1,q]+=w*ep
                term[p+1,q+1]+=w*(1-ep)
            else:
                C[p,q]+=w*d
                nxt[2*y]=(q,w*ep)
                if y%3==2:nxt[(2*y-1)//3]=(q+1,w*(1-ep))
        row=nxt
    # Causal finite convolution with signed defect in row p, injected in row p+1.
    G=defaultdict(F);G[0,0]=F(1)
    for (p,q),w in C.items():
        G[p+1,q]-=w/2;G[p+1,q+1]+=w/2
    for p in range(P+1):
        for q in range(p+1):
            assert M[p,q]==(M[p-1,q]+M[p-1,q-1])/2+G[p,q]
            assert M[p,q]==sum((v*F(comb(p-j,q-l),1<<(p-j)) for (j,l),v in G.items()
                              if j<=p and 0<=q-l<=p-j),F(0))
    # For exact finite Green formula, attach the final signed defect too then remove actual
    # terminal outgoing flows; at the next row the entire mass vanishes. Verify cumulatives
    # using direct recurrence plus signed terminal correction by computing actual final defect.
    # The truncated walk potential uses only rows remaining until the horizon.
    def V(t,m):
        return sum((F(comb(r,s),1<<r) for r in range(m+1) for s in range(r+1)
                    if h(r,s)<=t),F(0))
    for t in [F(i,2) for i in range(-2,25)]:
        lhs=sum((w for (p,q),w in M.items() if h(p,q)<=t),F(0))
        rhs=V(t,P)+sum((w*(V(t-h(p,q)+b,P-p-1)-V(t-h(p,q)-1,P-p-1))/2
                         for (p,q),w in C.items() if w),F(0))
        assert lhs==rhs
    # Discounted Green at finite horizon, including both final real transition probabilities,
    # represented by multiplying their actual outgoing masses by the height factor.
    d0=kappa.denominator;root=F(17,16)
    f=lambda p,q:root**(-int(d0*h(p,q)))
    Z=sum((w*f(p,q) for (p,q),w in M.items()),F(0))
    D=sum((w*f(p,q) for (p,q),w in C.items()),F(0))
    a=root**(-d0);bb=root**int(d0*b)
    # For rows p<P use fair propagation plus signed correction, and subtract fair (not actual) final propagation.
    # C excluded final row, so this is the correct terminal term.
    terminal_fair=sum((w*f(p,q)*(a+bb)/2 for (p,q),w in M.items() if p==P),F(0))
    assert (1-(a+bb)/2)*Z==1+(bb-a)*D/2-terminal_fair
    return (P+1)*(P+2)//2,27

if __name__=='__main__':
    rows=windows=0
    for N in [5,7,11]:
        for kappa in [F(3,2),F(8,5),F(5,3)]:
            r,w=run(N,12,kappa);rows+=r;windows+=w
    print('exact finite synthetic two-clock drift cells',rows)
    print('exact truncated potential cutoff identities',windows)
    print('exact discounted finite-terminal identities',9)
