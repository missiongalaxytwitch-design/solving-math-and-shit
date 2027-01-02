"""Exact finite controls for fixed-degree polynomial digit kernels and carry coupling."""
from itertools import product, combinations
from collections import Counter, defaultdict
from math import comb
import random
import sympy as S
from fractions import Fraction

# Odd multiplier carry chain and exact joint bit covariance.
carrychecks=0;words=0;cov=[]
for q in (3,5,9,27):
    C=Counter()
    for c in range(q):
        for b in (0,1):
            y=(q*b+c)%2;d=(q*b+c)//2
            assert 0<=d<q and (1-2*b)*(1-2*y)==(-1)**c
            C[d]+=1;carrychecks+=1
    assert all(C[d]==2 for d in range(q))
    assert sum((-1)**c for c in range(q))==1
    for t in (4,8,12):
        seen=set();cross=0
        for r in range(1<<t):
            c=0;out=0;sx=sy=0
            for i in range(t):
                b=(r>>i)&1;y=(q*b+c)%2;c=(q*b+c)//2
                out|=y<<i;sx+=1-2*b;sy+=1-2*y
            assert out==q*r%(1<<t) and c==q*r//(1<<t)
            seen.add(out);cross+=sx*sy;words+=1
        assert len(seen)==1<<t
        cov.append((q,t,Fraction(cross,t*2**t)))
print('carry transition cells',carrychecks,'literal word products',words)
for q,t,v in cov:print('multiplier',q,'length',t,'normalized carry covariance',v)

# Linear scattered scores: expansion in centered digit monomials
# after absorbing the fixed first digit into coefficients.
rng=random.Random(17625)
K=5
patterns=['']+[''.join(x) for k in range(1,K+1) for x in product('01',repeat=k)]
def wordcounts(w):
    c={'':1}
    for b in w:
        for p,v in list(c.items()):
            if len(p)<K:c[p+b]=c.get(p+b,0)+v
    return c
def profiles(coef):
    prof=[Counter() for _ in range(K+1)]
    for p,a in coef.items():
        k=len(p)
        for r in range(k+1):
            for bs in combinations(range(k),r):
                bins=tuple(y-x-1 for x,y in zip((-1,)+bs,bs+(k,)))
                sign=1
                for i in bs:sign*=1 if p[i]=='0' else -1
                prof[r][bins]+=a*2**(K-k)*sign
    return prof
def choose(n,r):return comb(n,r) if 0<=r<=n else 0
def evalkernel(prof,t,idx):
    gaps=tuple(y-x-1 for x,y in zip((0,)+idx,idx+(t+1,)))
    return sum(a*prodint(choose(g,s) for g,s in zip(gaps,bins))
               for bins,a in prof.items())
def prodint(xs):
    p=1
    for a in xs:p*=a
    return p
def evaluate(prof,w):
    t=len(w);s=0
    eps=[0]+[1 if b=='0' else -1 for b in w]
    for r,pr in enumerate(prof):
        for idx in combinations(range(1,t+1),r):
            s+=evalkernel(pr,t,idx)*prodint(eps[i] for i in idx)
    return s
def symbolic(prof,t,ix):
    gaps=[y-x-1 for x,y in zip((0,)+ix,ix+(t+1,))]
    def binompoly(x,k):
        return S.prod(x-i for i in range(k))/S.factorial(k)
    return S.expand(sum(a*S.prod(binompoly(g,s) for g,s in zip(gaps,bins))
                            for bins,a in prof.items()))

scores=[{p:rng.randrange(-3,4) for p in patterns} for _ in range(4)]
# Examples where highest degrees cancel.
scores += [{'0':1,'1':-1},{'01':1,'10':-1},
           {'00':2,'11':2,'01':-2,'10':-2}]
kernelchecks=0;boundary=0
t=S.Symbol('t')
for coef in scores:
    prof=profiles(coef)
    for _ in range(18):
        w=''.join(rng.choice('01') for i in range(rng.randrange(1,11)))
        actual=sum(a*wordcounts(w).get(p,0) for p,a in coef.items())
        assert evaluate(prof,w)==2**K*actual
        kernelchecks+=1
    for r,pr in enumerate(prof):
        ix=tuple(S.symbols(f'i0:{r}'))
        P=symbolic(pr,t,ix)
        if P==0:continue
        d=S.Poly(P,t,*ix).total_degree()
        for h in (1,2):
            Q=S.expand(P.subs({t:t+h,**{i:i+h for i in ix}},simultaneous=True)-P)
            assert Q==0 or S.Poly(Q,t,*ix).total_degree()<d
            boundary+=1
