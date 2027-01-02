#!/usr/bin/env python3
"""Necessary finite shadow records for safe inverse words (1,2, no 22).
Rows: m,J,ell,E,delta,c,g; g = 2^(delta+E)-3^ell.
No claim of matched-word realizability for a cone record.
"""
import sys

def generate(P):
    rows=[];prefixes=0;maxclock=0
    for J in range(1,P+5,2):
        # J < m + 5, m <= P: J <= P+4
        x=J;l=E=0;seen=set()
        while True:
            if x==1 and 2**E-3**l>=P and 2**(E+2)-3**(l+1)>=P:
                # From 1, odd step increases ell; for the partial one-step
                # endpoint also need to stop safely.
                if 2**(E+1)-3**(l+1)>=P:break
            if x not in (1,2):
                assert x not in seen and E<100000;seen.add(x)
            odd=x%2;l+=odd;E+=1
            x=(3*x+1)//2 if odd else x//2
            prefixes+=1;maxclock=max(maxclock,E)
            if l==0:continue
            d=0;A=1
            while A*2**E<3**l+P:
                g=A*2**E-3**l
                if d==0:
                    cand=(x,)
                elif d==1:
                    cand=((x-1)//2,) if x%2 else ()
                else:
                    # c=x-Am, 1<=c<=5(A-1), c odd
                    lo=max(0,(x-5*(A-1)+A-1)//A,J-4)
                    hi=min(P,(x-1)//A)
                    cand=range(lo,hi+1) if x%2 else ()
                for m in cand:
                    c=x-A*m
                    if not 0<=m<=P or not J<m+5:continue
                    if d==0 and c!=0:continue
                    if d>0 and not(1<=c<=5*(A-1) and c%2):continue
                    if d==1 and c!=1:continue
                    if g>=0 and g>=m-J:continue
                    assert J*3**l<2**E*x
                    rows.append((m,J,l,E,d,c,g))
                d+=1;A*=2
    return sorted(set(rows)),prefixes,maxclock

if __name__=='__main__':
    P=int(sys.argv[1]) if len(sys.argv)>1 else 8191
    rows,n,mc=generate(P)
    for row in rows:print(*row)
    ms={r[0] for r in rows}
    print('P',P,'rows',len(rows),'cone-protected',P+1-len(ms),
          'units',sum(m%3!=0 and m not in ms for m in range(P+1)),
          'prefix-visits',n,'max-clock',mc,
          'max-delta',max((r[4] for r in rows),default=0),
          'positive-g',sum(r[6]>0 for r in rows),file=sys.stderr)
