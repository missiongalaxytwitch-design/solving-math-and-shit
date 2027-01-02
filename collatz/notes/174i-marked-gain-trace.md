# A constant affine-energy cutoff and a trace detecting both failure modes

1 January 2027 · [Exact certificate and checks](../checks/marked-gain-trace.py) · [Log](../LOG.md)

[Note 174h](174h-integer-gain-transport.md) gave a squared-gain trace whose vanishing excludes escape but not additional cycles. Here a uniform distinct-path correction bound with an explicit, locally reproduced finite certificate gives a **constant** cutoff of five for detecting repeated positive odd sites. Mark the mass dissipation above that cutoff, except at the trivial odd fixed point. Adding it back to the old trace gives a single nonnegative decreasing scalar whose zero limit is equivalent to the *full* classical Collatz conjecture. Every term has an exact affine-word expression; no orbit classification is required in that expression. We derive the limit criterion and the certificates, not the zero limit.

**Prior work and correction.** [Weaver, Ternary Syracuse laws, Paper 9/v2, §8.1 Proposition 11](https://rstation.ai/problems/collatz/papers/9/v2) already proves the exact positive odd target identity for squared-gain digit masses used in Note 174h (4), as well as summability at every fixed positive odd center, including periodic centers. These parts should be credited to that result; Note 174h's global weighted dissipation bound and moving-representative escape formulation are subsequent working deductions here. [Wang, Optimal Inverse Histories and Component Energies, December 27, 2026, §6.1 Theorem 6.1](https://hexagonmath.org/2612.09500v1) uses a depth-dependent rational product cutoff from distinct odd inputs to separate cycles and escape in a different extremal-history mass system. The [verification index](https://github.com/wyakun/collatz-papers/blob/cda2e424fe1b04c3b3bb256845fbfa60874ec42f/optimal-histories/verification.md) reports Lean verification of the numbered statements, including that separation, and explicitly leaves Collatz open. We reviewed the statement and written proof, and the verification scope, not a local kernel replay. The marking principle is therefore prior work. Our refinement uses a constant cutoff certified by the packing estimates of Notes 170a,b and a bounded-source finite replay; the resulting scalar is for the all-word squared-gain trace, not Wang's optimal-history energy. No general priority claim is made.

## 1. A uniform correction threshold of five

Use the odd-to-odd map $A(s)=(3s+1)/2^{\nu_2(3s+1)}$ on positive odd integers. For a length-$p$ orbit segment from $s$, let
$$
 P_p(s)=\prod_{i=0}^{p-1}\left(1+\frac1{3A^is}\right),\qquad P_0=1.
$$
We prove the following explicit bound:
$$
 \boxed{\text{All departing odd sites distinct and greater than 1}\ \Longrightarrow\ P_p(s)<5.} \tag{1}
$$
The same bound holds for every finite prefix of an escaping orbit. This uses no assumption of verification through $2^{71}$; it includes a new finite check through $2^{20}$, entirely reproduced by the accompanying checker. Even this local finite check cannot by itself say anything about escape from larger starts.

### 1.1. Coarse high-segment bound

Put $B=2^{20}$. For a finite sequence of consecutive distinct shortcut sites under $T(2v)=v$, $T(2v+1)=3v+2$, the all-site and odd counts below $2^m$ are bounded by $N_m,O_m$ in Note 170a §2. To recall the proof, for $r=1,2,3$ with $r\le m$ put $j=\min\{k:3^k>2^{m-r}\}$. Apart from the final $m$ sites, a site at most $2^m$ whose $m$-step parity word has fewer than $j$ odds maps injectively inside the sequence to at most $2^{m-r}$: follow that same word from the nonpositive lift $v-2^m$ to obtain the upper bound $3^k$. High-odd-count words occur once per parity residue modulo $2^m$. Thus
$$
 N_m\le N_{m-r}+m+\sum_{k\ge j}\binom mk,\qquad
 O_m\le N_{m-r}+m+\sum_{k\ge j}\binom{m-1}{k-1},
$$
where the notation denotes the recursive upper envelopes obtained by taking the minimum of these candidates and the trivial bounds $2^m,2^{m-1}$; initialize $N_0=O_0=1$. The inequalities for the actual counts follow by induction. The second counts only parity words starting odd. Taking a dyadic integral of the cumulative count gives the reciprocal-loss upper for all odd sites above $B$:
$$
 H_0=\sum_{m=21}^{512}\frac{O_m}{3\cdot2^m}+\frac{8}{3}\frac{(39/40)^{513}}{1-39/40}. \tag{2}
$$
For the analytic remainder, the binomial bound with $r=1$ gives $N_m<8(39/20)^m$: use $3^5<2^8$ to bound the threshold by $5(m-1)/8$, multiply the retained binomial terms by $2^{k-5(m-1)/8}$, and use $(3/2)^8<32(39/40)^8$; the recurrence then sums a geometric series with the extra $m$ bounded by $(39/20)^m$. This is the tail calculation of Note 170a. The exact checker obtains $H_0\approx1.80148747<\log7$. For all distinct high segments its correction product is therefore below seven, without making any hypothesis about the future trajectory.

The shortcut interpolation of a list of distinct consecutive odd departing sites, through its *last odd departing site* inclusive, is distinct: a repeated even site before that last departure would force a repeated subsequent odd input (even steps are decreasing until the next odd). If consecutive odd sites are both above $B$, the intermediate even sites are above $B$ too. Hence the high initial part of an odd segment avoiding low sites is covered by this bound, including the factor at its last high odd departure. We never need to append an eventual repeated landing to the distinct interpolation.

### 1.2. Bootstrap with odd-unit packing

We reuse Note 170b's fixed-odd-shift argument, but with the smaller cutoff $B$ and without assuming a failing orbit. Suppose every distinct segment above $B$ has correction at most $C$. Let $U(X)$ count odd units in such a segment at most $X$. For a positive integer odd-step count $j$ and a valuation budget $h>j$, impose $C3^j X\le2^hY$. Apart from the final $j$ odd input sites, each counted site whose total valuation over the next $j$ odd departures is at least $h$ has an odd unit image at most $Y$, with distinct images. A start having total valuation less than $h$ has at least $j$ odd bits among the next $h-1$ shortcut parities after its initial odd bit. Set $V(h,j)=\sum_{k=j}^{h-1}\binom{h-1}{k}$. There are exactly $V(h,j)$ such odd parity classes mod $2^h$. Write $X-B=q2^h+r$ and $u(q)=q-\lfloor q/3\rfloor$. Taking the mod-three restriction into account, their number in $(B,X]$ is at most
$$
 D(B,X;h,j)=u(q)V(h,j)+(u(q+1)-u(q))\min(V(h,j),\lceil r/2\rceil).
$$
Indeed each modulus-$2^h$ class cycles through trits, and extra occurrences lie in a consecutive remainder interval. Thus $U(X)\le U(Y)+j+D(B,X;h,j)$. Discarding at most one odd nonunit in the whole segment is valid because after its first odd departure every odd site is a unit. Its logarithmic loss is at most $1/(3B)$.

The checker imports the existing exact `grid` routine of Note 170b with $M=20$, starting from $U(B)=0$. It rounds $Y\ge C3^jX/2^h$ upward to an earlier grid point, minimizes the above bound over the stated finite choices of $(h,j)$ and the trivial count, and sums the resulting cumulative estimates by parts; the infinite tail is the one in (2), with the extra odd nonunit term included. Three finite bootstrap passes suffice:

| Input correction bound | Subdivisions per octave | Grid points | Logarithmic loss upper (decimal display) | New certified correction bound |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 8 | 3,937 | 1.6547607061 | 21/4 |
| 21/4 | 16 | 7,873 | 1.4624237859 | 87/20 |
| 87/20 | 32 | 15,745 | 1.3484425143 | 39/10 |

Every logarithmic comparison uses a rational lower bound for $\log c$, namely $2\sum_{i=0}^{31}t^{2i+1}/(2i+1)$ with $t=(c-1)/(c+1)>0$. Thus the last high-segment bound is **strictly** below $39/10$. No numerical extrapolation and no large published verification is used.

### 1.3. Bounded initial values and the split

The checker follows all 524,288 positive odd starts below $B$ to their first arrival at 1, storing the total odd count $p$ and halving exponent $H$ for each visited source. Recursion on known terminating suffixes is a finite certificate: each newly stored source is connected by the exact odd map to a previously stored or newly verified terminating successor. Thus at every seed the correction up to the first arrival at 1 is the exact rational $2^H/(3^p s)$. All are at most $63/50$, with the observed maximum at 993 (about 1.25314214). This is a local finite check, not an extrapolation to arbitrary starts.

For any segment of distinct departing odds above 1, split before its first odd start at most $B$ (if any). The initial high part contributes strictly less than $39/10$. The remaining part is necessarily a prefix of one of the verified low-start orbits *before* first arrival at 1, since no departing odd in this segment is 1. Its correction is at most $63/50$. If no low site occurs there is only the high bound. Their combined upper is $(39/10)(63/50)=2457/500=4.914<5$, proving (1). The use of a low-start replay is restricted to these genuinely bounded starts; the high packing bound is uniform for arbitrary distinct segments. An escaping orbit, which never repeats and cannot visit 1, consequently has $P_\infty\le2457/500<5$.

## 2. A threshold mark that certifies periodicity away from 1

Let $g_p(s)=3^p/2^{H_p(s)}$ denote the homogeneous gain along the forward segment, where in this section $H_p(s)$ is its halving exponent sum (not the mass function of Note 174h). If $a=A^p(s)$ is the odd endpoint, write the affine intercept $B_p=a-g_p s$. Then
$$
 P_p(s)=\frac{a}{g_p s},\qquad P_p(s)>5\quad\Longleftrightarrow\quad B_p>\frac45 a. \tag{3}
$$
For any word legal at a positive odd endpoint $a>1$, none of its actual preceding odd sites can be 1, because $A(1)=1$. Hence if (3) holds, (1) forces a repetition among the departing sites. Determinism then puts $a$ on an additional positive cycle. Conversely, on entry to any such cycle the successive factors of $P_p$ are all greater than 1, and repetition of the finite lap eventually makes $P_p>5$. This proves
$$
 \boxed{\text{An additional positive cycle exists iff a finite legal word ending at odd }a>1\text{ has }B_p>4a/5.} \tag{4}
$$
Unlike the depth-dependent cutoff of Wang §6.1, the threshold here is independent of word length. It uses the reproduced bounded verification and the uniform packing estimate rather than just the sum over the first $p$ odds. It still does not prove that the mark is absent. A smaller unproved cutoff would be invalid: the accompanying finite checks explicitly find marks on distinct paths when the correction threshold is reduced to $21/20$.

## 3. Marked dissipation and the combined full-conjecture trace

Use $b(a)=(3a/(3a+1))^2$, $\delta(a)=1-b(a)$ and $Z_2=\sum_{a\text{ odd}>0}a^{-2}$. The finite-source weight at date $p$ is $w_p(s)=s^{-2}P_p(s)^{-2}$. For the unmarked trace $M_p$ of Note 174h,
$$
 M_p=\sum_{s\;\mathrm{odd}} w_p(s)=\sum_{a\;\mathrm{odd}} F_p(a)/a^2,
 \qquad M_p-M_{p+1}=\sum_{s\;\mathrm{odd}}\delta(A^p s) w_p(s).
$$
Here $F_p(a)$ is the squared gain sum of inverse words stopped at the $p$th odd inverse. Define the marked loss
$$
 L_p=\sum_{a\;\mathrm{odd}>1}\frac{\delta(a)}{a^2}
       \sum_{\substack{w\text{ legal at }a,\;p\text{ odd inverses}\\ B_w>4a/5}}g_w^2. \tag{5}
$$
It is nonnegative and at most $M_p-M_{p+1}$ by the positive integer source bijection (4) of Note 174h, namely $g_w^2/a^2=w_p(s)$. This gives the decreasing combined trace
$$
 \boxed{D_p=M_p+\sum_{i<p}L_i,\qquad 0\le D_{p+1}=D_p-(M_p-M_{p+1}-L_p)\le D_p\le Z_2.} \tag{6}
$$
We compute its limit exactly by partitioning the sources, not by assuming every source type occurs. All series admit nonnegative interchanges and the initial mass is finite.

* For a source reaching 1, no mark at $a>1$ is possible by (4), and $w_p(s)\to0$ from the repeated factor at 1. Its limiting contribution to (6) is zero.
* For an escaping source, every odd site is distinct, $P_p(s)<5$ by (1), and $w_\infty(s)=s^{-2}P_\infty^{-2}\ge 1/(25s^2)$. There is no mark, so that is its limiting contribution.
* For a source eventually entering an additional cycle, let $\tau(s)$ be the first $p$ with $P_p(s)>5$. It is finite. All marked endpoints are on that cycle and none is 1. From this date onwards the marked loss is the entire weight difference $w_p(s)-w_{p+1}(s)$. Its sum is exactly $w_{\tau(s)}(s)$ because $w_p\to0$ on cycling. The crossing overshoots by at most the correction factor $10/9$ (all departing odds are at least 3), so $5<P_\tau\le50/9$. Its limiting contribution is between $(9/50)^2/s^2$ and $1/(25s^2)$.

Consequently, with $J=\sum_{s\text{ odd fails to reach }1}s^{-2}$,
$$
 \boxed{\left(\frac9{50}\right)^2 J\le D_\infty\le J,\qquad
       D_\infty=0\iff\text{every positive integer reaches 1}.} \tag{7}
$$
The upper bound follows because each source's term is at most its initial weight. The positive initial weight on *every* odd integer ensures that a single failing source suffices, and any even failure has an odd part that fails. Equation (7) is an exact scalar criterion for both obstructions at once, unlike the old unmarked trace. We do not presently have an analytic upper bound tending to zero for $D_p$.

For finite computation the contribution of a sampled source to $D_p$ is still $w_p(s)$ if it has no mark at a target above 1. If it has marked above 1 by this date, its contribution is fixed at the weight at its first mark, by the same telescoping (including $w_p$ at the terminal date). Thus it can be computed by forward finite prefixes without deciding whether any unmarked source eventually reaches 1. The omitted contribution for odd sources greater than any odd cutoff $B'$ is at most $1/(2B')$, **uniformly in both p and the number of accumulated marks**. This is again a finite-stage uniform error bound, not a uniform convergence rate for the limit in (7).

