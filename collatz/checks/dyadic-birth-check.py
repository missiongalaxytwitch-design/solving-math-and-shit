#!/usr/bin/env python3
"""Exact finite tests for dyadic boundary births; no assumptions about real labels."""
from fractions import Fraction as F
from random import Random

def levels(values,m):
    out=[]
    for i in range(m+1):
        a=1<<i
        v=[values[n] for n in range(a,2*a+1)]
        edge=sum(x!=y for x,y in zip(v,v[1:]))
        ep=em=0
        if i<m:
            ep=sum(values[2*n]==values[2*n+2]==0 and values[2*n+1]==1 for n in range(a,2*a))
            em=sum(values[2*n]==values[2*n+2]==1 and values[2*n+1]==0 for n in range(a,2*a))
        out.append((v,edge,ep,em))
    return out

def verify(v,m):
    rows=levels(v,m);cells=0
    for i in range(m):
        _,V,P,M=rows[i]
        assert rows[i+1][1]==V+2*(P+M)
    for a in range(m):
        for b in range(a+1,m+1):
            va,V,_,_=rows[a];vb=rows[b][0]; z=1<<(b-a)
            gp=sum(va[j//z]==0 and vb[j]==1 for j in range(1<<b))
            gm=sum(va[j//z]==1 and vb[j]==0 for j in range(1<<b))
            bp=sum(F(rows[i][2],1<<i) for i in range(a,b))
            bm=sum(F(rows[i][3],1<<i) for i in range(a,b))
            assert F(gp,1<<b)<=F(V,1<<a)+bp
            assert F(gm,1<<b)<=F(V,1<<a)+bm
            # More precise pointwise containment: gain in a nonmixed initial
            # cell must be covered by a directed birth cell at some intermediate level.
            for j in range(1<<b):
                k=j//z
                if va[k]==va[k+1] and vb[j]!=va[k]:
                    hit=False
                    for i in range(a,b):
                        n=(1<<i)+(j>>(b-i))
                        if v[2*n]==v[2*n+2]==va[k] and v[2*n+1]!=va[k]:
                            hit=True;break
                    assert hit
                cells+=1
    return cells

def examples():
    count=checks=0
    # Exhaust all assignments to odd sites through level 3 (octave [8,16]).
    for bits in range(1<<8):
        v={}
        for n in range(1,17):
            v[n]=v[n//2] if n%2==0 else (bits>>(n//2))&1
        checks+=verify(v,3);count+=1
    rng=Random(17613)
    for _ in range(30):
        m=10;v={}
        for n in range(1,(2<<m)+1):
            v[n]=v[n//2] if n%2==0 else rng.randrange(2)
        checks+=verify(v,m);count+=1
    print("dyadic-copy label assignments",count,"pointwise sign containment checks",checks)

def denominator():
    # nearest integer l to k log_2(3) by exact comparisons of squared powers
    for k in range(1,400):
        p=3**k; l=p.bit_length()-1
        if p*p>2*(1<<(2*l)):l+=1
        q=1<<l
        assert p!=q
        assert max(p,q)<2*min(p,q)
        # ratio separation >= 1/(2*3^k), using only integer arithmetic
        assert F(abs(p-q),q)>=F(1,2*p)
    print("exact irrational-rotation rational separation checks",399)

if __name__=='__main__':
    examples();denominator()
    print("all finite checks passed")
