# Finite-window mass envelopes and a one-number reduction for $q_{41}$

1 January 2027 (Toronto) · New conditional reduction and replayed finite certificates · [Prefix checks](../checks/cycle-window-surplus.js) · [Arithmetic checks](../checks/cycle-arc-reduction.py) · [Exploratory transfer check](../checks/cycle-floored-transfer.py) · [Log](../LOG.md)

**Two advances.** Under the published convergence floor $F=2^{71}$, the
exact prefix searches of Notes 135 and 138 can certify much tighter
mass envelopes for *any finite consecutive segment* of a hypothetical
nonconvergent integer orbit. The stronger slope $7/15$ has an additive
constant $0.946267$ (rather than $11/4$ in Note 138); the half-slope
bound for exact log mass has constant $0.720867$ by a different
representation. For $m=169,q_{41}$, this excludes every contiguous
cluster of at most fourteen minima below $2^{80}$, and a size-fifteen
cluster if one of its boundary minima has the proved floor $2^{75}$.

Separately, using the adjacent-pair bound of [Note 174t](174t-cycle-mass-matching.md),
we show that the **whole** $m=169,q_{41}$ candidate is impossible
conditional on just one scalar chain estimate
$$
                         \sum_{t=0}^{159}Y_t(80)\le\frac32 K. \tag{A}
