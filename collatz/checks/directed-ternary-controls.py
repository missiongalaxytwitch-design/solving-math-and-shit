"""Brute independently enumerate all parameter residues through depth ten."""
from subprocess import run
from fractions import Fraction as Q
import sys
def T(x):
    return (3*x+1)//2 if x%2 else x//2

def count(a,z):
    k=0
    while z>1:
        assert z%3==0
        z//=3;k+=1
    return a,k

def main(exe):
    caps=(1,4,16,64,256,1024,32768)
    L=10; D=L+6
    rows=run([exe,str(L)],capture_output=True,text=True,check=True).stdout.splitlines()[1:]
    # A rule may be tested by explicit lifting to a single common ternary precision.
    # Use exact interval union via sets of low-digit residue classes, not a trie.
    sets=[set() for _ in caps]
    checks=0
    for l in range(L+1):
        good=0
        for s in range(2**l):
            B=729*s+20;B1=B+729*2**l
            for _ in range(l):B=T(B);B1=T(B1)
            m=B1-B
            A=81*s+2;A1=A+81*2**l
            best=A1-A
            for _ in range(l):
                A=T(A);A1=T(A1);best=min(best,A1-A)
            checks+=1
            if 3*best>m:continue
            good+=1
            r,k=count(B%m,m)
            assert r%3
            for C,S in zip(caps,sets):
                if 2**l>C*m:continue
                S.add((r,k))
        expected=[l,good]
        for S in sets:
            total=0
            for r,k in S:
                if any((r%3**h,h) in S for h in range(1,k)):continue
                total+=3**(D-k)
            expected.append(total)
        expected.append(2*3**(D-1))
        assert list(map(int,rows[l].split(',')))==expected
    print(f'{checks} parameter residues, {len(rows)*len(caps)} exact cumulative ternary counts')
if __name__=='__main__':main(sys.argv[1])
