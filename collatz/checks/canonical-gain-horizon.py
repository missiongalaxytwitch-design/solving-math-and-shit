"""Exact rational certificate for the near-diagonal gain veto."""
from fractions import Fraction as Q

def log_interval(u, n=120):
    # log((u+1)/(u-1)), geometric bound for the omitted atanh tail.
    lo = sum((Q(2, i*u**i) for i in range(1, 2*n, 2)), Q(0))
    return lo, lo + Q(2, (2*n+1)*u**(2*n+1))/(1-Q(1,u*u))

l2,h2=log_interval(3)
l3,h3=log_interval(2)
F=2**71
p,q=10439860591,6586818670
P,Qn=103768467013,65470613321
assert abs(p*Qn-P*q)==1
elo,ehi=p*l2-q*h3,p*h2-q*l3
Elo,Ehi=P*l2-Qn*h3,P*h2-Qn*l3
assert elo*ehi>0 and Elo*Ehi>0 and elo*Elo<0
delta=min(abs(elo),abs(ehi))
cap=F*delta*69/25
J=-(-cap.numerator//cap.denominator)-1
L=Qn-1
assert J==65971048648 and L==65470613320
assert Q(25*J,69)<F*delta<=Q(25*(J+1),69)
print(f"opposite log errors, determinant ±1: {p}/{q}, {P}/{Qn}")
print(f"certified gap lower bound {float(delta):.15g}; prefix J={J}, depth distance L={L}")
print(f"all-earlier-depth horizon={min(J,L)}")
