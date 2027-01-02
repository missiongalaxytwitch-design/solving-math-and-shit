#!/usr/bin/env python3
"""Split the tightened backward (1,1) job into exact next-rise jobs.
Reads one extended sieve job on stdin, even descent following e is 1.
Output jobs start at boundary 2 (pass second CLI argument 2 to C++ checker).
"""
import sys,argparse
from fractions import Fraction as Q
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("e",type=int,choices=range(9,13))
args=ap.parse_args()
e=args.e
l=sys.stdin.read().splitlines()
F,G,qhi,H,jobs,m=map(int,l[0].split())
assert jobs==1
o,d,b,x,A,y,S,T,r,R=map(int,l[1].split())
assert (o,d,b)==(0,1,1) and r==y and R==S and y+S*T<2*F
fs=list(map(int,l[2].split()));dl=list(map(int,l[3].split()))
# Check the preceding three-minimum threshold cut and the next-length proof.
assert Q(5,4)+Q(2,3)**13 < Q(F*dl[3],G)
assert Q(3,2)**8*(y+S*T+1)/2 < 2**fs[2]
D=2**e;P=3**e;M=2*D
t=(((D+M)//2*pow(P,-1,M)-(y+1)//2)*pow(S//2,-1,M))%M
# Independent exhaustive test of the one residue in the entire lifting modulus.
def direct_block(n):
    odd=even=0
    while n%2:n=(3*n+1)//2;odd+=1
    while not n%2:n//=2;even+=1
    return odd,even,n
valid=[j for j in range(M) if direct_block(y+S*j)[:2]==(e,1)]
assert valid==[t]
if t>T:
 print(F,G,qhi,H,0,m);sys.exit()
x+=A*t;y+=S*t;T=(T-t)//M
A*=M;R=S*M
z=(P*(y+1)-D)//M;S*=P
assert z%2 and ((y+1)&-(y+1))==D
# Require exact second destination floor, and correct order vs root.
def cd(a,b):return -(-a//b)
t=max(0,cd(2**fs[2]-z,S))
if S>R:t=max(t,cd(y-z,S-R))
elif z<y:
 print(F,G,qhi,H,0,m);sys.exit()
if S<R:T=min(T,(z-y)//(R-S))
if t>T:
 print(F,G,qhi,H,0,m);sys.exit()
x+=A*t;y+=R*t;z+=S*t;T-=t
# beta2 mass bracket and lookahead boundary 3 (as in C++ checker).
B=z*A-x*S
lo=max(0,cd(cd(B*G,S*qhi)-x,A))
hi=T
if dl[2]>0:hi=min(hi,((B*G)//(S*dl[2])-x)//A)
if dl[3]>0:hi=min(hi,(((B+A)*G)//(S*dl[3])-x)//A)
if lo>hi:
 print(F,G,qhi,H,0,m);sys.exit()
x+=A*lo;y+=R*lo;z+=S*lo;T=hi-lo
for j in (0,T//2,T):
    xx=x+A*j;yy=y+R*j;zz=z+S*j
    assert direct_block(xx)==(1,1,yy)
    assert direct_block(yy)==(e,1,zz)
    beta=Q(zz*2**(e+3),3**(e+1))-xx
    assert Q(dl[2],G)<=beta/xx<=Q(qhi,G)
    assert beta/xx+Q(2**(e+3),3**(e+1)*xx)>=Q(dl[3],G)
print(F,G,qhi,H,1,m)
print(o,e,1,x,A,z,S,T,y,R)
print(l[2]);print(l[3]);print(l[4])
print("second odd length",e,"starts",T+1,"root cap",float(Q(y+R*T,F)),file=sys.stderr)
