"""Exact certificate for a tighter distinct odd-unit packing bound.

Depends on the published verification below 2**71 (not reproduced here).
No simulation of a failing orbit is used. All proof-critical comparisons
use integers/Fraction. Floating point is only for printed summaries.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import comb

M=71
L=512
RHO=F(39,40)
Q=2*RHO

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def tables(L):
    row=[1]; tails=[[1,0]]
    for n in range(1,L+1):
        row=[1]+[a+b for a,b in zip(row,row[1:])]+[1]
        assert len(row)==n+1
        # Independent binomial coefficients, then separate suffix sum.
        other=[comb(n,k) for k in range(n+1)]
        assert row==other
        t=[0]*(n+2)
        for k in range(n,-1,-1): t[k]=t[k+1]+row[k]
        assert t[0]==2**n
        tails.append(t)
    return tails,[3**j for j in range(L+1)]

def prior_bound(tails,powers):
    # Independently reproduce the seed bound of Note 170a.
    N=[1]; O=[1]
    for m in range(1,L+1):
        n=2**m; o=2**(m-1)
        for r in range(1,min(3,m)+1):
            j=bisect_right(powers,2**(m-r))
            n=min(n,N[m-r]+m+tails[m][j])
            o=min(o,N[m-r]+m+tails[m-1][j-1])
        N.append(n); O.append(o)
    assert 3**5<2**8 and F(3,2)**8<32*RHO**8
    assert Q>F(3,2) and 1+3*Q/(Q-1)<8
    tail=F(8,3)*RHO**(L+1)/(1-RHO)
    val=sum((F(O[m],3*2**m) for m in range(M+1,L+1)),F(0))+tail
    assert val<F(107,500)<F(7,32)
    return tail

def unit_bad_bound(lo,x,h,a):
    q,rem=divmod(x-lo,2**h)
    u=q-q//3; u1=q+1-(q+1)//3
    return u*a+(u1-u)*min(a,(rem+1)//2)

def grid(C,K,tails,powers,M=M,L=L):
    """For a distinct segment above 2**M with correction <= C,
       bound its cumulative count of odd units at each grid point."""
    lo=2**M
    pts=[lo]; bounds=[0]
    for m in range(M+1,L+1):
        for i in range(2**(K-1)+1,2**K+1):
            x=i*2**(m-K)
            best=x//2
            choice=None
            for h in range(max(2,m-K-4),m+1):
                jmax=bisect_left(powers,(C.denominator*2**h+C.numerator-1)//C.numerator)-1
                for j in range(max(1,jmax-9),jmax+1):
                    assert j<h
                    num=C.numerator*powers[j]*x
                    den=C.denominator*2**h
                    z=(num+den-1)//den
                    k=bisect_left(pts,z)
                    if k==len(pts):continue
                    a=tails[h-1][j]
                    cnt=unit_bad_bound(lo,x,h,a)
                    cost=bounds[k]+j+cnt
                    if cost<best:
                        best=cost; choice=(h,j,k,num,den,a)
            if choice is not None:
                h,j,k,num,den,a=choice
                assert num<=pts[k]*den and pts[k]<x
                assert k==0 or num>pts[k-1]*den
                assert best==bounds[k]+j+unit_bad_bound(lo,x,h,a)
            pts.append(x); bounds.append(best)
    finite=sum((F(o,3)*(F(1,a)-F(1,b))
                for a,b,o in zip(pts,pts[1:],bounds[1:])),F(0))
    return pts,bounds,finite

def log_lower(c):
    # c in (1,2); the four-term alternating Taylor polynomial.
    t=c-1
    return t-t*t/2+t**3/3-t**4/4

def certificate(tails,powers,tail):
    one_nonunit=F(1,3*2**M)
    C=F(5,4)
    for K,nextC in [(4,F(10,9)),(5,F(12,11)),(7,F(25,23))]:
        pts,bounds,finite=grid(C,K,tails,powers)
        total=finite+tail+one_nonunit
        assert total<log_lower(nextC)
        print("input",C,"grid subdivisions per octave",2**(K-1),
              "points",len(pts),"finite",float(finite),
              "tail",float(tail),"all odd loss upper",float(total),
              "next",nextC,flush=True)
        C=nextC
    assert total<F(83027,1000000)<F(1,12)<log_lower(F(25,23))
    ln2lower=2*(F(1,3)+F(1,3**3*3)+F(1,3**5*5))
    assert total/ln2lower<F(121,1000)

def residue_controls(tails):
    # For an odd starting residue, the next h-1 shortcut parity bits
    # count completed odd-to-odd steps before shortcut time h.
    checks=0
    for h in range(2,13):
        mask=2**h-1
        count={}
        for x in range(1,2**h,2):
            y=x;k=0
            for _ in range(h-1):
                y=T(y); k+=y&1
            count[x]=k
        for j in range(1,h):
            a=sum(k>=j for k in count.values())
            assert a==tails[h-1][j]
            # Diverse whole and partial periods, including wraparound.
            for lo in (0,1,2**(h-1)-1,2**h+3):
                for length in (1,2**(h-1)+1,2**h,2*2**h+1,3*2**h,5*2**h+17):
                    x=lo+length
                    actual=sum(1 for v in range(lo+1,x+1)
                               if v&1 and v%3 and count[v&mask]>=j)
                    assert actual<=unit_bad_bound(lo,x,h,a)
                    checks+=1
    print("direct residue/interval comparisons",checks,flush=True)

def path(x):
    seq=[];seen=set()
    while x not in seen:
        assert len(seq)<10000
        seq.append(x);seen.add(x);x=T(x)
    return seq

def path_controls(tails,powers):
    segments=0; comparisons=0
    for x in (27,703,871,6171,77031,837799,2**127-1):
        p=path(x); assert 1 in p
        # Finite high segments above smaller, known cutoffs. These
        # are not assumed to continue above the cutoff forever.
        for m in (4,6,8):
            lo=2**m
            seg=[]
            for v in p+[0]:
                if v>lo:
                    seg.append(v);continue
                if not seg:continue
                odds=[y for y in seg if y&1]
                P=F(1)
                for y in odds:P*=F(3*y+1,3*y)
                C=F(5,4)
                if P<=C and odds:
                    # Check the exact accelerated formula for each
                    # pair of consecutive odd states in the segment.
                    pos={y:i for i,y in enumerate(seg)}
                    for a,b in zip(odds,odds[1:]):
                        e=pos[b]-pos[a]
                        assert b*2**e==3*a+1
                    stop=max(seg).bit_length()
                    pts,bd,_=grid(C,2,tails,powers,M=m,L=stop)
                    units=[y for y in odds if y%3]
                    for t,n in zip(pts,bd):
                        assert sum(y<=t for y in units)<=n
                        comparisons+=1
                    segments+=1
                seg=[]
    print("high-segment controls",segments,"grid count comparisons",comparisons,flush=True)

if __name__=="__main__":
    tails,powers=tables(L)
    tail=prior_bound(tails,powers)
    residue_controls(tails)
    path_controls(tails,powers)
    certificate(tails,powers,tail)