## 4. Affine-word form: at most one positive lift can carry a mark

Work on the squared-gain gap probability $P_*(e)=3/4^e$, $e\ge1$. For the first $p$ independent gaps $e_i$ put $h_i=e_1+\cdots+e_i$, $g=3^p2^{-h_p}$, $B_p=\sum_{i=1}^p3^{i-1}2^{-h_i}$. The residue label $Z_p=B_p\bmod3^p$ is well-defined (the denominator is a power of two); let $a_p$ be its least positive **odd** representative in $[1,2\cdot3^p)$. All positive odd targets legal for the given word are $a_p+2\cdot3^p k$, $k\ge0$. The word probability is $3^{-p}g^2$.

By the all-one-gap bound $B_p\le(3/2)^p-1$. A mark entails $a<(5/4)B_p<2\cdot3^p$, including for $p=0$ where there is no mark. Hence at most **one** odd positive lift is eligible, and it is exactly $a_p$. Positivity of the actual inverse endpoint gives $B_p<a_p$ automatically. Equation (5) becomes a finite-prefix, real-ternary expectation
$$
 \boxed{L_p=3^p E_*\!\left[\frac{\delta(a_p)}{a_p^2}\,1_{\{a_p>1,\;B_p>4a_p/5\}}\right].} \tag{8}
