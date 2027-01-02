"""Brute-force controls for independent run-prefix search."""
from collections import defaultdict
from fractions import Fraction as Q
from random import Random
import subprocess,re,sys

def block(n):
    """Independent elementary iteration, not the closed form."""
    d=b=0
    while n%2:
        n=(3*n+1)//2;d+=1
    while not n%2:
        n//=2;b+=1
    return d,b,n

def admissible(x,r,F,H,fs,scale,qhi,dlo):
    z=x;mul=Q(1)
    for j in range(H):
        d,b,y=block(z)
        if y<max(2**fs[j+1],r) or b>=2 and z<=2*F+1 or b%2==0 and y<=3*F//2:
            return False
        mul*=Q(2**(d+b),3**d)
        beta=y*mul-x
        if not Q(dlo[j+1],scale)<=beta/x<=Q(qhi,scale):return False
        z=y
    return True

def test(binpath):
    rng=Random(17423);tests=0;total=0;found=0
    for z in range(12):
        F=2**(4+z%3);H=2+z%4;scale=2**96
        qhi=scale*rng.choice([2,3,4,8])//F
        jobs=[];expect=0
        for rootfirst in (0,1):
            fs=[(F.bit_length()-1) for _ in range(H+1)]
            if z%2:fs[-1]+=rng.randrange(0,4)
            # Monotonically increasing lower mass tests, including some zero.
            dlo=sorted(rng.randrange(qhi//2+1) for _ in range(H+1));dlo[0]=0
            groups=defaultdict(list)
            for x in range(F+1,2**(11+z%3),2):
                d,b,y=block(x)
                if y<F+1 or b>=2 and x<=2*F+1 or b%2==0 and y<=3*F//2:continue
                if (y>=x)!=bool(rootfirst):continue
                groups[d,b].append((x,y))
            for (d,b),vals in groups.items():
                a,n=vals[0];A=2**(d+b+1);S=2*3**d;T=len(vals)-1
                assert all((x,y)==(a+A*i,n+S*i) for i,(x,y) in enumerate(vals))
                r,R=(a,A) if rootfirst else (n,S)
                jobs.append((rootfirst,d,b,a,A,n,S,T,r,R,fs,dlo))
                for i in range(T+1):
                    total+=1
                    expect+=admissible(a+A*i,r+R*i,F,H,fs,scale,qhi,dlo)
        lines=[f"{F} {scale} {qhi} {H} {len(jobs)}"]
        for job in jobs:
            lines.extend(" ".join(map(str,v)) for v in (job[:-2],job[-2],job[-1]))
        res=subprocess.run([binpath],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True)
        m=re.search(r"COMPLETE \d+ nodes \d+ direct \d+ pruned (\d+) survivors (\d+) unresolved",res.stdout)
        assert m, res.stdout[-600:]
        got=sum(map(int,m.groups()))
        assert got==expect,(z,got,expect,res.stdout[-300:])
        found+=got;tests+=1
        print("control",z,"jobs",len(jobs),"survivors",got,flush=True)
    print("PASS",tests,"instances;",total,"initial starts;",found,"surviving starts")
if __name__=='__main__':test(sys.argv[1] if len(sys.argv)>1 else './cycle-pair-search-fast')
