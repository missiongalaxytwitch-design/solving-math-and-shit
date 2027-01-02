"""Small complete mixed-cylinder comparison without a split suffix."""
from itertools import combinations
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
import sys

def words(T):
    tab={}
    for t in range(1,T+1):
        for k in range(1,t+1):
            m=3**k
            for cuts in combinations(range(1,t),k-1):
                C=sum(3**(k-1-i)*2**c for i,c in enumerate((0,)+cuts))
                r=C*pow(2,-t,m)%m
                key=(k,r)
                tab[key]=min(t,tab.get(key,t))
    return tab

def prefixes(r,H):
    x=r;q=C=0
    yield q,C
    for s in range(H):
        if x%2:
            x=(3*x+1)//2;q+=1;C=3*C+2**s
        else:x//=2
        yield q,C

def main(dic,mts):
    trials=direct_tests=0
    with TemporaryDirectory() as tmp:
        for H,R in [(2,1),(3,2),(4,3),(5,4),(6,3),(7,4),(8,5),(9,4),(10,4)]:
            A=[(3**l).bit_length()-1 for l in range(R+1)]
            N=3**R
            tab=words(H+A[R])
            base=run([dic,str(H)],capture_output=True,text=True,check=True).stdout
            path=Path(tmp)/'base';path.write_text(base)
            ledger=run([mts,str(H),str(R),str(path)],capture_output=True,text=True,check=True).stdout
            rows={}
            for line in ledger.splitlines():
                _,s,r,b,Q=line.split();s,r,b,Q=map(int,(s,r,b,Q))
                q,C=list(prefixes(r,s))[-1]
                d=b-s;D=(2**d*C-Q)//3**q
                assert (2**d*C-Q)%3**q==0
                rows.setdefault((s,r),set()).add((d,D%N))
            for row in base.splitlines():
                mark,r,*_=row.split();r=int(r)
                if mark!='F':continue
                native=list(prefixes(r,H))
                keys=set()
                for s in range(H+1):keys|=rows.get((s,r%2**s),set())
                for z in range(N):
                    # Independent full competitor lookup, no first-q split.
                    expect=False
                    for s,(q,C) in enumerate(native):
                        x=(3**q*z+C)*pow(2,-s,3**(q+R))%3**(q+R)
                        for l in range(1,R+1):
                            direct_tests+=1
                            if tab.get((q+l,x%3**(q+l)),10**9)<=s+A[l]:
                                expect=True;break
                        if expect:break
                    got=any(tab.get((l,(2**d*z+D)%3**l),10**9)+d<=A[l]
                            for d,D in keys for l in range(1,R+1))
                    assert got==expect,(H,R,r,z,got,expect)
                    trials+=1
    # Published Paper 148 v1 example, direct exact path replay.
    def replay(x,w):
        for g in w:
            y=3*x+1
            assert y%2**(g+1)==2**g
            x=y//2**g
        return x
    assert replay(1731,(1,))==replay(1215,(1,1,1,1,1,2,3))==2597
    z=4*1731+1
    assert replay(1215,(1,1,1,1,1,2))==z
    assert 2**9<3**6
    print(f'{trials} mixed classes, {direct_tests} unsplit exact inverse-depth queries; Paper 148 example reproduced')
if __name__=='__main__':main(sys.argv[1],sys.argv[2])
