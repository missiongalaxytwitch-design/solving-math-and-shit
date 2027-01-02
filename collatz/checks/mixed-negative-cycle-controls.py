"""Independent direct replay of every chosen cycle bypass and small full scans."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from collections import Counter
import sys

F=2**71
def T(x):return (3*x+1)//2 if x%2 else x//2
def replay(x,s):
    q=0
    for _ in range(s):
        q+=x%2;x=T(x)
    return x,q
def cycle(D):
    x=D;w=[]
    while True:
        y=3*x+1
        g=(abs(y)&-abs(y)).bit_length()-1
        assert g>=1
        x=y//2**g;assert x<0 and x%2
        w.append(g)
        if x==D:return tuple(w)
        assert len(w)<100
def phase_list():
    Ds=set()
    for u in (-1,-5,-17):
        x=u
        for g in cycle(u):
            Ds.add(x);x=(3*x+1)//2**g
        assert x==u
    return sorted(Ds)
def Lmin(d,D):
    w=cycle(D);l=c=0
    while True:
        c+=w[-1-l%len(w)];l+=1
        if 3**l>2**(c+d):return l

def verify(path,base,H):
    residues=[int(l.split()[1]) for l in base.splitlines() if l.startswith('F')]
    hist=Counter();steps=0;rows=0
    byroot={}
    for line in path.read_text().splitlines():
        r=int(line.split()[1]);assert r not in byroot;byroot[r]=line
    assert set(byroot)==set(residues)
    for r in residues:
        line=byroot[r]
        if line.startswith('F'):
            assert int(line.split()[1])==r;hist[0]+=1;continue
        mark,r0,s,rp,d,D,L=line.split();r0,s,rp,d,D,L=map(int,(r0,s,rp,d,D,L))
        assert mark=='B' and r0==r and 1<=s<=H and rp==r%2**s and d>=1 and D in phase_list()
        # Exact affine coalescence on the whole prefix, not merely a sample.
        assert replay(2**d*rp+D,s+d)==replay(rp,s)
        assert L==Lmin(d,D)
        # A positive sample from the mixed residue class, with exact full
        # signed-cycle reversal and direct shortcut replay.
        Z=3**L
        k=r*pow(Z,-1,2**H)%2**H
        k+=(max(0,(F//Z-k)//2**H+1))*2**H
        M=Z*k
        assert M>F and M%2**H==r and M%Z==0
        z=2**d*M+D
        assert replay(z,s+d)==replay(M,s)
        w=cycle(D);back=[w[-1-j%len(w)] for j in range(L)];y=z;D1=D
        for g in back:
            t=2**g*y-1;u=2**g*D1-1;assert t%3==0 and u%3==0;y=t//3;D1=u//3
            assert y>0 and y%2 and D1<0 and D1%2;steps+=1
        assert y==D1+2**(sum(back)+d)*(M//Z) and y<M
        assert replay(y,sum(back))==(z,L)
        hist[L]+=1;rows+=1
    return hist,rows,steps

def brute(r,H):
    best=0
    for s in range(1,H+1):
        rp=r%2**s;x,q=replay(rp,s)
        if not q:continue
        for D in phase_list():
            # All feasible d end before the (q+1)-st signed odd departure.
            z=D;p=0;d=0
            while True:
                p+=z%2;z=T(z);d+=1
                if p>q:break
                if replay(2**d*rp+D,s+d)==(x,q):
                    L=Lmin(d,D)
                    if not best or L<best:best=L
    return best

def main(dic,mncb,base,witness):
    hist,rows,steps=verify(witness,base.read_text(),22)
    print('large witness histogram:',sorted(hist.items()),'positive replays:',rows,'inverse odd steps:',steps)
    n=0
    with TemporaryDirectory() as tmp:
        for H in range(2,11):
            raw=run([dic,str(H)],capture_output=True,text=True,check=True).stdout
            path=Path(tmp)/'base';path.write_text(raw)
            out=run([mncb,str(H),str(path)],capture_output=True,text=True,check=True).stdout
            for row in out.splitlines():
                parts=row.split();r=int(parts[1]);got=int(parts[-1]) if parts[0]=='B' else 0
                assert got==brute(r,H),(H,r,got)
                n+=1
    print('small independent all-d scans:',n)
if __name__=='__main__':
    main(sys.argv[1],sys.argv[2],Path(sys.argv[3]),Path(sys.argv[4]))
