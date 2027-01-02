# 175s — Critical reciprocal moment for odd-clock phase transversals

**2027-01-02.** An arbitrary-height estimate, not a resolution of Collatz. Extends Note 175r's uniform phase-transversal bound by another factor of the logarithm. Main novelty here is the odd-clock finite-injectivity formulation, not the logarithmic saving for periodic points.

**Primary comparison.** C. M. Hong, [*How Many Least Periods Can Collatz Cycles Have?*, v1, 20 December 2026](https://hexagonmath.org/2612.04978v1), Theorem 2 and Lemma 3, already proves the logarithmic saving and critical gap moment for periodic points (also fixed rational denominators), using a symmetric logarithmic barrier on a Bernoulli shortcut-clock walk. Hong acknowledges earlier work by Weaver, including a stronger integer periodic-point bound. We adapt the barrier argument to geometric odd-clock gaps, where the negative increments are unbounded, and to arbitrary non-forward-closed collections with only finite injectivity. For component energies use Yakun Wang, [*Optimal Inverse Histories and Component Energies for the Collatz Map*, v1, 27 December 2026](https://hexagonmath.org/2612.09500v1), Lemma 2.2 and Propositions 2.3, 5.1–5.2. Both current v1 PDFs checked. Wang's [formal verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md) is a source reference, not a local kernel replay. Neither new argument below nor those source proofs were independently Lean-checked in this run; no Lean executable is available here.

## 1. Statement and exact small-image split

Use the odd map $U(x)=(3x+1)/2^{a(x)}$ with $a(x)=v_2(3x+1)$, and set

$$S_i(x)=\sum_{j<i}a(U^j x),\quad E_i(x)=\sum_{j<i}\log(1+1/(3U^jx)).$$

Let $\rho=\log_2 3$, $p=1/\rho$, and $\theta=H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ (approximately 0.949956). In particular $1/2<\theta<1$: $1/2<p<2/3$, where binary entropy exceeds $1/2$. Put

$$k_l=\lfloor pl\rfloor,\qquad K_m=\sum_{l=0}^{m-1} k_l.$$

For integer $m\ge0$, write $F_m$ for the maximum of $|A\cap[1,2^m]|$ over **all sets of positive odds on which $U^{K_m}$ is injective**. We may restrict to sets contained in this range. Put $F_m=0$ for $m<0$. Then there is an absolute constant $C$ such that

$$\boxed{F_m\le C\,2^{\theta m}(1+m)^{-3/2}.}\tag{1}$$

In particular (1) applies to every phase transversal (a set on which every $U^n$ is injective), and to strict depth-$n$ winners with $n\ge K_m$. Sets do not have to be orbits, forward closed, disjoint at asynchronous times, or restricted to a particular component. All constants are uniform over the sets and over depth $n\ge K_m$. In the non-asymptotic numerical results below we do not evaluate $C$.

Fix an integer $J\ge1$ to be chosen large, and for $m$ sufficiently large take $k=k_{m-J}\ge1$. For $0\le i\le k$ define

$$d_i=J+\lceil4\log_2(1+\min(i,k-i))\rceil.$$

Consider a set $A$ attaining $F_m$. Its images at time $i\le k$ are distinct; they remain injective for at least $K_m-i\ge K_{m-1}$ additional steps. Thus at most $F_{m-d_i}$ starts have $U^ix\le2^{m-d_i}$. If $m-d_i<0$ there are none. Likewise the subset with $S_k(x)\ge m$ has at most $F_{m-J}$ starts: the exact translated-height lemma in Note 175r gives $U^kx\le3^k\le2^{m-J}$ with enough residual injectivity to apply $F_{m-J}$.

For clarity, that lemma follows by comparing the shortcut map $T(x)=(3x+1)/2$ for odd $x$ and $x/2$ otherwise on all integers with the translate $x-2^m\le0$. The first $m$ shortcut parities agree; if $j$ are odd then the difference at time $m$ is $3^j$, and the translated orbit stays nonpositive. When $S_k\ge m$, $j\le k$. If $j=k$, finishing the last gap only halves. Otherwise complete the current gap and use $U(v)+1\le(3/2)(v+1)$ through the remaining $k-j$ steps; this gives $(3/2)^{k-j}(3^j+1)-1\le3^k$. This handles a crossing inside an odd gap, not just at its endpoint.

Next the total log energy across all starts at the same time $i$ is at most $(1+\log F_m)/3$, since their $U^i$ images are distinct positive integers and $\log(1+1/(3v))\le1/(3v)$. With $F_m\le2^m$, the sum of $E_k$ over all starts is at most $k(1+m)/3$ (an empty set needs no estimate). Consequently at most $k(m+1)/2$ starts have $E_k>\log 2$, using $\log2>2/3$. This costs only $O(m^2)$, even if the sets contain repeating paths at different times.

The remaining starts have $S_k<m$, $E_i\le E_k\le\log2$, and $U^i x>2^{m-d_i}$ at **every** $i$. By the exact identity

$$\log_2(U^ix/x)=\rho i-S_i+E_i/\log2,$$

they satisfy

$$W_i=\rho i-S_i\ge-d_i-1\ge-a-A_0\log(1+\min(i,k-i)),\qquad a=J+2,\quad A_0=4/\log 2.\tag{2}$$

All logarithms without subscript are natural. We count the short gap words meeting (2), without assuming the arithmetic paths themselves are random.

## 2. Ballot estimate for centered geometric gaps

Let $G_1,\ldots,G_k$ be independent with $\Pr(G_i=g)=p(1-p)^{g-1}$ for $g=1,2,\ldots$. Define the centered increments $X_i=\rho-G_i$ and the random walk $W_i=\sum_{j=1}^i X_j$, with $W_0=0$. This auxiliary law is only for counting residue words. We show for fixed $a,A_0\ge0$ and every integer $b\ge0$,

$$\Pr\left(W_i\ge-a-A_0\log(1+\min(i,k-i))\ (0\le i\le k),\quad W_k+a\in[b,b+1)\right)
\ll_{a,A_0,p}(1+b)(1+k)^{-3/2}.\tag{3}$$

The argument includes the unbounded-overshoot issue absent from the Bernoulli version.

### One-sided estimate

Consider the walk $V_j$ of increments $X_i$ or of increments $-X_i$. For $u\ge0$ put $f(j)=u+A_0\log(1+j)$, $\tau=\inf\{j\ge1: V_j<-f(j)\}$, $q_j=\Pr(\tau>j)$. On a crossing at time $j$, given a surviving prefix, the expected overshoot below $-f(j)$ conditional on crossing is bounded by a constant $C_0$ depending only on $p$. For increments $X_i$, the crossing condition is $G_j>\rho+V_{j-1}+f(j)\ge\rho$, as $f$ is nondecreasing. Conditional on this inequality the shifted geometric variable has mean $1/p$ by the memoryless property; the fractional threshold can only decrease the overshoot from that mean. For increments $-X_i=G_i-\rho$, the downward jump is bounded by $\rho-1$. Thus one can take $C_0=\rho$ for either sign.

By the centered martingale identity at bounded stopping time $\tau\wedge j$, and this conditional overshoot bound,

$$\begin{aligned}
\mathbb E[(V_j+f(j))\,\mathbf1_{\tau>j}]
&=\mathbb E[-V_\tau\mathbf1_{\tau\le j}]+f(j)q_j\\
&\le \mathbb E[f(\tau\wedge j)]+C_0\\
&=u+C_0+\sum_{i=1}^j(f(i)-f(i-1))q_{i-1}.
\end{aligned}\tag{4}$$

The first equality holds because $\mathbb E V_{\tau\wedge j}=0$; no infinite-time optional stopping or recurrence is used.

On survival $V_j+f(j)\ge V_j^+$, and both $V_j^+$ and the survival indicator are coordinatewise nondecreasing functions of the independent walk increments. Their covariance is nonnegative: in one coordinate this follows using an independent copy and multiplying differences of the two increasing functions; induction by conditioning gives the product version. Truncation permits unbounded $V_j^+$, which is integrable. Therefore the left side of (4) is at least $q_j\mathbb E V_j^+$. The increments have positive finite variance and finite fourth moment, so $\mathbb E V_j^2=j\sigma^2$ and $\mathbb E V_j^4=j\mu_4+3j(j-1)\sigma^4=O(j^2)$. Hölder gives

$$\mathbb E V_j^+=\tfrac12\mathbb E|V_j|
\ge\tfrac12 (\mathbb E V_j^2)^{3/2}/(\mathbb E V_j^4)^{1/2}\gg_p\sqrt j.$$

First apply (4) with $q_i\le1$, obtaining $q_j\ll_{A_0,p}(1+u+\log(1+j))/\sqrt{1+j}$ for $j\ge1$. Plug this back into the sum on its right; the increments of $f$ are at most $A_0/i$, and $\sum_{i\ge2}(1+\log i)/i^{3/2}<\infty$. The $i=1$ term is bounded separately. This establishes

$$q_j\ll_{A_0,p}(1+u)/\sqrt{1+j}\qquad(j\ge0).\tag{5}$$

The dependence is linear in $1+u$, as needed to sum over endpoint groups.

### Two ends and the middle

For $k\ge3$, split into lengths $r=\lfloor k/3\rfloor$, $k-2r$, $r$. In the group of (3), the first $r$ increments obey the forward one-sided condition of (5) with $u=a$. The reverse walk with negated increments in the last $r$ positions has partial sums $W_{k-t}-W_k\ge-(b+1)-A_0\log(1+t)$ for $t\le r$, so it obeys (5) with $u=b+1$. These two sets of increments are independent.

For any fixed first and last blocks, membership in the endpoint interval requires the middle-block sum to lie in a half-open interval of length one. The middle sum is a fixed real offset minus an integer, and the maximum atom of a sum of $h$ independent geometric variables is $O_p((1+h)^{-1/2})$. Indeed at integer $s\ge h$ its mass is

$$\binom{s-1}{h-1}p^h(1-p)^{s-h}
=p\,\Pr(\mathrm{Bin}(s-1,p)=h-1),$$

and the maximal binomial atom is $O_p((1+s-1)^{-1/2})$ by Stirling (the finitely many small sizes are harmless). Outside $s\ge h$ the mass is zero. Conditioning just on the two outer blocks and discarding other middle constraints now gives the product of the three bounds, proving (3). The cases $k<3$ fit by increasing the constant.

## 3. Change of measure, dyadic induction

A prescribed $k$-gap word of total length $s<m$ corresponds to exactly one odd residue class modulo $2^{s+1}$. For example the shortcut parity word of length $s+1$ specifies all the odd input times up to and including the next odd input at time $s$; the parity map is bijective on residue classes by induction on bit count (adding $2^t$ preserves the first $t$ bits and flips bit $t$). Hence among positive odd starts through $2^m$ the word occurs exactly $2^{m-s-1}$ times. There is no assertion that longer words have this multiplicity.

On the auxiliary iid geometric law, the likelihood for that word is $p^k(1-p)^{s-k}$. Its fair-gap weight $2^{-s}$ divided by that likelihood is

$$((1-p)/p)^k\,\beta^s,\qquad\beta=1/[2(1-p)]>1.$$

Substitute $s=\rho k-W_k$. The constant prefactor for converting tilted probabilities to counts is

$$2^{m-1}((1-p)/p)^k\beta^{\rho k}=O_J(2^{\theta m}).$$

To see this, at $k=pm$ its base-two logarithm is exactly $\theta m-1$; the actual $k$ differs by $O_J(1)$. Group the words meeting (2) by $W_k+a\in[b,b+1)$ with $b\ge0$. Their remaining weight $\beta^{-W_k}$ is at most $\beta^{a-b}$. By (3) the sum of weighted probabilities over groups is $O_{J,p}((1+k)^{-3/2})$, since $\sum_{b\ge0}(1+b)\beta^{-b}<\infty$. For large $m$, $k\asymp m$, and we may safely drop $s<m$ **in this upper probability estimate only** after counting the actual short words with the exact multiplicity. The remaining starts are therefore $O_J(H_m)$, where $H_m=2^{\theta m}(1+m)^{-3/2}$.

Returning to the discarded starts in section 1 (their union need not be disjoint) yields

$$F_m\le C_J H_m+F_{m-J}+\sum_{i=0}^k F_{m-d_i}.\tag{6}$$

The polynomial energy discard has been absorbed into $C_J H_m$. For $0\le d\le m$,

$$H_{m-d}/H_m\le(1+d)^{3/2}2^{-\theta d}\le C_1 2^{-\theta d/2}.$$

Each value of $\min(i,k-i)$ occurs at most twice. Consequently the sum of ratios for all nonnegative lower-scale indices in (6), including the separate $m-J$ term, is at most

$$C_1 2^{-\theta J/2}\left(1+2\sum_{t\ge0}(1+t)^{-2\theta}\right).$$

It tends to zero as $J\to\infty$ because $2\theta>1$. Fix $J$ so this upper bound is at most $1/2$. Induction in $m$, taking the multiplicative constant in (1) at least $2C_J$ and covering the finitely many small heights, finishes the proof. All estimates concern the arbitrary start range through $2^m$; no limiting integer cutoff or density-one assumption has entered.

## 4. Consequences and exact unresolved target

Let $P$ be any phase transversal. Dyadic summation of (1) immediately shows

$$\sum_{x\in P:x>X} x^{-\theta}\ll (1+\log X)^{-1/2},\qquad
\sum_{x\in P:x>X} x^{-1}\ll X^{\theta-1}(1+\log X)^{-3/2}\quad(X\ge2).\tag{7}$$

For the first, the shell bound is $O((1+m)^{-3/2})$; for the second it is geometric times $(1+m)^{-3/2}$. These bounds are uniform over $P$, and give finiteness of the full critical reciprocal moment. They apply in particular to separate minima of the equivalence classes $x\sim z$ iff $U^n x=U^n z$ for some common $n$, regardless of the presence of cycles. They also apply to all strict permanent winners, by uniqueness at every depth (Wang Lemma 2.2, or the equality of odd parts of residual gains). Any subset of the depth-$n$ winners within height $2^m$ obeys (1) when $n\ge K_m$; do not extrapolate its finite-depth tail to heights with $K_m>n$.

Write $f(x)$ for Wang's eventual share, and $\Delta_D$ for a component's energy (cycle gap or escaping-orbit energy supremum). Use the source results $f(x)\le1/(3x)$, positive only at permanent winners, and $\Delta_D=\sum_{x\in D}f(x)>0$. Since $0<\theta<1$, subadditivity of the power and monotone limits of finite nonnegative sums give

$$\boxed{\sum_D \Delta_D^\theta\le\sum_x f(x)^\theta<\infty.}\tag{8}$$

Hong already supplies the critical gap moment for periodic components; (8) includes all escaping components as well. It is an application of the source's component-energy identity, not an independent formal verification of that identity.

For $0<\delta\le1/2$, count components with $\Delta_D\ge\delta$. Those containing a permanent label $x\le1/\delta$ are at most the transversal count in that range. The remaining ones are at most $\delta^{-1}$ times the aggregate high-label energy, bounded by the second estimate of (7) divided by three. Hence

$$\#\{D:\Delta_D\ge\delta\}\ll\delta^{-\theta}(1+\log(1/\delta))^{-3/2}.\tag{9}$$

This is an unconditional-in-height mathematical bound, conditional only on the cited energy identities, with an absolute but unevaluated constant; it does not assume convergence of any finite range. It also improves the high-label tail used in Note 175r's forward-only upper-margin method. For a nontrivial component whose least member in an escaping component, or least cycle member in a periodic one, is $u$, the cited identity gives $\Delta_D\ge\log(1+1/(3u))>1/(3u+1)$. Thus choosing, for sufficiently large $u$,

$$X=C_2 u^{1/(1-\theta)}(1+\log u)^{-3/[2(1-\theta)]}$$

with fixed sufficiently large $C_2$ makes the high-label energy tail less than $1/(3u+1)$. Such a component must have a permanent label at most $X$. Here the constant and starting threshold have not been computed; the logarithmic improvement is asymptotic and still an enormous height relative to $u$.

Equations (8)–(9) allow infinitely many positive components whose energies approach zero. They do not force even one additional component to be absent. In particular no new cycle period exclusion follows merely by reusing Hong's periodic critical moment, and the conjecture remains open. No finite test of an escaping orbit proves that it escapes.

## 5. Exact reproducible controls and negative numerical result

From the directory of this note's checker (with Note 175r's companion script alongside it):

