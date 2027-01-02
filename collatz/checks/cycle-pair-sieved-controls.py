#!/usr/bin/env python3
"""Integration controls for Note 174x's periodic affine cutoff search."""
from collections import defaultdict
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import subprocess,re,sys,runpy
g=runpy.run_path(str(Path(__file__).with_name("cycle-pair-controls.py")))
block=g["block"]
admissible=g["admissible"]
sg=runpy.run_path(str(Path(__file__).with_name("cycle-pair-sieve.py")))

def main(binpath):
    rng=Random(174241);total=0;surv=0
    for i in range(12):
        F=2**(4+i%3);H=5;G=2**96
        qhi=G*rng.choice([2,4,8,12])//F
        modulus=3**4
        tab,_,_=sg["cuts"](F,4)
        jobs=[];expected=0
        for rootfirst in (False,True):
            fs=[F.bit_length()-1]*(H+1)
            if i%3==1:fs[-1]+=rng.randrange(0,3)
            dlo=[0]*(H+1) if i%2==0 else sorted(rng.randrange(qhi//3+1) for _ in range(H+1))
            dlo[0]=0
            groups=defaultdict(list)
            for x in range(F+1,2**(11+i%2),2):
                d,b,y=block(x)
                if y<F+1 or b>=2 and x<=2*F+1 or b%2==0 and y<=3*F//2:continue
                if rootfirst and y<x or not rootfirst and y>x:continue
                groups[d,b].append((x,y))
            for (d,b),vals in groups.items():
                a,z=vals[0];A=2**(d+b+1);S=2*3**d;T=len(vals)-1
                assert all((x,y)==(a+A*t,z+S*t) for t,(x,y) in enumerate(vals))
                r,R=(a,A) if rootfirst else (z,S)
                c=sg["job_cut"](F,tab,d,b,a,A,z,S,T)
                if i%3==0:c=[rng.randrange(2**12) for _ in c]
                if i==11:c=[0]*len(c)
                jobs.append((int(rootfirst),d,b,a,A,z,S,T,r,R,fs,dlo,c))
                for t in range(T+1):
                    total+=1
                    xx=a+A*t
                    expected+=xx>c[xx%modulus] and admissible(xx,r+R*t,F,H,fs,G,qhi,dlo)
        lines=[f"{F} {G} {qhi} {H} {len(jobs)} {modulus}"]
        for j in jobs:
            for v in (j[:-3],j[-3],j[-2],j[-1]):lines.append(" ".join(map(str,v)))
        r=subprocess.run([binpath],input="\n".join(lines)+"\n",capture_output=True,text=True,check=True)
        match=re.search(r"COMPLETE \d+ nodes \d+ direct \d+ pruned (\d+) survivors (\d+) unresolved",r.stdout)
        assert match,r.stdout[-300:]
        got,unresolved=map(int,match.groups())
        assert unresolved==0
        assert got==expected,(i,got,expected)
        surv+=got
        print("integration",i,"jobs",len(jobs),"survivors",got)
    print("PASS 12 instances",total,"starts",surv,"positive survivors")

if __name__=="__main__":main(sys.argv[1])
