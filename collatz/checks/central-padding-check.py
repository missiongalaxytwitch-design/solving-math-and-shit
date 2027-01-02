"""Exact controls for balanced quotient words and Collatz padding identities."""
from collections import Counter, defaultdict
from itertools import permutations, product
import random
import sympy as sp

def euler_words(q0,q1,mul,e):
    """Every labeled edge of the finite quotient is used four times.
    Reserve 000 first, then take a remaining Euler trail back to e."""
    gens=(q0,q1)
    states={e}; todo=[e]
    for g in todo:
        for q in gens:
            h=mul(g,q)
            if h not in states:
                states.add(h); todo.append(h)
    edges={g: [0]*4+[1]*4 for g in todo}
    g=e
    for i in (0,0,0):
        edges[g].remove(i)
        g=mul(g,gens[i])
    # Hierholzer, on the remaining graph.
    vertices=[g]; labels=[]; reverse=[]
    while vertices:
        g=vertices[-1]
        if edges[g]:
            i=edges[g].pop()
            vertices.append(mul(g,gens[i]))
            labels.append(i)
        else:
            vertices.pop()
            if labels: reverse.append(labels.pop())
    w=tuple([0,0,0]+reverse[::-1])
    assert len(w)==8*len(states)
    def verify(w):
        count=Counter(); g=e
        for i in w:
            count[g,i]+=1
            g=mul(g,gens[i])
        assert g==e and count==Counter({(g,i):4 for g in states for i in (0,1)})
    verify(w)
    # All cyclic rotations have the same quotient edge census.
    rots=[w[k:]+w[:k] for k in range(len(w))]
    for r in rots:verify(r)
    assert w[:3]==(0,0,0)
    r0=w[3:]+w[:3]
    k=w.index(1)+1
    r1=w[k:]+w[:k]
    assert r0[-3:]==(0,0,0) and r1[-1]==1
    return w,r0,r1,rots,len(states)

def matprod(A,w):
    out=sp.eye(A[0].rows)
    for i in w: out=out*A[i]
    return out

def check(A,q0,q1,mul,e):
    w,r0,r1,rots,size=euler_words(q0,q1,mul,e)
    pref=[sp.eye(A[0].rows)]
    for i in w:pref.append(pref[-1]*A[i])
    suf=[sp.eye(A[0].rows)]
    for i in reversed(w):suf.append(A[i]*suf[-1])
    suf.reverse()
    B=pref[-1]
    assert matprod(A,w)==B==suf[0]
    for k in range(len(rots)):
        assert suf[k]*pref[k]==B
    assert B*A[0]==A[0]*B and B*A[1]==A[1]*B
    assert matprod(A,r0)==B==matprod(A,r1)
    return size,len(w),len(rots),B

def pcomp(p,q):return tuple(q[p[i]] for i in range(len(p)))
def monomial(p,weights):
    A=sp.zeros(len(p))
    for i,j in enumerate(p):A[i,j]=weights[i]
    return A

rng=random.Random(17620)
rotations=0; quotient_cases=0
for d in range(1,6):
    for trial in range(5):
        p=list(range(d));q=p[:]
        rng.shuffle(p);rng.shuffle(q);p,q=tuple(p),tuple(q)
        A=[monomial(p,[rng.choice([-3,-2,-1,1,2,3]) for _ in p]),
           monomial(q,[rng.choice([-3,-2,-1,1,2,3]) for _ in q])]
        size,length,rots,B=check(A,p,q,pcomp,tuple(range(d)))
        rotations+=rots;quotient_cases+=1

# Two affine (generally nonmonomial, with unipotent translation kernel) examples.
def affine(P,t):
    return sp.Matrix([list(P.row(0))+[0],list(P.row(1))+[0],list(t)+[1]])
def flat(P):return tuple(P)
def mul2(a,b):return flat(sp.Matrix(2,2,a)*sp.Matrix(2,2,b))
for name,P,Q,t,s in [
    ("S3",sp.Matrix([[0,-1],[1,-1]]),sp.Matrix([[0,1],[1,0]]),(1,2),(3,-2)),
    ("reflection",sp.diag(-1,1),sp.eye(2),(1,2),(3,4))]:
    A=[affine(P,t),affine(Q,s)]
    size,length,rots,B=check(A,flat(P),flat(Q),mul2,flat(sp.eye(2)))
    rotations+=rots;quotient_cases+=1
    print(name,"quotient",size,"length",length,"B",list(B))
    if name=="reflection":assert B!=sp.eye(3) and B[2,1]!=0

# Explicit reducible monomial example: central B non-scalar.
A=[sp.diag(2,3),sp.diag(5,7)]
idp=(0,1)
size,length,rots,B=check(A,idp,idp,pcomp,idp)
assert B[0,0]!=B[1,1]
rotations+=rots;quotient_cases+=1
print("reducible central B diagonal",list(B.diagonal()))

def T(n):return (3*n+1)//2 if n&1 else n//2
def it(n,k):
    for _ in range(k):n=T(n)
    return n
arithmetic=0
for p in range(1,10001):
    # 01-preserves odd prefix; 11 vs 1 at a prefix divisible by eight.
    if p%2:
        assert it(4*p+1,2)==3*p+1==2*it(p,1)
        arithmetic+=1
    if p%8==0:
        assert it(4*p+3,5)==it(2*p+1,4)
        arithmetic+=1

# Descendant deletion controls, no invocation at n=0.
deletions=0
for prefix in range(3,64,2):
    for k in range(9):
        for r in range(2**k):
            n=(prefix<<k)+r
            while n!=prefix:
                if n%2==0:n//=2
                elif n%4==1:
                    assert n//4>=prefix
                    n//=4
                else:
                    assert n//4>=1
                    n//=2
                deletions+=1
            assert n==prefix
print("quotient cases",quotient_cases,"cyclic rotation product checks",rotations)
print("literal Collatz arithmetic identities",arithmetic)
print("prefix-preserving deletions",deletions)
print("All exact controls passed; no claim of an invariant classifier.")
