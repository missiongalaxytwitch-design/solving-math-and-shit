"""Verify emitted conditional descent certificates independently of search.

Usage: python3 directed-descent-verify.py /path/to/replay-dir
Files: 0.txt, 1_1024.txt, 1_730.txt, 1_256.txt, 1_16.txt, 1.txt, 64.txt, 32768.txt.
Only OK rows certify anything; FAIL rows account for uncovered classes.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from functools import lru_cache
import sys

F=2**71
H=22
SIZE=2**(H-2)
CAPS=(Q(0),Q(1,1024),Q(1,730),Q(1,256),Q(1,16),Q(1),Q(64),Q(32768))

def T(a,d):
    assert d%2==0
    return ((3*a+1)//2,3*d//2) if a%2 else (a//2,d//2)

@lru_cache(None)
def rule(l,s,hA):
    assert 0<=s<2**l and 0<=hA<=l
    b,m=729*s+20,729*2**l
    for _ in range(l):b,m=T(b,m)
    a,d=81*s+2,81*2**l
    for _ in range(hA):a,d=T(a,d)
    assert m>0 and d>0
    return a,d,b,m

def check(h,r,ops,cap):
    a,d=r,2**h
    N=2**h
    v0=F//N
    maxcap=Q(0)
    nbridge=0
    for op in ops:
        assert d>0 and a+d*v0>0
        if op=='T':
            a,d=T(a,d)
            continue
        l,s,hA=map(int,op.split(':'))
        y,e,b,m=rule(l,s,hA)
        assert (a-b)%m==0 and d%m==0
        c=s+2**l*((a-b)//m)
        vstep=2**l*(d//m)
        assert vstep>0 and c+vstep*v0>=0
        need=max(Q(vstep,N),Q(c+vstep*v0,r+F))
        assert need<=cap
        maxcap=max(maxcap,need)
        a,d=y+e*((a-b)//m),e*(d//m)
        nbridge+=1
    assert d>0 and a+d*v0>0
    assert d<=N and a+d*v0<r+F
    return maxcap,nbridge

def main(root):
    union=bytearray(SIZE)
    print('cap,ok_rows,fail_rows,checked_ops,bridge_ops,covered,union_covered,union_uncovered,sha256')
    for cap in CAPS:
        path=root/(str(cap).replace('/','_')+'.txt')
        data=path.read_bytes()
        seen=bytearray(SIZE)
        ok=fail=ops=bridges=0
        for line in data.decode('ascii').splitlines():
            flag,h,r,*word=line.split()
            h,r=int(h),int(r)
            assert 2<=h<=H and 0<=r<2**h and r%4==3
            base,step=(r-3)//4,2**(h-2)
            sl=slice(base,SIZE,step)
            assert not any(seen[sl]), ('overlap',h,r)
            count=1<<(H-h)
            if flag=='OK':
                _,nbridge=check(h,r,word,cap)
                seen[sl]=b'\1'*count
                union[sl]=b'\1'*count
                ok+=1;ops+=len(word);bridges+=nbridge
            elif flag=='FAIL':
                seen[sl]=b'\2'*count
                fail+=1
            else:raise ValueError(flag)
        assert all(seen)
        covered=seen.count(1); total=union.count(1)
        print(f'{cap},{ok},{fail},{ops},{bridges},{covered},{total},{SIZE-total},{sha256(data).hexdigest()}')
if __name__=='__main__': main(Path(sys.argv[1]))