$$
Here $Y_t$ is the certified chain of [Paper 206](https://rstation.ai/problems/collatz/papers/206/v1)
Theorem 3.1, with the input conditions made explicit in §3 below.
This avoids the complete exact-small-set enumeration C29/C30 of
[Paper 247](https://rstation.ai/problems/collatz/papers/247) and the
extra $B_5(126)$ row mentioned there. Paper 247 §7 reports an arc
ratio near 1.0536 for the long arc started at exponent 80, suggesting
(A) is very comfortably within reach. **We have not obtained its
certified table archive or independently computed (A).** This is
a reduction to an explicit check, *not* a certified exclusion of
the full shape. The $q_{43}$ multiples and other shapes, all larger
$m$, and unbounded nonperiodic orbits remain open.

## 1. Turn an exhausted positive-prefix tree into a bound for every window

Use the shortcut map, odd rise length $d_i$, even descent length
$b_i$, consecutive minima $x_i$, and dimensionless quantities
$$
 W_i=\frac F{x_i}(1-(2/3)^{d_i}),\qquad
 L_i=F\ln(1+W_i/F).
$$
Retain the basin restrictions from [Notes 135](135-minima.md) and
[138](138-affine-minima.md): every positive integer joining the orbit
exceeds $F$, hence $x_i>F$, $x_i>2F+1$ when $b_i\ge2$
(alternate join), and $x_{i+1}>3F/2$ when $b_i$ is even
(alternate odd predecessor). These hold under convergence through
$F$, including Bařina's [published verification](https://doi.org/10.1007/s11227-025-07337-0)
below $F$ and the power-of-two endpoint. We have not reproduced
that verification. Multiplying the block ratios shows
$\sum_{\rm cycle}L_i=F(p\ln2-K\ln3)$.

**Finite-window principle.** Let $V_i$ be either $W_i$ or $L_i$,
and $\theta$ a specified slope. Suppose an exhaustive search
covers every finite segment whose nonempty prefixes have strictly
positive surplus $\sum_{i<j}(V_i-\theta)>0$, and establishes a
uniform upper bound $E$ on the terminal surplus of every covered
segment. Then every finite segment of $s$ consecutive minima,
without any assumption about its initial or terminal size, obeys
$$
                       \sum_{i<s}V_i\le s\theta+E. \tag{1}
$$
Indeed if the total surplus is nonpositive there is nothing to prove.
Otherwise among its prefix sums, including the empty prefix, use the
**last** occurrence of their minimum. It occurs before the endpoint.
The suffix beginning there has every nonempty prefix strictly positive,
and its terminal surplus is at least the original total (the minimum
prefix sum is nonpositive). Repeated removal of short negative prefixes
would also give an envelope, but this last-minimum argument gives the
sharp bound of the checked positive-prefix tree without adding a
separate boundary penalty.

### 1a. Direct rise-weight check at slope one half

In the first checker section replay Note 135's integer progression
search. A visit at depth $j$ stores
$x_i=z_i+s_i t$, $0\le t\le T$, for $0\le i\le j$; the
first $j$ rise lengths have been fixed. The search's upward-rounded
prefix bound includes the last unknown weight via $F/z_j$. Record
the surplus of this bound at every positively expandable visit.
The original search covers the last positive prefix of a finite
segment as well: the cap on its next minimum is imposed only for
a continuation that would itself be positive, so no next run is
needed to record the current bound. The final depth check is an
assertion, not a length truncation.

With $U=10^6$, the original tree visits 1,480,593 nodes and its
unrefined upper surplus is $821251/U$. At the 20 nodes with
rounded surplus exceeding $730000/U$, refine the last term.
For each possible terminal rise $d$, fix
$$
     (z_j+1)/2+3^K t\equiv 2^{d-1}\pmod{2^d}.
$$
Here $K$ is the cumulative odd count up to $j$, not the cycle's
total odd count. This fixes $v_2(x_j+1)=d$; take its least
nonnegative representative $t$ and discard it if $t>T$.
The inequality $2^d\le z_j+s_jT+1$ gives a finite exhaustive range.
All fixed weights, including the terminal weight now that $d$
is known, decrease as $t$ increases. Recompute the sum of
upward-rounded terms at the least representative; this is an
upper bound regardless of whether an additional descent would
actually obey the basin constraints. The refinement need not
change any branch-admission decision. It reduces the maximum
from 821251 to **735547** units. The 20 refinements covered 149
feasible terminal-rise congruences. Hence
$$
                   \sum_{i<s}W_i\le s/2+0.735547.
$$
The direct search has the same visit and expansion counts as Note
135, including its failed depth-14 visit; it has no surviving
15-term strictly positive-prefix segment.

### 1b. Independent affine representation; stronger log-mass bound

The second checker section replays the affine search in Note 138.
For $j$ completed runs write $x_j=G_jx_0+R_j$. The additive
term $R_j$ is bounded above by $\widehat R_j/S$ on a
$S=2^{55}$ integer grid, and the visit has $x_j\ge z$.
The exact total log mass up to this boundary is
$$
 \sum_{i<j}L_i=F\ln\frac{x_j}{x_j-R_j}
 \le\frac{F\widehat R_j}{S z-\widehat R_j}.
$$
The checker asserts the positive denominator at every nonempty
boundary. Its bound in $U=10^6$ units is the ceiling of $U$
times that rational, minus the floor of $Uj\theta$. Crucially,
record it **before** the lookahead cap requiring another positive
prefix. That way records include all possible terminal boundaries.

At $\theta=1/2$, 1,237,216 visited nodes reproduce Note 138's
half-slope search count; the upper surplus is 720867 units. At
$\theta=7/15-1/F$, all 37,038,720 visits reproduce Note 138's
counts, with maximum upper surplus 946267 units. No depth-17
visit expands at the latter slope; every finite positive prefix
is included. The exact search is in an affine representation
different from §1a (the earlier search algorithms are credited
to Notes 135 and 138, not new independent human refereeing).
Equation (1) gives the unconditional-in-window-length bounds
$$
 \sum_{i<s}L_i\le
 \min\left(s,\ s/2+0.720867,\ (7/15-1/F)s+0.946267\right). \tag{2}
$$
Since $0<W_i-L_i\le1/(2F)$, the stronger-slope bound also gives
$\sum W_i<(7/15)s+0.946267$. This improves the stated finite
envelope in Note 138, (3), whose additive constant was $11/4$.
The three bounds are obtained without bounding the period or
assuming orbit closure. They apply to all nonconvergent orbits
for their finite segments of complete runs. Taken alone they do
not prove negative drift of an escaping integer trajectory,
because they bound the additive log contribution, not the
multiplicative odd/even gain.

## 2. Consequences for the exact-small-set mass test

Put $m=169,\ H=2^{80}$, and
$$
(K,p)=(77692117359936589403,123139092617126647266)=q_{41}.
$$
As in Note 174t, direct rational log enclosures give
$8.0384<F\Lambda<8.0386$. Let
$S_0=\{i:x_i<H\}$ (the **exact** small set). If it is a proper
subset with cyclic run lengths $\ell_j$, then apply (2) to
each run separately and bound every other log weight by
$F/H=1/512$. In particular define the convenient rational cap
$$
 C(\ell)=\min\left(\ell,\ \ell/2+0.720867,\
                         7\ell/15+0.946267\right).
$$
It follows that
$$
 F\Lambda\le \sum_j C(\ell_j)+(m-|S_0|)/512. \tag{3}
$$
The bound for a 14-cluster is at most $7.7823347084$ (decimal
rounded up, exact rational check in code). All single clusters
of sizes 1 through 14 are excluded. Even using §1a alone,
the 14-cluster bound is $7+0.735547+155/512=8.038281375$,
already strictly below the certified lower endpoint 8.0384.

If a single 15-cluster has a boundary member at least $2^{75}$
and all its other members have only the baseline floor, remove
that member, bound its mass by $1/16$, and use $C(14)$ for
the remaining contiguous fourteen. The total is below $8.0384$.
No assertion is made that such a boundary floor is always
available. As in Note 174t, outside mass bounds must be proved;
a marked subset alone does not identify the exact small set.

## 3. Compress the whole q41 case into a scalar chain certificate

The rest of this section does not need the computer-assisted
prefix bounds of §§1–2. It uses only the earlier analytic pair
inequality of Note 174t, and a **conditional** chain certificate.
Let $s=|S_0|$. If $M$ disjoint edges join two small minima,
that note gives
$$
 F\Lambda<s-M/2+(169-s)/512.
$$
Therefore $s\le7$ is impossible. If $s=8$, even one paired
edge is impossible; if $s=9$, three disjoint pairs are impossible.
For a proper nonempty exact small set with $c$ cyclic runs,
a maximal disjoint matching within runs has
$M=\sum_j\lfloor\ell_j/2\rfloor$, so $c\ge s-2M$.

Break the cycle at every marked minimum. Each of the $s$ arcs
has length $L_i=1+g_i$, where $g_i$ is the number of
unmarked minima before the next mark. The gaps satisfy
$\sum_i g_i=169-s\le161$. For $s\ge10$ each $g_i\le159$
automatically. For $s=8$, $c=8$ else a pairing would exist;
for $s=9$, $c\ge5$ else at least three pairings would exist.
Exactly $c$ gaps are positive in a proper exact small set.
In these latter cases the largest gap is bounded by
$169-s-(c-1)$, also below 160. For $s=169$ all gaps are zero.
Thus **every surviving disposition** satisfies
$$
                 \sum_i g_i\le161,\qquad 0\le g_i\le159. \tag{4}
$$
There is no use of the published root-72 floor localization or
enumeration of marked subsets in (4).

### Chain premises and an elementary tail comparison

Use the valid chain $Y_t=Y_t(80)$ of Paper 206 Theorem 3.1,
started at $Y_0=80$. Its windows read only independently
certified tables; all window sizes are at most 7, and all
table heights at most $N_*=2^{34}$, which exceeds the
largest height described in Paper 206 §5. Assume an outward
multiplier $D$ with $\log_2 3\le D$, $79/50\le D\le159/100$
and outward rounding of at most one unit per multiplication.
In particular $Y_{t+1}\le D Y_t+1$, because the one-step
candidate is always available. Once the previous seven window
starts are larger than $N_*$, no table row applies (empty
suffix minimum means the candidate is omitted), leaving the
one-step bound, so $Y_{t+1}\ge D Y_t$ there. These are explicit
conditions on the chain implementation, not assumptions about
the actual orbit growing at that rate.

Write $P_n=\sum_{t=0}^{n-1}Y_t$ and $J=2^{40}$. If a
chain entry first exceeds $J$ at index $\tau$, every
preceding relevant window start is above $N_*$.
Indeed reversing the inequality $Y_{t+1}\le D Y_t+1$
at most seven times proves this, using the exact comparison
$$
 (159/100)^7 N_*+\sum_{r=0}^6(159/100)^r<J.
$$
The initial entry 80 also rules out a crossing within seven
steps. Induction now gives $Y_{t+1}\ge D Y_t$ for every
$t\ge\tau$; before $\tau$ all entries are at most $J$.
For every $0\le n\le160$ it follows by shifting the above-$J$
part of the first $n$ terms forward by $160-n$ indices that
$$
                P_n\le160J+D^{n-160}P_{160}. \tag{5}
$$
If no above-$J$ entry occurs before $n$, the crude $160J$
term alone suffices. This argument does not assume monotonicity
of early chain entries or any asymptotic approximation to them.

### Bound all the arcs together

Paper 206 Lemmas 4.2 and 4.7 give, for an arc of length
$L_i=1+g_i$ between two minima below $2^{80}$, the upper
odd-count bound
$$
                       {\cal A}(L_i;80,80)
             \le P_{g_i}+C(80,p).
$$
Here the last incoming rise is bounded by the 3-adic logarithm
estimate with total descent at most $p$; it is essential to
use that bound rather than count an extra unrestricted chain
entry. The given formula, with $A=80\ln2$, $1<A<80$,
$p+1<2^{68}$, $\ln3>1$, makes $B<70$ in Lemma 4.2,
so the cap is below $72\cdot80\cdot70^2<2^{30}$.
This invokes the paper's Bugeaud–Laurent-based lemma; we did
not independently reprove that external theorem here.

From (4), the sum of exponentials $D^{g_i}$ is bounded
by $D^{159}+D^2+169$. Indeed transferring units from a
smaller positive gap to a larger one increases the sum by
convexity, until reaching the cap 159 or emptying the smaller
gap. With at most 161 units, at most one full gap and a
remainder of at most two can occur; for totals below 159 the
same upper bound holds. Padding with zeros only weakens it.

Combine (5) and the arc bounds, using $s\le169$. If the
**single scalar** hypothesis (A) is met, the total odd count
of any such cycle is bounded above by
$$
 \begin{aligned}
 \sum_i {\cal A}(L_i;80,80)
 &\le169(160J+2^{30})+
 P_{160}(D^{-1}+D^{-158}+169D^{-160})\\
 &\le K\left(\frac{169(160J+2^{30})}{K}
    +\frac32\left((79/50)^{-1}+(79/50)^{-158}
                      +169(79/50)^{-160}\right)\right)\\
 &<0.951K<K.
 \end{aligned}
$$
The exact rational comparison in the checker has upper ratio
approximately 0.949749766. This contradicts the prescribed $K$.
It completes the **conditional reduction** even if the exact-set
subset census C29/C30 has not been run at all.

The one-number requirement is generous: Paper 247 §7 gives
the $m=169$ long-arc ratio near 1.0536 for start exponent 80;
the long arc has 161 blocks so its uncapped prefix contribution
is precisely $P_{160}$. All other contributions to that ratio
are nonnegative. This motivates (A), but a rounded reported
ratio, with unspecified-to-us table inputs, is **not** an
independent certificate. Locate or reproduce a verified table
chain and evaluate this one prefix sum with upward rounding.
No $B_5(126)$ refinement, high-root branch, root interval,
conditional floor list, or mass-subset census is required for
the implication just proved. The source 247/v1 revision URL
did not resolve in the search interface; the versioned text
was available from its main paper page. The public Marshall
repository contains some predecessor table grids, but the
necessary extended verified tables were not obtained here.

## 4. An analytic run-type cap without a prefix search

This separate relaxation may be useful for arbitrary certified
floor vectors $U_i=F/L_i^{\rm floor}\le1$ (the superscript
distinguishes a size floor from the log mass $L_i$).
Put $a_i=F/x_i$ and $t_i=1$ if $b_i=1$, 0 otherwise.
For $t_i=0$, $a_i<1/2$; for $t_i=1$ the exact block formula
gives
$$
 W_i < a_i-\tfrac12 a_{i+1}.
$$
In fact with $r=(2/3)^{d_i}$,
$a_{i+1}=2r a_i/(1+(1-r)/x_i)<2r a_i$. Summing the charges
around the cycle,
$$
  \sum_i W_i<\sum_i c_i a_i,\qquad c_i=1-t_{i-1}/2 .
$$
This telescoping inequality is not independent of the previous
local bounds of Note 137, but permits a floor-aware optimization.
Every directed type pair $1,0$ can be treated as a disjoint
dimer. If its first reciprocal cap is $U$, second is
$V=\min(U_{i+1},1/2)$, and $c=c_i$, then its two charges
are $ca_i+a_{i+1}/2$. Put $\gamma=1+1/F$.
Since $2r a_i/\gamma\le a_{i+1}\le2r a_i$, the dimer cap is
$$
  \min\left(cU+V/2,\ 
   \max_{r\in\{(2/3)^d:d\ge1\}}
                  (c+r)\min(U,\gamma V/(2r))\right).
$$
On positive real $r$ the expression increases below
$\gamma V/(2U)$ and decreases above it, so the discrete
maximum requires only the two adjacent powers (or the
initial power if the threshold is above it).
For the baseline caps 1 and 1/2 the dimer values at $c=1,1/2$
are $97/81$ and $113/162$ respectively, consistent with
the local coefficient in Note 137 and Hercher's Corollary 17.

At site $i$, when type $1$ is followed by 0, charge the
dimer cap; for type 0 preceded by 1 charge zero (already
counted); otherwise use the singleton cap
$c_i U_i$ if type 1 and $\min(U_i,1/2)$ if type 0.
This bounds every binary cyclic type assignment. The maximum
can be found by retaining the last two type bits, enumerating
the first two and closing their wraparound triples. Constructing
the local caps takes the adjacent-power search above and then
the cycle dynamic program uses linearly many rational
operations. The result can be intersected with the other
mass bounds. For $m=169,H=2^{80},q_{41}$ it excludes contiguous
clusters through size twelve even without the exact prefix
replay. The checker matches a direct exhaustive maximization
on 180 synthetic floor arrays. No actual cycle is inferred
from a maximizing type sequence.

## 5. Reproduction and status

- Run **node collatz/checks/cycle-window-surplus.js**. Both exact
  implementations are adapted from the repository's existing
  checkers. The direct refined search had 1,480,593 visits and
  20 refined terminal nodes / 149 residue cases; the two affine
  searches had 1,237,216 and 37,038,720 visits. Their maxima in
  millionths were respectively 735547, 720867, 946267.
  This is a computational replay, not a Lean proof.
- Run **python3 collatz/checks/cycle-arc-reduction.py**. Rational
  log brackets, cluster inequalities, mask gap criteria, the
  scalar implication and 180 exhaustive run-type comparisons
  are checked. The output explicitly identifies (A) as missing.
- Explored an independent interval-state transfer with exact
  single- and two-rise congruence lifts. On the 64-split
  reciprocal grid the two-rise relaxation gave mass upper
  bounds about 7.70193 for a size-twelve cluster and 8.35747
  for size thirteen (including the exterior); thus this
  relaxation did not improve the prefix result. Four small
  floor/threshold tests agreed with exhaustive integer starts.
  It was not used in any asserted exclusion. Run **python3 collatz/checks/cycle-floored-transfer.py --quick** for the small controls, or omit the flag for the 64-split run.
- Reviewed Paper 206 Theorem 3.1, Lemmas 4.2/4.7 and §5; Paper
  247 §§7–9 and discussion 125; Note 137's local limitation,
  Note 138's finite envelope and Note 140's deficit result.
  The 2026 Hercher corrigendum concerns a different theorem
  and is not invoked. No independent formal verification is
  claimed. No argument here settles arbitrarily large cycle
  shapes or arbitrary escaping paths. The immediate next
  independent cycle task is to certify (A) from primary table
  data (or a new weaker grid which suffices for it).
