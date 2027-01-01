"""Logarithmic octave profiles and rotation checks for the visit-5 control.

All orbit labels and partition endpoints are computed with integers.
The logarithmic integrals and Fourier coefficients use double precision.
"""
from math import log2, tau, cos, sin
import argparse

def T(n):
    return (3*n+1)//2 if n & 1 else n//2

def labels(limit):
    known={1:0, 5:1}
    for x in range(1,limit):
        z=x
        path=[]
        while z not in known:
            path.append(z)
            z=T(z)
            if len(path)>10_000:
                raise RuntimeError("control did not classify within cap")
        value=known[z]
        for z in path:
            known[z]=value
    return [0]+[known[n] for n in range(1, limit)]


def profile(f,N):
    edges=[log2(n/N) for n in range(N,2*N+1)]
    alpha=sum(f[n]*(edges[n-N+1]-edges[n-N]) for n in range(N,2*N))
    prefix=0.0
    lo=hi=0.0
    for n in range(N,2*N):
        prefix+=(f[n]-alpha)*(edges[n-N+1]-edges[n-N])
        lo=min(lo,prefix)
        hi=max(hi,prefix)
    assert abs(prefix)<1e-10
    return edges,alpha,hi-lo


def rotation_difference(f,N,g):
    # Integrate |F(x)-F(x+g*log2(3))| over x in [0,1).
    # Set w=3**g*N*2**x. Both floors are constant between
    # consecutive integer grid boundaries in w.
    A=3**g
    j=A.bit_length()-1
    split=(1<<(j+1))*N
    changed=mass=0.0
    for start,stop,k in [(A*N,split,j),(split,2*A*N,j+1)]:
        w=start
        while w<stop:
            a,b=w//A,w//(1<<k)
            assert N<=a<2*N and N<=b<2*N
            end=min(stop,(a+1)*A,(b+1)*(1<<k))
            width=log2(end/w)
            mass+=width
            if f[a]!=f[b]:
                changed+=width
            w=end
    assert abs(mass-1)<1e-9
    return changed


def spectral_check(f,N,edges,alpha,delta,B=8):
    # Exact antiderivative of exp(-2*pi*i*k*x) on each cell,
    # with ordinary floating-point evaluation.
    total=weighted=0.0
    for k in range(1,B+1):
        re=im=0.0
        for n in range(N,2*N):
            if f[n]:
                a,b=tau*k*edges[n-N],tau*k*edges[n-N+1]
                re+=(sin(b)-sin(a))/(tau*k)
                im+=(cos(b)-cos(a))/(tau*k)
        energy=2*(re*re+im*im)
        total+=energy
        weighted+=energy*(2-2*cos(tau*k*log2(3)))
    assert total<=alpha*(1-alpha)+1e-9
    assert weighted<=delta+1e-9
    return total,weighted


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--max-m',type=int,default=16)
    args=p.parse_args()
    f=labels(1<<(args.max_m+1))
    # q=12, p=19 is a reduced approximation to log2(3).
    q,p=12,19
    assert abs(q*log2(3)-p)<1/q
    print("m alpha arc_discrepancy delta1 low_mode_energy weighted_energy")
    for m in range(8,args.max_m+1,2):
        N=1<<m
        edges,alpha,disc=profile(f,N)
        ds=[rotation_difference(f,N,g) for g in range(q)]
        low,en=spectral_check(f,N,edges,alpha,ds[1])
        assert disc<=sum(ds)/q+3/q+1e-9
        assert all(ds[g]<=g*ds[1]+1e-9 for g in range(q))
        print(m,*(f"{v:.8f}" for v in [alpha,disc,ds[1],low,en]),flush=True)

if __name__=='__main__':
    main()
