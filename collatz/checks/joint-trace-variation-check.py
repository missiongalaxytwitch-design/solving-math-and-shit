#!/usr/bin/env python3
"""Exact finite vector transport and signed-shell estimator controls for 175w."""
from fractions import Fraction as Q

def U(x):
    z=3*x+1
    return z//(z&-z)
def T(x):
    return (3*x+1)//2 if x&1 else x//2
def c(x):
    return Q(3*x,3*x+1)
def first_record(x):
    d={};seen=set();w=Q(1);k=0
    while x not in seen:
        seen.add(x);d[k,x]=w/x;w*=c(x);x=U(x);k+=1
    return d
def loss_record(x,K):
    d={};w=Q(1)
    for k in range(K):
        d[k,x]=w/(3*x+1);w*=c(x);x=U(x)
    return d
def normdiff(a,b):
    return sum(abs(a.get(z,0)-b.get(z,0)) for z in a.keys()|b.keys())
def controls():
    nfirst=nloss=0
    for x in range(1,2048,2):
        a=first_record(x);y=x;w=Q(1);prefix=Q(0)
        for r in range(1,9):
            prefix+=Q(1,y);w*=c(y);y=U(y)
            b=first_record(y);shift={(k+r,N):v for (k,N),v in b.items()}
            # Check a signed vector difference against prefix and product errors.
            assert normdiff(a,shift)<=2*prefix+(1-w)*sum(b.values())
            nfirst+=1
            g=loss_record(x,24);h=loss_record(y,24-r)
            shift={(k+r,N):v for (k,N),v in h.items()}
            assert normdiff(g,shift)<=2*(1-w)
            nloss+=1
    print('first-visit prefix-vector norm controls',nfirst,'loss prefix-vector controls',nloss)
    corrections=0
    for x in range(1,4096,2):
        a=first_record(x);y=U(x);b=first_record(y)
        # a at positive depth equals c(x) times the shifted first record,
        # except that x itself may be a spurious new first visit in suffix.
        lhs={z:v for z,v in a.items() if z[0]>0}
        rhs={(k+1,N):c(x)*v for (k,N),v in b.items()}
        extra={z:v for z,v in rhs.items() if z[1]==x}
        assert len(extra)<=1
        for z in extra:del rhs[z]
        assert lhs==rhs
        corrections+=len(extra)
    print('first-visit odd-step corrections',2048,'actual periodic corrections',corrections)

def make_ratio(N):
    # All visited paths in this finite test either attain N or enter an
    # actually repeated orbit. A cached value is W_N(x)/x, zero on nonhits.
    cache={N:Q(1,N)}
    def get(x):
        path=[];seen=set();y=x
        while y not in cache and y not in seen:
            seen.add(y);path.append(y);y=T(y)
        v=cache.get(y,Q(0))
        for z in reversed(path):
            v*=Q(3,2) if z&1 else Q(1,2);cache[z]=v
        return cache[x]
    return get

def shell_estimates():
    targets=(1,5,7,17,27,97);fs=[make_ratio(N) for N in targets];G=1<<60
    lo=[G//(N*(3*N+1)) for N in targets]
    hi=[-(-G//(N*(3*N+1))) for N in targets]
    # Finite-shell stationary vector estimator. Rounding is outward on each
    # exact signed term. N=1 uses the whole recurrent loss after its first hit.
    # Other targets' nonperiodicity is checked by their actual hit of 1.
    for N in targets[1:]:assert fs[0](N)>0
    for x in range(1,1<<16):
        assert fs[0](x)>0
        s=2 if x%3==2 else -1
        for j,(N,f) in enumerate(zip(targets,fs)):
            v=Q(s,2)*f(x)/(1 if N==1 else 3*N+1)
            z=v*G
            lo[j]+=z.numerator//z.denominator
            hi[j]+=-(-z.numerator//z.denominator)
        if (x+1)&x==0 and x+1 in (1<<8,1<<12,1<<16):
            scale=10**12
            a=[Q(v,G)*scale for v in lo];b=[Q(v,G)*scale for v in hi]
            print('cutoff',x+1,'signed estimator intervals x1e12',
                  ' '.join(f'{v.numerator//v.denominator}:{-(-w.numerator//w.denominator)}' for v,w in zip(a,b)))
    print('target order:',*targets)
    # The published polynomial clock coefficient constant used in the crude envelope.
    assert Q(66,1000)*3950**3 < 4100000000
    assert 6*4100000000 < 30000000000
    print('polynomial Fourier-envelope arithmetic checked; finite estimates carry no small certified infinite-tail error')

if __name__=='__main__':
    controls();shell_estimates()
