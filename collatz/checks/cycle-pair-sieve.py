#!/usr/bin/env python3
"""Exact inverse-ancestor cut table for Note 174x.

Reads the plain-text jobs produced by cycle-pair-census.py on stdin.
Writes the extended jobs for cycle-pair-sieved-search.cpp on stdout.
No assumption of exhaustion beyond the explicitly enumerated inverse words.
"""
from itertools import product
from random import Random
from fractions import Fraction as Q
import argparse
import sys

def cuts(F,kmax):
    """Thresholds of definite descent to <=F for residues mod 3^kmax.
    Inverse step blocks are (2^a*x-1)/3 with a>=1, preceded by
    a-1 even inverses. Here the total exponent is at most 2*kmax.
    """
    m=3**kmax
    table=[0]*m
    witness=[None]*m
    pm=2*kmax
    visited=0;qual=0
    def walk(k,p,C,B,w):
        nonlocal visited,qual
        visited+=1
        if k:
            assert B==3**k
            t=(B*F+C)//2**p
            if t>=F+1 and 2**p*(F+1)>C:
                qual+=1
                r=C*pow(2**p,-1,B)%B
                for u in range(r,m,B):
                    if table[u]<t:
                        table[u]=t
                        witness[u]=w
        if k==kmax:return
        for a in range(1,pm-p+1):
            walk(k+1,p+a,(C<<a)+B,3*B,w+(a,))
    walk(0,0,0,1,())
    return table,witness,(visited,qual)

def verify_witness(x,w,F):
    n=x
    for a in w:
        q=(n<<a)-1
        assert q%3==0
        n=q//3
        assert n>0 and n%2
    assert n<=F
    # Forward shortcut iteration returns to x along the inverse word,
    # independently of the formula that built the threshold.
    for _ in range(sum(w)):
        n=(3*n+1)//2 if n%2 else n//2
    assert n==x

def controls():
    rng=Random(17424)
    successes=0
    for F,k in ((32,3),(64,4),(128,5),(256,5),(512,6)):
        tab,words,_=cuts(F,k);m=len(tab)
        for x in range(F+1,4*F+1):
            if x<=tab[x%m]:
                verify_witness(x,words[x%m],F)
                successes+=1
    print("inverse witness controls",successes,"positive starts",file=sys.stderr)

def job_cut(F,tab,d,b,x,A,y,S,T):
    m=len(tab)
    X=x+A*T;Y=y+S*T
    P=3**d;D=2**d;B=2**b
    # y=(P*(x+1)-D)/(D*B) on the exact first-run progression.
    gain=P*pow(D*B,-1,m)%m
    intercept=(gain-pow(B,-1,m))%m
    out=[]
    for r in range(m):
        s=(gain*r+intercept)%m
        if r%3==0 or s%3==0: # no cycle local minimum divisible by 3
            out.append(X)
        else:
            ycut=(D*B*tab[s]+D)//P-1
            out.append(min(X,max(0,tab[r],ycut)))
    return out

def tighten(F,G,line,fs,dlo):
    orient,d,b,x,A,y,S,T,z,R=map(int,line.split())
    # For y<2F its following even descent must have b'=1. Then
    # W_y+W_{z2} < F/y+F/(2*z2) <= F/y+F/2^(f2+1).
    assert y+S*T<2*F
    target=Q(F*dlo[3],G)-Q(F,2**(fs[2]+1))
    def mass(t):
        return Q(F,x+A*t)*(1-Q(2,3)**d)+Q(F,y+S*t)
    if mass(0)<=target:
        print("analytic exclusion",orient,d,b,"pair cap",float(mass(0)),"need",float(target),file=sys.stderr)
        return None
    l,h=0,T+1
    while h-l>1:
        m=(l+h)//2
        if mass(m)>target:l=m
        else:h=m
    assert mass(l)>target and (l==T or mass(l+1)<=target)
    if (orient,d,b)==(0,1,1):
        # 1st rise d=1,b=1: x=(4y-1)/3, W_x=F/(4y-1)<1/4.
        # If next odd rise e>=13, with b'=1 the first-three mass
        # is <1.25+(2/3)^13, too small. If e<=8, next peak
        # cannot reach the floor f2. Thus 9<=e<=12.
        assert Q(5,4)+Q(2,3)**13 < Q(F*dlo[3],G)
        assert Q(3,2)**8 * (y+S*l+1)/2 < 2**fs[2]
        print("backward (1,1): subsequent odd length 9..12",file=sys.stderr)
    print("three-minimum cut",orient,d,b,"T+1",T+1,"new",l+1,file=sys.stderr)
    return (orient,d,b,x,A,y,S,l,z,R)

