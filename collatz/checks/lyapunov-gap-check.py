"""Exact checks of algebra in 176s; no probabilistic asymptotic is tested."""
from itertools import product
from fractions import Fraction

def T(n):
    return (3*n+1)//2 if n%2 else n//2

def iterate(n,k):
    j=0
    for _ in range(k):
        j+=n%2
        n=T(n)
    return n,j

affine=0
for k in range(11):
    for r in range(2**k):
        c,j=iterate(r,k)
        for n in (1,2,3,19,256,12345):
            assert iterate(2**k*n+r,k)==(3**j*n+c,j)
            affine+=1

rot=0
for n in range(1,1025):
    for a in range(32):
        y=Fraction(32*n+a,32)
        # h=1 or 2 in the rotation of a binary octave
        for h in (1,2):
            m=2**h*(3*y//2**h)
            assert -3<=m-3*n<=2
            rot+=1

# A strictly nonzero signed readout, tied leading exponents, and
# arbitrary letter words. Not Collatz invariant: f(1)!=f(4).
def tied_score(w):
    a=2**w.count(0)
    b=2**w.count(1)
    return 2*a-3*b

tied=0
for t in range(13):
    for w in product((0,1),repeat=t):
        score=tied_score(w)
        assert score!=0
        assert (score>0)==(w.count(0)>w.count(1))
        tied+=1
assert tied_score((1,))<0<tied_score((1,0,0))
assert (tied_score((1,))<0) and (tied_score((1,0,0))>0) # f(1) differs from f(4)

# Nonnegative cone, boundary readouts, finite continuation witness.
# A0 cyclically permutes coordinates, v=e1.
def a0(x):
    return x[2],x[0],x[1]
cone=0
for x in product(range(8),repeat=3):
    if not any(x):continue
    y=a0(x); z=a0(y)
    assert a0(z)==x
    assert max(x[0],y[0],z[0])**2*3>=sum(i*i for i in x)
    cone+=1
print(f'affine identities: {affine}')
print(f'bounded shift identities: {rot}')
print(f'tied-spectrum nonzero score controls: {tied}')
print(f'cone boundary finite readout controls: {cone}')
print('All finite exact controls passed; no asymptotic theorem tested.')
