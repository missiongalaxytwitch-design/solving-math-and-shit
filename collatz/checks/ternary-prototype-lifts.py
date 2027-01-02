#!/usr/bin/env python3
"""Exact CRT examples and symbolic convergent lifts for m=1 obstruction."""
from math import gcd
H=22
F=1<<71
def T(x):return (3*x+1)//2 if x%2 else x//2
def native(r):
    C=q=0;x=r
    for s in range(H):
        if x%2:C=3*C+(1<<s);q+=1
        x=T(x)
    assert (3**q*r+C)%2**H==0
    return q,C

def threshold(k):
    den=1<<k;num=256*3**k*(3**k+1)
    return max(F,(num+den-1)//den)

def crt(r,k):
    P=3**k;B=1<<H
    t=(r-1)*pow(P,-1,B)%B
    base=1+P*t; modulus=B*P
    a=threshold(k)
    M=base+((a-base)//modulus+1)*modulus
    assert a<M<=a+modulus and M%P==1 and M%B==r
    return M

def log4(u,n):
    # 4 generates the subgroup 1 modulo 3; lift one ternary digit.
    assert u%3==1
    v=0;step=1
    for j in range(1,n):
        mod=3**(j+1)
        cs=[v+t*step for t in range(3) if pow(4,v+t*step,mod)==u%mod]
        assert len(cs)==1
        v=cs[0];step*=3
    assert pow(4,v,3**n)==u%3**n
    return v,step

def convergent(r,k):
    q,C=native(r)
    n=q+k+1;P=3**n
    # M=[2^H(2^a-1)-3C]/3^(q+1).
    u=(2**H+3*C+3**(q+1))*pow(2**H,-1,P)%P
    v,period=log4(u,n)
    a=2*v
    # Guarantee M>threshold(k) without constructing the enormous M.
    target=(threshold(k)*3**(q+1)+3*C+2**H).bit_length()+1
    if a<target:a+=2*period*((target-a+2*period-1)//(2*period))
    assert a%2==0 and a>=target
    assert (2**H*(pow(2,a,P)-1)-3*C)%P==3**(q+1)%P
    assert (-3*C*pow(3**(q+1),-1,2**H))%2**H==r
    return q,C,a

def inverse_control(M,k):
    # For an actual smaller odd source of depth p and cost t, the affine
    # intercept is less than 3^p 2^(t-p). Hence t has an exact finite cap.
    # Enumerate every legal gap word within it, without using gain class.
    nodes=leaves=0;x=M;q=0
    for s in range(H+1):
        for p in range(1,q+k+1):
            den=x*(1<<p)-3**p
            assert den>0
            cap=((3**p*M*(1<<p)-1)//den).bit_length()-1
            def rec(z,n,c):
                nonlocal nodes,leaves
                nodes+=1
                if n==0:
                    leaves+=1
                    assert z>=M,(M,s,p,z)
                    return
                if z%3==0:return
                first=1 if z%3==2 else 2
                for e in range(first,cap-c-n+2,2):
                    num=(z<<e)-1
                    assert num%3==0 and (num//3)%2
                    rec(num//3,n-1,c+e)
            if cap>=p:rec(x,p,0)
        q+=x%2;x=T(x)
    return nodes,leaves

if __name__=='__main__':
    import sys
    rs=[]
    for line in open(sys.argv[1]):
        if line.startswith('F '):
            rs.append(int(line.split()[1]))
            if len(rs)==4:break
    for r in rs:
        for k in (1,2,4,8,16,32,64,128):
            M=crt(r,k);q,C,a=convergent(r,k)
            print(r,k,M.bit_length(),q,C,a)
    for r in rs[:2]:
        for k in (1,2,4):
            M=crt(r,k);nodes,leaves=inverse_control(M,k)
            print("literal",r,k,nodes,leaves)
