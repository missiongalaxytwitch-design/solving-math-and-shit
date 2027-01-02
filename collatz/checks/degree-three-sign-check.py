"""Exact arithmetic and polynomial controls for third-degree sign scores."""
from itertools import product
from collections import Counter
from fractions import Fraction
from math import comb
from random import Random
def T(n):return (3*n+1)//2 if n&1 else n//2
def replay(n,k):
    j=0
    for _ in range(k):j+=n&1;n=T(n)
    return j,n
def counts(w):
    C={'':1}
    for bit in w:
        for p,x in list(C.items()):
            if len(p)<3:C[p+bit]=C.get(p+bit,0)+x
    return C
def invariants(w):
    a=b=0;D=[]
    for x in w:
        if x=='0':a+=1
        else:D.append(a-b);b+=1
    h=D[-1];u=sum(x-h for x in D);v=sum((x-h)**2 for x in D)
    z=sum(i*(x-h) for i,x in enumerate(D))
    return b,h,u,v,z
r=Random(17623)
patterns=['']+[''.join(w) for k in range(1,4) for w in product('01',repeat=k)]
coeffs=[{p:r.randint(-10,10) for p in patterns} for _ in range(5)]
literal=0
pairs=[('0001','00011'),('010001','01001011')]
for X,Y in pairs:
    J,C=replay(int(X,2),len(X))
    assert replay(int(Y,2),len(Y))==(J,C)
    for n in range(1,2049):
        xx=(n<<len(X))+int(X,2);yy=(n<<len(Y))+int(Y,2)
        assert replay(xx,len(X))==replay(yy,len(Y))==(J,3**J*n+C)
        literal+=1
print("literal suffix-pair affine identities",literal)

# Check polynomial normal forms on every canonical word through length 10.
rawcells=0;oddform=0;endform=0
for l in range(1,11):
    for bits in product('01',repeat=l-1):
        w='1'+''.join(bits);N=counts(w)
        n=lambda p:N.get(p,0)
        for a in coeffs:
            for k in (0,1,3,7):
                M=counts(w+'0'*k)
                actual=sum(a[p]*M.get(p,0) for p in patterns)
                expect=sum(comb(k,j)*sum(a[p]*n(p[:-j] if j else p)
                            for p in patterns if p.endswith('0'*j))
                            for j in range(4))
                assert actual==expect
                rawcells+=1
        if w[-1]!='1':continue
        b,h,U,V,W=invariants(w)
        for k in (0,1,3,7):
            B,H,U2,V2,W2=invariants(w+'01'*k)
            assert (B,H,U2,V2,W2)==(b+k,h,U,V,W)
            oddform+=1
        for a in coeffs:
            A=a['01']-Fraction(a['001'],2)
            B=a['011']-a['101']
            C=a['001']-a['011']+2*a['101']
            D=Fraction(a['001'],2)
            P0=a[''];P1=a['1']
            P2=a['11']+a['01']+a['101']
            P3=a['111']+a['001']+a['011']+a['101']
            actual=sum(a[p]*n(p) for p in patterns if p=='' or p[-1]=='1')
            expect=(P0+(P1+A*h+D*h*h+B*U)*b
                    +(P2+(2*B+C)*h)*comb(b,2)+P3*comb(b,3)
                    +(A-B+2*D*h)*U+C*W+D*V)
            assert actual==expect
            endform+=1
print("zero-padding polynomial cells",rawcells)
print("alternating-invariant cells",oddform)
print("terminal-one polynomial cells",endform)

# Isolate mixed coefficient B with P_m=1001(01)^m1.
mixed=0
for m in range(101):
    P='1001'+'01'*m+'1'
    b,h,U,V,W=invariants(P)
    assert (b,h,U)==(m+3,0,m+1)
    c=[]
    for X in pairs[1]:
        d,Xh,XU,_,_=invariants(P+X)
        delta=X.count('0')-X.count('1')
        assert Xh==delta and XU==U-b*delta+invariants('1'+X)[2]+delta
        # Direct check of two opposite slopes as m increases.
        c.append(XU)
    assert c[0]==-m-7 and c[1]==m+3
    mixed+=1
print("mixed-coefficient separating prefixes",mixed)

# Largest exact mass of any fixed odd-part imbalance in a dyadic octave.
for t in (8,16,32,64):
    # odd-part length ell=t+1-v; conditional binomial over middle bits.
    H=Counter()
    for ell in range(1,t+2):
        if ell==1:H[0]+=1
        else:
            for bmid in range(ell-1):
                a=ell-2-bmid;b=bmid+2
                H[a-b+1]+=comb(ell-2,bmid)
    assert sum(H.values())==2**t
    mass=Fraction(max(H.values()),2**t)
    print("dyadic exponent",t,"max fixed imbalance mass",float(mass))
print("All exact controls passed.")
