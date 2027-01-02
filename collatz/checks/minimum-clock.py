"""Exact source recurrences and finite first-entry controls."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import comb, fsum

def T(x,c=1):
    return (3*x+c)//2 if x&1 else x//2

def children(x,c=1):
    yield 2*x,0
    a=2*x-c
    if a>0 and a%3==0:
        assert a//3&1
        yield a//3,1

def first_layer(B, N, exact_end=14):
    B=set(B)
    cur={y:{y:0} for y in B}
    e_history=[]
    npaths=0
    reports={}
    def weights(layer):
        a=defaultdict(F)
        for y, nodes in layer.items():
            for x,j in nodes.items():
                a[y,j]+=F(1,x)
        return a
    for n in range(N+1):
        if n in (16,24,32):
            for y,nodes in cur.items():
                a=[0.]*(n+1)
                for x,j in nodes.items(): a[j]+=1/x
                tot=fsum(a)
                reports[n,y]=(len(nodes),tot,0.5*fsum(abs(v/tot-comb(n,j)/2**n) for j,v in enumerate(a)) if tot else float('nan'))
        if n<=exact_end:
            H=weights(cur)
            for y,nodes in cur.items():
                for x,j in nodes.items():
                    u=x; odd=0
                    for _ in range(n):
                        assert u not in B
                        odd+=u&1;u=T(u)
                    assert u==y and odd==j
                    npaths+=1
            if n==0:
                e=dict(H)
            else:
                e=defaultdict(F)
                # Direct source, not H_n minus two shifted H_(n-1).
                for y,nodes in prev.items():
                    for x,j in nodes.items():
                        for u,d in children(x):
                            if u not in B: e[y,j+d]+=F(1,u)
                        e[y,j]-=F(1,2*x)
                        e[y,j+1]-=F(1,2*x)
                keys=set(H)|set(e)|set(lastH)|{(y,j+1) for y,j in lastH}
                for y,j in keys:
                    assert H[y,j]==e[y,j]+(lastH[y,j]+lastH[y,j-1])/2
            e_history.append(dict(e))
            # Reconstruct every cell from all signed sources.
            from_e=defaultdict(F)
            for t,es in enumerate(e_history):
                for (y,j),v in es.items():
                    for k in range(n-t+1): from_e[y,j+k]+=v*F(comb(n-t,k),2**(n-t))
            assert all(H[k]==from_e[k] for k in set(H)|set(from_e))
            lastH=dict(H); lastH=defaultdict(F,lastH)
        if n==N: break
        prev=cur
        cur={y:{} for y in B}
        for y,nodes in prev.items():
            for x,j in nodes.items():
                for u,d in children(x):
                    if u in B: continue
                    assert u not in cur[y]
                    cur[y][u]=j+d
        assert sum(map(len,cur.values()))==len({u for nodes in cur.values() for u in nodes})
    print("first-entry",sorted(B),"replayed",npaths)
    for (n,y),(cnt,m,tv) in sorted(reports.items()):
        print(f"  n={n:2} root={y:2} vertices={cnt:6} mass={m:.7f} TV={tv:.6f}")

def certified_closed(c,N):
    D=set(); failures=0
    for start in range(1,N+1):
        path=[];seen=set();x=start
        while x not in seen and x not in D and len(path)<1000 and x.bit_length()<200:
            path.append(x);seen.add(x);x=T(x,c)
        if x in seen or x in D: D.update(path)
        else: failures+=1
    assert all(T(x,c) in D for x in D)
    return D,failures

def check_forest(c,N):
    D,miss=certified_closed(c,N)
    label={}
    for x in D:
        seq=[];seen=set();u=x
        while u not in seen:
            seq.append(u);seen.add(u);u=T(u,c)
        y=min(seq);n=seq.index(y);j=sum(v&1 for v in seq[:n])
        label[x]=(y,n,j)
    H=defaultdict(F)
    for x,key in label.items(): H[key]+=F(1,x)
    e=defaultdict(F)
    roots={x for x in D if label[x][0]==x}
    for y in roots:
        assert y&1 or (c==0) # positive maps have no even minimum
        e[y,0,0]+=F(1,y)
    for x,(y,n,j) in label.items():
        for u,d in children(x,c):
            if u in D:
                yy,nn,jj=label[u]
                if u<=y:
                    assert u in roots and d==1
                else:
                    assert (yy,nn,jj)==(y,n+1,j+d)
                    e[y,n+1,j+d]+=F(1,u)
        e[y,n+1,j]-=F(1,2*x)
        e[y,n+1,j+1]-=F(1,2*x)
    keys=set(e)|set(H)|{(y,n+1,j+d) for y,n,j in H for d in (0,1)}
    for y,n,j in keys:
        assert e[y,n,j]==H[y,n,j]-(H[y,n-1,j]+H[y,n-1,j-1])/2
    # The finite graph has no infinite-layer limit: exact restricted residual
    # and root birth/removal flux cancel (including all missing-child corrections).
    fluxes=[]
    for Y in (1,4,16,128,1024):
        f=lambda y:min(y,Y)
        signed=sum((f(y)*(sum((F(1,u) for u,d in children(x,c) if u in D),F(0))-F(1,x))
                    for x,(y,n,j) in label.items()),F(0))
        flux=sum((F(f(label[T(u,c)][0])-f(u),u) for u in roots),F(0))
        assert signed==flux
        fluxes.append(float(flux))
    print(f"closed +{c}: vertices={len(D)}, roots={len(roots)}, excluded seeds={miss}, fluxes={fluxes}")

def residue_constant():
    lo=sum((F(1,(2*i+1)*7**(2*i+1)) for i in range(16)),F(0))
    hi=lo+F(1,33*7**33)*F(49,48)
    for N in (1,2,4,8,16,64,256,1024):
        direct=sum((F(1,2*k+1) for k in range(N)),F(0))-sum((F(1,2*x) for x in range(1,3*N+1)),F(0))
        H=lambda n:sum((F(1,x) for x in range(1,n+1)),F(0))
        assert direct==H(2*N)-H(N)/2-H(3*N)/2
        assert lo-F(2,N)<direct<hi+F(2,N)
    print("residue constant checks=8; last sum",float(direct))

if __name__=="__main__":
    first_layer({1},32)
    first_layer({5},32)
    first_layer({1,5,17},32)
    for c in (1,3,5,7):
        check_forest(c,512)
    residue_constant()
