#!/usr/bin/env python3
"""Exact controls for prefix-survival distinct-path packing (Note 174o)."""
from math import comb,log2
from collections import Counter

L=768; R=24
# S_i >= -alpha*r is exactly 3**J_i * 2**r >= 2**i.
p3=[3**i for i in range(L+1)]
p2=[2**i for i in range(L+1)]
B=[[0]*(R+1) for _ in range(L+1)]
for r in range(R+1):
    prev=[1]; B[0][r]=1
    for m in range(1,L+1):
        cur=[0]*(m+1)
        for j in range(m+1):
            if p3[j]*p2[r] >= p2[m]:
                cur[j]=(prev[j] if j<m else 0)+(prev[j-1] if j else 0)
        B[m][r]=sum(cur)
        prev=cur

# Independent enumeration with exact partial products and actual parity residues.
def T(x): return (3*x+1)//2 if x%2 else x//2
small=0; lift_checks=0
for m in range(1,15):
    counts=[0]*min(m+1,R+1)
    words=set()
    for s in range(1,2**m+1):
        x,y=s,s-2**m; g=1; bits=0
        smallest_r=0
        for k in range(1,m+1):
            b=x%2; assert b==y%2
            bits|=b<<(k-1)
            g*=3**b
            x,y=T(x),T(y)
            assert x-y==g*2**(m-k) and y<=0
            assert x<=g*2**(m-k)
            # r is the least integer with g*2**r >= 2**k.
            r=0
            while g*2**r<2**k: r+=1
            smallest_r=max(smallest_r,r)
            lift_checks+=1
        words.add(bits)
        for r in range(smallest_r,len(counts)): counts[r]+=1
    assert len(words)==2**m
    assert counts==B[m][:len(counts)]
    small+=len(words)

# Reproduce terminal-word and new survival envelopes, without rounding.
old=[1]; new=[1]; pure=[1]; improve=[]
for m in range(1,L+1):
    terminal=[]
    for r in range(1,min(m,3)+1):
        A=sum(comb(m,j) for j in range(m+1) if p3[j]>p2[m-r])
        terminal.append((r,A))
    old.append(min([p2[m]]+[old[m-r]+m+A for r,A in terminal]))
    pure.append(min([p2[m]]+[(m+1)*pure[m-r]+m+B[m][r] for r in range(1,min(m,R)+1)]))
    new.append(min([p2[m]]+[new[m-r]+m+A for r,A in terminal]+[(m+1)*new[m-r]+m+B[m][r] for r in range(1,min(m,R)+1)]))
    assert new[m]<=old[m] and new[m]<=pure[m]
    if new[m]<old[m]: improve.append(m)

# Actual paths: verify the all-prefix classification, injection with a fixed
# lag, multiplicity at most m+1, and the new packing inequality.
segment_checks=lag_checks=inequality_checks=0
for seed in range(1,8192,2):
    path=[]; seen=set(); x=seed
    while x not in seen:
        seen.add(x); path.append(x); x=T(x)
    n=len(path)
    for m in range(1, min(16,max(path).bit_length())+1):
        ix=[i for i,v in enumerate(path) if v<=2**m]
        assert len(ix)<=new[m]
        for r in sorted({1,min(3,m),min(m,8)}):
            lows=Counter(); survivors=set(); tail=0
            for i in ix:
                if i+m>=n:
                    tail+=1; continue
                g=1; bits=0; crossing=None
                if path[i]<=2**(m-r): crossing=0
                for k in range(1,m+1):
                    b=path[i+k-1]%2; bits|=b<<(k-1);g*=3**b
                    assert path[i+k]<=g*2**(m-k)
                    if crossing is None and g*2**r<2**k: crossing=k
                if crossing is not None:
                    assert path[i+crossing]<=2**(m-r)
                    lows[i+crossing]+=1
                    lag_checks+=1
                else:
                    assert bits not in survivors; survivors.add(bits)
            assert tail<=m
            assert max(lows.values(),default=0)<=m+1
            assert len(survivors)<=B[m][r]
            assert len(ix)<=tail+(m+1)*sum(v<=2**(m-r) for v in path)+B[m][r]
            assert len(ix)==tail+sum(lows.values())+len(survivors)
            inequality_checks+=1
        segment_checks+=1

