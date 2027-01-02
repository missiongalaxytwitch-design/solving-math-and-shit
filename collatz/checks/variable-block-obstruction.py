"""Exact finite replay of the shifted variable-block source obstruction."""
from fractions import Fraction as F
from math import gcd, factorial, lcm
from random import Random
from itertools import product


def v2(x):
    if isinstance(x,F):
        return v2(x.numerator)-v2(x.denominator)
    assert x
    x=abs(x)
    return (x&-x).bit_length()-1


def affine(w):
    a,b=1,0
    for i,e in enumerate(w):
        a*=3**e
        b=3**e*b+e*(1<<i)
    return a,b


def residue(w):
    a,b=affine(w)
    mod=1<<len(w)
    return -b*pow(a,-1,mod)%mod


def read(x,n):
    out=[]
    for _ in range(n):
        if isinstance(x,F):
            assert x.denominator%2
            e=x.numerator%2
            x=(3*x+1)/2 if e else x/2
        else:
            e=x%2
            x=(3*x+1)//2 if e else x//2
        out.append(e)
    return tuple(out),x


def evalpoly(poly,z):
    v=F(0)
    for c in poly[::-1]:
        v=v*z+c
    return v


def convolution(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def aux(f,d,r):
    # Exact rational RREF of the first r coefficient equations.
    mat=[[F(f[k-j] if 0<=k-j<len(f) else 0) for j in range(d+1)]+
         [F(-int(k==j)) for j in range(d+1)] for k in range(r)]
    n=2*d+2
    row=0
    piv=[]
    for j in range(n):
        k=next((k for k in range(row,r) if mat[k][j]),None)
        if k is None: continue
        mat[k],mat[row]=mat[row],mat[k]
        a=mat[row][j]
        mat[row]=[x/a for x in mat[row]]
        for h in range(r):
            if h!=row and mat[h][j]:
                a=mat[h][j]
                mat[h]=[x-a*y for x,y in zip(mat[h],mat[row])]
        piv.append(j)
        row+=1
        if row==r: break
    free=next(j for j in range(n) if j not in piv)
    x=[F(0)]*n
    x[free]=1
    for h,j in enumerate(piv):
        x[j]=-mat[h][free]
    den=lcm(*(t.denominator for t in x))
    xi=[int(den*t) for t in x]
    g=gcd(*xi)
    xi=[t//g for t in xi]
    P,Q=xi[:d+1],xi[d+1:]
    assert any(P)
    E=convolution(P,f)
    if len(E)<len(Q):
        E.extend([F(0)]*(len(Q)-len(E)))
    for i,t in enumerate(Q):
        E[i]-=t
    assert not any(E[:r])
    return P,Q,E


def dictionary(words):
    ls=list(map(len,words))
    js=list(map(sum,words))
    Bs=[affine(w)[1] for w in words]
    L,J=min(ls),min(js)
    lm,jm=max(ls),max(js)
    R2,R3=lm-L,jm-J
    Ds=[3**j-(1<<l) for j,l in zip(js,ls)]
    assert all(a%2 for a in Ds)
    c=F(-Bs[0],Ds[0])
    N=[3**(jm-j)*(Bs[0]*a-b*Ds[0]) for j,a,b in zip(js,Ds,Bs)]
    g=gcd(*N)
    if not g:
        for l,j,b in zip(ls,js,Bs):
            assert F((1<<l),3**j)*c-F(b,3**j)==c
        return None
    delta=F(g,Ds[0]*3**jm)
    ks=[a//g for a in N]
    K=max(map(abs,ks))
    for l,j,b,k in zip(ls,js,Bs,ks):
        assert F((1<<l),3**j)*c-F(b,3**j)-c==delta*k
    return L,J,lm,jm,R2,R3,c,delta,ks,K


def prefix(s,words,labels,data):
    L,J,lm,jm,R2,R3,c,delta,ks,K=data
    z=F(1<<L,3**J)
    E=[0]
    D=[0]
    f=[]
    states=[s]
    # Read actual path independently.
    for i in labels:
        w=words[i]
        f.append(F(ks[i]*(1<<E[-1]),3**D[-1]))
        E.append(E[-1]+len(w)-L)
        D.append(D[-1]+sum(w)-J)
        actual,x=read(states[-1],len(w))
        assert actual==w
        states.append(x)
    if not isinstance(s,F):
        s=F(s)
    value=(s-c)/delta
    n=len(labels)
    assert value==evalpoly(f,z)+z**n*F(1<<E[n],3**D[n])*(states[-1]-c)/delta
    return value,z,E,D,f,states


def finite(s,words,labels,data,d=6,r=13):
    L,J,lm,jm,R2,R3,c,delta,ks,K=data
    R,z,E,D,f,states=prefix(s,words,labels,data)
    H=2*(s+1)*3**(len(words[0])+lm+R3)
    assert max(abs(R.numerator),R.denominator)<=H
    P,Q,err=aux(f,d,r)
    V=(1<<R2)*3**R3
    W=K*V**(r-1)
    A=factorial(r)*W**r
    assert max(map(abs,P+Q))<=A
    if not any(err):
        return 0,0
    M=next(i for i,e in enumerate(err) if e)
    assert M>=r>d
    # Verify the local integral factor for every nonzero late coefficient,
    # allowing the formal polynomial's artificial zero tail.
    for h in range(r,len(err)):
        if not err[h]: continue
        a=E[min(h-d,len(E)-1)]
        b=D[min(h,len(D)-1)]
        v=err[h]*F(3**b,1<<a)
        assert v.denominator==1
        assert abs(v)<=(d+1)*max(map(abs,P+Q))*K*V**d
    T=(d+1)*A*K*V**d
    if (1<<L)<=T:
        return 0,0
    assert M-d<len(E)
    v=err[M]*F(3**D[min(M,len(D)-1)],1<<E[M-d])
    order=M*L+E[M-d]+v2(v)
    assert v2(evalpoly(err,z))==order
    n=len(labels)
    if M>=n or n*L+E[n]-v2(delta)<=order:
        return 1,0
    ret=evalpoly(P,z)*R-evalpoly(Q,z)
    assert R.denominator%2 and ret and v2(ret)==order
    I=R.denominator*3**(J*d)*ret
    assert I.denominator==1
    G=max(1<<L,3**J)
    assert 1<<order<=abs(I)<=2*(d+1)*A*H*G**d
    return 1,1


def period_control(words,labels,data):
    full=sum((words[i] for i in labels),())
    a,b=affine(full)
    s=F(b,(1<<len(full))-a)
    R,z,E,D,f,x=prefix(s,words,labels,data)
    n=len(labels)
    tau=F(1<<E[-1],3**D[-1])
    assert x[-1]==s
    assert R==evalpoly(f,z)/(1-tau*z**n)
    _,_,_,_,_,xs=prefix(s,words,labels*2,data)
    for m in range(n+1):
        assert xs[m]==xs[m+n]
    # Check actual-state quotient reconstructed from independently evaluated
    # periodic geometric tails, for every nonzero dictionary label.
    L,J,lm,jm,R2,R3,c,delta,ks,K=data
    quotient_count=0
    prod=F(1)
    for m,i in enumerate(labels):
        if ks[i]:
            # Geometric sum from the phase m, avoiding endpoint heights.
            shift=labels[m:]+labels[:m]
            ff=[]
            P=F(1)
            for j in shift:
                ff.append(ks[j]*P)
                P*=F(1<<len(words[j]),3**sum(words[j]))
            ratio=sum(ff)/(1-P)/ks[i]
            assert ratio==(x[m]-c)/(delta*ks[i])
            quotient_count+=1
        prod*=F(1<<len(words[i]),3**sum(words[i]))
    assert prod==tau*z**n
    return quotient_count


def main():
    rng=Random(175)
    anchor_checks=common=periods=quotients=0
    for _ in range(280):
        words=[]
        for j in range(rng.randrange(2,6)):
            L=rng.randrange(1,10)
            words.append(tuple(rng.randrange(2) for i in range(L)))
        data=dictionary(words)
        anchor_checks+=len(words)
        if data is None:
            common+=1
            continue
        labels=list(range(len(words)))+[rng.randrange(len(words)) for _ in range(7)]
        rng.shuffle(labels)
        quotients+=period_control(words,labels,data)
        periods+=1
    # Explicit different templates with the same periodic anchor.
    assert dictionary([(0,1),(0,1,0,1)]) is None
    assert dictionary([(1,),(1,1,1)]) is None
    common+=2
    print('anchor identities, common-anchor controls:',anchor_checks,common)
    print('periodic rational controls and actual-state quotients:',periods,quotients)

    small=nonzero=0
    for _ in range(160):
        words=[]
        for j in range(3):
            L=rng.randrange(2,12)
            words.append(tuple(rng.randrange(2) for i in range(L)))
        data=dictionary(words)
        if data is None: continue
        labels=[rng.randrange(len(words)) for _ in range(22)]
        full=sum((words[i] for i in labels),())
        s=residue(full) or 1<<len(full)
        value,z,E,D,f,x=prefix(s,words,labels,data)
        finite(s,words,labels,data,d=2,r=5)
        small+=1

    leading=certs=two=three=0
    for k in range(64):
        L=600+2*(k%5)
        if k%2:
            J=L//2
            w=[1]*J+[0]*(L-J)
            rng.shuffle(w)
            w0=tuple(w)
            w1=w+[1]
            rng.shuffle(w1)
            words=[w0,tuple(w1)]
            two+=1
        else:
            # Long common periodic core, then zero, one, or no tail.
            w0=(0,1)*(L//2)
            words=[w0,w0+(0,),w0+(1,)]
            three+=1
        data=dictionary(words)
        assert data is not None
        assert data[4:6]==(1,1)
        assert data[-1]==(1 if k%2 else 2)
        labels=list(range(len(words)))+[rng.randrange(len(words)) for _ in range(28)]
        rng.shuffle(labels)
        full=sum((words[i] for i in labels),())
        s=residue(full) or 1<<len(full)
        a,b=finite(s,words,labels,data)
        leading+=a
        certs+=b
    assert certs>=50
    print('small paths; long two/three-template paths:',small,two,three)
    print('exact leading valuations and strict-precision source certificates:',leading,certs)

    # Formal weighted geometric-periodic sequence with zero gaps and signs;
    # find a degree-p recurrence, then verify proportional normalized states.
    recurrence=0
    for p in range(1,9):
        for _ in range(12):
            a=[F(rng.randrange(-2,3)) for i in range(p)]
            if not any(a): a[0]=F(1)
            ratios=[F(2**rng.randrange(0,3),3**rng.randrange(0,3)) for i in range(p)]
            vals=[]
            scale=F(1)
            for i in range(5*p):
                vals.append(a[i%p]*scale)
                scale*=ratios[i%p]
            tau=F(1)
            for q in ratios: tau*=q
            P=[1]+[0]*(p-1)+[-tau]
            E=convolution(P,vals)
            assert not any(E[p:len(vals)])
            for j in range(3*p):
                assert vals[j+p]==tau*vals[j]
            recurrence+=1
    print('proportional recurrence controls with zeros and signed labels:',recurrence)
    print('all controls passed')


if __name__=='__main__': main()
