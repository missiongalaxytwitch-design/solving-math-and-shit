#!/usr/bin/env python3
"""Exact arithmetic checks for Note 174u.

The scalar chain bound is an explicit premise, NOT a table evaluation.
No external chain or verification table is reproduced by this checker.
"""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from random import Random

F = 2**71
H = 2**80
K = 77692117359936589403
p = 123139092617126647266
m = 169
eps = Q(F,H)
LAMBDA_LO = Q("8.0384")

def logs(u,n=100):
    lo=sum((Q(2,j*u**j) for j in range(1,2*n,2)),Q(0))
    return lo,lo+Q(2,(2*n+1)*u**(2*n+1))/(1-Q(1,u*u))

l2,h2=logs(3); l3,h3=logs(2)
assert LAMBDA_LO<F*(p*l2-K*h3)
assert F*(p*h2-K*l3)<Q("8.0386")

# Finite-window envelopes: the constants are the replayed JS outputs.
def window(s):
    assert s>=1
    return min(Q(s),Q(s,2)+Q(735547,10**6),
               Q(s,2)+Q(720867,10**6),
               Q(7*s,15)+Q(946267,10**6))

for s in range(1,15):
    assert window(s)+(m-s)*eps<LAMBDA_LO
assert Q(14,2)+Q(735547,10**6)+(m-14)*eps<LAMBDA_LO
assert window(14)+Q(1,16)+(m-15)*eps<LAMBDA_LO
print("finite-window caps: all single clusters <=14; size 15 with boundary floor 2^75")
print("14-cluster log cap + exterior =",float(window(14)+(m-14)*eps))

# Use the weaker, purely analytic matching bound to eliminate dispositions
# with few marks before invoking the scalar chain premise.
for s in range(1,m+1):
    if s<=7:
        assert s+(m-s)*eps<LAMBDA_LO
    elif s<=9:
        for pairs in range(s//2+1):
            if s-Q(pairs,2)+(m-s)*eps<LAMBDA_LO:continue
            c=s-2*pairs                  # at least this many small runs
            assert c>0
            gmax=(m-s)-(c-1)             # every other run has >=1 high minimum
            assert gmax<=159
    else:
        assert m-s<=159
print("surviving exact-small-set masks: every high gap has <=159 unmarked minima")

# Conditional chain compression; inequalities use deliberately generous limits.
Dlo,Dhi=Q(79,50),Q(159,100)
Nmax,J,R=2**34,2**40,7
assert 1<Dlo<Dhi
# If a chain entry crosses J, all preceding R starts exceed Nmax, since
# any consecutive step is <= D*previous+1.
assert Dhi**R*Nmax+sum(Dhi**i for i in range(R))<J
# At exponent 80 the Lemma 4.2 cap C(80,p) is below 2^30:
# 1<A=80ln2<80, ln3>1, p+1<2^68, first logarithmic term <70.
assert p+1<2**68 and 72*80*70**2<2**30
C=2**30
# Schur-convex extremum: total high gap length <=161, each <=159.
# One gap of 159, another of at most 2, remainder zeros dominates.
# At most 169 terms. Use the weaker hypothesis S_160 <= (3/2)K.
ratio=Q(m*(160*J+C),K)+Q(3,2)*(Dlo**-1+Dlo**-158+m*Dlo**-160)
assert ratio<Q(951,1000)
print("conditional total odd-count upper / K < 0.951 (computed",float(ratio),")")
print("MISSING input: independently certified S_160(80) <= 3K/2. No full-shape verification.")

# Optional run-type charge refinement, an analytic cap not needed by the
# preceding implication. gamma accounts for the exact +1 in the run map.
half=Q(1,2);gamma=1+Q(1,F)
@lru_cache(None)
def dimer(c,U,V):
    V=min(V,half)
    r=Q(2,3); t=gamma*V/(2*U)
    prev=None
    while r>t:
        prev=r;r*=Q(2,3)
    options=[(c+r)*min(U,gamma*V/(2*r))]
    if prev is not None:options.append((c+prev)*min(U,gamma*V/(2*prev)))
    return min(c*U+V/2,max(options))

@lru_cache(None)
def charge(p,a,b,U,V):
    c=half if p else Q(1)
    if not a:return Q(0) if p else min(U,half)
    if b:return c*U
    return dimer(c,U,V)

def charge_bound(A):
    n=len(A);best=None
    for t0,t1 in product((0,1),repeat=2):
        states={(t0,t1):Q(0)}
        for i in range(1,n-1):
            ds={}
            for (p,a),val in states.items():
                for b in (0,1):
                    nxt=val+charge(p,a,b,A[i],A[i+1])
                    if (a,b) not in ds or ds[a,b]<nxt:ds[a,b]=nxt
            states=ds
        for (p,a),val in states.items():
            val+=charge(p,a,t0,A[-1],A[0])+charge(a,t0,t1,A[0],A[1])
            if best is None or val>best:best=val
    return best

rng=Random(17421)
for n in range(3,12):
    for _ in range(20):
        A=[rng.choice([Q(1),half,Q(1,3),eps,Q(1,5)]) for i in range(n)]
        direct=max(sum(charge(t[i-1],t[i],t[(i+1)%n],A[i],A[(i+1)%n])
                       for i in range(n)) for t in product((0,1),repeat=n))
        assert charge_bound(A)==direct
for s in range(1,13):
    assert charge_bound([Q(1)]*s+[eps]*(m-s))<LAMBDA_LO
assert dimer(Q(1),Q(1),half)==Q(97,81)
assert dimer(half,Q(1),half)==Q(113,162)
print("180 exhaustive binary-type checks; analytic charge cap closes single clusters <=12")
