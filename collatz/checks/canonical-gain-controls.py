"""Independent exhaustive small-depth comparison of the canonical gain DP.

Run with the compiled canonical-inverse-gain.cpp executable as sole argument.
"""
from itertools import combinations
from fractions import Fraction
from subprocess import run
import sys

def allwords(n,cap):
    for S in range(n,cap+1):
        for cuts in combinations(range(1,S),n-1):
            a=tuple(v-u for u,v in zip((0,)+cuts,cuts+(S,)))
            C=sum(3**(n-1-i)*2**s for i,s in enumerate((0,)+cuts))
            yield a,S,C

def grow(w):
    s=0
    for i,a in enumerate(w,1):
        s+=a
        if 2**s>3**i:return False
    return True

N=7
cmd=run([sys.argv[1],str(N),'--dump'],check=True,capture_output=True,text=True)
rows={}
for line in cmd.stdout.splitlines():
    if line.startswith('R '):
        _,n,r,S,C,g,b,k,t=line.split()
        rows[int(n),int(r)]=tuple(map(int,(S,C,g,b,k,t)))
d=[{0:(0,0,())}]; words=0
for n in range(1,N+1):
    m=3**n
    tab={}
    for w,S,C in allwords(n,4*n):
        words+=1
        r=C*pow(2,-S,m)%m
        assert r%3
        if r not in tab or (S,-C)<(tab[r][0],-tab[r][1]):
            tab[r]=S,C,w
        elif (S,C)==tab[r][:2]:
            assert w==tab[r][2]
    assert len(tab)==2*3**(n-1)
    d.append(tab)

def good(w):
    C=S=0
    for j,a in enumerate(w,1):
        C=3*C+2**S;S+=a
        r=C*pow(2,-S,3**j)%3**j
        if d[j][r][:2]!=(S,C):return False
        g=Fraction(3**j,2**S)
        if any(Fraction(3**k,2**d[k][r%3**k][0])>g for k in range(j)):
            return False
    return True

compares=0; inverse=0
for n in range(1,N+1):
    for r,(S,C,w) in d[n].items():
        k,t=max(((k,d[k][r%3**k][0]) for k in range(n+1)),key=lambda kt:Fraction(3**kt[0],2**kt[1]))
        assert rows[n,r]==(S,C,int(grow(w)),int(good(w)),k,t)
        compares+=1
        # Three positive odd lifts, including a representative as small as possible.
        # Independent direct inverse/forward replay of the chosen word.
        for z in (r if r%2 else r+3**n, r+(101 if r%2==0 else 100)*3**n, r+(1001 if r%2==0 else 1000)*3**n):
            y=z
            for a in reversed(w):
                assert (2**a*y-1)%3==0
                y=(2**a*y-1)//3
                assert y>0 and y%2
            assert y==(2**S*z-C)//3**n
            for a in w:
                v=3*y+1
                assert v%(2**(a+1))==2**a
                y=v//2**a
            assert y==z
            inverse+=1
print(f'{words} words, {compares} full residue-row comparisons, {inverse} direct inverse/forward replays')
# Check first nontrivial gain-veto witness independently.
r,S,C,w=410,9,697,(1,1,1,1,2,3)
assert d[6][r]==(S,C,w) and grow(w) and good(w[:-1]) and not good(w)
assert d[1][r%3][0]==1
z=1139
M=(2**S*z-C)//3**6
b=(2*z-1)//3
assert M==799 and b==759 and b<M
print(f'witness: {w}, root {M}, target {z}, alternative root {b}')
