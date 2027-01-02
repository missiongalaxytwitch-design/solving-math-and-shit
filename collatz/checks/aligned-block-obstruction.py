"""Exact checks of the aligned-block auxiliary and finite source certificate.

Finite controls only: no assertion of a general Collatz proof.
"""
from fractions import Fraction as F
from math import gcd, lcm, factorial
from itertools import product
from random import Random


def v2(n):
    if isinstance(n, F):
        return v2(n.numerator)-v2(n.denominator)
    n = abs(n)
    assert n
    return (n & -n).bit_length()-1


def affine(word):
    a, b = 1, 0
    for i,e in enumerate(word):
        a *= 3**e
        b = 3**e*b + e*(1 << i)
    return a,b


def shortcut(x):
    # Odd denominator rationals as well as integers.
    if isinstance(x, F):
        assert x.denominator % 2
        e = x.numerator % 2
        return (3*x+1)/2 if e else x/2
    return (3*x+1)//2 if x % 2 else x//2


def read(x, length):
    b = []
    for _ in range(length):
        b.append((x.numerator if isinstance(x,F) else x) % 2)
        x = shortcut(x)
    return tuple(b), x


def residue(word):
    a,b=affine(word)
    mod = 1 << len(word)
    return -b*pow(a,-1,mod) % mod


def heights(x):
    return max(abs(x.numerator), x.denominator)


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return c


def val(a,z):
    t=F(0)
    for x in a[::-1]:
        t=t*z+x
    return t


