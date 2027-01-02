"""Independent brute completeness tests for every residue through H=10."""
from itertools import combinations
from subprocess import run
import sys
F=2**71

def main(exe):
    trials=0;wordchecks=0
    for H in range(2,11):
        N=2**H; v0=F//N
        words=[]
        for s in range(1,H+1):
            for k in range(1,s+1):
                for cuts in combinations(range(1,s),k-1):
                    C=sum(3**(k-1-i)*2**t for i,t in enumerate((0,)+cuts))
                    words.append((k,s,C))
        lines=run([exe,str(H)],capture_output=True,text=True,check=True).stdout.splitlines()
        assert len(lines)==N//4
        for r,line in zip(range(3,N,4),lines):
            a,d,q=r,N,0;ordinary=inverse=False
            for s in range(H+1):
                if d<=N and a+d*v0<r+F:ordinary=True
                for k,t,C in words:
                    if k>q:continue
                    wordchecks+=1
                    c=(2**t*a-C);e=2**t*d;m=3**k
                    if c%m:continue
                    assert e%m==0
                    c//=m;e//=m
                    if e<=N and 0<c+e*v0<r+F:inverse=True
                if s<H:
                    assert d%2==0
                    if a%2:a,d=(3*a+1)//2,3*d//2;q+=1
                    else:a,d=a//2,d//2
            expected='T' if ordinary else ('I' if inverse else 'F')
            assert line.split()[:2]==[expected,str(r)]
            trials+=1
    print(f'{trials} full classifications, {wordchecks} independent composition comparisons')
if __name__=='__main__':main(sys.argv[1])
