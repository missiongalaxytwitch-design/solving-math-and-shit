"""Five-fold correction cap and marked dissipative trace controls (all exact)."""
from fractions import Fraction as F
from bisect import bisect_right
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path

M=20;B=1<<M;L=512;R=F(5)
sp=spec_from_file_location('packing',Path(__file__).with_name('odd_unit_packing.py'))
pack=module_from_spec(sp);sp.loader.exec_module(pack)


def log_lower(c,N=32):
    q=(c-1)/(c+1)
    return 2*sum((q**(2*i+1)/(2*i+1) for i in range(N)),F(0))


def packing_bound():
    tails,powers=pack.tables(L);rho=F(39,40);q=2*rho
    assert 3**5<2**8 and F(3,2)**8<32*rho**8 and 1+3*q/(q-1)<8 and q>F(3,2)
    n=[1];o=[1]
    for m in range(1,L+1):
        nv=2**m;ov=2**(m-1)
        for r in range(1,min(3,m)+1):
            j=bisect_right(powers,2**(m-r))
            nv=min(nv,n[m-r]+m+tails[m][j]);ov=min(ov,n[m-r]+m+tails[m-1][j-1])
        n.append(nv);o.append(ov)
    tail=F(8,3)*rho**(L+1)/(1-rho)
    coarse=sum((F(o[m],3*2**m) for m in range(M+1,L+1)),F(0))+tail
    C=F(7);assert coarse<log_lower(C)
    print('coarse high correction log bound:',float(coarse),flush=True)
    count=0
    for K,new in [(4,F(21,4)),(5,F(87,20)),(6,F(39,10))]:
        pts,_,val=pack.grid(C,K,tails,powers,M=M,L=L)
        bound=val+tail+F(1,3*B)
        assert bound<log_lower(new)
        count+=len(pts)
        print('grid',K,'input',C,'points',len(pts),'upper log',float(bound),'certified product',new,flush=True)
        C=new
    assert C==F(39,10)
    print('total high packing grid points:',count,flush=True)
    return C


def step(x):
    y=3*x+1;e=(y&-y).bit_length()-1;return y>>e,e


def b(x):return F((3*x)**2,(3*x+1)**2)


def low_certificate(C):
    memo={1:(0,0)};mx=F(1);where=1;edges=0
    for s in range(1,B,2):
        x=s;path=[];seen=set()
        while x not in memo:
            assert x not in seen and len(path)<10000;seen.add(x)
            y,e=step(x);assert y&1 and (y<<e)==3*x+1
            path.append((x,e));x=y;edges+=1
        p,H=memo[x]
        for u,e in reversed(path):p+=1;H+=e;memo[u]=(p,H)
        p,H=memo[s]
        # P before the first visit to 1 (never counting a departure from 1).
        c=F(1<<H,3**p*s)
        assert 1<=c<=F(63,50)
        if c>mx:mx=c;where=s
    assert C*F(63,50)<R and where==993
    print('low sources:',B//2,'new edges:',edges,'memo:',len(memo),'max at',where,'max correction',float(mx),'combined bound',float(C*F(63,50)),flush=True)


def inverse_words(P=6,E=6):
    counts=0;lifts=0;marked_one=0;small_marks=0;small_nonperiodic=0
    for p in range(1,P+1):
        N=3**p
        for es in product(range(1,E+1),repeat=p):
            H=0;C=0
            for i,e in enumerate(es):H+=e;C=(C<<e)+3**i
            B=F(C,1<<H);g=F(N,1<<H);r=C*pow(1<<H,-1,N)%N
            a=r if r&1 else r+N
            assert a&1 and 1<=a<2*N
            for k in (0,1):
                y=a+2*k*N
                x,rem=divmod((y<<H)-C,N);assert rem==0 and x>0 and x&1
                u=x;ee=[];seq=[];q=F(1)
                for i in range(p):
                    seq.append(u);q*=F(3*u+1,3*u);u,e=step(u);ee.append(e)
                assert u==y and tuple(reversed(ee))==es and g*x+B==y and q==F(y,g*x)
                mark=B>F(4,5)*y;assert mark==(q>R)
                if k:assert not mark;lifts+=1
                elif mark:
                    assert y==1;marked_one+=1
                if k==0 and B>F(y,21):
                    small_marks+=1
                    if y>1 and len(set(seq))==p:small_nonperiodic+=1
                counts+=1
    assert marked_one>0 and small_nonperiodic>0
    print('inverse endpoint replays:',counts,'extra lifts unmarked:',lifts,'genuine threshold marks at 1:',marked_one,'smaller-threshold marks:',small_marks,'small marks with distinct departures:',small_nonperiodic,flush=True)


def finite_source_trace(B=4095,P=128):
    # Use the dyadic/ternary affine formula directly rather than a product of b's.
    Q=10**26;states=[(s,0) for s in range(1,B+1,2)];steps=0;marks=0
    for p in range(P+1):
        lo=0;mlow=0;nxt=[];g=3**p
        for a,H in states:
            # Track original source separately by fixed enumeration order.
            s=2*len(nxt)+1
            assert a and a&1
            wnum=g*g;wden=(1<<(2*H))*a*a
            lo+=Q*wnum//wden
            mark=a*(1<<H)>5*g*s
            if mark:
                marks+=1;assert a==1
            if mark and a>1:mlow+=Q*wnum//wden
            v,e=step(a);nxt.append((v,H+e));steps+=1
        assert mlow==0
        if p in (0,8,16,32,64,128):
            lower=F(lo,Q);upper=lower+F(len(states),Q)+F(1,2*B)
            print('p',p,'marked trace enclosure',float(lower),float(upper),flush=True)
        states=nxt
    print('bounded-source updates:',steps,'marks at 1:',marks,flush=True)


def synthetic_trace(P=128):
    # Abstract graph, NOT Collatz: an absorbing 1, a 5<->7 cycle,
    # and a rapidly increasing ray 101,201,401,... .
    def nxt(a):
        if a==1:return 1
        if a==3:return 1
        if a==9:return 3
        if a==5:return 7
        if a==7:return 5
        if a==11:return 101
        assert a>=101 and (a-1)%100==0
        return 2*a-1
    src=(1,3,5,7,9,11,101);state={s:(s,F(1)) for s in src};cut={};sums=F(0);prior=None;updates=0
    for p in range(P+1):
        M=sum((F(1,s*s)/P0**2 for s,(a,P0) in state.items()),F(0))
        Q=M+sums
        if prior is not None:assert Q<=prior
        expected=F(0);C=F(0);new={}
        for s,(a,P0) in state.items():
            w=F(1,s*s)/P0**2
            if a in (5,7) and P0>R:
                cut.setdefault(s,w);C+=(1-b(a))*w
            expected+=cut.get(s,w)
            v=nxt(a);new[s]=(v,P0*F(3*a+1,3*a));updates+=1
        assert expected==Q
        assert Q>=F(9,50)**2*sum((F(1,s*s) for s in (5,7,11,101)),F(0))
        sums+=C;state=new;prior=Q
    assert set(cut)=={5,7}
    print('synthetic graph exact updates:',updates,'marked cycle sources:',len(cut),flush=True)


if __name__=='__main__':
    C=packing_bound();low_certificate(C)
    inverse_words();finite_source_trace();synthetic_trace()
