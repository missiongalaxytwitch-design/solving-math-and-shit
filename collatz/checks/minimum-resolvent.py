"""Finite exact controls for minimum records and spare-branch score bounds.

The asymptotic statements use a strict-arrival lower density estimate.
All test trajectories here reach 1; the minimum and product tests for
high segments stop at a finite terminal, not at an imagined escape.
"""
from fractions import Fraction as F
from collections import Counter
import argparse

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def path(n):
    out=[n];seen={n}
    while out[-1]!=1:
        x=T(out[-1])
        assert x not in seen and len(out)<10000
        seen.add(x);out.append(x)
    return out

def product(p):
    z=F(1)
    for v in p:
        if v&1:z*=F(3*v,3*v+1)
    return z

def strict(p,k):
    a=p[k]
    return all(v**16>a**16*2**(k-i) for i,v in enumerate(p[:k]))

def setup(seed):
    p=path(seed)
    t=max((i for i,y in enumerate(p) if y&1 and y>1),key=lambda i:p[i])
    seg=p[:t+1]; z=seg[-1]
    suffix=[];m=None
    for i in range(len(seg)-1,-1,-1):
        if m is None or seg[i]<m:
            m=seg[i];suffix.append(i)
    suffix.reverse()
    assert all(seg[i]&1 for i in suffix)
    for i,j in zip(suffix,suffix[1:]):
        assert seg[j]>seg[i] and 2*(seg[j]+1)<=3*(seg[i]+1)
    oddidx=[i for i,v in enumerate(seg[:-1]) if v&1]
    score={i:product(seg[i:-1]) for i in oddidx}
    spare={}
    allp=set(p)|{2}
    for k,i in enumerate(oddidx):
        y=seg[i];a=3*y+1
        assert a not in allp and a%3!=0 and a not in spare
        rnext=score[oddidx[k+1]] if k+1<len(oddidx) else F(1)
        w=F(1,a)
        assert score[i]==(1-w)*rnext
        s=1-score[i];sn=1-rnext
        assert s>=w and s-sn<=w
        if k+1<len(oddidx):
            y2=seg[oddidx[k+1]]
            assert y2*2<=3*y+1
            assert sn>=w/2 and s<=3*sn
        spare[a]=(i,s,sn,i in suffix)
    return seg,z,spare,suffix

def checks(X):
    assert 33**16<2*32**16 # strict-height prefix loss <= (32/3)/a < 11/a
    seeds=(27,703,871,6171,77031)
    data=[setup(s) for s in seeds]
    total=Counter()
    for n in range(1,X+1):
        p=path(n);pos={v:i for i,v in enumerate(p)}
        for seed,(seg,z,spare,suffix) in zip(seeds,data):
            hits=[a for a in spare if a in pos]
            assert len(hits)<=1
            if not hits:continue
            a=hits[0];k=pos[a]
            if not strict(p,k):continue
            i,s,sn,record=spare[a]
            assert z in pos and pos[z]>k and p[k+1:pos[z]+1]==seg[i+1:]
            ppre=p[:k]
            budget=sum((F(1,3*v) for v in ppre if v&1),F(0))
            assert budget<=F(11,a)
            R=product(p[:pos[z]])
            assert R==product(ppre)*(1-sn)
            assert 1-R<=sn+F(11,a)<=12*s
            if record:
                assert min(p[:pos[z]+1])>=seg[i]
                total[(seed,"minimum")]+=1
            total[(seed,"score")]+=1
    for seed,(seg,z,spare,suffix) in zip(seeds,data):
        print(seed,"terminal",z,"odd spares",len(spare),
              "suffix records before terminal",len(suffix)-1,
              "strict sampled arrivals",total[(seed,"score")],
              "strict record arrivals",total[(seed,"minimum")],flush=True)
    # Actual known cycle and its off-cycle even spare 4.
    # Each first arrival to 4 satisfying the same strict test has
    # distinct full-orbit score = prefix product times 3/4.
    ncheck=0
    for n in range(1,X+1,max(1,X//1024)):
        p=path(n)
        if 4 not in p:continue
        k=p.index(4)
        if not strict(p,k):continue
        z=product(p[:-1])*F(3,4)
        assert z==product(p[:k])*F(3,4)
        assert 1-z<=F(1,4)+F(11,4)
        ncheck+=1
    print("known-cycle spare controls",ncheck,flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cutoff",type=int,default=32768)
    checks(p.parse_args().cutoff)
