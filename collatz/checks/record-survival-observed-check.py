#!/usr/bin/env python3
"""Check integer-scaled direct table aggregates with arbitrary precision."""
import sys
from fractions import Fraction as Q
M=10**6
w=(Q(1,2),Q(257,500),Q(103,200));rates=(Q(953,1000),Q(953,1000),Q(997,1000),Q(9997,10000))
p=sys.argv[1] if len(sys.argv)>1 else 'record-survival-observed.rows'
rows=iter(open(p)); assert next(rows).startswith('#'); old=None;count=0
print('n residues active density weighted_density weighted_jump pressure_514 pressure_515')
for line in rows:
    a,n,R,D,active,density,jl,ju=line.split();assert a=='N';n,R,D,active,density,jl,ju=map(int,(n,R,D,active,density,jl,ju))
    assert R==3**n and D==(9*n-1)//4
    t=[]
    for k in range(D+1):
        s,lo,hi=map(int,next(rows).split());assert s==k and 0<=lo<=hi;t.append((lo,hi))
    def pv(v):return tuple(sum(Q(t[s][b],M)*v**s for s in range(D+1)) for b in (0,1))
    now=(pv(w[0]),(Q(jl,(1<<D)*R*M),Q(ju,(1<<D)*R*M)),pv(w[1]),pv(w[2]))
    if old is not None:
        assert n==oldn+1
        for x,y,q in zip(old,now,rates):assert y[1]<=q*x[0];count+=1
    print(n,R,active,*[f'{float(x):.12g}' for x in (Q(density,1<<D),*(a[1] for a in now))])
    if n==3:
        print('  depth3 exact weighted sums:',*[a[1] for a in now]);
        for v,tau,a in zip(w[1:],rates[2:],now[2:]):
            factor=1+v/(1-v)+(v/(1-v))**2+a[1]/(Q(19,20)*(1-tau))
            print('  permanent-count constant for cutoff 2^m, weight',v,'upper',factor,'rounded up',-(-factor.numerator//factor.denominator))
    old=now;oldn=n
print('passed exact interval inequalities',count)
