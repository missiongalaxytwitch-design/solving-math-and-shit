"""Exact finite controls for positive-center gain bounds and odd transport."""
from collections import defaultdict
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

# Reuse only the finite threshold-word/cylinder enumeration from Note 174g.
spec=spec_from_file_location('overlap',Path(__file__).with_name('reverse-gain-overlap.py'))
ov=module_from_spec(spec);spec.loader.exec_module(ov)


def reverse_tables(P):
    # Independent backward gap recurrence, summed over full modular period.
    tabs=[([1],1)];terms=0
    for p in range(1,P+1):
        arr,d=tabs[-1];M=3**p;K=2*M//3;out=[0]*M
        weights=[9*4**(K-e) for e in range(1,K+1)]
        powers=[pow(2,e,M) for e in range(1,K+1)]
        for r in range(M):
            for a,w in zip(powers,weights):
                u=a*r%M
                if u%3==1:out[r]+=w*arr[(u-1)//3];terms+=1
        nd=d*(4**K-1)
        assert sum(out)==M*nd
        assert all(sum(out[r::len(arr)])*d==3*arr[r]*nd for r in range(len(arr)))
        tabs.append((out,nd))
    print('backward modular gap terms:',terms)
    return tabs


def val(tabs,p,a):
    arr,d=tabs[p];return F(arr[a%len(arr)],d)


def A(s):
    u=3*s+1;e=(u&-u).bit_length()-1
    return u>>e,e


def weights(s):return F((3*s)**2,(3*s+1)**2)


def forward_checks(tabs,B=2047):
    P=len(tabs)-1;states=[(s,s,0) for s in range(1,B+1,2)];records=0;queries=0
    eps=F(1,2*B);trace=[];boundchecks=0
    for p in range(P+1):
        cells=defaultdict(F);allcells=defaultdict(F);nxt=[]
        for s,a,h in states:
            g2=F(3**(2*p),1<<(2*h));cells[a]+=g2
            assert g2/a**2<=F(1,s*s)
            if p==0:allcells[a]+=g2
            v,e=A(a);h2=h+e
            gn2=F(3**(2*p+2),1<<(2*h2))
            assert gn2/v**2==(g2/a**2)*weights(a)
            assert a*(1-weights(a))>=F(7,16)
            nxt.append((s,v,h2));records+=1
        if p:
            # All even sites between the last odd departure and the next odd,
            # recomputed from the original starting value, independently of the target table.
            for s,a,h in states:
                x=s;t=0;last=0
                for i in range(p):x,last=A(x);t+=last
                assert (x,t)==(a,h)
                g2=F(3**(2*p),1<<(2*h))
                for k in range(last):allcells[a<<k]+=g2*(1<<(2*k));records+=1
        assert allcells if p else True
        for a in sorted(set(range(1,258,2))|set(cells)):
            f=val(tabs,p,a);got=cells[a]
            assert 0<=f-got<=a*a*eps;queries+=1
        if p:
            for z in sorted(set(range(1,258))|set(allcells)):
                a=z//(z&-z);g=val(tabs,p,z);got=allcells[z]
                assert 0<=g-got<=z*z*eps
                assert g/z**2<=val(tabs,p,a)/a**2;boundchecks+=1
        mp=sum((v/a**2 for a,v in cells.items()),F(0));trace.append(mp)
        if p:
            assert trace[-2]-mp==lastloss
        lastloss=sum(((1-weights(a))*g/a**2 for a,g in cells.items()),F(0))
        print(f'p={p} forward source cutoff={B}: odd targets={len(cells)} trace lower={float(mp):.12g} tail<={float(eps):.8g}')
        states=nxt
    print('forward transport/endpoint records:',records,'odd cylinder comparisons:',queries,'all-center comparisons:',boundchecks)
    return trace,eps


def periodic_trace(tabs,forward,eps,K=384):
    Q=10**20;visits=0
    for p,(arr,d) in enumerate(tabs):
        M=len(arr);lo=0;num=0
        for r,v in enumerate(arr):
            if not v:continue
            a=r if r%2 else r+M
            for k in range(K):
                z=a+2*M*k;lo+=Q*v//(d*z*z);num+=1
        lower=F(lo,Q);upper=lower+F(num,Q)+F(1,4*M*(K-1))
        assert lower<=forward[p]+eps and forward[p]<=upper
        visits+=num
        print(f'p={p} periodic trace enclosure [{float(lower):.12g},{float(upper):.12g}]')
    print('periodic trace terms:',visits)


def center_checks(tabs):
    seen=0;earlycount=0;checks=0;retchecks=0;replays=0
    for D in map(F,('1','3/2','9/4','4','8','16','32')):
        rows,n=ov.threshold_rows(D,20);seen+=n
        for p in range(1,len(tabs)):
            assert 3**p< D*(1<<20) # all possible early crossings are in the enumeration
            late=[w for w in rows if w[1]>p]
            if not late:continue
            vals,den=ov.integrals(late,p,1)
            early=[w for w in rows if w[1]<=p];bad=[False]*(3**p)
            for t,j,r,C,S,b in early:
                for a in range(r,3**p,3**j):bad[a]=True
            # R=18 applies when z<=D; larger centers use their own relaxed budget.
            keep=[w for w in late if ov.good(w,D,18)]
            if keep:kept,den2=ov.integrals(keep,p,5)
            for z in range(1,129):
                a=z%(3**p)
                if bad[a]:earlycount+=1;continue
                f=val(tabs,p,z)
                assert F(vals[a][0],den)<=F(vals[a][1],den)<=f/D**2;checks+=1
                if z<=D and keep:
                    K=F(13*27,36)
                    for k in range(2,6):
                        from math import factorial
                        assert kept[a][k]<=factorial(k)*K**(k-1)*kept[a][1];retchecks+=1
            # Directly replay some cut prefixes at small positive centers, even beyond the old precision range.
            for t,j,r,C,S,b in late[:1200]:
                z=r%(3**p) or 3**p
                if bad[z%(3**p)]:continue
                x=z;k=0;Qnum=0
                for i in range(1,t+1):
                    odd=(b>>(t-i))&1
                    if odd:
                        assert x%3==2;x=(2*x-1)//3;k+=1
                    else:x*=2
                    Qnum*=2
                    if odd:Qnum+=3**k
                    assert x>0
                    if k==p:
                        assert F(Qnum,1<<i)<3*z
                        assert F(3**k,1<<i)<=D
                        replays+=1;break
    print('crossing recursion states:',seen,'early full cylinders:',earlycount,'late local inequalities:',checks,'retained moment controls:',retchecks,'positive cut replays:',replays)


def long_trace(B=4095,P=128):
    Q=10**30;states=[(s,0) for s in range(1,B+1,2)];steps=0;prev=None
    for p in range(P+1):
        lo=0;nxt=[];g=3**(2*p)
        for a,h in states:
            lo+=Q*g//((1<<(2*h))*a*a)
            v,e=A(a);nxt.append((v,h+e));steps+=1
        if prev is not None:assert lo<=prev+len(states)
        if p in (0,1,2,4,8,16,32,64,128):
            low=F(lo,Q);high=low+F(len(states),Q)+F(1,2*B)
            print(f'p={p} trace from bounded sources [{float(low):.12g},{float(high):.12g}]')
        prev=lo;states=nxt
    print('long finite-source trace updates:',steps)


def finite_event_checks(tabs,L=16):
    # E_p: a_p(z)<G(z), with G truncated to first L inverse letters.
    # Enumerate EVERY odd threshold up to the maximum attainable gain.
    totals=[F(0) for _ in tabs];first=[F(0) for _ in tabs];checks=0;words=0
    for a in range(1,int(F(3,2)**L)+1,2):
        rows,_=ov.threshold_rows(F(a),L);words+=len(rows)
        for p in range(len(tabs)):
            M=3**p;legal=[w for w in rows if w[2]%min(3**w[1],M)==a%min(3**w[1],M)]
            # An integer a itself cannot have gain >a, so no early word is possible.
            assert all(w[1]>p for w in legal)
            cells=defaultdict(set);union=F(0)
            for t,j,r,C,S,b in sorted(legal,key=lambda w:w[1]):
                if any(r%3**k in cells[k] for k in cells if k<=j):continue
                cells[j].add(r);union+=F(1,3**(j-p))
            assert union<=val(tabs,p,a)/a**2
            totals[p]+=union
            if a<2*M:first[p]+=union
            checks+=1
    for p in range(len(tabs)):
        M=3**p;assert 0<=totals[p]-first[p]<=F(1,2*M)
        print(f'p={p} finite gain event M*prob={float(first[p]):.10g}, all-lift trace={float(totals[p]):.10g}')
    print('finite-event comparisons:',checks,'crossing rows:',words)


def external_axiom_check():
    # Classical (not shortcut) parity count in the documented external axiom.
    n=(1<<101)-1;x=n;odd=even=0
    assert n>=1<<71 and n%4==3
    for k in range(1,201):
        if k%2:assert x==3**((k-1)//2)*(1<<(101-(k-1)//2))-1
        if x&1:x=3*x+1;odd+=1
        else:x//=2;even+=1
        assert (odd,even)==((k+1)//2,k//2)
        assert not (odd<=44 and even>=71)
    print('external structural axiom: all 200 prefixes fail at 2^101-1')


if __name__=='__main__':
    tabs=reverse_tables(5)
    f,eps=forward_checks(tabs)
    periodic_trace(tabs,f,eps)
    center_checks(tabs)
    finite_event_checks(tabs)
    long_trace()
    external_axiom_check()