def aux(coeff,d,r):
    """Exact null vector, by rational RREF and clearing denominators."""
    mat=[]
    N=2*(d+1)
    for k in range(r):
        mat.append([F(coeff[k-j] if 0<=k-j<len(coeff) else 0)
                    for j in range(d+1)] +
                   [F(-int(k==j)) for j in range(d+1)])
    row=0
    piv=[]
    for col in range(N):
        idx=next((i for i in range(row,r) if mat[i][col]),None)
        if idx is None: continue
        mat[row],mat[idx]=mat[idx],mat[row]
        den=mat[row][col]
        mat[row]=[u/den for u in mat[row]]
        for i in range(r):
            if i!=row and mat[i][col]:
                m=mat[i][col]
                mat[i]=[x-m*y for x,y in zip(mat[i],mat[row])]
        piv.append(col)
        row+=1
        if row==r: break
    free=next(j for j in range(N) if j not in piv)
    y=[F(0)]*N
    y[free]=1
    for i,j in enumerate(piv):
        y[j]=-mat[i][free]
    den=lcm(*(x.denominator for x in y))
    yi=[int(x*den) for x in y]
    g=gcd(*yi)
    yi=[x//g for x in yi]
    P,Q=yi[:d+1],yi[d+1:]
    assert any(P)
    E=add(mul(P,coeff),[-x for x in Q])
    assert all(x==0 for x in E[:r])
    return P,Q,E


def block_data(words,J=None,C=None):
    L=len(words[0])
    js=[sum(w) for w in words]
    bs=[affine(w)[1] for w in words]
    if J is None: J=sum(js)//len(js)
    ds=[0]
    for j in js: ds.append(ds[-1]+j-J)
    if C is None: C=max(map(abs,ds))
    assert all(abs(t)<=C for t in ds)
    U=[3**(C-d)*b for d,b in zip(ds[1:],bs)]
    U0=min(U)
    delta=gcd(*(u-U0 for u in U)) or 1
    c=[(u-U0)//delta for u in U]
    K=max(1,max(c))
    return L,J,C,ds,U,U0,delta,c,K


def rational_check(s,words,data):
    L,J,C,ds,U,U0,delta,c,K=data
    z=F(1<<L,3**J)
    N=len(words)
    x=s
    for i,w in enumerate(words):
        ww,x=read(x,L)
        assert ww==w
        # Recovery of the whole word from discrepancy and U.
        intercept=F(U[i])*F(3)**(ds[i]-J-C)
        mod=1<<L
        rr=-intercept.numerator*pow(intercept.denominator,-1,mod)%mod
        assert rr==residue(w)
    R=(-(3**J-(1<<L))*3**C*s-U0)/delta if isinstance(s,F) else F(-(3**J-(1<<L))*3**C*s-U0,delta)
    ff=mul([1,-1],c)
    assert R==val(ff,z)-z**N*(U0+3**(J+C-ds[-1])*(1-z)*x)/delta
    # Directly compare the original finite inverse block expansion.
    assert s==z**N*F(3)**(-ds[-1])*x-F(1,3**(J+C))*val(U,z)
    return R,z,ff


def finite_check(s,words,data,d=2,r=5):
    L,J,C,ds,U,U0,delta,c,K=data
    R,z,ff=rational_check(s,words,data)
    assert heights(R)<=(s+1)*3**(L+2*C)
    P,Q,E=aux(ff,d,r)
    A=factorial(r)*K**r
    assert max(map(abs,P+Q))<=A
    if not any(E):
        return 0,0
    M=next(i for i,e in enumerate(E) if e)
    assert M>=r
    # Exact coefficient and leading-valuation test uses actual max auxiliary
    # coefficient, never greater than the theorem's uniform determinant bound.
    T=(d+2)*max(map(abs,P+Q))*K
    if (1<<L)<=T:
        return 0,0
    assert v2(val(E,z))==M*L+v2(E[M])
    if M>=len(words) or len(words)*L-v2(delta)<=M*L+v2(E[M]):
        return 1,0
    assert R.denominator%2
    ev=val(P,z)*R-val(Q,z)
    assert ev and v2(ev)==M*L+v2(E[M])
    I=R.denominator*3**(J*d)*ev
    assert I.denominator==1
    G=max(1<<L,3**J)
    assert 1<<v2(I)<=abs(I)<=2*(d+1)*A*(s+1)*3**(L+2*C)*G**d
    return 1,1


def main():
    rng=Random(1742)
    affine_count=0
    for L in range(1,11):
        seen=set()
        for w in product((0,1),repeat=L):
            a,b=affine(w)
            j=sum(w)
            assert 0<=b<=3**L-(1<<L)
            assert b<=(1<<(L-j))*(3**j-(1<<j))
            r=residue(w)
            assert r not in seen
            seen.add(r)
            n=r+3*(1<<L)
            ww,y=read(n,L)
            assert ww==w and y*(1<<L)==a*n+b
            affine_count+=1
        assert len(seen)==1<<L
    print('affine residues and sharp intercept bounds:',affine_count)

    # Periodic words give rational anchors, sometimes negative or noninteger.
    # Balanced discrepancy returns to zero at the period boundary.
    per_tests=0
    for _ in range(160):
        L=rng.randrange(2,9)
        J=rng.randrange(1,L)
        words=[]
        for _ in range(rng.randrange(1,5)):
            for j in (J-1,J+1):
                w=[1]*j+[0]*(L-j)
                rng.shuffle(w)
                words.append(tuple(w))
        rng.shuffle(words)
        full=sum(words,())
        a,b=affine(full)
        s=F(b,(1<<len(full))-a)
        data=block_data(words,J)
        R,z,ff=rational_check(s,words,data)
        assert data[3][-1]==0
        # Periodic coefficient generating function; constant series is allowed.
        cs=data[-2]
        assert R==(1-z)*val(cs,z)/(1-z**len(cs))
        # Replaying two periods gives the same rational source.
        w,x=read(s,2*len(full))
        assert w==full*2 and x==s
        per_tests+=1
    print('balanced periodic rational controls:',per_tests)

    general=leading=certs=two=0
    for _ in range(280):
        L=rng.randrange(1,13)
        N=rng.randrange(7,18)
        s=rng.randrange(1,20000)
        w,x=read(s,L*N)
        words=[w[i*L:(i+1)*L] for i in range(N)]
        dta=block_data(words)
        a,b=finite_check(s,words,dta)
        leading+=a
        certs+=b
        general+=1

    # Two actual equal-count templates of large length, arbitrary finite labels.
    # Obtain the real positive source by the parity residue, independently replay.
    for _ in range(240):
        L=rng.randrange(12,34)
        J=rng.randrange(1,L)
        w=[1]*J+[0]*(L-J)
        rng.shuffle(w)
        A=tuple(w)
        while True:
            rng.shuffle(w)
            B=tuple(w)
            if B!=A: break
        N=rng.randrange(12,25)
        c=[0,1]+[rng.randrange(2) for i in range(N-2)]
        rng.shuffle(c)
        words=[A if i==0 else B for i in c]
        full=sum(words,())
        s=residue(full) or 1<<len(full)
        ww,x=read(s,len(full))
        assert ww==full
        dta=block_data(words,J,0)
        assert dta[-1]==1
        a,b=finite_check(s,words,dta)
        leading+=a
        certs+=b
        two+=1
    print('actual finite source paths, general and two-type:',general,two)
    print('exact leading-valuation and strict-precision certificates:',leading,certs)
    assert certs > 100

    aux_tests=0
    for d in range(1,8):
        for r in range(d+1,2*d+2):
            for K in (1,3,10):
                f=[rng.randrange(-K,K+1) for i in range(r+10)]
                P,Q,E=aux(f,d,r)
                assert max(map(abs,P+Q))<=factorial(r)*K**r
                # All later coefficient bounds, not only initial vanishing.
                assert max(map(abs,E))<=(d+2)*max(map(abs,P+Q))*K
                aux_tests+=1
    print('integer auxiliary systems:',aux_tests)
    print('all controls passed')


if __name__=='__main__':
    main()
