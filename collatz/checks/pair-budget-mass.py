"""Forward census of first counted mergers for adjacent starts (Python 3).

Aggregate by total odd events, not by clock. Each entry retains
(number of cylinders, greatest clock, numerator of their Haar mass
with denominator 2**greatest_clock). Assertions enabled.
"""
import argparse
from fractions import Fraction
from math import comb
from collections import Counter

# Accumulate count, maximum clock, and exact dyadic mass.
def add(table, key, count, clock, num):
    old = table.get(key)
    if old is None:
        table[key] = (count, clock, num)
        return
    c, t, a = old
    m = max(t, clock)
    table[key] = (c + count, m, (a << (m-t)) + (num << (m-clock)))


def census(J):
    P = [3**i for i in range(J+1)]
    layers = [{} for _ in range(2*J+1)]
    layers[0][(0, 0, 1)] = (1, 0, 1)
    hits = {}
    rejected = {}
    states = edges = 0
    for h in range(2*J+1):
        current = layers[h]
        layers[h] = {}
        states += len(current)
        for (i,j,A), (count,t,num) in current.items():
            assert i+j == h and i >= j and (i > j or A > 0)
            assert A != 0
            # A = 3**i * Y - 3**j * X, without dividing by a power of 3.
            v = (abs(A) & -abs(A)).bit_length() - 1
            # Both even e times, then both odd if e < v;
            # otherwise exactly one odd when e = v.
            for e in range(v+1):
                B = A // (1 << e)
                possibilities = [(1,1)] if e < v else [(1,0),(0,1)]
                for p,q in possibilities:
                    k,l = i+p,j+q
                    if k > J or l > J:
                        add(rejected, 0, count, t+e+1, num)
                        continue
                    C = 3**(p+q)*B + q*P[k] - p*P[l]
                    assert C % 2 == 0
                    C //= 2
                    clock = t+e+1
                    edges += 1
                    if C == 0:
                        # By the unit-after-first-odd property, equality
                        # of these scaled endpoints forces equal counts.
                        assert k == l
                        add(hits, k, count, clock, num)
                    else:
                        if k < l:
                            k,l,C = l,k,-C
                        elif k == l:
                            C = abs(C)
                        add(layers[k+l], (k,l,C), count, clock, num)
    assert sum(Fraction(n,1<<t) for _,t,n in hits.values()) + Fraction(rejected[0][2],1<<rejected[0][1]) == 1
    return hits, states, edges


def direct(J):
    """Uncompressed low-bit prefix traversal with two actual intercepts."""
    stack = [(0,0,0,1,0)]
    hist = Counter()
    states = 0
    while stack:
        t,x,i,y,j = stack.pop()
        states += 1
        if x == y and i == j:
            hist[i,t] += 1
            continue
        assert t < (2*J+1)*(4*J+2)
        for bit in (0,1):
            a,b = x + bit*3**i, y + bit*3**j
            p,q = a%2,b%2
            if i+p <= J and j+q <= J:
                stack.append((t+1,(a*3+1)//2 if p else a//2,i+p,
                               (b*3+1)//2 if q else b//2,j+q))
    hits = {}
    for q in sorted({q for q,t in hist}):
        rows = [(t,n) for (k,t),n in hist.items() if k == q]
        hi = max(t for t,n in rows)
        hits[q] = (sum(n for t,n in rows),hi,sum(n<<(hi-t) for t,n in rows))
    return hits, states


def frontier(H):
    powers=[3**i for i in range(H+2)]
    layers=[{} for _ in range(H+2)]
    layers[0][(0,0,1)]=(1,0,1)
    out={}
    absorbed={}
    for h in range(H+2):
        current=layers[h]
        layers[h]={}
        for (i,j,A),(c,t,a) in current.items():
            if h>=H:
                add(out,(i,j),c,t,a)
                continue
            v=(abs(A)&-abs(A)).bit_length()-1
            for e in range(v+1):
                B=A//(1<<e)
                for p,q in ([(1,1)] if e<v else [(1,0),(0,1)]):
                    k,l=i+p,j+q
                    value=3**(p+q)*B+q*powers[k]-p*powers[l]
                    assert value%2==0
                    C=value//2
                    if C==0:
                        assert k==l
                        add(absorbed,k,c,t+e+1,a)
                    else:
                        if k<l: k,l,C=l,k,-C
                        elif k==l: C=abs(C)
                        add(layers[k+l],(k,l,C),c,t+e+1,a)
    mass=lambda r:Fraction(r[2],1<<r[1])
    assert sum(map(mass,out.values()))+sum(map(mass,absorbed.values()))==1
    amp=sum(max(i-j,1)*mass(row) for (i,j),row in out.items())
    def survival(n,d):
        if n<0: return Fraction(1)
        return Fraction(sum(comb(n,(n+s)//2) for s in range(max(-n,1-d),min(n,d)+1) if (n+s)%2==0),1<<n)
    def lower(J):
        total=Fraction(0)
        for (i,j),row in out.items():
            if i>J or j>J: value=Fraction(1)
            elif i==j: value=survival(2*J-i-j-1,1)
            else: value=survival(2*J-i-j,i-j)
            total+=value*mass(row)
        total+=sum(mass(row) for q,row in absorbed.items() if q>J)
        return total
    return out,absorbed,amp,lower


def replay(n,q,t,endpoint):
    # A direct integer witness for each newly extended maximum.
    x,y,i,j=n,n+1,0,0
    for h in range(1,t+1):
        p,r=x%2,y%2
        x=(3*x+1)//2 if p else x//2
        y=(3*y+1)//2 if r else y//2
        i,j=i+p,j+r
        assert ((x,i)==(y,j))==(h==t)
    assert x==y==endpoint and i==j==q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=int,default=20)
    parser.add_argument('--direct-through',type=int,default=11)
    parser.add_argument('--frontier',type=int,default=28)
    args = parser.parse_args()
    hits, states, edges = census(args.budget)
    D = min(args.budget, args.direct_through)
    check, direct_states = direct(D)
    assert check == {q: row for q,row in hits.items() if q <= D}
    previous = [3,5,9,15,18,27,32,37,42,47,52,57,69,72,89,92,109,112,129,132]
    total = Fraction(0)
    max_date = 0
    print('J,exact_cylinders,longest_exact,mass_numerator,mass_denominator,remaining_mass')
    for q in range(1,args.budget+1):
        c,t,n = hits[q]
        mass = Fraction(n,1<<t)
        total += mass
        max_date = max(max_date,t)
        assert total < 1
        if q <= len(previous):
            assert max_date == previous[q-1]
        print(q,c,t,mass.numerator,mass.denominator,format(float(1-total),'.12f'),sep=',')
    for q,t,n,y in [(19,129,1261088892477724682523082110406868860928,2153674667),
                      (20,132,6003096299920435234398252296982144221184,3844509842)]:
        if q <= args.budget:
            assert hits[q][1]==t
            replay(n,q,t,y)
    print('Census states:',states,'event edges:',edges,
          'direct states:',direct_states,'direct budget:',D,
          'exact remaining mass:',1-total)
    if args.frontier:
        _,_,amp,bound=frontier(args.frontier)
        print('Frontier odd-event threshold:',args.frontier, 'amplitude:',amp, 'approx:',float(amp))
        for q in (20,100,1000):
            val=bound(q)
            if q<=args.budget:
                assert val<=1-sum(Fraction(n,1<<t) for j,(_,t,n) in hits.items() if j<=q)
            print('tail lower bound at',q,':',format(float(val),'.12f'))

if __name__ == '__main__':
    main()