print('exact scattered score kernel checks',kernelchecks,'symbolic boundary reductions',boundary)

# Exact product linearization for a nonlinear example.
# N01*N10 = counts of compatible two embeddings whose union has <=4 letters.
p,q='01','10'
co=Counter()
for l in range(2,5):
    for I in combinations(range(l),len(p)):
        for J in combinations(range(l),len(q)):
            if set(I)|set(J)!=set(range(l)):continue
            w=['?']*l
            for i,b in zip(I,p):w[i]=b
            if any(w[i] not in ('?',b) for i,b in zip(J,q)):continue
            for i,b in zip(J,q):w[i]=b
            co[''.join(w)]+=1
linearchecks=0
for l in range(1,11):
    for bits in product('01',repeat=l-1):
        N=wordcounts('1'+''.join(bits))
        assert N.get(p,0)*N.get(q,0)==sum(a*N.get(v,0) for v,a in co.items())
        linearchecks+=1
print('nonlinear score linearization checks',linearchecks)

# Non-invariant example score signs at octave scale; exact finite counts,
# not claimed to establish the limiting theorem.
for t0 in (8,12,16):
    diff1=diff2=0
    def signs(n):
        w=bin(n)[2:];a=b=z=0
        for x in w:
            if x=='0':a+=1;z-=b
            else:b+=1;z+=a
        return 2*(a-b)+1>0,2*z+1>0
    for n in range(1<<t0,1<<(t0+1)):
        x,y=signs(n),signs(3*n)
        diff1+=x[0]!=y[0];diff2+=x[1]!=y[1]
    print('octave',t0,'imbalance/ordered pair example disagreements',diff1,diff2,'of',1<<t0)
# Constant ordered kernels: elementary symmetric polynomials of fair signs.
# At finite t the coupled chaoses are not simply independent across orders.
# Their limiting matched-order correlations in the theorem are (1/3)^r.
for t in (8,12,16):
    E=[[sum((-1)**j*choose(m,j)*choose(t-m,r-j) for j in range(r+1))
         for r in (1,2,3)] for m in range(t+1)]
    cross=[[0]*3 for _ in range(3)]
    marginal=[0]*3
    for x in range(1<<t):
        ex=E[x.bit_count()];ey=E[(3*x% (1<<t)).bit_count()]
        for i in range(3):
            marginal[i]+=ex[i]**2
            for j in range(3):cross[i][j]+=ex[i]*ey[j]
    assert marginal==[(1<<t)*comb(t,r) for r in (1,2,3)]
    print('matched-order carry-chaos correlation length',t,
          *[str(Fraction(cross[i][i],marginal[i])) for i in range(3)])
# Carry-conditioned exact elementary-symmetric cross-moment DP.
# M[c,r,s] is the sum of e_r(input)e_s(output) over words ending in c.
M=[[[int(c==0 and i==0 and j==0) for j in range(4)] for i in range(4)] for c in range(3)]
for t in range(1,1025):
    Z=[[[0]*4 for i in range(4)] for c in range(3)]
    for c in range(3):
        for b in (0,1):
            d=(3*b+c)//2;ex=1-2*b;ey=1-2*((3*b+c)%2)
            for i in range(4):
                for j in range(4):
                    Z[d][i][j]+=M[c][i][j]
                    if i:Z[d][i][j]+=ex*M[c][i-1][j]
                    if j:Z[d][i][j]+=ey*M[c][i][j-1]
                    if i and j:Z[d][i][j]+=ex*ey*M[c][i-1][j-1]
    M=Z
    if t in (8,12,16,64,256,1024):
        vs=[Fraction(sum(M[c][r][r] for c in range(3)),(1<<t)*comb(t,r)) for r in (1,2,3)]
        print('exact carry-chaos DP length',t,*[f'{float(v):.9f}' for v in vs])
print('All exact controls passed.')
