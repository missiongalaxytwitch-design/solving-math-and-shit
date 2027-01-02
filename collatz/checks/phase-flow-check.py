#!/usr/bin/env python3
"""Exact finite regression for full-path weighting and collision flux.
Arbitrary synthetic source masses, not values of the unknown canonical trace.
"""
from collections import defaultdict
from fractions import Fraction as F

def T(x):
    return x//2 if x%2==0 else (3*x+1)//2

def c(x):
    return F(3*x,3*x+1) if x%2 else F(1)

def run(root, depth):
    # Enumerate exact first-hit inverse levels, exclude repeated vertices.
    rows=[{root}]
    visited={root}
    for _ in range(depth):
        row=set()
        for y in rows[-1]:
            candidates=[2*y]
            if y%3==2: candidates.append((2*y-1)//3)
            for x in candidates:
                assert T(x)==y
                if x not in visited: row.add(x)
        rows.append(row)
        visited.update(row)
    a=defaultdict(F); b=defaultdict(F)
    z=sum(1+x%11 for x in rows[-1])
    wtot=F(0)
    for x in rows[-1]:
        path=[x]
        for _ in range(depth): path.append(T(path[-1]))
        assert path[-1]==root and len(set(path))==len(path)
        W=F(1)
        for v in path[:-1]: W*=c(v)
        mass=F(1+x%11,z)
        wtot+=mass*W
        for v in path:
            a[v]+=mass
            b[v]+=mass*W
    assert a[root]==1 and b[root]==wtot
    count=0; kernels=0; fluxchecks=0
    for p,row in enumerate(rows):
        assert sum(a[x] for x in row)==1
        assert sum(b[x] for x in row)==wtot
        # Exact full-path Radon-Nikodym marginal:
        assert sum(a[x]*(b[x]/a[x]/wtot) for x in row if a[x])==1
        if p==depth: continue
        children=defaultdict(list)
        for x in rows[p+1]: children[T(x)].append(x)
        for y in row:
            ch=children[y]
            assert a[y]==sum(a[x] for x in ch)
            assert b[y]==sum(b[x] for x in ch)
            if a[y]:
                assert sum(a[x]*(b[x]/a[x]) for x in ch if a[x])/a[y]==b[y]/a[y]
                assert sum(b[x]/b[y] for x in ch)==1
                kernels+=1
            count+=1
        for mass in (a,b):
            for power in (2,3,4):
                coarse=sum(mass[y]**power for y in row)
                fine=sum(mass[x]**power for x in rows[p+1])
                merged=sum(mass[y]**power-sum(mass[x]**power for x in children[y]) for y in row)
                assert coarse-fine==merged>=0
                if power==2:
                    cross=2*sum(mass[ch[0]]*mass[ch[1]] for ch in children.values() if len(ch)==2)
                    assert cross==merged
                fluxchecks+=1
    # Direct sum over integer merge vertices: collision flux is distributed
    # over the unique first common successor, plus same-leaf diagonal.
    for mass in (a,b):
        energy0=sum(mass[x]**2 for x in rows[-1])
        total=F(0)
        for row in rows[:-1]:
            for y in row:
                if y%3==2:
                    total+=2*mass[2*y]*mass[(2*y-1)//3]
        assert total+energy0==mass[root]**2
    return len(rows[-1]),count,kernels,fluxchecks

if __name__=='__main__':
    total=[0,0,0,0]
    for root in [5,7,11,27,41,97]:
        r=run(root,16)
        print(root,*r)
        total=[a+b for a,b in zip(total,r)]
    print("leaves, conservation cells, kernel cells, moment flux rows:",*total)
    print("all exact rational checks passed; no escaping component simulated")
