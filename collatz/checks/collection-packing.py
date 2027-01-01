"""Exact collective loss bounds for disjoint failing Collatz components.

Uses Note 170b's published-verification-dependent per-orbit C=25/23
and the elementary analytic packing tail. Does not reproduce Barina's
verification below 2**71. No positive failing component is simulated.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from math import comb

M,L,K=71,512,6
B=2**M
C=F(25,23)
RHO=F(39,40)
Q=2*RHO
J0=1024

def short_cycles():
    p3=lo=hi=1
    for j in range(1,J0+1):
        p3*=3;lo*=3*B;hi*=3*B+1
        t=p3.bit_length()
        assert 2**(t-1)<p3<2**t
        # Any possible period t' >= t; min-height product <= (1+1/(3B))**j.
        assert (lo<<t)>p3*hi
    print("excluded all hypothetical odd cycle lengths through",J0,flush=True)

def tables():
    row=[1]; tails=[[1,0]]
    for n in range(1,L+1):
        row=[1]+[a+b for a,b in zip(row,row[1:])]+[1]
        other=[comb(n,k) for k in range(n+1)]
        assert row==other
        t=[0]*(n+2)
        for k in range(n,-1,-1):t[k]=t[k+1]+row[k]
        assert t[0]==2**n
        tails.append(t)
    return tails,[3**j for j in range(L+1)]

def unit_bad(lo,x,h,a):
    q,r=divmod(x-lo,2**h)
    u=q-q//3;u1=q+1-(q+1)//3
    return u*a+(u1-u)*min(a,(r+1)//2)

def grid(tails,powers):
    pts=[B]; core=[0]; union=[0]
    for m in range(M+1,L+1):
        for i in range(2**(K-1)+1,2**K+1):
            x=i*2**(m-K);bc=bu=x//2
            wc=wu=None
            for h in range(max(2,m-K-4),m+1):
                jmax=bisect_left(powers,(C.denominator*2**h+C.numerator-1)//C.numerator)-1
                for j in range(max(1,jmax-9),jmax+1):
                    assert 1<=j<h<=L<=J0
                    num=C.numerator*powers[j]*x
                    den=C.denominator*2**h
                    k=bisect_left(pts,(num+den-1)//den)
                    if k==len(pts):continue
                    a=tails[h-1][j];d=unit_bad(B,x,h,a)
                    cc=core[k]+d
                    cu=union[k]+core[k]+d
                    if cc<bc:bc=cc;wc=(k,num,den,h,j,d)
                    if cu<bu:bu=cu;wu=(k,num,den,h,j,d)
            for w,v,full in [(wc,bc,False),(wu,bu,True)]:
                if w is not None:
                    k,num,den,h,j,d=w
                    assert num<=den*pts[k] and pts[k]<x
                    assert k==0 or num>den*pts[k-1]
                    assert d==unit_bad(B,x,h,tails[h-1][j])
                    assert v==(core[k] if not full else union[k]+core[k])+d
            pts.append(x);core.append(bc);union.append(bu)
    def integrate(v):
        return sum((F(o,3)*(F(1,a)-F(1,b))
                    for a,b,o in zip(pts,pts[1:],v[1:])),F(0))
    return len(pts),integrate(core),integrate(union)

def certificate():
    # Core N_m <= 8 Q**m by the same elementary binomial estimate as Note 170a.
    assert 3**5<2**8 and F(3,2)**8<32*RHO**8
    assert Q>F(3,2) and 1+3*Q/(Q-1)<8
    # The union tail is N_m <= (13+m/100) Q**m,
    # using the cycle count bound and ceil(m/P) <= 1+m/J0.
    assert (8+2*Q)/(Q-1)<13
    assert F(8,J0)/(Q-1)<F(1,100)
    n,fc,fu=grid(*tables())
    star=RHO**(L+1)/(1-RHO)
    tc=F(8,3)*star
    tu=(13*star+F(1,100)*star*(L+1+RHO/(1-RHO)))/3
    core=fc+tc
    union=fu+tu
    allstarts=(F(5,2)+F(1,2*B))*union
    assert core<F(1,12)
    ln2lower=2*(F(1,3)+F(1,3**3*3)+F(1,3**5*5))
    assert core/ln2lower<F(121,1000)
    assert union<F(11,100)
    assert allstarts<F(11,40)<F(5,18) # ln(4/3)>1/3-1/18
    print("grid points",n,"core finite",float(fc),"tail",float(tc),
          "bound",float(core),flush=True)
    print("union finite",float(fu),"tail",float(tu),
          "bound",float(union),"arbitrary-start bound",float(allstarts),flush=True)

def graph_controls():
    # Synthetic tail+cycle graphs validate the collision bound for a
    # fixed iterate of a map on a single selected forward orbit.
    # No arithmetic property of Collatz is inferred from these models.
    tests=0
    for pre in range(0,24):
        for period in range(1,18):
            n=pre+period
            f=list(range(1,n))+[pre]
            for m in range(1,43):
                target=[]
                for x in range(n):
                    y=x
                    for _ in range(m):y=f[y]
                    target.append(y)
                c=Counter(target)
                for y in range(n):
                    if y<pre:
                        assert c[y]<=1
                    else:
                        assert c[y]<=1+(m+period-1)//period
                # When the preperiod is dropped, all targets are unique.
                assert len(set(target[pre:]))==period
                tests+=1
    print("synthetic tail/cycle clock checks",tests,flush=True)

if __name__=="__main__":
    short_cycles()
    graph_controls()
    certificate()
