# Counting a drop and a late climb together

1 January 2027 · Two separated parity observations · [Checks](../checks/two-observations.js) · [Log](../LOG.md)

[Note 127](127-first-wall.md) lost precision by charging either the original drop or the final climb. We can charge both. When the climb is short we keep an initial string of parities, **skip a middle portion of arbitrary length within the test**, and keep the climb from a suitably chosen low point. A separation argument shows why these two strings still distinguish starts after a few counts have been fixed. For a long climb we use the available observations at low points of its profile.

## 1. The improvement

Use $T(2v)=v,\ T(2v+1)=3v+2$ and let $M(x)$ be the highest site up to the first 1, or infinity on failure. Write
$$
 n_X=\min\{x:M(x)>X\},\qquad
 B(X)=\frac1{\ln(4/3)}\sum_{\substack{X/2<x\le X\\M(x)\le X}}\frac1x .
$$
All logs other than $\ln$ are binary. Set $\theta=\log 3$, $p_0=1/\theta$, $\kappa=1-H_2(p_0)=0.05004447\ldots$ with binary entropy $H_2$, and $\lambda=p_0\log(p_0/(1-p_0))=0.488077\ldots$.

**Claim.** For every fixed $0<q<\kappa$ and integral $X\ge2$,
$$
 \boxed{\displaystyle |1-B(X)|\ll_q n_X^{-0.091}+X^{-q}.}           \tag{1}
$$
In particular $q=0.05$ works, improving $0.0346$ in Note 127. If every start below $R$ finishes without exceeding $X$ and $X\ge R^{1.82}$ then $|1-B(X)|\ll R^{-0.091}$. This is an asymptotic statement with ineffective constants. Neither it nor the calculations below show that $n_X$ tends to infinity.

This proof uses [Note 126](126-climbs.md), including the finite-place Subspace Theorem and the parity pair estimate derived there from the method of Plasma. Section 3 below needs the Subspace Theorem only in dimension two. Section 4 uses the multi-window argument of that note. There is no claim of formal verification.

## 2. What remains after the stopped test

Write $m=\lfloor\log X\rfloor$. By Note 127 §§2,4 it suffices to count starts $X/2<x\le X$ passing the ceiling test for $m$ steps but failing the full test. In fact their weight is the short score minus $B$, and the short score differs from one by $O(X^{-\kappa}(1+m)^{-3/2})$.

Recall the reduction precisely. Let $t>m$ be the first exit or $\infty$ on failure without exit. Take $C_0,\epsilon$ from Note 126 (1). With a sufficiently small fixed rational $0<d<\epsilon/C_0$, minimize $2^{dj}T^j x$ through $t$, taking the first minimum at $i$. Put
$$
 z=T^i x,\qquad k=\lfloor\log z\rfloor,\qquad h=t-i .
$$
Every site through the stop is at least $n_X$. We have $T^{i-j}x>2^{dj}z$ for $1\le j\le i$ and $T^j z\ge2^{-dj}z$ through $h$. By the uniform strict-arrival estimate used in Note 127, each prescribed $z$ costs $O_d(1/z)$ in the normalized shell weight.

If $h\ge C_0 k$ or the suffix reaches $2^{k/4}z$, Note 126 and summation over $k$ give total cost $O_d(n_X^{-0.091})$. In all remaining cases,
$$
 t<\infty,\quad X<T^h z<2^{k/4}z,\quad z>X^{4/5},\quad
 h<C_0 k,\quad i\le m/d+1/d.                                       \tag{2}
$$
The last inequality follows by comparing the minimum with date zero. We have polynomially many possible dates and odd counts in $m$. We will always have slack in the exponent to pay for such factors.

Write $J_j(w)$ for the number of odd departures through $j$ steps from $w$. A length-$l$ parity word fixes a single residue modulo $2^l$. The number of words with $\theta J_l-l\ge D$ is at most
$$
                       2^{(1-\kappa)l-\lambda D}.                 \tag{3}
$$
Indeed each such word has probability at least $2^{-(1-\kappa)l+\lambda D}$ under independent bits of odd probability $p_0$. This also counts several strings by concatenation.

## 3. A short climb, with the middle omitted

