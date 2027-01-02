"""Exact controls for the class-two digit group obstruction."""
from itertools import product
from collections import defaultdict
import sympy as S

def T(n):return (3*n+1)//2 if n&1 else n//2

def stats(w):
    a=b=d=0
    for i in w:
        if i=='0':a+=1
        else:b+=1; d+=a
    return a,b,d

def score_matrix(A,w):
    M=S.eye(A[0].rows)
    for i in w:M=M*A[int(i)]
    return M

# Nonabelian class-two Heisenberg pair, then a singular enlargement
# of the same example; the central commutation relation is exact.
I=S.eye(3); E12=S.zeros(3); E12[0,1]=1
E23=S.zeros(3); E23[1,2]=1
A0=I+E12;A1=I+E23
C=(A0*A1).inv()*A1*A0
assert A0*A1!=A1*A0
assert C*A0==A0*C and C*A1==A1*C and A1*A0==A0*A1*C
pairs=[(A0,A1,C),(S.diag(A0,0),S.diag(A1,0),S.diag(C,1))]
matrix_checks=0
for X,Y,Z in pairs:
    assert X*Y*Z==Y*X and X*Z==Z*X and Y*Z==Z*Y
    P=[S.eye(X.rows)];Q=[S.eye(X.rows)];R=[S.eye(X.rows)]
    for _ in range(10):P.append(P[-1]*X);Q.append(Q[-1]*Y)
    for _ in range(25):R.append(R[-1]*Z)
    for l in range(1,11):
        for w in product('01',repeat=l):
            a,b,d=stats(w); c=a*b-d
            assert score_matrix((X,Y),w)==P[a]*Q[b]*R[c]
            matrix_checks+=1

# Construct explicit pairs connecting d and d+1 in every b>=3 layer.
bridges=literal=0
for b in range(3,21):
    for d in range(3,81):
        p='1'*(b-1)+'0'*d+'1'
        q='1'*(b-2)+'00'+'1'+'0'*(d-3)+'1'
        assert stats(p)==(d,b,d)
        assert stats(q)==(d-1,b,d+1)
        pp=p+'01'; qq=q+'010'  # pad one zero to match all three statistics
        assert stats(pp)==stats(qq)==(d+1,b+1,2*d+1)
        assert score_matrix((A0,A1),pp)==score_matrix((A0,A1),qq)
        for w in (p,q):
            n=int(w,2); z=int(w+'01',2)
            assert n%2 and T(T(z))==2*T(n)
            literal+=1
        bridges+=1

# Whole finite rectangle of labels as abstract equivalence constraints:
# every state (b,d) is constructed by putting d zeros before last one;
# odd appending 01 creates (b+1,2d+1), plus bridge edges.
# Use a slightly larger rectangle so even boundary states can reach
# the common tail; no inference about f outside the proven identities.
parent={}
def find(p):
    parent.setdefault(p,p)
    if parent[p]!=p:parent[p]=find(parent[p])
    return parent[p]
def join(p,q):parent[find(p)]=find(q)
for b in range(2,19):
    for d in range(161):
        join((b,d),(b+1,2*d+1))
        if b>=3 and d>=3:join((b,d),(b,d+1))
join((1,0),(2,1))
root=find((1,0))
states=1
for b in range(2,16):
    for d in range(81):
        assert find((b,d))==root
        states+=1
print('exact ordered product checks',matrix_checks)
print('adjacent-statistic bridges',bridges)
print('literal 01 shortcut identities',literal)
print('abstract linked statistic states',states)

# The other proposed collision route fails for an elementary reason:
# T^l(r) lies strictly below 3^j for a suffix r<2^l.
cells=0
for l in range(1,14):
    for r in range(1<<l):
        x=r;j=0
        for k in range(l):
            j+=x%2;x=T(x)
            assert 0<=x<3**j*2**(l-k-1)
            cells+=1
print('suffix endpoint bound path cells',cells)
print('All exact controls passed.')
