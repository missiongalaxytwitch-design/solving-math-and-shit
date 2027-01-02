#!/usr/bin/env python3
"""Pure-forward upper margins for permanent record labels.
At a fixed time group by endpoint and compare exact energy products. Prior
endpoint maxima are all strictly shorter. A losing label never returns.
"""
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict,Counter
import sys

def U(x):
    y=3*x+1;b=y&-y;return y//b,b.bit_length()-1

def direct(n,y):
    return H(n,y%3**n)
@lru_cache(None)
def H(n,r):
    if n==0:return Q(0)
    return max([Q(0)]+[ (3*H(n-1,((2**a*r-1)//3)%3**(n-1))+1)/2**a
                        for a in range(1,n+3) if (2**a*r-1)%3==0])

def true_factor(n,y,s,x):
    h=Q(y)-Q(3**n*x,2**s)
    if h!=direct(n,y) or h<=direct(n-1,y):return Q(1)
    return (Q(y)-direct(n-1,y))/(Q(y)-h)

class Forward:
    def __init__(self,orig,cut):
        self.n=0;self.orig=sorted(set(orig));assert all(x>0 and x%2 for x in self.orig)
        self.cut=cut;self.states={x:(x,0) for x in self.orig}
        self.best={};self.upper={x:Q(3*x+1,3*x) for x in self.orig if 1<x<=cut}
        self.death={};self.cause={};self.arrival={};self.p3=1
    def advance(self,control=False):
        self.n+=1;n=self.n;self.p3*=3
        rows=defaultdict(list)
        for x,(v,s) in self.states.items():
            y,a=U(v);s+=a;self.states[x]=(y,s)
            p=Q((1<<s)*y,self.p3*x)
            rows[y].append((x,p,s))
            if y==1 and x!=1:self.arrival.setdefault(x,n)
        exact=0
        for y,grp in rows.items():
            # Strictly shorter best competitor, empty included at every y.
            prev=self.best.get(y,Q(1));top=max(p for x,p,s in grp)
            for x,p,s in grp:
                if x not in self.upper:continue
                if p<top or p<=prev:
                    f=Q(1)
                    if x not in self.death:
                        self.death[x]=n;self.cause[x]='same' if p<top else 'shorter'
                else:f=min(self.upper[x],p/prev)
                assert 1<=f<=self.upper[x]
                self.upper[x]=f
                if control:
                    t=true_factor(n,y,s,x);assert f>=t;exact+=1
            self.best[y]=max(prev,top)
        return exact

def tests():
    # Separate complete literal history-comparison audit, including
    # same-depth strict losses and equal-energy shorter losses.
    seeds=list(range(1,128,2));F=Forward(seeds,127);old={x:Q(3*x+1,3*x) for x in seeds if x>1};history=defaultdict(list);states={x:(x,0) for x in seeds};checks=0;directtests=0
    for n in range(1,11):
        now=defaultdict(list)
        for x,(v,s) in states.items():
            y,a=U(v);s+=a;states[x]=(y,s);p=Q(y*(1<<s),3**n*x);now[y].append((x,p));history[y].append((n,x,p))
        directtests+=F.advance(control=True)
        for y,group in now.items():
            for x,p in group:
                if x==1:continue
                same=[q for k,z,q in history[y] if k==n and q>p]
                shorter=[q for k,z,q in history[y] if k<n]+[Q(1)]
                cand=Q(1) if same or max(shorter)>=p else min(old[x],p/max(shorter))
                assert cand==F.upper[x];old[x]=cand;checks+=1
    print('literal history comparison controls',checks,'exact H-row upper controls',directtests)

def sample(cut,competitors):
    F=Forward(range(1,competitors+1,2),cut)
    peak=0
    for n in range(1,201):
        F.advance()
        if n in (1,2,4,8,12,16,24,32,48,64,96,128,200) or len(F.death)==len(F.upper):
            # Summing f bounds by log(1+t)<=t avoids floating arithmetic.
            from math import log1p
            fsum=sum((log1p(float(p-1)) for p in F.upper.values()))
            alive=len(F.upper)-len(F.death)
            print('cut',cut,'competitorCut',competitors,'depth',n,'remaining',alive,'arrived',sum(x<=cut for x in F.arrival),'upper log sum (display)',f'{fsum:.12g}')
        if len(F.death)==len(F.upper) and len(F.arrival)==len(F.orig)-1:break
    assert len(F.death)==len(F.upper)
    assert all(x in F.arrival for x in F.upper)
    early=sum(F.death[x]<F.arrival[x] for x in F.upper);equal=sum(F.death[x]==F.arrival[x] for x in F.upper)
    assert early+equal==len(F.upper)
    lag=max((F.arrival[x]-F.death[x],x) for x in F.upper)
    print('death causes',dict(Counter(F.cause.values())),'before arrival',early,'at arrival',equal,'max saved odd steps',lag)

def main():
    tests();sample(511,511);sample(4095,4095);sample(4095,8191);sample(32767,32767)
if __name__=='__main__':main()
