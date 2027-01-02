#!/usr/bin/env python3
"""Note 174v: independent chain arithmetic and listed-hit descent replay.

Usage: python3 cycle-chain-certificate.py /path/to/Paper206-v1-supplement.zip
Only data are read from the pinned archive; no external code is executed.
Assumes correctness/completeness of the source rise-bound tables, the
published convergence floor, and the source incoming-climb theorem.
"""
import argparse
from bisect import bisect_left
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
import re
import tarfile
import zipfile

F, U, M = 2**71, 2**160, 169
Q41 = (77692117359936589403, 123139092617126647266)
Q43 = (205632218873398596256, 325919355854421968365)
Q45 = (31150961018190238869556, 49373105075258054570781)

def ceildiv(a, b):
    return -(-a // b)

def ceil(q):
    return ceildiv(q.numerator, q.denominator)

def log_interval(u, n=120):
    """Enclose ln((u+1)/(u-1)) with exact rational arithmetic."""
    a = sum((Q(2, i*u**i) for i in range(1, 2*n, 2)), Q(0))
    return a, a + Q(2, (2*n+1)*u**(2*n+1))/(1-Q(1, u*u))

l2, h2 = log_interval(3)
l3, h3 = log_interval(2)
D = ceil(h3/l2*U)
E = {r: ceil(2*(Q(4,3)**r-1)/l2) for r in range(2,8)}
assert Q(79,50) < Q(D,U) < Q(159,100)
assert E == {2:3, 3:4, 4:7, 5:10, 6:14, 7:19}

def checked(data, digest):
    assert sha256(data).hexdigest() == digest
    return data

def shortcut(n):
    return (3*n+1)//2 if n%2 else n//2

def score(n, r):
    s = 0
    for _ in range(r):
        assert n%2
        while n%2:
            n = shortcut(n)
            s += 1
        while n%2 == 0:
            n = shortcut(n)
    return s

def load(path):
    from pathlib import Path
    zbytes = checked(Path(path).read_bytes(),
        "97af0fac94cb52c6e45a99025963ee9e68e61404e46b391d5744b6fff8475fae")
    with zipfile.ZipFile(BytesIO(zbytes)) as z:
        tbytes = checked(z.read("supplement/bundle.tar.gz"),
            "f59de4bee8249b9c98e3e1a95e33bcbc64029b9e15e85e82432da8aa5e90e1fd")
    with tarfile.open(fileobj=BytesIO(tbytes)) as t:
        files = [("T_V_tables.json",
            "01f9a0c8ce02fbe549da1a94d31218d30b7430a16a794fbfe5410e47cfb85d4f"),
            ("T_V_cycle_only_rows.json",
            "8674c0a4fee49c47e5b95c62796b7fce88c383a03c6ee294d332a443ba82cbec")]
        parsed = []
        manifest = dict((name.lstrip("./"), digest) for digest, name in
            (line.split(maxsplit=1) for line in t.extractfile("supplement/SHA256SUMS").read().decode().splitlines() if line.strip()))
        for file, digest in files:
            name = "supplement/chain/"+file
            assert manifest[name.removeprefix("supplement/")] == digest
            parsed.append(json.loads(checked(t.extractfile(name).read(), digest)))
        universal = {(int(r),int(n)):v["B"] for r, tab in parsed[0].items() for n,v in tab.items()}
        cycle = {(int(r),int(n)):v for r,tab in parsed[1]["rows"].items() for n,v in tab.items()}
        assert len(universal)==500 and len(cycle)==8
        # Recompute every listed candidate's score and its descent to F.
        # This checks the published lists, NOT their exhaustive enumeration.
        total = 0
        covered = set()
        for name in sorted(t.getnames()):
            pat = re.fullmatch(r"supplement/join/expected/hits_B(\d+)_(\d+)_ge(\d+)\.txt",name)
            if not pat:
                continue
            r,N,S = map(int,pat.groups())
            seen = set()
            maxsteps = 0
            for line in t.extractfile(name).read().decode().splitlines():
                if not line.strip() or line.startswith("#"):
                    continue
                hit = re.fullmatch(r"HIT (\d+) (\d+)",line.strip())
                assert hit
                s,n = map(int,hit.groups())
                assert n%2 and n<2**N and n not in seen
                seen.add(n)
                assert s>=S and score(n,r)==s
                for c in range(1_000_001):
                    if n<=F:
                        break
                    n = shortcut(n)
                else:
                    raise AssertionError("descent not verified")
                maxsteps = max(maxsteps,c)
            total += len(seen)
            if (r,N) in cycle:
                assert S==cycle[r,N]+1
                covered.add((r,N))
            print("listed hits r,N,threshold,count,maxsteps",r,N,S,len(seen),maxsteps)
        assert total==439 and covered==set(cycle)-{(7,131)}
        print("439 listed-hit occurrences replayed; B7(131) zero-hit enumeration NOT replayed")
    rows = dict(universal)
    for k,v in cycle.items():
        rows[k] = min(rows.get(k,v),v)
    assert max(n for r,n in rows) <= 2**34 and max(r for r,n in rows)==7
    assert all(v>0 and r>=2 for (r,n),v in rows.items())
    return universal,rows

def chain(rows,b,L):
    # A table row at integer height N can be used only at Y<=N.
    tabs = {}
    for r in range(2,8):
        keys = sorted(n for rr,n in rows if rr==r)
        suffix = []
        best = None
        for n in reversed(keys):
            cand = (rows[r,n],n)
            best = cand if best is None else min(best,cand)
            suffix.append(best)
        tabs[r] = keys,list(reversed(suffix))
    y = [b*U]
    used = set()
    for t in range(1,L):
        choices = [(ceildiv(D*y[-1],U),0,0)]
        for r in range(2,min(7,t)+1):
            keys, suffix = tabs[r]
            v = y[t-r]
            j = bisect_left(keys,ceildiv(v,U))
            if j==len(keys):
                continue
            B,N = suffix[j]
            choices.append((v+(D-U)*B-r*U+ceildiv(E[r]*U,F),r,N))
        w,r,N = min(choices)
        assert w>0
        y.append(w)
        if r:
            used.add((r,N))
    return y,used

def q41(universal,rows):
    K,p=Q41
    s=sum(chain(rows,80,160)[0])
    v=ceildiv(s,U)
    assert v==81855372275073529812
    assert 2*s<3*K*U
    print("q41 S160/K =",float(Q(s,K*U)),"integer upper",v)
    print("universal-only S160/K =",float(Q(sum(chain(universal,80,160)[0]),K*U)))
    _,used=chain(rows,80,160)
    assert len(used)==71
    # Independently replay the scalar implication of Note 174u.
    dlo,dhi=Q(79,50),Q(159,100)
    J=2**40
    assert dhi**7*2**34+sum(dhi**i for i in range(7))<J
    assert Q("8.0384")<F*(p*l2-K*h3)
    # For surviving masks: s>=10, or s=8,9 with >=s-2M runs.
    eps=Q(1,512)
    for marks in range(1,M+1):
        if marks<=7:
            assert marks+(M-marks)*eps<Q("8.0384")
        elif marks<=9:
            for pairs in range(marks//2+1):
                if marks-Q(pairs,2)+(M-marks)*eps<Q("8.0384"):
                    continue
                runs=marks-2*pairs
                assert runs>0 and M-marks-(runs-1)<=159
        else:
            assert M-marks<=159
    assert p+1<2**68 and 72*80*70**2<2**30
    factor=dlo**-1+dlo**-158+M*dlo**-160
    ratio=Q(M*(160*J+2**30),K)+Q(s,U*K)*factor
    assert ratio<1
    print("q41 all-mask odd-count upper/K =",float(ratio))

def bootstrap(rows):
    @lru_cache(None)
    def ch(b):
        y,_=chain(rows,b,M)
        pre=[0]
        for v in y:
            pre.append(pre[-1]+v)
        return y,pre
    def arc(L,b,c):
        assert 1<=L<=M and b>=71 and c>=71
        y,pre=ch(b)
        # p+1<2^76 for each tested shape; see note for why 355000*c
        # is a deliberately loose bound from the incoming-climb theorem.
        return pre[L-1]+min(y[L-1],355000*c*U)
    def floors(K,b):
        # Exclusion of n_j<2^e by the two arcs gives n_j>=2^e.
        out=[71]
        for j in range(1,M):
            def good(e):
                return arc(j,b,e)+arc(M-j,e,b)<K*U
            lo,hi=71,257
            while hi-lo>1:
                e=(hi+lo)//2
                if good(e):
                    lo=e
                else:
                    hi=e
            assert lo==71 or good(lo)  # check certificate, not monotonicity
            out.append(lo)
        return out
    def boot(K,p):
        assert p+1<2**76 and l3>1 and h2<Q(7,10)
        lam=p*l2-K*h3
        assert lam>0
        b=(ceil(Q(M)/lam)-1).bit_length()
        prev=[71]*M
        hist=[]
        while True:
            hist.append(b)
            if b<=71 or arc(M,b,b)<K*U:
                return hist,True,prev
            fl=[max(x,y) for x,y in zip(prev,floors(K,b))]
            y,_=ch(b)
            if any(y[j]<fl[j]*U for j in range(1,M)):
                return hist,True,fl
            next_b=b
            for r in range(71,b):
                # If n0>=2^r, since n0 is the smallest minimum, all
                # n_i>=2^max(r,f_i). But Lambda<sum_i 1/n_i.
                mass=sum(Q(1,2**max(r,e)) for e in fl)
                if mass<=lam:
                    next_b=r
                    break
            if next_b==b:
                return hist,False,fl
            b,prev=next_b,fl
    h,closed,_=boot(*Q45)
    assert h==[89,82] and closed
    print("q45 root exponent history:",h,"closed")
    expected=[[81,77],[80,76],[80,75],[79,74,73],[79,74,73],
              [79,73],[78,72,71],[78,72,71],[78,72,71],[78,71]]
    for d in range(1,11):
        K,p=[d*x for x in Q43]
        h,closed,fl=boot(K,p)
        assert h==expected[d-1] and closed==(d>=7)
        print("d*q43",d,h,"closed" if closed else "not closed")
        if d==6:
            # Exact small set at threshold 2^75 contains root 0, and
            # may contain only either/both of positions 1 and 168.
            assert [i for i,e in enumerate(fl) if e<75]==[0,1,168]
            mass=sum(Q(F,2**(71 if i==0 else max(e,75))) for i,e in enumerate(fl))
            assert mass<F*(p*l2-K*h3)
            both=arc(1,73,75)+arc(167,75,75)+arc(1,75,73)
            assert both<K*U
            print("6*q43 root-only mass upper",float(mass),"both-neighbor arc ratio",float(Q(both,K*U)))
            print("6*q43 exact small set survives only as {0,1} or {0,168}")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive")
    args=ap.parse_args()
    universal,rows=load(args.archive)
    print("D numerator",D,"E",E,"merged rows",len(rows))
    q41(universal,rows)
    bootstrap(rows)
