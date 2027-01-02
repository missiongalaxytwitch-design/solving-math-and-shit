# 176l — Effective capacity enclosure from gap barriers

**2027-01-02.** Make the infinite-clock counted-pair capacity in Notes 176j–k explicitly computable, without extrapolating a finite synchronization experiment. For the adjacent pair the exact stopped calculation below gives $\mathcal L>3.457$. An explicit upper envelope and relative gap-barrier error bound are proved, but the constants are far too conservative for a tight practical interval. This does **not** bound actual component-label differences below or prove the Collatz conjecture.

**Inputs.** Main at 8d429c0d, LOG, Notes 176j–k. Rechecked current [Plasma pair-law manuscript at 71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex); existing physical-time rates and capacity credited to David Leen, [Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751), and [Weaver's discussion and conditional clock paper](https://rstation.ai/problems/collatz/papers/13/v1). No claim of priority for capacity, coupling, its finiteness, or the synchronization exponent. The goal here is an elementary explicit truncation certificate. No local Lean executable.

## 1. Explicit uniform tie budget

Use the common fair-low-bit affine chain of Note 176j. With signed adjusted odd-count gap $D$, invariant normalized offset $R=|I|/(1+3^D)$, and merger time $\sigma$, set $D=R=0$ after merger. Let $G=\sqrt R$. The contraction from Note 176j gives $E(G'\mid\mathcal F)\le\kappa G+1$ on live dates, $\kappa=(\sqrt{1/2}+\sqrt{3/2})/2<97/100$. All bounds here concern this fair-bit chain, not each integer.

Write $A_n$ for the expected number of live zero-gap dates before $n$, and $J_n$ for the number of zero departures by opposite parity. At each signed level $k$ the expected number of unit departures before $n$ is $E|D_n-k|-|D_0-k|$, hence at most $A_n+2|k|$ by Tanaka at zero. At nonzero $k$, each holding interval including its departure has conditional mean at most $v_2(3^{|k|}-1)+2\le |k|+3$. This is the congruence calculation of 176k; it is valid also for a truncated interval. The number of entrances is at most the number of departures plus one, in every finite realization.

Set $s=49/50$, $w(k)=s^{|k|}$, and let $K_n=E\sum_{t<n,t<\sigma}w(D_t)$ and $B_n=E\sum_{t<n,t<\sigma}w(D_t)G_t$. Summing over signed levels gives
$$K_n\le A_n+2\sum_{k\ge1}s^k(k+3)(A_n+2k+1)=5195 A_n+1004794.$$
The contraction and $w(D')\le w(D)/s$ give
$$E(w(D')G'\mid\mathcal F)\le (97/98)w(D)G+(50/49)\mathbf1_{t<\sigma}w(D).$$
Finite summation and nonnegative terminal term give
$$B_n\le98G_0+100K_n\le98G_0+519500A_n+100479400.$$

Put $K=1039000$, $M=K^2$. Live ties with $G>K$ contribute at most $B_n/K$ to $A_n$. A tie with $G\le K$ has integral absolute offset $1\le h_0\le2M<2^{41}$. There is a uniform prescribed word of length at most 300 forcing counted merger. For even $h_0$ choose both even (one bit, difference halves). For odd $h_0$, choose the lower track even and higher odd, leaving gap one and relative intercept $(3h_0+1)/2$. Write $k=v_2(3h_0+1)\ge1$. Keep lower even through the next $k-1$ even-intercept holds, then choose lower odd and higher even: this restores the tie with new difference $h_1=((3h_0+1)/2^k-1)/2\ge0$. The block uses $k+1$ bits and if $h_1>0$, $h_1\le 3h_0/2^{k+1}\le(\sqrt3/2)^{k+1}h_0$. Even blocks also decrease by this factor per bit. Since $\sqrt3/2<7/8$ and $(7/8)^6<1/2$, fewer than 246 cumulative bits can have been spent in completed blocks with positive remaining difference. The terminal odd block has length at most 44 since $3h_0+1<2^{43}$ throughout; a terminal even block cannot increase the difference. Thus 300 suffices. Prescribed track parities have exact fresh-bit probability $1/2$ at each step.

Each small live tie has conditional probability at least $2^{-300}$ of merger within the next 300 steps (extend the prescribed word arbitrarily after merger). Each absorption is counted at most 300 times when summing these future-window indicators over dates. Therefore
$$A_n\le300\,2^{300}+B_n/K.$$
Since $519500/K=1/2$, letting $n\to\infty$ proves the **explicit** global bounds, with $C=2^{310}$,
$$\boxed{E\sum_{t<\sigma}\mathbf1_{D_t=0}\le C(1+G_0),\qquad E J\le C(1+G_0).}\tag{1}$$
The constants are deliberately relaxed rational bounds. Almost-sure merger follows as in 176j: any live tie has finite holding time by its nonzero difference valuation; all nonzero-level holds are finite by congruence; infinite survival would give infinitely many visits to zero of the embedded simple symmetric walk, contradicting (1).

There is a useful improvement of the dependence on the initial state. With $l(R)=24\lceil\log_2(2+R)\rceil$, $(97/100)^{24}<1/2$ gives $E G_l<35$ by the contraction, while $EJ_l=E|D_l|-|D_0|\le E|D_l-D_0|\le\sqrt l$ by the bounded-increment martingale second moment. Apply (1) from that date:
$$\boxed{EJ\le36 C+\sqrt{24\lceil\log_2(2+R)\rceil}.}\tag{2}$$
For a random live starting pair with conditional mean $g$ of $G$, monotonicity and Jensen's inequality give the conditional upper bound
$$F(g)=36C+\sqrt{24\big(1+2\log_2(2+g)\big)}.$$
Indeed $2+R\le(2+G)^2$ and both logarithm and square root are concave. In particular, for the adjacent pair $R_0=1/2$, $E G_n<35$ at all deterministic dates. If $p_n=P(\sigma>n)>0$ and $L_n=E J_n$, the Markov property gives the explicit a posteriori enclosure
$$\boxed{0\le\mathcal L-L_n\le p_n F(35/p_n).}\tag{3}$$
Use zero residual if $p_n=0$. This tends to zero since $p_n\to0$. Both $L_n$ and $p_n$ are exactly dyadic via a finite parity tree; (3) gives an effective algorithm to enclose $\mathcal L$ within any prescribed positive rational tolerance. Logarithms and square roots can be rounded upwards, or bounded by integer bit lengths. The work required with these constants may be prohibitive.

## 2. Relative error at a bounded gap

For the adjacent pair, let $\tau_h$ stop at absorption or first hitting $|D|=h$ ($h\ge2$), $p=P(|D_{\tau_h}|=h)$, $L_h=E J^{(h)}=hp$ by 176j. The first launch necessarily occurs and reaches $h$ before returning to zero with probability $1/h$, so $p\ge1/h$.

For each launch, condition on its past. Its absolute gap on the unit-move clock, after the first unit step, is a fair walk started at 1 and killed at 0 or $h$. The killed Green function from $j$ at level $k$ ($1\le j,k<h$) is
$$g(j,k)=2\min(j,k)(h-\max(j,k))/h.$$
It solves $(I-P)g(\cdot,k)=\mathbf1_k$ with zero endpoints. The finite interval exit time has finite mean, as follows from a positive uniform probability of exit in $h$ bits. Thus the unique solution equals expected visits (including departure date); in particular $g(1,k)=2(h-k)/h$. By predictable inclusion of launches and Tonelli, the expected number of departures from absolute level $k$ by $\tau_h$ is $2(h-k)p$, with no independence between inclusion and earlier excursions assumed.

Let $H_h=4+\lceil\log_2 h\rceil$. The holding-interval calculation in 176k gives mean duration at most $H_h$ uniformly in $1\le k<h$ (odd gap valuation 1, even gap valuation $2+v_2(k)$). Every visited nonzero-level interval ends at its departure before or at $\tau_h$, so the expected number of entrances equals expected departures there. For $w_h(k)=s^{h-|k|}$ on $|k|\le h$, the expected weighted occupation is therefore
$$E\sum_{t<\tau_h}w_h(D_t)\le 2C s^h+2pH_h\sum_{r\ge1}r s^r=2C s^h+4900p H_h.$$
The zero portion is bounded by (1) with $G_0<1$; all other levels used the exact killed Green function. The weighted one-step inequality in Section 1 applies equally to $w_h$ before stopping, since successive weights have ratio at most $1/s$. Drop the negative drift, telescope first at bounded times $\tau_h\wedge n$, use nonnegativity and Fatou, and note $w_h(D_{\tau_h})=1$ on exit and $G_{\tau_h}=0$ on merger. This gives
$$E[G_{\tau_h};|D_{\tau_h}|=h]\le s^h(G_0+(50/49)2C)+5000 p H_h.$$
Consequently the conditional mean of $G$ at gap exit is at most
$$g_h= h s^h(1+3C)+5000H_h.$$
Apply (2) and its conditional Jensen form to the future launch count at exit (no future at absorption):
$$\boxed{L_h\le\mathcal L\le L_h\left(1+\frac{F(g_h)}h\right).}\tag{4}$$
For fixed explicit constants this is relative error $O((C+\sqrt{\log\log h})/h)$ as $h\to\infty$. It is not a useful small numerical error at the tested barriers. To calculate $L_h$ itself effectively, finite-time dyadic first-exit probabilities increase to $p$; the omitted mass is at most the exact finite-time probability of not yet reaching either absorbing boundary. This tends to zero by almost-sure merger. Equations (3) and (4) do not require a chronological clock asymptotic.

## 3. Exact finite calculation

For the orientated state $(d,I)$, larger slope second, $d=|D|$, with $I\ge0$ when $d=0$ by swapping, the two equally likely children are
- even $I$: $(d,I/2)$, $(d,(3I+1-3^d)/2)$;
- odd $I$, $d\ge1$: $(d+1,(3I+1)/2)$, $(d-1,(I-3^{d-1})/2)$;
- odd $I$, $d=0$: $(1,(3I+1)/2)$, $(1,(1-3I)/2)$.

Reorient at $d=0$. Count a zero launch exactly at a live odd tie. Start at $(0,1)$, stop on merger, $d\ge h$, $R>M_{\rm cut}$, or $n$ physical bits. The dynamic program uses integer path counts with denominator $2^n$, including all truncated continuations of already stopped words. Both probability conservation and stopped absolute-gap Tanaka identities are asserted. Three smaller cases compare a separately written direct replay of actual affine coefficients and parities to the compressed transitions; the Green formula is checked by exact rational recurrence.

| gap barrier | normalized cap | bits | stopped expected launches (display only) |
|---:|---:|---:|---:|
| 7 | 8 | 120 | 2.5066466740 |
| 8 | 32 | 160 | 3.1334775257 |
| 9 | 64 | 200 | 3.4573470360 |

The last run has exact rational lower endpoint
$$\frac{694467810545467386877810519894042779720397709165179624001327}{200867255532373784442745261542645325315275374222849104412672}>3457/1000.$$
Because each discarded continuation has nonnegative future launch count, this rigorously lower bounds $\mathcal L$. No extrapolation of its value. The same run stops at the gap boundary with probability 0.35468638, at the offset boundary with probability 0.02864183, and remains live at the horizon with probability 0.05885889 (rounded); none of these quantities is an actual distinct-component probability. Equation (1) gives the crude adjacent upper bound $\mathcal L<2^{311}$, far from a tight interval.

Reproduce with `python capacity-cert-check.py --h 9 --M 64 --n 200` in `collatz/checks`; smaller parameters as in the table. The script checks arithmetic constants, 100000 finite steering lengths, 12288 literal affine words and the killed Green recurrence. No independent formal verification has been obtained. The next meaningful numerical step would be a substantially smaller supersolution for the remaining launches, preferably via a verified finite-core/tail decomposition, rather than interpreting survival mass or the lower endpoint as evidence of an exceptional positive integer.
