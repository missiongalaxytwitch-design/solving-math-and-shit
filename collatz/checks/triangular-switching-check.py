#!/usr/bin/env python3
"""Exact finite checks for Note 177. Logs are base 2 integer exponents."""
from itertools import product
from math import comb
from random import Random

def matrices(mu, nu, optional):
    d=len(mu)
    out=[]
    for bit in (0,1):
        mat=[[None]*d for _ in range(d)]
        for i in range(d):
            mat[i][i]=mu[i]+(1-2*bit)*nu[i]
            for j in range(i+1,d):
                if j!=i+1 or not optional or bit==i%2:
                    mat[i][j]=(i+j)%3
        out.append(mat)
    return out

def exact_and_max(word,mats):
    d=len(mats[0])
    P=[[int(i==j) for j in range(d)] for i in range(d)]
    M=[[0 if i==j else None for j in range(d)] for i in range(d)]
    for b in word:
        A=mats[b]
        Q=[[0]*d for _ in range(d)]
        N=[[None]*d for _ in range(d)]
        for i in range(d):
            for j in range(i,d):
                terms=[(P[i][k],M[i][k],A[k][j]) for k in range(i,j+1)
                       if A[k][j] is not None and M[i][k] is not None]
                Q[i][j]=sum(p*(1<<a) for p,m,a in terms)
                if terms: N[i][j]=max(m+a for p,m,a in terms)
        P,M=Q,N
    return P,M

def relax(word, mu, nu, inds):
    # All diagonal positions nondecreasing, zero-duration stays allowed.
    best=[0]*len(inds)
    for b in word:
        pref=best[0]
        nxt=[]
        for x,k in enumerate(inds):
            pref=max(pref,best[x])
            nxt.append(pref+mu[k]+(1-2*b)*nu[k])
        best=nxt
    return max(best)

configs=[([6,6,6,6],[-3,-1,0,3],False),
         ([6,4,6,6],[-3,1,0,2],True),
         ([5,5,5,5],[1,-2,2,-1],False)]
cnt=goodcnt=retained=closed=0
for mu,nu,optional in configs:
    mats=matrices(mu,nu,optional)
    d=len(mu); K=max(a for mat in mats for row in mat for a in row if a is not None)
    for t in range(1,9):
        for w in product((0,1),repeat=t):
            P,M=exact_and_max(w,mats)
            # Use shorter valid windows for small-word checks; theorem uses log t.
            L=next((L for L in range(1,t+1) if all(len(set(w[s:s+L]))==2
                         for s in range(t-L+1))), t+1) if optional else 1
            for i in range(d):
                for j in range(i,d):
                    m=j-i
                    R=relax(w,mu,nu,list(range(i,j+1)))
                    high=max(mu[i:j+1])
                    inds=[k for k in range(i,j+1) if mu[k]==high]
                    assert R>=relax(w,mu,nu,inds)
                    retained+=1
                    if all(x==mu[i] for x in mu[i:j+1]) and all(nu[k]<=nu[k+1] for k in range(i,j)):
                        D=[0]
                        for b in w:D.append(D[-1]+1-2*b)
                        assert R==mu[i]*t+nu[j]*D[-1]+(nu[i]-nu[j])*min(D)
                        closed+=1
                    if M[i][j] is None:
                        assert P[i][j]==0
                    else:
                        paths=1 if m==0 else sum(comb(t,r)*comb(m-1,r-1)
                                     for r in range(1,min(m,t)+1))
                        assert (1<<M[i][j])<=P[i][j]<=paths*(1<<M[i][j])
                        assert M[i][j]<=R+m*K
                    cnt+=1
                    if m*L<t:
                        # Shift each of m desired cut positions by at most mL
                        # then replace m diagonal edges by permitted transitions.
                        assert M[i][j] is not None
                        assert R-M[i][j] <= (m*m*L+m)*K
                        goodcnt+=1
print("exact product/path-count and relaxed-upper controls:",cnt)
print("good-window rounded-cut lower controls:",goodcnt)
print("maximal-mean retained-list lower controls:",retained)
print("monotone-slope closed-form controls:",closed)

# Strict toy: the difference of two upper-right entries with weights 2,
# plus constant 1. The two endpoint pairs differ; not Collatz invariant.
matsA=matrices([6,6],[-3,3],False)
matsB=matrices([6,6],[-2,4],False)
def toy(n):
    w=tuple(map(int,bin(n)[3:]))
    p,_=exact_and_max(w,matsA)
    q,_=exact_and_max(w,matsB)
    val=2*(p[0][1]-q[0][1])+1
    assert val%2
    return val>0
for t in (5,8,11):
    diff=sum(toy(n)!=toy(3*n) for n in range(1<<t,1<<(t+1)))
    assert diff>0
    print(f"strict toy t={t}: n,3n opposite signs {diff}/{1<<t}")

rng=Random(177)
for t in (64,256,1024):
    w=tuple(rng.randrange(2) for _ in range(t))
    mu,nu,opt=configs[1]
    P,M=exact_and_max(w,matrices(mu,nu,opt))
    R=relax(w,mu,nu,list(range(4)))
    top=relax(w,mu,nu,[0,2,3])
    assert P[0][3]>0 and R>=top
    print(f"mixed mean t={t}: relaxed={R}, top-only={top}, actual max-log={M[0][3]}")
