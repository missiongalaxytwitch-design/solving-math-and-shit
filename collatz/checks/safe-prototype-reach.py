#!/usr/bin/env python3
"""Exact lower and rigorous high-boundary upper reachability for safe matched words."""
from collections import deque,Counter
import sys

def cone(d,c):
    return (c==0 if d==0 else 1<=c<=5*((1<<d)-1) and c%2 and (d!=1 or c==1))

def step(d,c,a,b):
    p=d+b-a
    if p<0:return None
    n=(1<<p)+(c<<b)-1
    if n%3:return None
    z=n//3
    if z<0 or (z%2 != (p>0)):return None
    return p,z

def neighbors(d,c,cap):
    for b in range(1,cap-d+2):
        v=step(d,c,1,b)
        if v and cone(*v):yield v,(1,),(b,)
    for B in range(2,cap-d+4):
        for b in range(1,B):
            u=step(d,c,2,b)
            if u is None:continue
            v=step(*u,1,B-b)
            if v and cone(*v):yield v,(2,1),(b,B-b)

def close(cap,seeds):
    # parent maps reachable states to a witness; high-boundary seeds marked None.
    parent={s:None for s in seeds};q=deque(parent);edges=0
    while q:
        u=q.popleft()
        for v,w,b in neighbors(*u,cap):
            edges+=1
            if v not in parent:
                parent[v]=(u,w,b);q.append(v)
    return parent,edges

def incoming(cap):
    # The only complete block lowering delta is (2,1) with alt (1,1).
    d=cap+1;out=set()
    for c in range(1,5*((1<<d)-1)+1,2):
        if not cone(d,c):continue
        u=step(d,c,2,1)
        if u:
            v=step(*u,1,1)
            if v and v[0]==cap and cone(*v):out.add(v)
    return out

def witness(state,parent):
    W=[];B=[]
    # Pullback blocks were assembled from the target backwards. Walking the
    # predecessor links from final state reverses the block order.
    while state!=(0,0):
        p=parent[state];assert p is not None
        state,w,b=p
        W.extend(reversed(w));B.extend(reversed(b))
    return tuple(W),tuple(B)

def main():
    rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
    query={(r[4],r[5]) for r in rows}
    cap=int(sys.argv[2]);assert all(d<=cap for d,c in query)
    low,le=close(cap,[(0,0)])
    boundary=incoming(cap)
    high,he=close(cap,[(0,0),*boundary])
    assert low.keys()<=high.keys()
    print('cap',cap,'lower',len(low),'upper',len(high),'incoming',len(boundary),
          'edges',le,he,'queries',len(query),'exact-yes',len(query&low.keys()),
          'exact-no',len(query-high.keys()),'ambiguous',len((query&high.keys())-low.keys()))
    rclear=[r for r in rows if (r[4],r[5]) in low]
    ramb=[r for r in rows if (r[4],r[5]) in high and (r[4],r[5]) not in low]
    yes={r[0] for r in rclear};possible=yes|{r[0] for r in ramb}
    P=int(sys.argv[3]) if len(sys.argv)>3 else 8191
    print('realizable prototypes',len(yes),'protected',P+1-len(possible),
          'ambiguous prototypes',len(possible-yes),'possible rows',len(rclear)+len(ramb),
          'realizable rows',len(rclear),'units protected',sum(m%3!=0 and m not in possible for m in range(P+1)))
    if len(sys.argv)>4:
        with open(sys.argv[4],'w') as f:
            for qstate in sorted(query&low.keys()):
                W,B=witness(qstate,low)
                print(*qstate,''.join(map(str,W)) if W else '-',
                      ','.join(map(str,B)) if B else '-',file=f)
if __name__=='__main__':main()
