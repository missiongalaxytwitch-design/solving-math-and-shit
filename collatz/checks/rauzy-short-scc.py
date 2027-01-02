#!/usr/bin/env python3
"""Exact controls for short compressed Rauzy components and affine phase bounds."""
from collections import defaultdict, deque, Counter
from dataclasses import dataclass
from itertools import product
import random

@dataclass(frozen=True)
class Arc:
    path: tuple
    @property
    def u(self): return self.path[0]
    @property
    def v(self): return self.path[-1]
    @property
    def d(self): return len(self.path)-1
    @property
    def bits(self): return ''.join(v[0] for v in self.path[:-1])

def graph(w, k):
    walk = [w[i:i+k] for i in range(len(w)-k+1)]
    out = {v:set() for v in walk}
    for u,v in zip(walk,walk[1:]): out[u].add(v)
    marks = {v for v in out if len(out[v])==2} | {walk[-1]}
    arcs = []
    for u in sorted(marks):
        for v in sorted(out[u]):
            path = [u,v]
            while path[-1] not in marks:
                assert len(out[path[-1]]) == 1 and path[-1] not in path[:-1]
                path.append(next(iter(out[path[-1]])))
            arcs.append(Arc(tuple(path)))
    lookup = {(a.u,a.path[1]):a for a in arcs}
    t = next(i for i,v in enumerate(walk) if v in marks)
    seq=[]
    while t < len(walk)-1:
        a=lookup[walk[t],walk[t+1]]
        assert tuple(walk[t:t+a.d+1])==a.path
        seq.append((t,a))
        t+=a.d
    return len(out), marks, arcs, seq

def simple_cycle(v, adj):
    """A shortest return by BFS, found independently for every vertex."""
    queue=deque([(v,())]); seen={v}
    while queue:
        u,path=queue.popleft()
        for a in adj[u]:
            if a.v==v: return path+(a,)
            if a.v not in seen:
                seen.add(a.v); queue.append((a.v,path+(a,)))
    return None

