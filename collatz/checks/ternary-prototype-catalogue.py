#!/usr/bin/env python3
"""All possible signed prototype keys on nonnegative integer ternary rays.
Positive trajectories explicitly checked to 1; negative distinct catalogue and
negative cycle floor are inputs from Note 175g. Negative cycle-only thresholds
are sufficient, not necessarily minimal over arbitrary off-cycle tails.
"""
import sys
from collections import defaultdict

H=22
CYCLES=((-1,),(-5,-7),(-17,-25,-37,-55,-41,-61,-91))
def T(x):return (3*x+1)//2 if x%2 else x//2
def oddstep(x):
    z=3*x+1;e=0
    while z%2==0:z//=2;e+=1
    return z,e
def gain(d,c,L):return (1<<(d+c))<3**L
def replay(J,L):
    x=J;c=0
    for _ in range(L):
        x,e=oddstep(x);c+=e
    return x,c

def put(p,key,value):
    if key not in p or value[0]<p[key][0]:p[key]=value

def keys(m,negative):
    direct=None
    p={}
    # d=0 has D=0, and m can be even: allow the final halving run
    # to be partial. Repeated 1->1 laps can only worsen gain.
    for J in range(1,m,2):
        x=J;c=L=0;seen=set()
        while x not in seen:
            seen.add(x)
            if x%2:L+=1
            x=T(x);c+=1
            if x==m and gain(0,c,L):
                v=(L,J,c)
                if direct is None or v[0]<direct[0]:direct=v
        assert x in (1,2)
    # d>=1: all prototypes Z are odd. Bound J<m+22/3 and
    # -256 < Z/2^d-m <= 22/3, with necessary strict gain.
    for J in range(1,m+8,2):
        x=J;c=L=0;seen=set()
        while x not in seen:
            seen.add(x);x,e=oddstep(x);c+=e;L+=1
            dmax=((3**L-1)>>c).bit_length()-1
            for d in range(1,dmax+1):
                if not (-(256<<d)<x-(m<<d) and 3*(x-(m<<d))<=22*(1<<d)):continue
                put(p,(d,x),(L,J,c,'P'))
        assert x==1
    # Negative, distinct product sites. The m=0 catalogue is a
    # superset for all m>=0; discard keys outside the sharper offset bound.
    for d,Z,L,J,c in negative:
        assert replay(-J,L)==(Z,c)
        if m*(1<<d)-Z<256*(1<<d):
            put(p,(d,Z),(L,-J,c,'N'))
    # Repeated negative product sites are on a known cycle by 175g's
    # local floor reduction, which persists for m>=0. Here D=Z-2^d*m.
    for cyc in CYCLES:
        for i,Z in enumerate(cyc):
            u=Z;a=0
            for d in range(1,100):
                a+=u%2!=0;u=T(u)
                if a>H:break
                if m*(1<<d)-Z>=256*(1<<d):continue
                phase=i;cc=0;L=0
                while not gain(d,cc,L):
                    phase=(phase-1)%len(cyc)
                    y,e=oddstep(cyc[phase]);assert y==cyc[(phase+1)%len(cyc)]
                    cc+=e;L+=1
                put(p,(d,Z),(L,cyc[phase],cc,'C'))
            else:raise AssertionError("phase cap")
    # Replay every witness and its strict gain.
    for (d,Z),(L,J,c,k) in p.items():
        assert replay(J,L)==(Z,c) and gain(d,c,L)
    return direct,p

if __name__=='__main__':
    neg=[tuple(map(int,s.split())) for s in open(sys.argv[1])]
    assert len(neg)==65
    ms=list(map(int,sys.argv[2:]))
    for m in ms:
        direct,p=keys(m,neg)
        if direct:
            L,J,c=direct
            print(m,0,m,L,J,c,'D')
            print(m,'direct',direct,file=sys.stderr)
        for (d,Z),(L,J,c,k) in sorted(p.items()):
            print(m,d,Z,L,J,c,k)
        print(m,'keys',len(p),'types',dict((k,sum(v[3]==k for v in p.values())) for k in 'PNC'),file=sys.stderr)
        if not p and not direct:print(m,-1,0,0,0,0,'F')
