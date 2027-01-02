"""Exact checks of local tilted gain law and first-crossing multiplicity bounds."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import factorial, comb


def tilted_tables(P):
    # Common denominator for the law of the first p ternary digits under
    # iid gaps with probability 3/4^e. Sum by the period of 2 mod 3^p.
    tabs=[([1],1)];states=0
    for p in range(1,P+1):
        prev,den=tabs[-1];mod=3**p;K=2*3**(p-1)
        out=[0]*mod;inv=1
        for e in range(1,K+1):
            inv=inv*pow(2,-1,mod)%mod
            weight=3*4**(K-e)
            for r,n in enumerate(prev):
                out[inv*(1+3*r)%mod]+=weight*n;states+=1
        nd=den*(4**K-1)
        assert sum(out)==nd
        assert all(sum(out[r::len(prev)])*den==prev[r]*nd for r in range(len(prev)))
        for a in range(mod):
            # squared-gain first-step recurrence in Note 130
            lhs=4*out[a]-out[(2*a)%mod]
            if a%3==2:
                assert lhs*den==3*nd*prev[((2*a-1)//3)%len(prev)]
            else: assert lhs==0
        tabs.append((out,nd))
    print('tilted digit convolution terms:',states, 'depth:',P)
    return tabs


def covers(tabs):
    pcount=0
    for p in range(1,len(tabs)):
        M=(3*p+1)//2;mod=3**p;classes=set()
        def words(i,last,C):
            nonlocal pcount
            if i==p:
                classes.add(C*pow(1<<last,-1,mod)%mod);pcount+=1;return
            for e in range(1,M-last-(p-i-1)+1):
                words(i+1,last+e,(C<<e)+3**i)
        words(0,0,0)
        assert len(classes)<=comb(M,p)
        numer,den=tabs[p];prob=F(sum(numer[c] for c in classes),den)
        gapmass=sum((F(comb(t-1,p-1)*3**p,4**t) for t in range(p,M+1)),F(0))
        assert prob>=gapmass
        print(f'cover p={p} M={M} classes={len(classes)} bound={comb(M,p)} mass={float(prob):.8f}')
    return pcount


def threshold_rows(D,L):
    # state: t, j, inverse numerator, cumulative odd gain numerator over 2^t, word bits
    rows=[];seen=0;P3=[3**i for i in range(L+1)]
    def visit(t,j,C,S,bits):
        nonlocal seen
        seen+=1
        if P3[j]*D.denominator>D.numerator*(1<<t):
            r=C*pow(1<<t,-1,P3[j])%P3[j]
            rows.append((t,j,r,C,S,bits));return
        if t==L or P3[j+L-t]*D.denominator<=D.numerator*(1<<L):return
        visit(t+1,j,2*C,2*S,bits<<1)
        visit(t+1,j+1,2*C+P3[j],2*S+P3[j+1],(bits<<1)|1)
    visit(0,0,0,0,0)
    return rows,seen


def good(row,D,R):
    t,j,a,C,S,bits=row
    return S*D.denominator<=R*D.numerator*(1<<t)


def integrals(rows,p,rmax=5):
    J=max((j for t,j,a,C,S,bits in rows),default=p)
    assert J>=p
    counts=defaultdict(Counter)
    for t,j,a,C,S,bits in rows:counts[j][a]+=1
    # row 0: union; rows 1..rmax: raw moments, integer numerator over 3^(J-p)
    ans=[[0]*(rmax+1) for _ in range(3**p)]
    for j in sorted(counts):
        assert j>=p
        scale=3**(J-j)
        for a,n in counts[j].items():
            anc=sum(counts[k].get(a%3**k,0) for k in range(p,j) if k in counts)
            cell=ans[a%3**p]
            if not anc:cell[0]+=scale
            for r in range(1,rmax+1):cell[r]+=((anc+n)**r-anc**r)*scale
    return ans,3**(J-p)


def prefix_checks(rows,D,R):
    chosen=[w for w in rows if good(w,D,R)]
    groups=defaultdict(set);terminals={}
    for t,j,a,C,S,bits in chosen:
        terminals[(j,a)]=F(D*(1<<t),3**j)
        n=0;B=0;W=0;word=0
        for i in range(1,t+1):
            odd=(bits>>(t-i))&1;word=word*2+odd
            if odd:
                B=2*B+3**n;n+=1;W=2*W+3**n
                residue=B*pow(1<<i,-1,3**n)%3**n
                assert a%3**n==residue
                groups[n,residue,i].add((B,word,W))
            else:B*=2;W*=2
    by_class=defaultdict(list);checks=0;peak=0
    for (j,a,t),prefixes in groups.items():
        L=F(D*(1<<t),3**j)
        assert L>=F(2,3)
        assert len(prefixes)<=F(R+9,6)*L
        root=a+3**j*(1<<40);numbers=set()
        for C,bits,S in prefixes:
            x=((root<<t)-C)//3**j
            assert x%2 and x*3**j==(root<<t)-C
            assert S*D.denominator<=R*D.numerator*(1<<t)
            assert F(1<<t,3**j)*root-R*L/3<=x<=F(1<<t,3**j)*root
            numbers.add(x);checks+=1
        assert len(numbers)==len(prefixes)
        by_class[j,a].append((L,len(prefixes)))
        peak=max(peak,len(prefixes))
    for key,lam in terminals.items():
        assert F(2,3)<=lam<1
        upper=sum((n if L<1 else n/L**2 for L,n in by_class[key][0:]),F(0))
        assert upper<=F(13*(R+9),36)
    print(f'prefix checks D={D} R={R}: {checks} distinct prefix/group records, {len(terminals)} terminal classes, peak multiplicity={peak}')
    return checks


def local_checks(tabs):
    total_words=0;total_states=0;moment_checks=0
    for D in map(F,('1','3/2','9/4','27/8','4','8')):
        rows,states=threshold_rows(D,22);total_words+=len(rows);total_states+=states
        P=max(p for p in range(len(tabs)) if F(3,2)**p<=D)
        J=max((j for t,j,a,C,S,bits in rows),default=0)
        p=min(P,J-1)
        vals,den=integrals(rows,p,1);n,nd=tabs[p]
        ratios=[]
        for a,row in enumerate(vals):
            Fp=F(n[a]*3**p,nd)
            assert F(row[0],den)<=F(row[1],den)<=Fp/D**2
            if Fp:ratios.append(F(row[0],den)*D**2/Fp)
        print(f'D={D} p={p}: crossing words={len(rows)}, states={states}, finite local union ratios [{float(min(ratios)):.6f},{float(max(ratios)):.6f}]')
        for R in (2,5,18):
            selected=[r for r in rows if good(r,D,R)]
            if not selected:continue
            K=F(13*(R+9),36)
            vals,den=integrals(selected,p,5)
            for row in vals:
                assert row[1]**2<=row[0]*row[2]
                for r in range(2,6):
                    assert row[r]<=factorial(r)*K**(r-1)*row[1]
                    moment_checks+=1
        if D in (F(9,4),F(4)):
            prefix_checks(rows,D,5)
    print('total words, recursion states, conditional moment inequalities:',total_words,total_states,moment_checks)


def stopped_moments(D,N,R=4):
    # Moment accumulators of sum of prehit normalized gains on P2 word space.
    alive={0:[F(1)]+[F(0)]*R};done=[F(0)]*(R+1);cells=0
    for t in range(N):
        nxt=defaultdict(lambda:[F(0)]*(R+1))
        for j,m in alive.items():
            cells+=1;x=F(3**j,D*(1<<t))
            assert x<=1
            a=[sum((comb(r,i)*m[i]*x**(r-i) for i in range(r+1)),F(0)) for r in range(R+1)]
            for nj,p in ((j,F(1,4)),(j+1,F(3,4))):
                target=done if 3**nj>D*(1<<(t+1)) else nxt[nj]
                for r in range(R+1):target[r]+=p*a[r]
        alive=nxt
    totals=[done[r]+sum((m[r] for m in alive.values()),F(0)) for r in range(R+1)]
    assert totals[0]==1
    for r,v in enumerate(totals):assert v<=factorial(r)*6**r
    print(f'stopped moments D={D} steps={N} states={cells} E A={float(totals[1]):.6f} E A^4={float(totals[4]):.6f}')
    return cells


if __name__=='__main__':
    tabs=tilted_tables(6)
    print('typical cover words:',covers(tabs))
    local_checks(tabs)
    print('total stopped-potential states:',sum(stopped_moments(D,48+16*k) for k,D in enumerate((1,2,4,8))))