print(f"{small:,} exhaustive parity words; {lift_checks:,} negative-lift prefix identities")
print(f"{(L+1)*(R+1):,} survival DP counts; {segment_checks:,} segment/height envelopes")
print(f"{inequality_checks:,} packing inequalities; {lag_checks:,} chosen low-image records")
print(f"First strict combined-envelope improvement: m={improve[0] if improve else None}; {len(improve)} levels improved")
for m in (64,128,256,512,768):
    print(f"m={m}: log2(old)={log2(old[m]):.6f}, log2(new)={log2(new[m]):.6f}, log2(pure)={log2(pure[m]):.6f}")
print("All exact controls passed. The finite DP is not an extrapolation of the asymptotic bound.")

# Two-sided moving boundary: r(m,k)=min(m, r0+2*ceil(log2(1+min(k,m-k)))).
# Cap is only for finite small levels; theory eventually has no cap.
def rr(m,k,r0):
    d=min(k,m-k)
    return min(m,r0+2*d.bit_length())

def moving_count(m,r0):
    prev=[1]
    for k in range(1,m+1):
        r=rr(m,k,r0)
        prev=[((prev[j] if j<k else 0)+(prev[j-1] if j else 0))
              if p3[j]*p2[r]>=p2[k] else 0 for j in range(k+1)]
    return sum(prev)

# Independent brute-force checks of the time-dependent boundaries.
movewords=0
for m in range(1,13):
    for r0 in (1,3,8):
        count=0
        for w in range(1<<m):
            j=0; ok=True
            for k in range(1,m+1):
                j+=(w>>(k-1))&1
                if p3[j]*p2[rr(m,k,r0)]<p2[k]:
                    ok=False; break
            count+=ok
        assert count==moving_count(m,r0)
        movewords+=1<<m

# A finite combined envelope, retaining the previous recurrences as well.
ML=256; MRs=range(1,9)
move=[1]; movepure=[1]; movecounts=0
for m in range(1,ML+1):
    cands=[]; purec=[]
    for r0 in MRs:
        surv=moving_count(m,r0); movecounts+=1
        # Group equal shifts, without assuming variable-time injectivity.
        rmult=Counter(rr(m,k,r0) for k in range(1,m+1))
        cands.append(m+surv+sum(mult*move[m-r] for r,mult in rmult.items()))
        purec.append(m+surv+sum(mult*movepure[m-r] for r,mult in rmult.items()))
    move.append(min([new[m]]+cands))
    movepure.append(min([p2[m]]+purec))
    assert move[m]<=new[m]

movepath=0; movinglow=0
for seed in range(1,2048,2):
    path=[]; seen=set(); x=seed
    while x not in seen:
        seen.add(x); path.append(x); x=T(x)
    n=len(path)
    for m in (6,8,10,12,14,16):
        ix=[i for i,v in enumerate(path) if v<=2**m]
        for r0 in (1,3,8):
            lowo=set(); survivors=set(); tail=0
            for i in ix:
                if i+m>=n: tail+=1; continue
                g=1; bits=0; chosen=None
                for k in range(1,m+1):
                    b=path[i+k-1]%2; bits|=b<<(k-1);g*=3**b
                    if chosen is None and g*2**rr(m,k,r0)<2**k: chosen=k
                if chosen is None:
                    assert bits not in survivors; survivors.add(bits)
                else:
                    t=i+chosen
                    assert path[t]<=2**(m-rr(m,chosen,r0))
                    assert (chosen,t) not in lowo
                    lowo.add((chosen,t)); movinglow+=1
            assert len(ix)==tail+len(lowo)+len(survivors)
            assert tail<=m and len(survivors)<=moving_count(m,r0)
            assert len(lowo)<=sum(sum(v<=2**(m-r) for v in path)*mult for r,mult in Counter(rr(m,k,r0) for k in range(1,m+1)).items())
            assert len(ix)<=move[m]
            movepath+=1
print(f"{movewords:,} moving-boundary brute-force words; {movecounts:,} moving-boundary envelope counts")
print(f"{movepath:,} moving packing inequalities; {movinglow:,} injective fixed-lag low records")
print(f"Moving-boundary finite combined improvements: {sum(move[m]<new[m] for m in range(1,ML+1))} through {ML}")
for m in (64,128,256):
    print(f"m={m}: log2(terminal)={log2(old[m]):.6f}, log2(moving-combined)={log2(move[m]):.6f}, log2(moving-only)={log2(movepure[m]):.6f}")
print("All two-sided moving-boundary controls passed.")
