"""Validate every emitted ordinary/inverse certificate and union with directed rows."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
import sys
F=2**71
H=22
N=2**H
SIZE=N//4

def T(a,d):
    assert d%2==0
    return ((3*a+1)//2,3*d//2) if a%2 else (a//2,d//2)

def decode(k,S,C):
    word=[];s=0
    for j in range(k-1):
        C-=3**(k-1-j)*2**s
        assert C>0
        v=(C&-C).bit_length()-1
        assert v>s
        word.append(v-s);s=v
    assert C==2**s and S>s
    word.append(S-s)
    return word

def main(root,inv):
    base=bytearray(SIZE);total=bytearray(SIZE)
    rows=inv.read_bytes()
    counts=[0,0,0];steps=0
    for i,line in enumerate(rows.decode('ascii').splitlines()):
        mark,r,*params=line.split();r=int(r)
        assert r==4*i+3
        if mark=='F':
            counts[2]+=1;continue
        s=int(params[0]);assert 0<=s<=H
        a,d=r,N;q=0
        for _ in range(s):
            q+=a%2;a,d=T(a,d)
        if mark=='T':
            counts[0]+=1;base[i]=1
        elif mark=='I':
            k,t,C=map(int,params[1:])
            assert 1<=k<=q and k<=t<=H and s<=H
            w=decode(k,t,C)
            ac,dc=a,d
            for gap in reversed(w):
                assert (2**gap*a-1)%3==0 and 2**gap*d%3==0
                a=(2**gap*a-1)//3;d=2**gap*d//3
                assert a%2 and d%2==0 and a+d*(F//N)>0
                steps+=1
            assert a==(2**t*ac-C)//3**k and d==2**t*dc//3**k
            counts[1]+=1
        else:raise ValueError(mark)
        assert d>0 and a+d*(F//N)>0 and d<=N and a+d*(F//N)<r+F
        total[i]=1
    assert sum(counts)==SIZE
    print('inverse row counts:',counts,'inverse steps:',steps,'SHA256:',sha256(rows).hexdigest())
    print('cap,unconditional_inverse_plus_directed_union,remaining')
    for cap in ('0','1_1024','1_730','1_256','1_16','1','64','32768'):
        data=(root/(cap+'.txt')).read_text().splitlines()
        checks=bytearray(SIZE)
        for l in data:
            mark,h,r,*_=l.split();h,r=int(h),int(r)
            if mark=='OK':
                step=2**(h-2);cnt=2**(H-h)
                sl=slice((r-3)//4,SIZE,step)
                checks[sl]=b'\1'*cnt
                total[sl]=b'\1'*cnt
        if cap=='0':assert base==checks
        print(cap,total.count(1),total.count(0),sep=',')
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