```sh
python phase-ballot-check.py
```

The independently coded dynamic count uses $S_i\le\lfloor\log_2(3^i)\rfloor+d_i+1$, $S_k<m$, with prefix-sum transitions for every positive gap. It uses only integer powers and bit lengths; no floating logarithmic cutoffs. Each count was compared against literal starts through $2^m$ for $m\le14$, several $J$ and barrier coefficients. At 128 finite-injection decompositions (choosing one origin for each image at $K_m$) it checks the small-image mapping, residual budget, exact rational energy cutoff $2^{S_k}U^kx/(3^kx)\le2$, and remaining-word coverage. It also tests 3,905 exact change-of-measure examples using the rational **proxy** $p=5/8$ and 100 negative-binomial atom identities. These are controls of the algebra and finite counting, not a numerical proof of the irrational-law ballot estimate.

A finite recursion test through $m=128$ compares the earlier full dyadic split with (6)'s explicit integer count and energy cap, testing $J=1,\ldots,8$ and barrier coefficients $0,\ldots,4$. It also checks a floor-aware case where all forward odd states exceed $B=2^{71}$ (then shortcut intermediate even states exceed it too, and for $k\le2B$ no energy exception is needed). This floor is a supplied assumption for that numerical calculation, corresponding to the published [Bařina verification limit](https://doi.org/10.1007/s11227-025-07337-0), not a locally repeated verification. The finite recursion's baseline uses the prior all-lower-scales dyadic bound, including floor-prefix necessary counts in the floor case, and the same sufficient $K_m$ budget. The new splitting options improved **zero** heights in either table on this range. In particular this run does not lower the explicit numerical global energy upper from Note 175r. The large-$m$ induction in section 3, not that finite table, is responsible for the new log saving.

The exact output accompanies the checker. A useful next question is whether one can replace the union-bound small-image term by a disjoint first-contact count in (6), yielding an effective sharper energy-tail constant, or use the new critical reciprocal moment in a genuinely stronger arithmetic obstruction. Neither is completed here. The remaining goal is still exclusion of all nontrivial periodic and escaping components, equivalently zero total extra energy.