Suppose $h<k$. Take $\eta>0$ with $(1-\kappa)(1+\eta)<1-q$, and put $N=m+\lceil\eta m\rceil$. If $t\le N$, the full word has $\theta J_t(x)-t\ge-O(1)$. To see this, sites before $i$ are at least $z$ and those after it are at least $2^{-dh}z$, exponentially large in $m$ for small $d$. The cumulative multiplicative correction from the added ones in $O_d(m)$ steps is $1+o(1)$. The path leaves above $X\ge x$. Thus (3) suffices since a word longer than $m$ identifies at most one shell start.

Now take $t>N$. Put $u=N-h$, so $0<u<i$. Retain only the first $u$ parities of $x$ and the first $h$ parities of $z$. Freeze $i,h,k$ and the odd count $J=J_i(x)$. The joint count obeys
$$
              \theta(J_u(x)+J_h(z))\ge u+h-O(1).                   \tag{4}
$$
Indeed $T^u x\ge z$ and $T^h z>X\ge x$. Multiply these two growth ratios and use the same correction bound. The omitted portion need not follow any particular parity pattern.

**Separation.** For large $m$ the two retained words distinguish starts in each frozen class. Put $L=3^J/2^i$. By the reverse-cell estimate [Note 125 (4)](125-barriers.md),
$$
             z-C_d\le Lx\le z,\qquad L\asymp 2^{k-m}.
$$
For two starts with matching observations put $a=x-x'$, $b=(z-z')/L$. Then
$$
 |a|\le2^m,\qquad |b-a|\ll_d1/L,\qquad
 2^u\mid a,\qquad 2^h\mid (z-z').
$$
Assume $a\ne0$. If $b=0$, then $|a|\ll_d 2^{m-k}<2^u$ for large $m$ because $h<k$ and $u=m+\lceil\eta m\rceil-h$. This is impossible.

For $b\ne0$ use forms $a,b-a$ at infinity and the two coordinate forms at 2 and 3. Their product of absolute values over the three places is
$$
 \ll_d 2^m L^{-1}\,2^{-u-i-h}3^J=2^{m-N}.
$$
Clear both denominators by multiplying by $3^J$. This leaves the product unchanged and produces integer coordinates of size at most $2^{O_d(m)}$. By the [finite-place Subspace Theorem as used in Note 126 §4](126-climbs.md), infinitely many exceptions with unbounded $m$ would give a fixed rational line $b=c a$ on a subsequence with $c\ne0$. Bounded integer heights also give a fixed line. But then
$$
                  v_2(a)\ge i+h-v_2(c)=t-v_2(c)>m
$$
eventually, again impossible. This proves separation.

The remaining count is at most $2^{(1-\kappa)N+O(1)}$ per class by (3)–(4). Summing the polynomially many classes and dividing by the shell scale costs $O_q(X^{-q})$.

## 4. A climb lasting at least one bit length

Fix $q<q'<\kappa$. We show that for all sufficiently small fixed $d$ and all sufficiently large $m$ depending on $d$, at most $2^{k-q'm}$ distinct targets $z$ in an octave obey (2) with $h\ge k$ and the suffix lower barrier. The strict-arrival cost and summation over $k$ then give $O_q(X^{-q})$ in (1).

Suppose otherwise. Take $d\to0$ along exceptions with $m\to\infty$. Freeze $h$, pass to a subsequence and take a common log multiplier profile from the starts $z$ as in [Note 126 §3](126-climbs.md). The scale is $k$. In detail, the scaled dates run to $h/k\to H\in[1,C_0]$. Freeze odd counts at a grid with mesh tending sufficiently slowly to zero, at cost $o(k)$ bits. Interpolate $(\theta J_j(z)-j)/k$ at time $j/k$. The Lipschitz functions converge along a subsequence to a common $F$. The suffix barrier gives exponentially large sites throughout, so the log multiplier differs from the log of the actual ratio by $o(1)$ before scaling. We have
$$
 F(0)=0,\quad F\ge0,\quad F(H)=A=\lim(m-k)/k\in[0,1/4],
$$
since the exit above $X$ overshoots by at most a factor two. The surviving family has log size divided by $k$ tending, after subselection, to
$$
                  \rho\ge1-q'(1+A)>1-\kappa(1+A).                 \tag{5}
$$

### The available windows

Put $g(s)=\min_{s\le v\le H}F(v)$. Use the windows of Note 126 §3 with auxiliary integer $r$, width $b=r^{-2}$ and tolerance $\xi=b^3$. Start at zero, then take the first time after each window with $F\le g+\xi$, allowing the endpoint. Truncate the last window if needed. The skipped gaps have constant $g$, so the total gain $g(\text{end})-g(\text{start})$ summed over windows is $A$. Let $W$ be a subsequential limit of the total ordinary width as $r\to\infty$. As in that note, take $k\to\infty$ first at fixed $r$. Rounding, freezing finitely many boundary counts and the accumulated tolerance then give vanishing normalized errors.

