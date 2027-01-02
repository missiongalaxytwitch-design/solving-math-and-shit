#!/usr/bin/env python3
"""Exact finite inverse-row controls for the dyadic barrier and rooted-max sieve."""
from fractions import Fraction as Q
from functools import lru_cache
from random import Random

def oddmap(x):
    t=3*x+1
    a=(t&-t).bit_length()-1
    return t>>a,a

def M(d):
    return Q(3**d-2**d,2**d)

def table_next(old,D,n):
    """Common dyadic denominator, H_n on all residues mod 3^n."""
    A=n+4
    # a>A => (3*M(n-1)+1)/2^a < 1/4. Legal unit has h>=1/4.
    assert 4*3**n<2**(n-1+A+1)
    mod=3**n; pmod=mod//3
    inc=[3*x+(1<<D) for x in old]
    H=[0]*mod
    for r in range(1,mod,3):
        H[r]=max(inc[((r<<a)-1)//3%pmod]<<(A-a) for a in range(2,A+1,2))
    for r in range(2,mod,3):
        H[r]=max(inc[((r<<a)-1)//3%pmod]<<(A-a) for a in range(1,A+1,2))
    return H,D+A

@lru_cache(None)
def direct(n,y):
    # Independent actual odd inverse recursion; deliberately looser exponent
    # cap, exact Fraction, count maximizing words up to two.
    if n==0 or y%3==0:return Q(0),1
    best=Q(0); count=1
    for a in range(1,2*n+9):
        z=(y<<a)-1
        if z%3:continue
        p=z//3
        assert p>0 and p%2
        h,c=direct(n-1,p)
        h=(3*h+1)/2**a
        if h>best:best=h;count=c
        elif h==best:count=min(2,count+c)
    return best,count

def crt_seed(J,R):
    # U^J(x)=(2^a-1)/3 and x=0 mod 3^R.
    K=J+R+1;mod=3**K
    rhs=(3**(J+1)*pow(2,-J,mod)-2)%mod
    assert rhs%3==1
    a=0;order=2;small=3
    # The powers of 2 have order 2*3^(k-1) modulo 3^k.
    for _ in range(1,K):
        small*=3
        choices=[a+t*order for t in range(3) if pow(2,a+t*order,small)==rhs%small]
        assert len(choices)==1
        a=choices[0];order*=3
    if a==0:a=order
    assert a%2==0 and pow(2,a,mod)==rhs
    x=((2**a+2)<<J)//3**(J+1)-1
    assert (x+1)*3**(J+1)==(2**a+2)<<J
    assert x>0 and x%2==1 and x%3**R==0
    return x,a

def tail_candidates(r,s):
    # Any winning excess history has an r-step suffix to a sibling t_k;
    # its source z must be a positive odd strictly below M(s).
    rows=[]
    bound=M(s)
    for z in range(1, int(bound)+1,2):
        if z>=bound:continue
        y=z;S=0
        for _ in range(r):
            y,a=oddmap(y);S+=a
        k=(3*y+1).bit_length()-1
        if (1<<k)==3*y+1 and k%2==0:
            rows.append((z, S+k)) # k here is twice the sibling index
    return rows

def stabilized_sieve(H,D,s):
    mod=3**s;den=1<<D
    choices=[];maxt=0
    bound=M(s)
    for z in range(1,int(bound)+1,2):
        if z>=bound:continue
        y=z;t=0;S=0
        while y!=1:
            assert t<1000
            y,a=oddmap(y);t+=1;S+=a
        maxt=max(maxt,t)
        c=pow(2,S-2*t+2,mod)
        choices.append((z,c))
    alive=bytearray(b"\1")*mod
    for v in range(0,mod,3):alive[v]=0
    for z,c in choices:
        for v in range(1,mod):
            if alive[v] and H[(z+c*v)%mod]>z*den:alive[v]=0
    return sum(alive),2*3**(s-1),maxt,choices

def main():
    H=[0];D=0;hcontrols=0;proxycontrols=0;directcontrols=0;rootrows=[]
    rng=Random(1742027)
    tables=[(H,D)]; reducecontrols=0; stablecontrols=0
    for n in range(1,14):
        old=H;oldD=D
        H,D=table_next(old,D,n)
        mod=3**n;den=1<<D
        tables.append((H,D))
        # Independent check of the r-step suffix reduction, at every
        # split of a depth <=13. Replays only known small candidates.
        for r in range(1,n):
            s=n-r-1
            hs,ds=tables[s]; ms=3**s
            candidates=tail_candidates(r,s)
            for _ in range(25):
                u=rng.randrange(1,3**(s+2))
                if u%3==0:u+=1
                x=3**r*u
                y=(3*x+1)*pow(2,-1,mod)%mod
                defeated=any(hs[(z+pow(2,b,ms)*u)%ms]>z*(1<<ds)
                             for z,b in candidates)
                assert defeated==(H[y]>den//2)
                if s==2:
                    assert defeated==((4**(r+1)*u)%9==7)
                reducecontrols+=1
        # Every exact all-one cylinder, including d=0 (zero row).
        for j in range(n+1):
            s=(3**j*pow(2,-j,mod)-1)%mod
            assert H[s]*2**j==(3**j-2**j)*den
            if n<=3:
                y=s if s%2 else s+mod
                if not y:y=mod
                h,c=direct(n,y)
                assert h==M(j) and c==1
                directcontrols+=1
            hcontrols+=1
        if n>=2:
            c1=sum(H[r]==den//2 for r in range(5,mod,9))
            c2=sum(H[r]==den//4 for r in range(7,mod,9))
            assert c1==c2
            rootrows.append((n,c1,mod//9))
            # Root survival depends on x mod 3^(n-1) and not min-exponent parity.
            for x in range(0,mod//3,3):
                y1=(3*x+1)*pow(2,-1,mod)%mod
                y2=(3*x+1)*pow(4,-1,mod)%mod
                assert H[y1]==2*H[y2]
                if n>=2:
                    assert H[y1]>=den//2
                    # If n<=v3(x)+1, then local root optimality exact.
                    if x==0:assert H[y1]==den//2
            if n==13:
                strata=[]
                for j in range(1,n):
                    num=0;total=0
                    for x in range(0,mod//3,3**j):
                        if j<n-1 and x%(3**(j+1))==0:continue
                        y=(3*x+1)*pow(2,-1,mod)%mod
                        num+=H[y]==den//2;total+=1
                    strata.append((j,num,total))
                print("root valuations (last row means >=)",strata)
        # Independent finite forward-inverse controls for small rows.
        if n<=3:
            for r in range(mod):
                y=r if r%2 else r+mod
                h,c=direct(n,y)
                assert h==Q(H[r],den)
                directcontrols+=1
        # Universal dyadic proxy certificate on every row at low depth,
        # and sampled rows at the larger scales.
        rows=range(mod) if n<=7 else [rng.randrange(mod) for _ in range(200)]
        for r in rows:
            for d in range(n+1):
                b=3**d-2**d
                b+=((r<<d)-b)%mod
                assert H[r]*2**d<=b*den
                proxycontrols+=1
        # Build explicit convergent x for each J+R<=13, verify every
        # applicable endpoint row (large x itself not enumerated).
        for J in range(1,n):
            R=n-J
            if n>10:continue # keep large exponents/integers modest
            x,a=crt_seed(J,R)
            y=x
            for j in range(1,J+1):
                y,b=oddmap(y);assert b==1
            z,b=oddmap(y);assert z==1 and b==a
            assert H[y%mod]==M(J)*den
            hcontrols+=1
        print("depth",n,"surviving leaf roots",rootrows[-1] if n>=2 else None,flush=True)
    print("exact all-one/CRT controls",hcontrols,
          "direct rows and unique maxima",directcontrols,
          "proxy inequalities",proxycontrols)
    print("root rows",rootrows)
    print("suffix reduction controls",reducecontrols)
    for s in range(1,13):
        hs,ds=tables[s]
        good,total,maxt,choices=stabilized_sieve(hs,ds,s)
        print("excess",s,"surviving normalized units",good,total,"max seed steps",maxt,"candidates",len(choices),flush=True)
        # Cross-check the exact stabilized formula against r-step suffixes
        # without materializing the huge main row for r+s+1.
        ms=3**s
        for r in (max(1,maxt),max(1,maxt)+1,max(1,maxt)+7):
            rows=tail_candidates(r,s)
            assert len(rows)==len(choices)
            for _ in range(20):
                u=rng.randrange(1,ms+1)
                if u%3==0:u+=1
                v=pow(4,r,ms)*u%ms
                a=any(hs[(z+pow(2,b,ms)*u)%ms]>z*(1<<ds) for z,b in rows)
                b=any(hs[(z+c*v)%ms]>z*(1<<ds) for z,c in choices)
                assert a==b;stablecontrols+=1
    print("stabilized sieve controls",stablecontrols)

if __name__=='__main__':main()