def exact_count(a,A,T,table):
    m=len(table);inv=pow(A,-1,m)
    n=0
    for r,c in enumerate(table):
        t0=(r-a)*inv%m
        lo=max(0,(c-a)//A+1)
        t=lo+(t0-lo)%m
        if t<=T:n+=(T-t)//m+1
    return n

def pair_controls():
    rng=Random(17425)
    F=64;k=4
    tab,w,_=cuts(F,k)
    for _ in range(100):
        x=rng.randrange(F+1,8*F)|1
        d=((x+1)&-(x+1)).bit_length()-1
        peak=3**d*((x+1)>>d)-1
        b=(peak&-peak).bit_length()-1
        y=peak>>b
        if y<=F:continue
        A=2**(d+b+1);S=2*3**d;T=rng.randrange(1,30)
        c=job_cut(F,tab,d,b,x,A,y,S,T)
        n=0
        for t in range(T+1):
            xx=x+A*t;yy=y+S*t
            assert yy==(3**d*(xx+1)-2**d)//2**(d+b)
            excluded=(xx%3==0 or yy%3==0 or xx<=tab[xx%len(tab)] or yy<=tab[yy%len(tab)])
            assert (xx<=c[xx%len(c)])==excluded
            n+=not excluded
        assert n==exact_count(x,A,T,c)
    print("100 randomized pair/threshold controls passed",file=sys.stderr)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--depth",type=int,default=9)
    ap.add_argument("--no-sieve",action="store_true")
    ap.add_argument("--tighten",action="store_true",help="also use proved three-minimum mass cut")
    ap.add_argument("--select",help="one branch, orientation,d (e.g. 0,6)")
    args=ap.parse_args()
    assert 1<=args.depth<=12
    controls();pair_controls()
    lines=sys.stdin.read().splitlines()
    F,scale,qhi,H,jobs=map(int,lines[0].split())
    tab,w,stats=cuts(F,args.depth)
    print("inverse words",stats,"modulus",len(tab),file=sys.stderr)
    # Verify each final winning threshold at the largest positive member
    # of its residue class <= threshold. Includes endpoint parity lifts.
    checked=0
    for r,c in enumerate(tab):
        if not c:continue
        v=c-(c-r)%len(tab)
        if v<=F:continue
        verify_witness(v,w[r],F);checked+=1
    print("winning threshold witnesses checked",checked,file=sys.stderr)
    entries=[]
    for i in range(jobs):
        line=lines[1+3*i]
        orient,d,b,x,A,y,S,T,z,R=map(int,line.split())
        if args.select and (orient,d)!=tuple(map(int,args.select.split(","))):continue
        if args.tighten:
            j=tighten(F,scale,line,list(map(int,lines[2+3*i].split())),list(map(int,lines[3+3*i].split())))
            if j is None:continue
            line=" ".join(map(str,j))
            orient,d,b,x,A,y,S,T,z,R=j
        entries.append((i,line))
    print(F,scale,qhi,H,len(entries),len(tab))
    for i,line in entries:
        orient,d,b,x,A,y,S,T,z,R=map(int,line.split())
        c=job_cut(F,tab,d,b,x,A,y,S,T)
        if args.no_sieve:c=[0]*len(c)
        n=exact_count(x,A,T,c)
        print("branch",orient,d,b,"starts",T+1,"after inverse cut",n,
              "ratio",float(Q(n,T+1)),file=sys.stderr)
        print(line);print(lines[2+3*i]);print(lines[3+3*i]);print(*c)
