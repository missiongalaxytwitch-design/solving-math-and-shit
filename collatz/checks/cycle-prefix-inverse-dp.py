#!/usr/bin/env python3
"""Exact all-exponent inverse thresholds and fixed two-rise prefix projections.
Use Note 174w's plain remaining jobs, no new external table assumption.
"""
import argparse,sys,runpy
from fractions import Fraction as Q
from random import Random
from pathlib import Path
from itertools import product
import pickle
def dp(F,K):
    tables=[[F]]; witnesses=[None]
    for k in range(1,K+1):
        prev=tables[-1];m=3**k;pm=m//3
        curr=[F]*m;w=bytearray(m)
        # Any candidate cutoff >F has 2^a*(F+1)<=3*max(prev)+1.
        A=((3*max(prev)+1)//(F+1)).bit_length()-1
        opts={s:[] for s in [1,2]}
        for a in range(1,A+1):
            opts[1 if a%2==0 else 2].append((a,1<<a))
        for s in [1,2]:
            for r in range(s,m,3):
                h=F;best=0
                for a,D in opts[s]:
                    p=((D*r-1)//3)%pm
                    t=(3*prev[p]+1)//D
                    if t>h:h=t;best=a
                curr[r]=h;w[r]=best
        tables.append(curr);witnesses.append(w)
        print("inverse DP depth",k,"max/F",float(Q(max(curr),F)),"improved residues",sum(v>F for v in curr),file=sys.stderr)
    return tables,witnesses
def verify(F,tables,ws):
    K=len(tables)-1;m=3**K;checked=0
    for r,c in enumerate(tables[-1]):
        x=c-(c-(r if r%2 else r+m))%(2*m)
        if x<=F:continue
        n=x
        for k in range(K,0,-1):
            if n<=F:break
            a=ws[k][n%3**k];assert a>0
            q=(n<<a)-1;assert q%3==0
            p=q//3;assert p>0 and p%2 and p<=tables[k-1][p%3**(k-1)]
            # Direct replay: exact odd-to-odd map (not quotient identity alone).
            v=3*p+1
            assert (v&-v)==1<<a and v>>a==n
            n=p
        assert n<=F;checked+=1
    print("winning DP witnesses checked",checked,file=sys.stderr)
def brute_small():
    old=runpy.run_path(str(Path(__file__).with_name('cycle-pair-sieve.py')))
    for F,k in ((32,3),(64,4),(512,6)):
        tab,w=dp(F,k);prev,_,_=old['cuts'](F,k)
        m=3**k
        # Raw real-floor thresholds can differ by an integer rounding;
        # compare the actual greatest odd lift in each residue above F.
        for r,(a,b) in enumerate(zip(tab[-1],prev)):
            rr=r if r%2 else r+m
            aa=a-(a-rr)%(2*m);bb=max(F,b)-(max(F,b)-rr)%(2*m)
            assert max(F,aa)==max(F,bb)
        verify(F,tab,w)
    print("inverse DP agrees with independent word enumeration",file=sys.stderr)

def cd(a,b):return -(-a//b)
def block(x):
    d=((x+1)&-(x+1)).bit_length()-1
    peak=3**d*((x+1)>>d)-1
    b=(peak&-peak).bit_length()-1
    return d,b,peak>>b
def second_jobs(F,G,qhi,H,line,fs,dl):
    o,d,b,x,A,y,S,T,r,R=map(int,line.split())
    assert y+S*T<2*F
    # Every second even descent is one. Exact e-lift and source ordering,
    # with the next mass and floor cuts as in Note 174x.
    for e in range(1,(y+S*T+1).bit_length()):
        D=2**e;P=3**e;M=2*D
        t=(((D+M)//2*pow(P,-1,M)-(y+1)//2)*pow(S//2,-1,M))%M
        if t>T:continue
        xx=x+A*t;yy=y+S*t;TT=(T-t)//M; AA=A*M; YS=S*M
        zz=(P*(yy+1)-D)//M;ZS=S*P
        rr=r+R*t;RR=R*M
        assert zz%2 and block(yy)==(e,1,zz)
        l=max(0,cd(2**fs[2]-zz,ZS));u=TT
        if ZS>RR:l=max(l,cd(rr-zz,ZS-RR))
        elif ZS<RR:u=min(u,(zz-rr)//(RR-ZS))
        elif zz<rr:continue
        B=zz*AA-xx*ZS
        l=max(l,cd(cd(B*G,ZS*qhi)-xx,AA))
        if dl[2]>0:u=min(u,((B*G)//(ZS*dl[2])-xx)//AA)
        if dl[3]>0:u=min(u,(((B+AA)*G)//(ZS*dl[3])-xx)//AA)
        if l>u:continue
        xx+=AA*l;yy+=YS*l;zz+=ZS*l;rr+=RR*l;TT=u-l
        for i in (0,TT//2,TT):
            assert block(xx+AA*i)==(d,b,yy+YS*i)
            assert block(yy+YS*i)==(e,1,zz+ZS*i)
        yield e,xx,AA,yy,YS,zz,ZS,TT,rr,RR

def transforms(d,b,e):
    # Each state is (P*(x+1)-D)/B, with P,D powers 3,2 or
    # integer offset; all denominators B are powers of two.
    # First rise odd states i=0..d-1: D=2^i=B.
    for i in range(d):yield 3**i,2**i,2**i
    # y+1=(3^d*(x+1)+2^d*(2^b-1))/2^(d+b).
    P=3**d;B=2**(d+b);C=2**d*(2**b-1)
    # second odd state y_i = 3^i*(y+1)/2^i -1.
    for i in range(e):
        yield P*3**i,B*2**i-C*3**i,B*2**i
    # z = (3^e*(y+1)-2^e)/2^(e+1)
    yield P*3**e,B*2**e-C*3**e,B*2**(e+1)
def forced_count(zmax,floor):
    # Needed peak >=2*next minimum. Exact largest possible peak after m
    # odd steps; if even this is too low, at least m+1 are necessary.
    n=1
    while 3**n*(zmax+1)<(2*floor+1)*2**n:n+=1
    return n
def projected(F,tab,d,b,e,X,K0,xmin=None,forced=1):
    m=len(tab);m0=3**K0
    # combine before projecting to all deep lifts.
    pairs=[]
    maxcut=max(tab)
    forms=list(transforms(d,b,e))
    Pz,Dz,Bz=forms[-1]
    for i in range(1,forced):
        forms.append((Pz*3**i,Bz*2**i-(Bz-Dz)*3**i,Bz*2**i))
    for P,D,B in forms:
        # At an actual odd site beyond the maximum cutoff the inverse
        # height test cannot help. Do not discard the source-unit test.
        if xmin is not None and P%3==0 and (P*(xmin+1)-D)>B*maxcut:
            assert D%3!=0 # unit at each such actual odd image
            continue
        gain=P*pow(B,-1,m)%m;off=(P-D)*pow(B,-1,m)%m
        pairs.append((P,D,B,gain,off))
    out=[X]*m0;deep=[0]*m
    # Only odd cycle vertices, including each intermediate odd departure.
    # After the first odd step all are units. Source local minimum also unit.
    for r in range(m):
        h=0
        for P,D,B,gain,off in pairs:
            t=(gain*r+off)%m
            if t%3==0:
                h=X;break
            cutoff=(B*tab[t]+D)//P-1
            if cutoff>h:h=cutoff
            if h>=X:h=X;break
        deep[r]=h
        i=r%m0
        if h<out[i]:out[i]=h
    return out,deep
def test_projection():
    F=64;K=4;M=2;tables,w=dp(F,K)
    rng=Random(175012)
    n=0;nf=0
    for _ in range(80):
        x=rng.randrange(F+1,16*F)|1;d,b,y=block(x);e,b2,z=block(y)
        if b2!=1:continue
        p,full=projected(F,tables[-1],d,b,e,x+100000,M)
        pp,ff=projected(F,tables[-1],d,b,e,x+100000,M,x)
        vs=[]
        v=x
        for i in range(d):vs.append(v);v=(3*v+1)//2
        assert v//2**b==y
        v=y
        for i in range(e):vs.append(v);v=(3*v+1)//2
        vs.append(v//2)
        assert vs[-1]==z
        assert vs==[(P*(x+1)-D)//B for P,D,B in transforms(d,b,e)]
        expected=any(q%3==0 or q<=tables[-1][q%3**K] for q in vs)
        assert (x<=full[x%3**K])==expected
        assert p[x%3**M]<=full[x%3**K]
        assert (x<=ff[x%3**K])==expected and pp[x%3**M]<=ff[x%3**K]
        # Forced third prefix, using its actual next minimum as the floor.
        d3,b3,z3=block(z);forced=forced_count(z,z3);assert forced<=d3
        v=z;more=list(vs)
        for k3 in range(1,forced):
            v=(3*v+1)//2;assert v%2;more.append(v)
        p3,f3=projected(F,tables[-1],d,b,e,x+100000,M,x,forced)
        exp3=any(q%3==0 or q<=tables[-1][q%3**K] for q in more)
        assert (x<=f3[x%3**K])==exp3 and p3[x%3**M]<=f3[x%3**K]
        nf+=1;n+=1
    print("prefix affine/projection controls",n,"forced-third controls",nf,file=sys.stderr)
def test_second_jobs():
    rng=Random(175013); trials=0; positive=0
    for _ in range(300):
        F=2**rng.randrange(5,12);x=rng.randrange(F+1,4*F)|1
        d,b,y=block(x)
        if not F<y<2*F:continue
        A=2**(d+b+1);S=2*3**d;T=min(rng.randrange(1,20),(2*F-y-1)//S)
        if T<0:continue
        o=int(x<=y);r=x if o else y;R=A if o else S
        line=' '.join(map(str,(o,d,b,x,A,y,S,T,r,R)))
        G=2**24; H=3
        # Vary mass and height constraints, with deliberately positive cases.
        qhi=Q(rng.randrange(1,40),F);qhi=(qhi*G).__ceil__()
        fs=[F.bit_length()-1,F.bit_length()-1,F.bit_length()-1+ rng.randrange(0,3),0]
        dl=[0,0,(Q(rng.randrange(0,4),F)*G).__floor__(),(Q(rng.randrange(0,4),F)*G).__floor__()]
        got=set()
        for e,xx,AA,yy,YS,zz,ZS,TT,rr,RR in second_jobs(F,G,qhi,H,line,fs,dl):
            got.update(xx+AA*i for i in range(TT+1))
        want=set()
        for i in range(T+1):
            xx=x+A*i;yy=y+S*i;rr=r+R*i
            e,b2,zz=block(yy)
            if b2!=1 or zz<max(2**fs[2],rr):continue
            beta=Q(zz*2**(d+b+e+1),3**(d+e))-xx
            if beta*G>qhi*xx or beta*G<dl[2]*xx:continue
            if (beta+Q(2**(d+b+e+1),3**(d+e)))*G<dl[3]*xx:continue
            want.add(xx)
        assert got==want
        positive+=len(got);trials+=1
    print("second-rise brute controls",trials,"positive starts",positive,file=sys.stderr)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--depth',type=int,default=11)
    ap.add_argument('--coarse',type=int,default=9)
    ap.add_argument('--select',required=True,help='orientation,d,e')
    ap.add_argument('--cache',default='')
    ap.add_argument('--min-e',type=int,default=1)
    ap.add_argument('--max-e',type=int,default=1000)
    ap.add_argument('--forced-third',action='store_true')
    a=ap.parse_args();o0,d0,e0=map(int,a.select.split(','))
    old=runpy.run_path(str(Path(__file__).with_name('cycle-pair-sieve.py')))
    brute_small();test_projection();test_second_jobs()
    l=sys.stdin.read().splitlines();F,G,qhi,H,J=map(int,l[0].split())
    if a.cache and Path(a.cache).exists():
        f,k,tables,w=pickle.loads(Path(a.cache).read_bytes());assert (f,k)==(F,a.depth)
    else:
        tables,w=dp(F,a.depth)
        verify(F,tables,w)
        if a.cache:Path(a.cache).write_bytes(pickle.dumps((F,a.depth,tables,w)))
    # Reverify the stored winning thresholds on every use.
    verify(F,tables,w)
    if a.depth>=9:
        tab,_,stat=old['cuts'](F,9);m=3**9
        for r,(h,c) in enumerate(zip(tables[9],tab)):
            rr=r if r%2 else r+m
            assert max(F,h-(h-rr)%(2*m))==max(F,c-(c-rr)%(2*m))
        print("production depth-nine word-table control",len(tab),stat,file=sys.stderr)
    jobs=[]
    for i in range(J):
        line=l[1+3*i]
        o,d,b,*_=map(int,line.split())
        if (o,d)!=(o0,d0):continue
        fs=list(map(int,l[2+3*i].split()));dl=list(map(int,l[3+3*i].split()))
        tightened=old['tighten'](F,G,line,fs,dl)
        if tightened is None:continue
        line=' '.join(map(str,tightened))
        for e,x,A,y,YS,z,S,T,r,R in second_jobs(F,G,qhi,H,line,fs,dl):
            if e<a.min_e or e>a.max_e or (e0 and e!=e0):continue
            X=x+A*T
            forced=forced_count(z+S*T,2**fs[3]) if a.forced_third else 1
            cut,deep=projected(F,tables[-1],d,b,e,X,a.coarse,x,forced)
            if a.forced_third:print("forced third odd length",forced,file=sys.stderr)
            # Independent exact residue counts of represented prefix starts.
            num=old['exact_count'](x,A,T,cut)
            print("job",o,d,e,"starts",T+1,"coarse survivors",num,file=sys.stderr)
            jobs.append(((o,e,1,x,A,z,S,T,r,R),fs,dl,cut))
    print(F,G,qhi,H,len(jobs),3**a.coarse)
    for q,fs,dl,cut in jobs:
        print(*q);print(*fs);print(*dl);print(*cut)
if __name__=='__main__':main()
