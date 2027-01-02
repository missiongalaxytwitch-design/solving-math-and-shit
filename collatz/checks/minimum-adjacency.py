"""Exact dyadic grouping and finite minimum-label controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F

def T(x,c=1):
    return (3*x+c)//2 if x&1 else x//2

def oddpart(x):
    return x//(x&-x)

def minimum(n,c,cache):
    if n in cache: return cache[n]
    path=[]; seen={}; x=n
    while x not in seen and x not in cache and len(path)<3000 and x.bit_length()<200:
        seen[x]=len(path);path.append(x);x=T(x,c)
    if x in cache:
        m=cache[x]; upto=len(path)
    elif x in seen:
        upto=seen[x]; m=min(path[upto:])
        for v in path[upto:]: cache[v]=m
    else:
        return None
    for v in reversed(path[:upto]):
        m=min(v,m);cache[v]=m
    return cache[n]

def add(d,y,v):
    if y is not None: d[y]+=v

def nozero(d): return {k:v for k,v in d.items() if v}

def group(cores,K):
    """Finite support on odd cores, all their dyadic lifts allowed."""
    chi=lambda x: 3*(x%3==2)-1
    raw=defaultdict(F); C=defaultdict(F); leading=defaultdict(F)
    limit=defaultdict(F); tail=defaultdict(F)
    for u,y in cores.items():
        for k in range(K):
            x=u<<k
            r=F(3,2*x-1) if x%3==2 else F(0)
            raw[y]+=r-F(1,2*x)
            leading[y]+=F(chi(x),2*x)
            C[y]+=r-F(3*(x%3==2),2*x)
        # exact remaining leading dyadic series from k=K onward
        x=u<<K
        tail[y]+=F(1,2*x)*(F(4,3)*chi(x)+F(2,3)*chi(2*x))
        limit[y]+=F((u%3==2)-(u%3==0),u)
    assert all(raw[y]==leading[y]+C[y] for y in raw)
    assert all(leading[y]+tail[y]==limit[y] for y in raw)
    # Paired positions 3v and 3v+2, v odd, same denominator 3v.
    S=defaultdict(F); J=defaultdict(F); A=defaultdict(F)
    for v in range(1,(max(cores)+2)//3+2,2):
        u=3*v; x=u+2
        add(S,cores.get(x),F(1,u));add(S,cores.get(u),-F(1,u))
        add(A,cores.get(x),F(1,x));add(A,cores.get(u),-F(1,u))
        add(J,cores.get(x),F(2,u*x))
    assert nozero(A)==nozero(limit)
    assert all(S[y]==raw[y]+tail[y]-C[y]+J[y] for y in raw)
    # Omitted affine terms at all remaining lifts are nonnegative,
    # at most sum(3/(2x(2x-1))) <= sum(1/x^2) for x>=2.
    bound=sum((F(4,3*(u<<K)**2) for u in cores),F(0))
    print(f"grouped cores={len(cores)} labels={len(raw)} levels={K} affine tail <={float(bound):.3g}")
    return len(cores)*K

def graph_checks(c,N):
    cache={}; checked=0; skipped=0; projected=0; roots=set(); nonunit_roots=set()
    for x in range(1,N+1):
        y=minimum(x,c,cache)
        if y is None:
            skipped+=1;continue
        checked+=1
        z=T(x,c)
        yz=minimum(z,c,cache)
        assert yz>=y
        assert minimum(2*x,c,cache)==y
        u=oddpart(x)
        assert minimum(u,c,cache)==y
        if y==x:
            assert x&1
            roots.add(x)
            if x%3==0: nonunit_roots.add(x)
        if y%3==0:
            assert u==y
        if x%3==0:
            w=T(u,c)
            assert w%3!=0
            assert minimum(w,c,cache)>=y
            assert w<=((3*u+c)//2)
            if y%3!=0: assert minimum(w,c,cache)==y
            projected+=1
        if yz>y:
            assert x==y
    # A unit root can never have a nonunit minimum on its future.
    for y in roots:
        z=minimum(T(y,c),c,cache)
        assert z>=y and z%3!=0
    core={u:minimum(u,c,cache) for u in range(1,1024,2)}
    core={u:y for u,y in core.items() if y is not None}
    print(f"+{c}: certified={checked} skipped={skipped} unit projections={projected} roots={len(roots)} nonunit roots={len(nonunit_roots)}")
    return group(core,12)

def first_entry(n,B):
    while n not in B:
        n=T(n)
    return n

if __name__=="__main__":
    total=graph_checks(1,8192)+graph_checks(5,8192)+graph_checks(7,8192)
    B={1,5,17}
    core={u:first_entry(u,B) for u in range(1,1024,2)}
    for x in range(1,16385): assert first_entry(x,B)==first_entry(oddpart(x),B)
    total+=group(core,12)
    print(f"exact dyadic terms={total}; first-entry dyadic checks=16384")
