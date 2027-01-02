#!/usr/bin/env python3
"""Exact finite functional-graph energy bounds and dyadic tail controls."""
from collections import deque
from fractions import Fraction as Q
from math import comb
import random

def oddmap(x):
    t=3*x+1
    return t//(t&-t)

def graph_bound(vertices, edges, weights):
    """Maximum product per observed sink tree, product over discovered cycles.
    All weights >=1, with the trivial fixed point's weight set to one.
    """
    indeg={v:0 for v in vertices}
    best={v:weights.get(v,Q(1)) for v in vertices}
    for u,v in edges.items():
        assert u in vertices and v in vertices
        indeg[v]+=1
    todo=deque(v for v in vertices if indeg[v]==0)
    product=Q(1); sinks=0; cycles=0; alive=set(vertices)
    while todo:
        u=todo.popleft()
        alive.remove(u)
        if u not in edges:
            product*=best[u]; sinks+=1
            continue
        v=edges[u]
        best[v]=max(best[v],best[u]*weights.get(v,Q(1)))
        indeg[v]-=1
        if indeg[v]==0: todo.append(v)
    # What remains is exactly the discovered directed cycles; their incoming
    # trees must not contribute to the cycle component.
    while alive:
        u=next(iter(alive)); v=u; cycles+=1
        while True:
            alive.remove(v)
            product*=weights.get(v,Q(1))
            v=edges[v]
            if v==u: break
    return product,sinks,cycles

def brute(vertices,edges,weights):
    # Independent set enumeration, using path sets rather than the DP.
    reach={}; cycle={}; terminal={}
    for u in vertices:
        path=[]; v=u
        while v not in path:
            path.append(v)
            if v not in edges: break
            v=edges[v]
        if v not in edges:
            terminal[u]=('sink',v); cycle[u]=set()
        else:
            c=set(path[path.index(v):]); terminal[u]=('cycle',min(c));cycle[u]=c
        reach[u]=set(path)
    vs=list(vertices); best=Q(1)
    for mask in range(1<<len(vs)):
        S=[v for i,v in enumerate(vs) if mask>>i&1]
        if any(cycle[v] and v not in cycle[v] for v in S): continue
        if any(terminal[u]==terminal[v] and v not in reach[u] and u not in reach[v]
               for i,u in enumerate(S) for v in S[:i]): continue
        p=Q(1)
        for v in S:p*=weights.get(v,Q(1))
        best=max(best,p)
    return best

def extend(vertices,edges,step):
    new={u:step(u) for u in vertices if u not in edges}
    edges.update(new); vertices.update(new.values())

def scales(L):
    """Uniform counts for every positive forward-closed injective shortcut set."""
    powers=[1]
    while powers[-1]<=2**L: powers.append(3*powers[-1])
    j=[next(i for i,p in enumerate(powers) if p>2**k) for k in range(L)]
    N=[1]; O=[1]
    for m in range(1,L+1):
        bt=[0]*(m+2);ot=[0]*(m+2)
        for k in range(m,-1,-1):
            bt[k]=bt[k+1]+comb(m,k)
            ot[k]=ot[k+1]+(comb(m-1,k-1) if k else 0)
        N.append(min([2**m]+[N[l]+bt[j[l]] for l in range(m)]))
        O.append(min([2**(m-1)]+[N[l]+ot[j[l]] for l in range(m)]))
    return N,O

def tail(M,L,O):
    assert 0<=M<=L and len(O)>L
    assert 3**8*20**8<2**5*39**8
    a=Q(39,40)
    return sum((Q(O[m],3*2**m) for m in range(M+1,L+1)),Q(0))+Q(320,3)*a**(L+1)

def synthetic():
    rng=random.Random(1742027); tests=0
    for n in range(2,10):
        for _ in range(60):
            vs=set(range(1,n+1))
            full={v:rng.randrange(1,n+1) for v in vs}
            weights={v:Q(rng.randrange(2,9),2) for v in vs}
            edges={}; prev=graph_bound(vs,edges,weights)[0]
            order=list(vs);rng.shuffle(order)
            for u in order:
                edges[u]=full[u]
                curr=graph_bound(vs,edges,weights)[0]
                assert curr==brute(vs,edges,weights)
                assert curr<=prev;prev=curr;tests+=1
    print("synthetic exhaustive partial graph comparisons",tests)

def collatz():
    rounds=0; new_edges=0
    for B in [32,128,512,2048,8192,32768]:
        vs=set(range(1,B+1,2)); edges={1:1}
        w={v:Q(3*v+1,3*v) for v in vs if v>1}
        old=graph_bound(vs,edges,w)[0]
        initial=float(old); mid=None; j=0
        while j<256:
            extend(vs,edges,oddmap);j+=1
            p,s,c=graph_bound(vs,edges,w)
            assert p<=old;old=p;rounds+=1
            if j==8:mid=(float(p),s)
            if s==0:
                assert c==1 and p==1
                break
        assert s==0
        print("seeds cutoff",B,"initial product",initial,"round8",mid,"closed round",j,"edges",len(edges))
        new_edges+=len(edges)
    print("actual monotonic rounds",rounds,"total verified edges",new_edges)

def dyadic_control():
    # A second direct enumeration: for small m, count every shortcut parity
    # word by the actual orbit of its representative in [1,2^m].
    N,O=scales(1024); controls=0
    for m in range(1,13):
        allc=[0]*(m+1);odd=[0]*(m+1)
        for x in range(1,2**m+1):
            y=x; j=0
            for _ in range(m):
                d=y&1;j+=d;y=(3*y+1)//2 if d else y//2
            allc[j]+=1;odd[j]+=(x&1);controls+=1
        assert allc==[comb(m,j) for j in range(m+1)]
        assert odd==[0]+[comb(m-1,j-1) for j in range(1,m+1)]
    last=None
    for M in [20,40,71,100,128,256,512,768,1024]:
        t=tail(M,1024,O)
        if last is not None: assert t<=last
        last=t;print("cutoff exponent",M,"tail upper",float(t))
    print("parity histogram controls",controls)
    assert all(N[m]*20**m<=8*39**m for m in range(len(N)))

if __name__=='__main__':
    synthetic();collatz();dyadic_control()