$$
Every gap word has positive probability, so $L_p>0$ at some finite $p$ is equivalent to an actual additional cycle, by (4). In particular, a zero marked probability at each $p$ is stronger than observing no marks in any finite collection of words. Formula (8) requires no maximum over histories or separate cycle labels. The unmarked $M_p$ is the positive odd lift sum $3^p E_*\sum_{k\ge0}(a_p+2\cdot3^p k)^{-2}$ of Note 174h; (6) therefore combines two explicit observations of the same affine gap process. The real condition in (8) concerns the finite prefix offset $B_p$, not the ternary series evaluated as a real number in an arbitrary way.

For an additional cycle with odd period $r$ and lap correction $c>1$, a mark occurs from any cycle vertex after at most $r(1+\lfloor\log5/\log c\rfloor)$ odd departures. This is finite but generally not a useful bound for arbitrarily large cycles. If all sites of an observed word are above a floor $m>1$, then a mark also requires $p\log(1+1/(3m))>\log5$, so our cutoff is not a short-depth cycle exclusion. With the additional published verification through $2^{71}$ any marked extra cycle must lie outside that range; this optional input is not needed for (7) or (8).

## 5. Reproducible controls and limitations

Run `python collatz/checks/marked-gain-trace.py`. It imports only the finite grid routines in the existing neighboring `odd-unit-packing.py`; it uses its own cutoff $M=20$ and recomputes the logarithmic comparisons and low-start correction cap. The three grids visit 27,555 points. The local replay certifies 524,288 positive odd seeds below $2^{20}$ and 832,481 newly stored exact odd-map edges. The largest low-start pre-1 correction is below 1.254; the proof uses the rational upper 63/50. The high and low bounds together give the strict product upper 4.914. This certificate deliberately does **not** import the earlier $2^{71}$ finite-verification hypothesis.

