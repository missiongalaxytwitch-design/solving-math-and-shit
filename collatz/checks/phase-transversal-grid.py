#!/usr/bin/env python3
"""Floor-aware phase transversal packing; all comparisons exact.
An optional published convergence floor is the only external input.
"""
from fractions import Fraction as Q
from bisect import bisect_left,bisect_right
from math import comb
import sys
import importlib.util
from pathlib import Path

def tails(L):
    out=[]
    for m in range(L+1):
        a=[comb(m,j) for j in range(m+1)];s=[0]*(m+2)
        for j in range(m,-1,-1):s[j]=s[j+1]+a[j]
        out.append(s)
    return out

def bad(B,X,h,a,unit):
    q,r=divmod(X-B,1<<h)
    if not unit:return q*a+min(a,(r+1)//2)
    u=q-q//3;v=q+1-(q+1)//3
    return u*a+(v-u)*min(a,(r+1)//2)

def dyadic_cap(M,L):
    s=importlib.util.spec_from_file_location('packing',Path(__file__).with_name('phase-transversal-packing.py'))
    mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod)
    return mod.packing(L,1<<M,M+128)[0]

def floor_tail(h,X,B,p3):
    # Same necessary parity-prefix filter at an arbitrary height X.
    dp=[1]
    for t in range(1,h+1):
        nd=[0]*(t+1)
        if t==1:nd[1]=1
        else:
            for j,v in enumerate(dp):nd[j]+=v;nd[j+1]+=v
        for j in range(t+1):
            if X*p3[j]+((p3[j]-(1<<j))<<(t-j))>B<<t:break
            nd[j]=0
        dp=nd
    out=[0]*(h+2)
    for j in range(h,-1,-1):out[j]=out[j+1]+dp[j]
    return out

def grid(M,L,K,refine=True):
    B=1<<M;A=tails(L+1);P=[3**j for j in range(L+2)]
    # Bernoulli bound (1+1/(3B))^L <= 1/(1-L/(3B)); use small
    # rational C for the published floor and the exact geometric bound otherwise.
    C=Q(3*B,3*B-L);assert C>1
    if M==71 and L<=768:
        assert C<=1+Q(1,1<<61);C=1+Q(1,1<<61)
    pts=[B];unit=[0];allv=[0];trans=0
    dc=dyadic_cap(M,L) if refine else None
    # Precompute all candidate (h,j) choices once per octave.
    for m in range(M+1,L+1):
        choices=[]
        for h in range(max(2,m-K-4),m+2):
            jmax=bisect_left(P,((C.denominator<<h)+C.numerator-1)//C.numerator)-1
            for j in range(max(1,jmax-12),jmax+1):
                assert 1<=j<h and j<=L
                num=C.numerator*P[j];den=C.denominator<<h
                assert num<den
                choices.append((h,j,num,den,A[h-1][j]))
        for i in range((1<<(K-1))+1,(1<<K)+1):
            X=i<<(m-K);bu=(X-B+2)//3;ba=(X-B)//2;wu=wa=None
            if refine:bu=min(bu,dc[m]);ba=min(ba,dc[m])
            ft={h:floor_tail(h,X,B,P) for h in sorted(set(c[0] for c in choices))} if refine and m<=M+10 else {}
            for h,j,num,den,a in choices:
                if h in ft:a=ft[h][j+1]
                z=(num*X+den-1)//den;k=bisect_left(pts,z)
                if k==len(pts):continue
                u=unit[k]+bad(B,X,h,a,True);v=unit[k]+bad(B,X,h,a,False)
                trans+=1
                if u<bu:bu=u;wu=(k,h,j,num,den,a)
                if v<ba:ba=v;wa=(k,h,j,num,den,a)
            for w,val,uis in ((wu,bu,True),(wa,ba,False)):
                if w is not None:
                    k,h,j,num,den,a=w
                    assert num*X<=den*pts[k] and pts[k]<X
                    assert a==(ft[h][j+1] if h in ft else A[h-1][j])
                    assert val==unit[k]+bad(B,X,h,a,uis)
            pts.append(X);unit.append(bu);allv.append(ba)
    return pts,unit,allv,trans

def integrate(pts,vec,cut):
    idx=pts.index(1<<cut);L=pts[-1].bit_length()-1;r=Q(483,500)
    z=sum(Q(o,3)*(Q(1,a)-Q(1,b)) for a,b,o in zip(pts[idx:],pts[idx+1:],vec[idx+1:]))
    return z+Q(2,3)*r**(L+1)/(1-r)

def controls():
    def T(x):return (3*x+1)//2 if x%2 else x//2
    cases=0
    for h in range(2,11):
        A=tails(h);a=[0]*(1<<h)
        for x in range(1,1<<h,2):
            y=x;q=0
            for t in range(h-1):y=T(y);q+=y%2
            a[x]=q
        for j in range(1,h):
            assert sum(a[x]>=j for x in range(1,1<<h,2))==A[h-1][j]
            for B in (0,2,1<<h,2*(1<<h)+2):
                for length in (1,1<<h,(1<<h)+17,3*(1<<h)+8):
                    X=B+length;vals=[x for x in range(B+1,X+1,2) if a[x% (1<<h)]>=j]
                    assert len(vals)<=bad(B,X,h,A[h-1][j],False)
                    assert sum(x%3!=0 for x in vals)<=bad(B,X,h,A[h-1][j],True)
                    cases+=1
    print('mixed interval direct residue checks',cases)
    prefix_cases=0
    for h in range(2,9):
        P=[3**j for j in range(h+1)]
        for X in ((1<<h)-2,(1<<h)+14,3*(1<<h)//4):
            for B in (0,X//4,X//2):
                direct=[0]*(h+2)
                for x in range(1,1<<h,2):
                    y=x;j=0;ok=True
                    for t in range(1,h+1):
                        j+=y%2;y=T(y)
                        if Q(3**j*X,1<<t)+Q(3**j,1<<j)-1<=B:ok=False
                    if ok:
                        for k in range(j+1):direct[k]+=1
                assert direct==floor_tail(h,X,B,P)
                prefix_cases+=1
    print('arbitrary-height prefix-filter enumerations',prefix_cases)

def main():
    controls();M=71;L=int(sys.argv[1]) if len(sys.argv)>1 else 512;K=int(sys.argv[2]) if len(sys.argv)>2 else 5
    assert 71<L<=768 and 1<=K<=8
    p,u,v,n=grid(M,L,K);print('grid points',len(p),'checked transitions',n)
    for m in (71,72,80,128,256,512,768):
        if m>L:break
        i=p.index(1<<m);print('grid count',m,u[i],v[i]);
        for name,z in [('unit',u),('all',v)]:
            q=integrate(p,z,m);c=-(-q.numerator*10**12//q.denominator)
            print('mass ceiling 1e12',m,name,c)
if __name__=='__main__':main()