If $(6W-5A)/11>1$, the pair-counting proof of Note 126 §§5–7 applies. Indeed each full window increases the stopping statistic by at least $(6-5(\theta-1))b/11$. There is fixed slack to reach $1+r^{-1/2}$, finish a block of $22r$ windows and take the terminal residue. The proof from that stop onward uses only the available windows, their gains and the separation rule. It gives $\rho\le0.908924$, contradicting (5) since $\kappa(1+1/4)<0.091$. Thus
$$
                    W\le(11+5A)/6\le2+A/6.                        \tag{6}
$$

### What one consecutive group costs

For a consecutive group of ordinary width $w$, starting level $g_0$ and gain $D$, append an unrestricted residue of width $p$ at the next eligible point if needed. If the group runs to the end this point is $H$. We may use
$$
 \rho\le w+p-\kappa w-\lambda D\qquad\text{when }w+p\ge1+g_0       \tag{7}
$$
for limiting widths. At equality first enlarge the padding by an arbitrarily small fixed amount.

Here are the details. The ordinary symbols from Note 126 include a rounded correction determined by the residue after the counts have been frozen. Their combined parity surplus is at least $D$ on scale $k$, up to vanishing error, by eligibility at the start of each window and $F\ge g$ at its end. Thus (3) gives the right side, including free padding. The separation condition in Note 126 (4) reduces to $w+p+D>1+g_0+D$ with slack for the tolerances, since the intervening gaps carry no gain. The two-row consequence bounds the multiplicity by $2^{o(k)}$. This argument still works at $H$ since the extra residue uses only the site there.

If the total width at finite $r$ is below one, extend ordinary windows into their following gaps until the width is exactly one, possible since $H\ge1$. Each extension preserves its gain because $g$ is constant in the gap. Starts remain eligible, and the end value of $F$ is still at least the end value of $g$. The separation proof in Note 126 §4 allows these unequal widths. In particular the rounded correction is still determined by the longer parity word and the increments after the new end are controlled by its unchanged $g$. Use (7) on this whole list, giving $\rho\le1-\kappa-\lambda A$ in the limit. This contradicts (5). We can therefore restrict to lists of width at least one.

### The first and last groups

Take an initial group of limiting width one by rounding at whole windows, and let its limiting gain be $P$. If $P\ge A/8$, (7) gives $\rho\le1-\kappa-\lambda A/8\le1-\kappa(1+A)$ since $\lambda/8>\kappa$.

Otherwise $A>0$. Take the final group of limiting width $w=\min(W,1+A/6)$. By (6) it starts by ordinary width one, so its initial level is at most $P$ and its gain at least $7A/8$. Pad to total width $1+A/6$. This exceeds $1+P$ and $w\ge1$, so (7) gives
$$
 \rho\le 1+A/6-\kappa-7\lambda A/8\le1-\kappa(1+A)
$$
since $7\lambda/8-1/6>\kappa$. Both choices contradict (5). This finishes the long climb estimate and the proof of (1).

## 5. Checks and what the exponent leaves open

Run **node collatz/checks/two-observations.js**. The script bounds $\kappa$ and $\lambda$ with integer arithmetic and checks the three numerical margins in §4. It also walks every start in the upper halves of $X=2^m$ for $10\le m\le19$, following each path to 1, first exit or repetition. Among 11,207 late exits it samples the 1,330 with $h<k$ and $z>X^{4/5}$ using $d=1/64$. With one extra observed bit, 937 have an omitted middle, the longest of length 18. There were zero repeated keys consisting of the two residues and frozen dates and counts. The script freezes both observed odd counts as well, which are determined by the two residues. It includes $t=m+1$ with no gap. These are finite illustrations. The proof supplies no effective starting size or usable value of $d$ for (1).

The exponent $q$ can approach $\kappa$ from below. The argument still spends a positive fraction of extra bits in §3, and gives no endpoint estimate. More importantly, even eliminating the ceiling term would leave the contribution from $n_X$. If a first failed start exists, then it is $n_X$ for every sufficiently large $X$. To decide the conjecture we need a restriction on that persistent case, beyond bounds on how many candidates can arise.
