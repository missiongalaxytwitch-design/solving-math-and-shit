# 176k — Odd-level exact clock and a finite-conductor even-gap defect

**2027-01-02.** Audit the chronological time change left open in 176j. At odd count gaps the waiting law is exactly geometric after averaging the entering sign, although it need not be independent of that sign. At nonzero even gaps the remaining predictable clock error is an explicit signed divisibility test of the relative intercept. An elementary modulo-walk Poisson corrector bounds the entire high-conductor part, even under the rare survival conditioning of 176j. A concrete pair disproves the tempting claim of uniform intercept parity at each even-gap arrival. This is a reduction of the remaining clock discrepancy, not a new proof of Collatz or of the already published physical-time constant.

**Prior work.** Main through 176j (f16a294). Rechecked Plasma [pair law at 71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex), and Weaver [Conditional clocks and source couplings, v1, §§2–5](https://rstation.ai/problems/collatz/papers/13/v1). The latter proves uniform quantitative physical-clock concentration conditional on the length of an interior mixed-step excursion, using selected occupation and entropy. Leen [Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751) already proves the physical leading constant and stationary-rigidity results; see the cited primary discussion and explicit attribution in Weaver. We do **not** claim the physical clock, scalar rates, or occupation approach as new; the direct DOI was unavailable on the preceding run. The deduction here uses the elementary holding distribution, exponential tie bound and embedded tail from 176j, and an explicit finite-residue reduction. No local Lean or independent verification.

## 1. Exact length of a hold

Use 176j notation: two forms with integer offsets and slopes powers of three, driven by common fair unread bits. At each time orient the larger slope second, writing $Y=3^d X+I$ with $d\ge0,I\in\mathbb Z$; at a tie either orientation is allowed. The signed gap before orientation is a martingale, and at discordant parity moves it has fair unit increments. Absorption means equal slopes and equal offsets. On the oriented chain, at a same-parity date ($I$ even) the two equiprobable transitions are
$$ (d,I/2),\quad(d,(3I+1-3^d)/2).$$
At a differing-parity date ($I$ odd), when $d\ge1$ they are
$$ (d+1,(3I+1)/2),\quad(d-1,(I-3^{d-1})/2).$$
At $d=0,I$ odd reorient the second outcome to $(1,(1-3I)/2)$.

At a state $d>0$ let $H$ be the number of same-parity dates before the next differing-parity date and $W=H+1$ its full waiting duration. Write $v=v_2(3^d-1)$ and $\nu=v_2(I)$, with $\nu=\infty$ at $I=0$. For every integer $l\ge1$, same parity for the next $l$ steps is equivalent to the congruence $(3^d-1)X+I\equiv0\pmod{2^l}$ by the parity-word bijection; $X$ is uniform on residues mod $2^l$, even when the common unread slope is not one. Hence
$$\Pr(H\ge l\mid d,I)=\mathbf1_{2^{\min(l,v)}\mid I}\,2^{-(l-v)_+}.\tag{1}$$
If $\nu<v$, $H=\nu$ exactly. Otherwise $H=v+G$, where $G$ has law $\Pr(G=j)=2^{-j-1}$ on $j\ge0$. In particular the predictable waiting mean is
$$\boxed{m(d,I)=1+\sum_{l=1}^{v}\mathbf1_{2^l\mid I}+\mathbf1_{2^v\mid I}.}\tag{2}$$
The conditional centered increment $W-m$ is either zero or $G-1$; it has a uniform exponential moment near zero, regardless of $d,I$. At zero gap with nonzero offset, same-parity moves scale the nonzero difference by $1/2$ or $3/2$ until it is odd, so $W=v_2(I)+1$ deterministically. Absorption cannot first occur in a hold, since equal-slope nonzero difference remains nonzero. Except for identical initial forms it occurs at a differing-parity move into zero gap.

In 176j (2) the expected sum of $1+R^\alpha$ over **all** unabsorbed zero-gap original dates was bounded. Repeat its binomial-moment induction at successive such dates (not just launches), each a stopping time with residual tie occupation governed by the same chain. If $A$ is their total number before absorption, then for small fixed $z>0$,
$$\mathbb E(1+z)^A\le C_\alpha(1+R_0^\alpha).\tag{3}$$
Indeed $\binom Ar=\sum_{i\le A}\binom{A-i}{r-1}$ and conditioning at date $i$ lets the induction use the weighted tie-occupation bound. For every fixed pair this bounds the complete physical time spent at zero by a variable with an exponential tail. Replacing those waiting durations by two per move creates absolute error at most $3A$.

## 2. Exact odd-gap waiting law; nonuniform even arrival

At every even $d$ just before an opposite-parity move, $I$ is odd. The resulting gap is odd. Its two possible new intercepts have **opposite parity**: for $d\ge2$, $3^{d-1}\equiv3\pmod4$, so $(3I+1)/2$ and $(I-3^{d-1})/2$ differ by an odd integer; at $d=0$ the two reoriented intercepts sum to one. At an odd gap $v_2(3^d-1)=1$. From (1), if that intercept is odd, $H=0$; if even, $\Pr(H\ge l)=2^{-(l-1)}$ for $l\ge1$. Averaging the incoming fair sign gives
$$\boxed{\Pr(W>l\mid\text{history just before even-to-odd move})=2^{-l},\quad l\ge0.}\tag{4}$$
Thus every such odd-level waiting duration is exactly geometric$(1/2)$ on positive integers, mean two. This is a conditional law on the history before the entering move, **not** a claim of independence from the entering sign or from the full future gap bridge. Successive odd-level waiting durations have this same fresh conditional law at their predictable entrances. They can be extended by independent geometric variables after absorption. An initially odd gap contributes one extra wait with mean one or three and a uniformly exponential centered tail.

There is no corresponding one-step uniformity at even-gap arrivals. For example start immediately before a move from oriented state $(d,I)=(4,3)$. The next odd-gap state is $(5,5)$ or $(3,-12)$, each with probability $1/2$. The former immediately makes a move, and both its possible even-gap intercepts are even. In the latter state, after one shared step the states are $(3,-6)$ and $(3,-31)$, each with probability $1/4$ overall; the second immediately makes a move, again with both even-gap intercepts even. Thus at the next even-gap arrival its intercept is even with probability at least $3/4$. All possible gaps at that arrival are $2,4,6$, not zero. The event's uncomputed mass in this two-stage certificate is $1/4$. This refutes a local conditional fair-intercept assertion independent of any asymptotic theorem. It does not refute eventual averaged equidistribution.

## 3. Predictable chronological defect

Let $N$ be the total number of discordant unit moves up to absorption, and $S_k$ the physical time after $k$ such moves, $S_0=0$. At move-clock index $j<N$ write $(d_j,I_j)$ for the oriented state after $j$ moves; let $D_j^*$ be the signed gap. After absorption extend the *signed* walk by independent fair unit moves to any deterministic horizon when needed, without extending physical time or the dying pair. Before absorption this extension agrees with the actual signed walk. Fresh move signs remain fair, since whether the two parities differ is determined before its fresh input bit, and all intervening holds end almost surely. Thus the extended signed walk has the ordinary simple-walk law.

For nonzero even $d$, $v=v_2(3^d-1)=2+v_2(d)$ (factor successive differences of squares). Define
$$g_l(I)=\mathbf1_{2^l\mid I}-2^{-l},\qquad
\mathcal D(d,I)=\sum_{l=1}^{v}g_l(I)+g_v(I)$$
only at those nonzero even levels, and zero otherwise. Indeed $\sum_{l=1}^{v}2^{-l}+2^{-v}=1$, so (2) gives $m(d,I)-2=\mathcal D(d,I)$. Set
$$\Delta_k=\sum_{j<k\wedge N}\mathcal D(d_j,I_j).$$
For nonzero even waiting durations, subtract the conditional means (2) to obtain martingale increments with uniform geometric exponential-moment bounds. Exponential Markov applied to the usual product supermartingale gives, for their maximal centered partial sum through $n$ moves, a bound $C\exp[-c\min(u^2/n,u)]$ at deviation $u$ (use both signs). For odd-gap waits use (4) at each entrance with the same centered exponential estimate, apart from the initial odd wait. These estimates also apply to stopped sums: after absorption extend odd waits by fresh geometric variables and even centered increments by zero; take maxima over the number of terms actually used, at most $n$. Count zero-gap intervals using (3). This proves for a fixed initial pair and every $B>0$, with constants depending on $B$,
$$\boxed{\max_{0\le k\le n}|S_{k\wedge N}-2(k\wedge N)-\Delta_k|
=O_B(\sqrt{n\log(2+n)})}\tag{5}$$
outside probability $O_B(n^{-B})$. This is a prefix-uniform statement, not conditioning the fair choices on a given future move path. In particular it transfers to the survival law $N>n$, which for a distinct fixed pair has probability asymptotic to a positive constant times $n^{-1/2}$ by 176j. We have isolated all remaining error in **even nonzero gap intercept divisibility**.

## 4. Uniform control of the high conductor tail by a finite-cycle corrector

We need not assume any independence between current gap and intercept. For each dyadic modulus $q=2^k$ on the extended signed walk, use the explicit function on residue representatives
$$u_q(r)=r^2/q-r,\qquad0\le r<q.$$
With $P$ the symmetric nearest-neighbor transition on residues, its second difference, including the wrap at zero, gives
$$\boxed{(I-P)u_q(r)=\mathbf1_{r=0}-1/q.}\tag{6}$$
Its range has length at most $q/4$, and the difference of two neighboring values across the wrap or inside the cycle is at most one. Along the walk, summing (6) on any interval $[a,b)$ gives
$$\sum_{j=a}^{b-1}(\mathbf1_{q\mid D_j^*}-1/q)
=u_q(D_a^*)-u_q(D_b^*)+M_b^{(q)}-M_a^{(q)},$$
where $M^{(q)}$ is a martingale with increments bounded by two. Here indices after absorption mean the extended walk. Apply the maximal bounded-difference inequality to each dyadic $q\le n^{3/4}$ and a union bound. Simultaneously on all intervals in $[0,n]$, apart from probability $O_B(n^{-B})$,
$$\sum_{j=a}^{b-1}\mathbf1_{q\mid D_j^*}\le(b-a)/q+q/4+C_B\sqrt{n\log n}.$$
For fixed initial gap the same bound on the maximum displacement of the signed walk implies $\max_{j\le n}|D_j^*|\ll_B\sqrt{n\log n}+|D_0|< 2^{\lfloor(3/4)\log_2 n\rfloor}$ for large $n$. No nonzero gap can be divisible by a larger dyadic modulus. It is harmless to include visits to zero in the low-modulus upper bound, but they are excluded from the sum over all moduli. Consequently for any integer $K\ge3$, summing the dyadic geometric means and the corrector errors gives the **uniform interval** estimate
$$\boxed{\sum_{a\le j<b,\ j<N,\ d_j\ne0}\sum_{l\ge K-1}\mathbf1_{2^l\mid d_j}
\le 2^{2-K}(b-a)+O_B(n^{3/4}+\sqrt n(\log n)^{3/2}).}\tag{7}$$
The bound is simultaneous over all $K\ge3$ because the maximal-event estimates held for all dyadic moduli. Restricting to $j<N$ just truncates the interval at the random time $N$, already covered by interval uniformity.

In the defect $\Delta$, retain for each $l\le K$ the two terms on the masks $v\ge l$ and $v=l$ respectively, still restricted to nonzero even gap. Denote this truncated defect by $\Delta^{(K)}$. The absolute omitted contribution from any one state with $v>K$ is at most $2\sum_{l>K}\mathbf1_{v\ge l}$ since $|g_l|\le1$. As $v=2+v_2(d)$ there, (7) gives
$$\boxed{|(\Delta_b-\Delta_a)-(\Delta_b^{(K)}-\Delta_a^{(K)})|
\le 2^{3-K}(b-a)+O_B(n^{3/4}+\sqrt n(\log n)^{3/2}),}\tag{8}$$
The bound holds for every interval $[a,b)$ simultaneously. The retained expressions involve only finitely many low intercept residues and low gap residues, with zero/odd gaps excluded. For example $v\ge l$ means even gap for $l=1,2,3$ and a fixed dyadic divisibility for larger $l$; the $v=l$ mask is a difference of two such masks.

This is a direct all-conductor tail estimate independent of offset regularity. In particular under $N>n$, the normalized high-conductor error has conditional limsup at most $2^{3-K}$ in probability, and the same transfers to any event of probability at least $n^{-C}$ for fixed $C$. Thus to identify the chronological slope it suffices to show, for every fixed $K$, the retained signed defect divided by $n$ vanishes on survival. The aggregate condition $\lim_{K\to\infty}\limsup_{n\to\infty}$ of these normalized truncated defects in conditional probability being zero is equivalent to $S_n/n\to2$ under $N>n$, by (5),(8). The local parity counterexample of §2 shows why pointwise conditional uniformity is not a valid proof of that condition.

## 5. Connection with the known physical tail and scope

For completeness the finite-conductor condition above would imply the known chronological tail coefficient directly. Equations (5),(7) also give a uniform interval bound
$$S_{b\wedge N}-S_{a\wedge N}\le C(b-a)+o_B(n)$$
outside $O_B(n^{-B})$, through a horizon $n$, with $o_B(n)=O_B(n^{3/4}+\sqrt n(\log n)^{3/2})$. To see this, the predicted nonzero even wait is at most $v+2=4+v_2(d)$; summing the valuations uses the proof of (7) with all $q\ge2$ (geometric means sum to one). Odd waits and zero occupation are controlled as in (5). This prevents small move counts from producing macroscopic physical times except on the stated small-probability event.

Assume the finite-conductor condition. At each fixed positive mesh point $k=\lfloor j\delta t\rfloor$ up to $t$, bad deviations of $S_k$ from $2k$ on $N>k$ have probability $o(t^{-1/2})$ by conditional convergence and 176j (6). Use finitely many mesh points. On $\delta t<N\le t$, choose a preceding mesh point strictly below $N$, and use the uniform interval bound to get $|S_N-2N|\le O(\delta t)+o(t)$ outside total probability $o(t^{-1/2})$ (for a fixed desired error, apply the convergence at the mesh points). If $N\le\delta t$, the uniform interval bound gives $S_N<t$ for sufficiently small $\delta$. If $N>t$, both clocks exceed their relevant thresholds since $S_N\ge N$. Taking $\delta\downarrow0$ sandwiches the physical survival probability between move survival at $(1\pm\epsilon)t/2$ up to $o(t^{-1/2})$. Thus $\sqrt t\Pr(\sigma>t)\to 2\mathcal L/\sqrt\pi$, exactly the already known physical constant. We have **not** proved the finite-conductor signed cancellation by this argument (prior stronger chronological results use other methods), nor any actual positive-integer component-label upper bound.

## 6. Reproducible controls

Run `python pair-clock-residue-check.py > pair-clock-residue-check.out` in `collatz/checks`. Exact enumeration of fair residue words verifies 7,008 holding-law congruence rows, including signed offsets. The entering-sign mixture arithmetic gives 17,000 odd-wait cells. The concrete even-arrival witness has exact interval $[3/4,1]$ independently of the unresolved tail. The scaled integral Poisson identity and neighbor bound pass at all 32,766 residues through modulus $2^{14}$. These finite checks verify algebra and refute unqualified local uniformity, not the limiting signed residue cancellation or Collatz. No new independent verification.