def periodic(bits,n):
    return (bits*((n+len(bits)-1)//len(bits)))[:n]

def affine(w):
    m,b=1,0
    for i,bit in enumerate(w):
        if bit=='1':
            m*=3; b=3*b+(1<<i)
    return m,b

def actual(w, lift=0, d=1, signed=False):
    m,b=affine(w)
    mod=1<<len(w)
    x=(-b*d*pow(m,-1,mod))%mod
    x=(x if signed else (x or mod))+lift*mod
    states=[x]
    for bit in w:
        assert (x%2)==int(bit)
        x=(3*x+d)//2 if x%2 else x//2
        states.append(x)
    return states

def F_bound(A,U,P,k,a0,d):
    power=A+U
    numerator=3**(P+power)*(abs(a0)+d)
    return A+U+max(0,numerator.bit_length()-1-power-k)

def audit(w,k,ell,G,counts,states=None,d=1):
    V,marks,arcs,seq=G
    B=len(marks)
    assert k >= (B+1)*ell
    adj=defaultdict(list)
    for a in arcs:
        if a.d<=ell: adj[a.u].append(a)
    cycles={v:cyc for v in marks if (cyc:=simple_cycle(v,adj))}
    cyclic=set(cycles)
    counts['qualifying graphs']+=1
    if k<(3*B+1)*ell: counts['outside older sufficient cutoff']+=1
    counts['short arcs']+=sum(map(len,adj.values()))
    counts['cyclic marks']+=len(cyclic)
    # Independent reachability test for every cyclic mark, not only the observed walk.
    for v,cyc in cycles.items():
        bits=''.join(a.bits for a in cyc)
        assert periodic(bits,k)==v
        assert len(cyc)<=B and len(bits)<=B*ell
        direct=[a for a in adj[v] if a.v in cyclic]
        assert direct==[cyc[0]]
        # Every departure from the directed cycle through an acyclic mark
        # must fail to reach any cyclic mark.
        for a in adj[v]:
            if a==cyc[0]: continue
            reached=set(); todo=[a.v]
            while todo:
                u=todo.pop()
                assert u not in cyclic
                if u in reached: continue
                reached.add(u); todo.extend(b.v for b in adj[u])
    if cyclic:
        counts['cyclic graphs']+=1
        if k<(3*B+1)*ell: counts['cyclic outside older cutoff']+=1
    if len(cyclic)>0 and any(len(adj[v])>1 for v in cyclic):
        counts['cyclic graphs with exits']+=1
    # Inspect every maximal actual short excursion.
    i=0
    any_anchor=False
    while i<len(seq):
        if seq[i][1].d>ell: i+=1; continue
        j=i
        while j<len(seq) and seq[j][1].d<=ell: j+=1
        start=seq[i][0]; end=seq[j-1][0]+seq[j-1][1].d
        visits=[(t,a.u) for t,a in seq[i:j]]+[(end,seq[j-1][1].v)]
        cp=[h for h,(_,v) in enumerate(visits) if v in cyclic]
        counts['short excursions']+=1
        if not cp:
            assert len(visits)==len({v for t,v in visits})
            assert end-start<=(B-1)*ell
        else:
            assert cp==list(range(cp[0],cp[-1]+1))
            r,v=visits[cp[0]]; last,_=visits[cp[-1]]
            D=last-r
            assert end-start-D<=(B-1)*ell
            bits=''.join(a.bits for a in cycles[v])
            p=len(bits)
            assert w[r:last+k]==periodic(bits,k+D)
            counts['cyclic excursions']+=1
            counts['positive cyclic durations']+=int(D>0)
            if states is not None:
                m,b=affine(bits)
                q=(1<<p)-m
                L=q*states[r]-d*b
                assert L%(1<<(k+D))==0
                assert abs(q)<=3**p and b<=3**p-(1<<p)
                if L==0:
                    assert states[r+p]==states[r]
                    any_anchor=True
                    counts['anchor equalities']+=1
                else:
                    assert (1<<(k+D))<=abs(L)<=3**p*(abs(states[r])+d)
                    assert (1<<(k+D+r))<=3**(p+r)*(abs(states[0])+d)
                    counts['nonzero anchor bounds']+=1
                # Recompute scaled expression directly from source.
                mt,bt=affine(w[:r])
                assert (q*(mt*states[0]+d*bt)-(d*b<<r))==L<<r
                if L!=0:
                    assert end<=F_bound(start,(B-1)*ell,B*ell,k,states[0],d)
        i=j
    if states is not None and not any_anchor:
        A=V
        long_count=sum(a.d>ell for t,a in seq)
        for j in range(long_count+1):
            if A>=len(w)-k: break
            A=F_bound(A,(B-1)*ell,B*ell,k,states[0],d)
            if j<long_count: A+=V+1
        assert len(w)-k<=A
        counts['whole-window bounds']+=1

def run(w,counts,ks=None,lift=None,d=1,signed=False):
    states=actual(w,lift,d,signed) if lift is not None else None
    for k in (ks if ks is not None else range(1,len(w))):
        if k>=len(w): continue
        G=graph(w,k)
        B=len(G[1]); lim=k//(B+1)
        if not lim: continue
        # Every relevant cutoff: graph changes only at an arc length.
        choices=sorted({a.d for a in G[2] if a.d<=lim}|{lim})
        for ell in choices:
            audit(w,k,ell,G,counts,states,d)

def main():
    counts=Counter()
    for n in range(2,15):
        for w in product('01',repeat=n):
            run(''.join(w),counts)
    print('exhaustive:',dict(counts),flush=True)
    synth=Counter()
    rng=random.Random(175)
    fixtures=[
        '0'*90, '1'*90, '01'*80, '00101'*50,
        '0'*70+'1'*70, '0'*70+'1'*70+'0'*70,
        '01'*60+'001'*40+'01'*60,
        '0011'*50+'11001'*40+'0011'*50,
    ]
    for _ in range(80):
        parts=[]
        for _ in range(rng.randrange(1,5)):
            p=''.join(rng.choice('01') for _ in range(rng.randrange(1,7)))
            parts.append(p*rng.randrange(10,40))
        fixtures.append(''.join(parts))
    for idx,w in enumerate(fixtures):
        ks=sorted({k for k in (8,10,12,16,20,24,32,40,48,64,80,96,128,160,len(w)//2) if 1<=k<len(w)})
        run(w,synth,ks,lift=idx%3)
    print('synthetic realized:',dict(synth),flush=True)
    # Explicit positive anchor and non-anchor cases on same word.
    extra=Counter()
    for w in ['01'*80,'10'*80,'1'*160,'0'*160]:
        for lift in [0,1,2]:
            run(w,extra,[24,48,80,112],lift=lift)
    print('anchor controls:',dict(extra),flush=True)
    rational=Counter()
    for w in fixtures[:16]:
        for d in [3,5,7]:
            for lift in [-2,-1,1]:
                run(w,rational,[24,32,48,64,80],lift=lift,d=d,signed=True)
    print('signed rational controls:',dict(rational),flush=True)
    # A tiny graph with k below the sufficient cutoff can contain two
    # short cycles and short edges between them; don't extrapolate lemma.
    G=graph('00110100',1)
    adj=defaultdict(list)
    for a in G[2]:
        if a.d<=1: adj[a.u].append(a)
    assert all(simple_cycle(v,adj) for v in G[1])
    assert any(len(adj[v])>1 for v in G[1])
    print('below-cutoff counter-control: 00110100, k=1, ell=1',flush=True)
    G=graph('01001010',3)
    assert len(G[1])==1 and sorted(a.d for a in G[2])==[2,3]
    assert all(a.u==a.v=='010' for a in G[2])
    print('B*ell insufficient: 01001010, k=3, B=1, ell=3, two loops of lengths 2 and 3',flush=True)

if __name__=='__main__': main()
