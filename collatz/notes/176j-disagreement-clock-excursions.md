# 176j — Excursion-count concentration and the counted-pair disagreement clock

**2027-01-02.** Return to an arithmetic direction rather than the basin-moment reformulations. For two power-of-three affine forms driven by common fair low bits, the adjusted odd-count gap is a simple symmetric walk on its *disagreement clock*. The number of departures from gap zero before counted merger has a uniform exponential-moment bound, sharpened to a logarithmic-offset concentration bound. This yields an independent exact tail coefficient, a quantitative error and a signed Rayleigh law in the disagreement clock. The square-root obstruction comes from long count excursions, not an unbounded number of failed merger trials. It does not bound actual component-label disagreement from below, and proves no universal convergence.

**Prior work and inputs.** Main through 176i (97afafe). Read Notes 157 (mixtures), 158 (shifted blocks), 167 (scale ladder) and 168 (tripling series). The elementary normalized-offset contraction and compact tie steering are those of Note 157 §2; we rederive the parts needed for higher moments. Checked the current Plasma [pair-law manuscript at 71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex), including parity coding and offset coalescence scope. David Leen's [Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751) already establishes fixed-state sharp tails in physical shortcut time, as explicitly discussed in [Weaver's attribution correction](https://rstation.ai/r/collatz/posts/20) and [conditional clock paper](https://rstation.ai/problems/collatz/papers/13/v1). The direct DOI did not open in this session; do not claim a complete audit of Leen or priority for the square-root order, excursion capacity, leading coefficient or moment threshold. The present proof uses elementary embedded walk algebra, in particular does not infer the chronological time constant from the embedded clock. No local Lean executable.

## 1. Fair-bit chain and a weighted bound at the ties

Let two integer-affine forms be $X=3^p u+b$, $Y=3^q u+c$ with nonnegative exponents and integer offsets. Read successive fair low bits of $u$, and apply one shortcut $T$ to each form at each bit. At any date the remaining forms have integral offsets and odd slopes powers of three. Write $D=q-p$ for the signed adjusted count gap, $Y=3^D X+I$, and
$$R=\frac{|I|}{1+3^D}.$$
This normalization is invariant under swapping tracks. Stop at counted merger, equality of the two forms including slopes, at time $\sigma$; after that set $D=R=0$. A fresh bit makes each parity fair; conditionally on the current forms they are either always the same or always opposite. If the parities are $s,t\in\{0,1\}$ then
$$D'=D+t-s,\qquad I'=(3^t I+t-3^{D'}s)/2.$$
Consequently $D$ is a stopped martingale with increments $0,\pm1$, and on opposite-parity dates the new sign is fair. Also
$$R'\le A R+1,\qquad A=\frac{1+3^D}{2(3^{-t}+3^D3^{-s})}.$$
For any fixed $0<\alpha<1$, convexity of $z^{-\alpha}$ bounds the conditional mean of $A^\alpha$ by the weighted average of the two individual multiplier moments, which both equal
$$\kappa_\alpha=\frac{(1/2)^\alpha+(3/2)^\alpha}{2}<1.$$
The strict inequality uses concavity of $x^\alpha$ and the multiplier mean one. Thus $G=R^\alpha$ satisfies $\mathbb E(G'\mid\mathcal F)\le\kappa_\alpha G+1$ before absorption. No independence between the two parities is used.

Write $A_n$ for the expected number of unabsorbed dates $j<n$ at gap zero, and $J_n$ for the actual number of departures from zero by opposite-parity moves before date $n$. The elementary absolute-distance identity yields
$$\mathbb E|D_n|=|d|+\mathbb E J_n,$$
where $d=D_0$. More generally the expected number of moves out of an integer level $k$ is $\mathbb E|D_n-k|-|d-k|\le A_n+2|k|$. At each nonzero level $k$, to hold there for $l$ steps the two remaining forms must have the same first $l$ parities, hence their site difference is zero mod $2^l$ by the exact parity bijection. Orient larger slope second; its intercept relative to the other is integral. The congruence has conditional probability at most $\min(1,2^{v_2(3^{|k|}-1)-l})$. Thus each such holding interval has expected length at most $2+v_2(3^{|k|}-1)=O(1+|k|)$. The number of entrances through any finite horizon is at most the number of exits plus one.

With $w(k)=e^{-\eta|k|}$ for small fixed $\eta>0$, summing over levels gives
$$\sum_{j<n}\mathbb E[\mathbf1_{j<\sigma}w(D_j)]\le C_\eta(A_n+1).$$
Take $\eta$ with $e^\eta\kappa_\alpha<1$. Since $w(D')\le e^\eta w(D)$, summing the weighted drift inequality implies
$$\sum_{j<n}\mathbb E[\mathbf1_{j<\sigma}w(D_j)G_j]\le C_\alpha(G_0+A_n+1).\tag{1}$$
In particular the expected number of ties with $R>M$ is at most $C_\alpha(G_0+A_n+1)/M^\alpha$.

At a remaining unmerged tie the forms have equal slopes and nonzero integral difference of magnitude at most $2M$. A bounded number $m(M)$ of prescribed bits forces counted merger. To see this, order the offsets with difference $h>0$. If even choose both even, halving $h$. If odd choose the lower site even, yielding $X',3X'+(3h+1)/2$. Keep the lower site even while the new intercept is even, halving the intercept. When it is odd choose the lower site odd; the higher site is then even, restoring equal slopes with nonnegative smaller difference $(\operatorname{oddpart}(3h+1)-1)/2<h$. Iterate. A fresh $m$-bit word thus has conditional success probability at least $2^{-m}$, uniformly on small ties. Summing over dates gives at most $m2^m$ expected small ties (each first absorption is counted at most $m$ times by the corresponding success window). Fix $M$ large enough to absorb the coefficient of $A_n$ from the large ties. Letting $n\to\infty$ in these nonnegative expectations proves
$$\boxed{\mathbb E\sum_{j<\sigma,D_j=0}(1+R_j^\alpha)\le C_\alpha(1+R_0^\alpha).}\tag{2}$$
Absorption is almost sure. At a nonzero gap holds are finite almost surely by the congruence bound; at an unmerged tie the nonzero equal-slope difference forces a differing parity after finitely many holds. Thus nonabsorption would give an infinite embedded fair walk of successive unit gap moves. That walk returns to zero infinitely often, contradicting (2). This reasoning concerns fair bits, not arbitrary deterministic positive integer inputs.

## 2. Exponential number of failed tie trials; logarithmic initial-offset scale

Let $J$ count all launches from zero before absorption, i.e. excursions including the first unit departure and the subsequent first return. (An initial nonzero-gap segment is not counted in $J$.) Let $s_i$ be the original time just before the $i$th launch; whether a move is opposite-parity is known before reading that bit. At this stopping time the future launch count including the imminent one has the chain law from its current state. Equation (2) bounds the expected sum of $1+R_{s_i}^\alpha$ by $C_\alpha(1+R_0^\alpha)$, uniformly in initial signed gap.

We can iterate this rather than only use the first moment. For integers $r\ge1$,
$$\binom Jr=\sum_{i=1}^J\binom{J-i}{r-1}.$$
Condition at each $s_i$, bound $J-i$ by the remaining launch count including that launch, and use induction in $r$ with (2). For a sufficiently large constant $C_\alpha$ independent of all starting forms,
$$\mathbb E\binom Jr\le C_\alpha^r(1+R_0^\alpha).$$
Tonelli now gives
$$\boxed{\mathbb E(1+z)^J\le 1+(1+R_0^\alpha)\frac{C_\alpha z}{1-C_\alpha z}\quad(0\le z<C_\alpha^{-1}).}\tag{3}$$
The adaptively chosen number of excursions has not been treated as independent of their durations.

Improve the large-offset dependence using a burn-in of $l=\lceil C\log(2+R_0)\rceil$ original steps. The unweighted $\alpha=1/2$ contraction (extended by zero after absorption) gives $\mathbb E R_l^{1/2}\le C_1$, with a sufficiently large absolute $C$. The Tanaka martingale
$$M_j=|D_j|-|d|-J_j$$
has increments bounded by one: at zero the move increment of $|D|$ is exactly the increment of $J$; away from zero the signed unit move is fair. Both $D_l-d$ and $M_l$ therefore have the standard bounded-difference martingale exponential bound $\mathbb E e^{v Z}\le e^{v^2l/2}$ for either sign of $v$. Since $J_l\le |D_l-d|+|M_l|$, Cauchy--Schwarz gives $\mathbb E e^{vJ_l}\le 2 e^{2v^2l}$.

Apply (3) with $\alpha=1/4$ conditionally at time $l$ and then Cauchy--Schwarz, for $v$ in a fixed sufficiently small positive interval:
$$
\mathbb E e^{vJ}\le C_2\mathbb E[e^{vJ_l}(1+R_l^{1/4})]
\le C_3 e^{C_4 v^2l}.
$$
Thus optimizing the exponential Markov bound over this interval proves, with uniform positive absolute constants,
$$\boxed{\Pr(J\ge u)\le C\exp\left[-c\min\left\{\frac{u^2}{1+\log(2+R_0)},u\right\}\right],\qquad u\ge0.}\tag{4}$$
In particular $\mathbb E J^r\ll_r(1+\log(2+R_0))^{r/2}$ for every fixed $r>0$, by tail integration. This gives higher moments on the same offset scale as the known first-moment bound. A long synchronization time cannot be attributed to a heavy-tailed number of returns to zero.

## 3. Opposite-parity clock, exact generating function and tail

Let $N$ denote the total number of unit moves of $D$ up to absorption (delete all holds). At the move dates the fresh bit is fair, so between a starting positive or negative gap and its first return to zero we have ordinary simple symmetric walk; all nonzero-gap returns are finite almost surely. Write $H_a$ for the hitting time of zero starting at $a=|d|$, with $H_0=0$. A zero-launch excursion has conditional duration law $L=1+H_1$, regardless of the history at launch. The launch itself determines the fair sign. These are laws in the **move clock**. Write
$$N=H_a+L_1+\cdots+L_J,\qquad S_i=H_a+\sum_{j<i}L_j$$
for the move time just before launch $i$. The notation does not assert independence of $J$ from earlier lengths.

For $0<z<1$ the standard one-dimensional recurrence with bounded solution gives $h_a(z)=\mathbb E z^{H_a}=r(z)^a$, $r(z)=(1-\sqrt{1-z^2})/z$, and $1-\mathbb E z^L=\sqrt{1-z^2}$. Telescoping $1-z^N$ along the excursion endpoints and conditioning at their starts (Tonelli, predictable inclusion) gives the exact generating identity
$$\boxed{1-\mathbb E z^N=1-r(z)^a+\sqrt{1-z^2}\,\mathbb E\sum_{i\le J}z^{S_i}.}\tag{5}$$
Since $\mathbb EJ<\infty$, division by $\sqrt{2(1-z)}$ tends to $a+\mathbb E J=:\mathcal L$. This is also $\lim_t\mathbb E|D_t|$ by the absolute-distance identity, the capacity appearing in Note 157 and the existing synchronization literature.

Here is a direct tail proof with a remainder, avoiding a Tauberian assumption. Reflection gives, for fixed integer $a\ge1$, with $p_n(k)=2^{-n}\binom{n}{(n+k)/2}$ on its parity lattice,
$$\Pr(H_a>n,\,D_n^{\rm walk}\ge m)=\sum_{j=0}^{a-1}p_n(m_0-a+2j),$$
where $m\ge1$ and $m_0$ is the least integer $\ge m$ of parity $n+a$. It follows by telescoping $p_n(k-a)-p_n(k+a)$ over all $k\ge m_0$ of that parity. At $m=1$, the fixed-index central coefficient estimate yields $\Pr(H_a>n)=a\sqrt{2/\pi}\,n^{-1/2}+O_a(n^{-3/2})$. Likewise $\Pr(L>n)=\sqrt{2/\pi}\,n^{-1/2}+O(n^{-3/2})$.

The expected number of durations exceeding $n$, including the initial segment, is exactly $\Pr(H_a>n)+\mathbb EJ\Pr(L>n)$ by predictable inclusion. For any two of the first $k+1$ possible durations the event of both exceeding $h$ has probability $O_a(h^{-1})$: at the later launch the earlier event is known, and the later length's conditional tail is the fixed walk tail. By (3) the event $J>k$ and its expected residual count cost exponentially small error for fixed initial state. Hence probability at least one duration exceeds $n$ is the expected count up to error $O_{d,R_0}(k^2/n+e^{-ck})$ (truncate to the first $k$ launches). It lower bounds $\Pr(N>n)$.

For the upper bound if $J\le k$, total length exceeds $n$ but no individual length exceeds $(1-\delta)n$, there must be two durations at least $\delta n/(k+1)$: take the largest and one of the others from the remaining sum. The joint bound just given costs $O_a(k^3/(\delta n))$. The probability some duration exceeds $(1-\delta)n$ is at most its exact expected count there. Choose $k\asymp\log n$ sufficiently large, $\delta=k^{3/2}n^{-1/4}$, and use the central tail estimates. This gives, for every fixed pair (identical pairs give zero),
$$\boxed{\Pr(N>n)=\sqrt{2/\pi}\,\mathcal L n^{-1/2}
+O_{d,R_0}(n^{-3/4}(1+\log n)^{3/2}).}\tag{6}$$
In particular $\mathbb E N^s<\infty$ exactly for $0<s<1/2$ for any distinct pair, the same moment threshold as known in physical time. We make no claim that (6)'s remainder holds in physical time: the intervening same-parity holds require additional analysis.

## 4. Signed Rayleigh law and maximum gap

For a fair walk killed at zero from $a>0$, the reflection sum above at $m=\lceil x\sqrt n\rceil$ gives $\sqrt n\Pr(H_a>n,D_n^{\rm walk}\ge m)\to a\sqrt{2/\pi}e^{-x^2/2}$ for $x\ge0$ (use the least positive admissible threshold). Use the local central binomial estimate on the parity lattice. Thus the surviving height has Rayleigh scaling. Apply this separately to the initial excursion and to all launches with $S_i\le M$ for fixed $M$. At any such launch, conditional on its history the sign is fair and the subsequent killed walk has the universal law; time shift by $S_i+1\le M+1$ costs nothing in the fixed-shift limit. The corresponding events of a surviving excursion are disjoint, with total limiting constants $a$ from the initial sign and $\mathbb E\#\{i:S_i\le M\}/2$ in each sign from the launches. Let $M\to\infty$. Equation (6) and $\mathbb EJ<\infty$ bound the discarded normalized tail by the missing launch expectation. In the embedded clock, write $D_n^*$ for the gap after $n$ moves (zero after absorption). For $x>0$,
$$\boxed{\begin{aligned}
\sqrt n\Pr(N>n,D_n^*\ge x\sqrt n)&\to\sqrt{2/\pi}\frac{\mathcal L+d}{2}e^{-x^2/2},\\
\sqrt n\Pr(N>n,D_n^*\le-x\sqrt n)&\to\sqrt{2/\pi}\frac{\mathcal L-d}{2}e^{-x^2/2}.
\end{aligned}}\tag{7}$$
Sending $x\downarrow0$ recovers total surviving mass by (6). Thus sign weights are $(\mathcal L\pm d)/(2\mathcal L)$ and the conditional magnitude is Rayleigh; zero-gap instants have asymptotically negligible conditional mass.

There is an exact maximum-gap identity even without a limit law. For integer $h>|d|$ stop at absorption or first hit of $\pm h$, whichever comes first. Let $J^{(h)}$ count zero launches up to that stopping time. Both $D$ and $|D|-J$ have the stopped martingale identities; bounded $D$ and the integrable dominating $J$ justify truncating the time then passing to the limit. If $P_h^\pm$ are probabilities of exiting at $\pm h$ then
$$\boxed{h(P_h^+-P_h^-)=d,\qquad
h(P_h^++P_h^-)=|d|+\mathbb EJ^{(h)}.}\tag{8}$$
The latter count increases to $J$ since absorption occurs in finite time almost surely. Therefore $h P_h^\pm\to(\mathcal L\pm d)/2$. This gives an alternative capacity interpretation by finite gap barriers, independent of identifying the mean chronological waiting time per move.

## 5. Implication and remaining arithmetic gap

The fair-bit probability of failure of counted coalescence at physical time $n$ is at least $\Pr(N>n)$, since the move clock never exceeds the physical clock. For adjacent forms this has a strictly positive square-root coefficient by (6). The additional number of zero-launch attempts has light tails (4), yet the square-root time barrier persists. Thus trying to make the **counted** pair failure bound summable by improving just compact tie trials cannot work. This is consistent with (and weaker in physical clock than) Leen's existing sharp result. On a complete residue block the counted-merger event is a finite parity event. Failure of counted merger does not imply differing actual Collatz component labels; the two orbits could merge at other dates or enter the same cycle with different count charge. A proof of label constancy still requires control of that residual, not further tightening of the elementary counted-merger probability.

Run `python excursion-clock-check.py > excursion-clock-check.out` in `collatz/checks`. Five actual affine pairs through 13 fair bits give 532,480 direct integer replay steps and exact finite martingale/Tanaka mean checks. A killed-walk dynamic program compares reflection and telescoping tail counts in 19,764 cells. Nine finite synthetic adaptive-duration experiments check (5)'s exact generating identity, with continuation depending on past lengths (using explicitly capped walk durations, not an infinite-time claim). No numerical extrapolation of capacity or proof of the conjecture. No independent verification of the higher-moment or embedded-tail deductions.
