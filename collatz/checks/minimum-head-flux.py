"""Finite controls for relative head localization; no infinite density claim."""
from fractions import Fraction as F
from collections import Counter
from math import gcd

B=64; D=16

def T(x,c=1): return (3*x+c)//2 if x&1 else x//2

def is_head(w,c):
    x=w; q=w**B
    for t in range(1,B*w.bit_length()+1):
        x=T(x,c)
        if (x**B)<<t < q: return False
    return True

def transport(c,N):
    # Exclude small w for modified rules so z <= 2w holds.
    heads=[w for w in range(c,N+1,2) if w%2 and is_head(w,c)] if c%2 else []
    targets={T(w,c):w for w in heads}
    assert len(targets)==len(heads)
    assert all(z%3 and z<=2*w for z,w in targets.items())
    hits=0; pairs=0; spread=0; peak=0
    for start in range(1,N+1):
        x=start; best=None; dates=[]; positions=[]
        for t in range(D*start.bit_length()+1):
            score=(x**D)<<t
            if best is None or score<best:
                best=score
                if x in targets:
                    dates.append(t);positions.append(x);hits+=1
            if (1<<t)>start**D: break
            x=T(x,c)
        peak=max(peak,len(dates))
        if dates: spread=max(spread,dates[-1]-dates[0])
        assert len(dates)<=22
        for i in range(len(dates)):
            for j in range(i+1,len(dates)):
                k=dates[j]-dates[i];z1,z2=positions[i],positions[j]
                w=targets[z1]
                assert z1**D>z2**D*(1<<k)
                assert w**B<=z2**B*(1<<(k+1))
                assert 3*k<65
                pairs+=1
    print(f'+{c}: heads={len(heads)} strict visits={hits} overlap pairs={pairs} max multiplicity={peak} max spread={spread}')
    return heads,hits,pairs

def coeff_ok(t,j): return 1<<(63*t)>3**(64*j)

def reverse_coeff(z,L):
    """Exact coefficient numerator with denominator 2^(L+1)."""
    total=0; cells=0; todo=[(z,0,0)]
    while todo:
        x,t,j=todo.pop(); cells+=1
        total+=(3*(x%3==2)-1)*3**j*(1<<(L-t))
        if t==L: continue
        todo.append((2*x,t+1,j))
        if x%3==2 and coeff_ok(t+1,j+1):
            todo.append(((2*x-1)//3,t+1,j+1))
    return total,cells

def actual(w,L):
    total=F(0); coeff=0; cells=0; todo=[(w,0,0)]
    while todo:
        x,t,j=todo.pop(); cells+=1
        total+=F(3,2*x-1)*(x%3==2)-F(1,2*x)
        coeff+=(3*(x%3==2)-1)*3**j*(1<<(L-t))
        if t==L: continue
        for y,nj in [(2*x,j)]+([((2*x-1)//3,j+1)] if x%3==2 else []):
            assert y>0
            passes=y**B>w**B*(1<<(t+1))
            assert passes==coeff_ok(t+1,nj)
            if passes: todo.append((y,t+1,nj))
    return total,coeff,cells

def residues(L):
    maxj=max(j for j in range(L+1) if coeff_ok(L,j));mod=3**(maxj+1)
    vals=[]; vertices=0
    for z in range(mod):
        p,n=reverse_coeff(z,L);vals.append(p);vertices+=n
        if not z%3: assert p==-(2**(L+1)-1)
    den=1<<(L+1)
    assert sum(vals)==0  # zero Haar mean over one entire period
    hist=Counter((p>0)-(p<0) for p in vals)
    checks=0
    # Lift representatives to actual large integers, and independently
    # use the actual-height condition rather than the coefficient barrier.
    for z in sorted({0,1,2,mod-1,*range(0,mod,max(1,mod//127))}):
        w=z+mod*(1<<80)
        a,p,n=actual(w,L)
        assert p==vals[z]
        assert abs(w*a-F(p,den))<=F(den*(den+4),w)
        checks+=n
    print(f'L={L} modulus={mod} signs={dict(sorted(hist.items()))} min={F(min(vals),den)} max={F(max(vals),den)} residue vertices={vertices} lifted vertices={checks}')
    return vertices,checks

if __name__=='__main__':
    for c in (1,5,7): transport(c,16384)
    for L in (4,8,12): residues(L)