An independent inverse gap enumeration through six odd moves, with gaps 1–6, replays 111,972 positive endpoints including 55,986 additional lifts. All extra lifts are unmarked at correction threshold five, and exactly one genuine marked canonical representative in this finite array is 1 (the six repetitions of the gap 2). It checks the exact affine identity and forward exponent recovery for every enumerated endpoint. A preliminary weaker-cap test at $6/5$ did not produce a distinct marked example in this particular finite sample; changing the *illustrative* cap to $21/20$ yields 422 marks, of which 234 with endpoint greater than 1 have distinct departing sites. The main cutoff five and its proof are unchanged. The finite enumeration is not a certificate that no other marks exist outside it.

A forward finite-source trace through date 128 replays 264,192 updates from the odd starts through 4,095. All 196,489 marks in these data are at 1. At depth 128 the combined trace lies in the exact rational enclosure with decimal summary $[2.98049044\cdot10^{-18},\;0.000122100122101]$, whose upper is dominated by the missing-source allowance $1/(2\cdot4095)$. A separate synthetic deterministic graph with an absorbing 1, a 5–7 cycle, an independent exponentially increasing ray, and incoming branches checks the marked telescoping and positive residual on both present failure types through 903 rational updates. The synthetic cycle is explicitly **not** a Collatz cycle; it exercises a branch that cannot be sampled from a known actual counterexample. The finite bound and proof do not give a convergence rate with $D_p\to0$ and do not establish the absence of the marks in (8). No Lean executable was available in this run. Neither the cited formal results nor this working derivation constitutes an independently verified complete proof or disproof of the conjecture.
