"""Exact finite controls for first-crossing gain cylinders and tilted intercepts."""
from collections import defaultdict, Counter
from fractions import Fraction as F


def is_cross(t,j,h=F(1)):
    return (1<<t)*h.denominator < 3**j*h.numerator


def replay(t,j,B,word,z,mod):
    root=z+mod*17
    x=root; j2=0
    for i in range(1,t+1):
        odd=(word>>(t-i))&1
        if odd:
            assert x%3==2
            x=(2*x-1)//3; j2+=1
        else: x*=2
        assert x>0
        assert is_cross(i,j2)==(i==t)
    assert j==j2 and x*mod==(root<<t)-B and x<root
    # Independently run the forward path and its homogeneous prefix.
    y=x; j2=0
    for i in range(1,t+1):
        j2+=y&1; y=(3*y+1)//2 if y&1 else y//2
        assert is_cross(i,j2)
    assert y==root and j2==j


def classes(L,do_replay=False):
    items=defaultdict(set); counts=Counter(); multiplicities=Counter(); visited=0; replays=0
    powers3=[3**j for j in range(L+1)]
    def dfs(t,j,b,word):
        nonlocal visited,replays
        visited+=1
        if (1<<t)<powers3[j]:
            counts[t]+=1
            z=b*pow(1<<t,-1,powers3[j])%powers3[j]
            items[j].add(z)
            multiplicities[t,j,z]+=1
            if do_replay and t<=19:
                replay(t,j,b,word,z,powers3[j]);replays+=1
            return
        if t==L or (1<<L)>=powers3[j+L-t]:return
        dfs(t+1,j,2*b,word<<1)
        dfs(t+1,j+1,2*b+powers3[j],(word<<1)|1)
    dfs(0,0,0,0)
    assert all(n<=t//6+1 for (t,j,z),n in multiplicities.items())
    minimal=defaultdict(set);mass=F(0)
    for j,cc in sorted(items.items()):
        for z in cc:
            if not any(z%powers3[i] in minimal[i] for i in range(1,j)):
                minimal[j].add(z)
        mass+=F(len(minimal[j]),powers3[j])
    return mass,visited,counts,items,minimal,replays


def direct_cross(z,L):
    # Enumerate actual residue branches independently of affine numerator construction.
    todo=[(z,0,0)]
    while todo:
        x,t,j=todo.pop()
        if is_cross(t,j): return True
        if t<L:
            todo.append((2*x,t+1,j))
            if x%3==2: todo.append(((2*x-1)//3,t+1,j+1))
    return False


def first_cross_counts(T):
    alive={0:1};counts=Counter();s=F(0);vals={0:F(0)}
    for t in range(1,T+1):
        nxt=defaultdict(int)
        for j,n in alive.items():
            nxt[j]+=n
            if is_cross(t,j+1):
                s+=F(n,3**(j+1));counts[t]+=n
            else:nxt[j+1]+=n
        alive=nxt;vals[t]=s
    return vals,counts


def tilted(k):
    h=F(1,1<<k);N=24*(k+1)
    alive={0:(F(1),F(0))};hit=F(0);mu=F(0);Bhit=F(0);Mhit=F(0);occupancy=F(0);cells=0
    for t in range(1,N+1):
        nxt=defaultdict(lambda:[F(0),F(0)])
        for j,(p,b) in alive.items():
            cells+=1
            occupancy+=p*h*F(3**j,1<<(t-1))
            for nj,q,B in ((j,p/4,b/2),(j+1,3*p/4,b/2+p/4)):
                W=F(1<<t,3**nj)
                if W<h:
                    assert W>=2*h/3 and nj==j+1
                    hit+=q;mu+=q*W*W;Bhit+=B;Mhit+=q*h/W
                else:
                    nxt[nj][0]+=q;nxt[nj][1]+=B
        alive=nxt
    Mlast=sum((p*h*F(3**j,1<<N) for j,(p,b) in alive.items()),F(0))
    assert Mhit+Mlast-h==occupancy/4
    assert occupancy<=6 and Bhit<=F(7,3) and hit>=F(1,2)
    assert F(2,9)*h*h<=mu<=h*h
    assert (F(29,30)**24)<F(1,2)
    print(f'h=2^-{k}: N={N}, states={cells}, mean count/h^2={float(mu/h**2):.9f}, tilted intercept={float(Bhit):.9f}, hit={float(hit):.9f}')
    return cells


def T(x):return (3*x+1)//2 if x&1 else x//2

def finite_orbit(x):
    seen=set()
    while x not in seen and len(seen)<10000:
        seen.add(x);x=T(x)
    assert x in seen
    return seen


def orbit_union():
    checks=0
    for seeds in ((1,),(27,),(27,31,703),(871,6171,77031),(2**24-1,2**30-1)):
        U=set().union(*(finite_orbit(x) for x in seeds))
        for X in (128,1024,8192):
            image=set(range(1,X+1));n=sum(x<=X for x in U)
            for k in range(1,25):
                image={T(x) for x in image}
                assert n<=len(image)+len(seeds)*k
                checks+=1
    print('orbit-union comparisons:',checks)


if __name__=='__main__':
    vals,counts=first_cross_counts(512)
    assert F(391,225)**2>3 # ((1+sqrt(3))/(2sqrt(2)))<29/30
    tail=30*F(29,30)**513
    for L in (11,19,22,25,28):
        mass,n,got,items,minimal,replays=classes(L,do_replay=(L==28))
        assert got==Counter({t:v for t,v in counts.items() if t<=L})
        if L==11:
            modulus=3**max(items)
            for z in range(modulus):
                assert direct_cross(z,L)==any(z%3**j in minimal[j] for j in minimal)
            print('independent residue comparison:',modulus)
        upper=mass+vals[512]-vals[L]+tail
        print(f'L={L}: words={sum(got.values())}, classes={sum(map(len,items.values()))}, maximal cylinders={sum(map(len,minimal.values()))}, DFS vertices={n}, replay={replays}, union={mass}, upper={float(upper):.12f}')
        if L==28:
            assert mass==F(181089049,387420489)
            assert sum(got.values())==385259 and replays==3331
            assert mass>F(4674,10000) and upper<F(474,1000)
    print('total tilted states:',sum(tilted(k) for k in range(7)))
    orbit_union()
