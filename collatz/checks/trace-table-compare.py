#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
def read(file):
    out={}
    for line in Path(file).read_text().splitlines():
        if not line.startswith('depth '):continue
        a=line.split();j=int(a[1]);l=a.index('(1e-9)');c=a.index('(1e-9)',l+1)
        out[j]=tuple(Q(int(k),10**9) for k in (a[l+1],a[l+2],a[c+1],a[c+2]))
    return out
a=read('trace-leakage-check.out');b=read('trace-leakage-large.out')
for k in a:
    x,y=a[k],b[k]
    assert max(x[0],y[0])<=min(x[1],y[1])
    assert max(x[2],y[2])<=min(x[3],y[3])
d=sum(Q(1,(2*j+1)*7**(2*j+1)) for j in range(6))
e=d+Q(1,13*7**13)*Q(49,48)
print('independent interval overlaps',len(a)*2)
print('delta enclosed in (1e-12)',d.numerator*10**12//d.denominator,-(-e.numerator*10**12//e.denominator))
below=[k for k,x in b.items() if x[1]<d]
above=[k for k,x in b.items() if x[0]>e]
assert below==[13,14,15,16] and above==list(range(13))
print('certified single-depth L_k below delta',below,'above',above)
assert all(x[2]>e for x in b.values())
print('all tested Cesaro means above delta; no limit direction inferred')
