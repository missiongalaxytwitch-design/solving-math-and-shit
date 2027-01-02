"""Exact sparse finite-difference controls, plus a class-three barrier."""
from math import comb
from itertools import product
from random import Random
import sympy as S

def binom_int(n,k):
    out=1
    for j in range(k):out=out*(n-j)//(j+1)
    return out

def z(j,c,D):
    q,r=divmod(j,D)
    return tuple(binom_int(q,k-r*c) if r*c<=k<(r+1)*c else 0
                 for k in range(c*D))

def point(dev,c,D):
    out=[0]*(c*D)
    for i,a in dev.items():
        for j,x in enumerate(z(1-i,c,D)):out[j]+=a*x
    return tuple(out)

def step(b,dev,B,sgn,c,D):
    L=D*(2**c-1)
    assert B>=b+L and sgn in (-1,1)
    old=point(dev,c,D)
    dev=dict(dev)
    for s in range(1,2**c):
        i=B-D*s+1
        assert b<i<=B and i not in dev
        dev[i]=sgn*(-1)**(s.bit_count()+1)
        assert dev[i]+1 in (0,2)
    assert point(dev,c,D)==tuple(a+sgn*x for a,x in zip(old,z(-B,c,D)))
    return B,dev

def shift_basis(b,dev,j,sgn,c,D):
    old=point(dev,c,D)
    L=D*(2**c-1)
    K=D*((b+L+abs(j)+D)//D)
    for s in range(1,2**c):
        B=-j+K*s
        b,dev=step(b,dev,B,sgn*(-1)**(s.bit_count()+1),c,D)
    assert point(dev,c,D)==tuple(a+sgn*x for a,x in zip(old,z(j,c,D)))
    return b,dev

rng=Random(17622)
translations=0; steps=0; linked=0
for c in range(1,5):
    for D in (1,2,3):
        for case in range(5):
            b=4
            dev={i:rng.choice((-1,0,1,2)) for i in range(2,b+1)}
            target={i:rng.choice((-1,0,1,2)) for i in range(2,b+1)}
            start=dict(dev)
            for i in target:
                delta=target[i]-start[i]
                for _ in range(abs(delta)):
                    b,dev=shift_basis(b,dev,1-i,1 if delta>0 else -1,c,D)
                    translations+=1
                    steps+=2**c-1
            assert point(dev,c,D)==point(target,c,D)
            linked+=1
print("sparse linked word pairs",linked,"basis translations",translations,"unit padding steps",steps)

# Literal matrices for abelian normal closure with R^D unipotent.
def matword(A,w):
    M=S.eye(A[0].rows)
    for i in w:M=M*A[int(i)]
    return M
def materialize(b,dev):
    return '1'+''.join('0'*(1+dev.get(i,0))+'1' for i in range(2,b+1))
literal=0
for c,D in ((1,1),(2,1),(3,1),(4,1),(2,2),(3,2)):
    P=S.zeros(D)
    for i in range(D):P[i,(i+1)%D]=1
    J=S.eye(c)
    for i in range(c-1):J[i,i+1]=1
    A1=S.diag(1,S.kronecker_product(P,J))
    A0=S.eye(A1.rows);A0[0,1]=1
    for sgn in (-1,1):
        b=3; dev={2:-1,3:2}; B=b+D*(2**c-1)
        _,new=step(b,dev,B,sgn,c,D)
        old_word=materialize(B,dev)
        new_word=materialize(B,new)
        if sgn==1:old_word+='0'
        else:new_word+='0'
        assert matword((A0,A1),old_word)==matword((A0,A1),new_word)
        literal+=1
print("literal padded matrix equalities",literal)

def energy(w):
    a=b=d=0;E=0
    for bit in w:
        if bit=='0':a+=1
        else:E+=(a-b)**2;b+=1
    return E

def counts3(w):
    count={'':1}
    for bit in w:
        for s,k in list(count.items()):
            if len(s)<3:count[s+bit]=count.get(s+bit,0)+k
    return count
checks=0
for l in range(1,13):
    for bits in product('01',repeat=l-1):
        w='1'+''.join(bits)
        m=counts3(w)
        n=lambda s:m.get(s,0)
        E=energy(w)
        assert E==n('01')+2*n('001')-2*(n('011')+n('101'))+2*n('111')+n('11')
        assert (E==0)==(energy(w+'0')==0)
        if w[-1]=='1':assert (E==0)==(energy(w+'01')==0)
        checks+=1
assert energy('11')>0 and energy('101')==0 # T(3)=5
print("third-order statistic/identity controls",checks)
print("All exact checks passed.")
