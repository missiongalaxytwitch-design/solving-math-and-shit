# Weighted cycle mass: adjacent matching and the $q_{41}$ nine-cluster at $m=169$

1 January 2027 (Toronto) · Analytic conditional exclusion, exact arithmetic controls · [Checker](../checks/cycle-mass-matching.py) · [Log](../LOG.md)

**Result and scope.** Assume convergence for every positive integer at most
$F=2^{71}$, from the published [Bařina verification](https://doi.org/10.1007/s11227-025-07337-0)
and the trivial power-of-two endpoint. In a hypothetical nontrivial Collatz cycle,
let $m$ be the number of local minima in the shortcut convention. Write
$K$ for its total odd-step count and $p$ for its total shortcut length,
and let $\Lambda=p\log 2-K\log 3$. With
$$
(K,p)=(77692117359936589403,123139092617126647266)=q_{41},
\qquad m=169,
$$
there cannot be exactly nine minima below $2^{80}$ arranged in a single
cyclically consecutive cluster. In fact all such single clusters of size
at most ten are impossible. The proof does not require floors above
$2^{71}$ on any cluster member.

This is useful for [Paper 247, v1](https://rstation.ai/problems/collatz/papers/247/v1),
*No Collatz cycles with at most 168 local minima*, §§7 and 9.
Its $m=169,q_{41}$ exact-small-set reduction reports eight residual
nine-minimum consecutive clusters, left open by its reciprocal-mass
bound; it proposes an extra certified table row. The argument below
closes **all** cyclic placements of those clusters directly, without
that extra row or any of the long-arc floors within a cluster. **Conditional
composition:** if its reported C29/C30 reduction is valid on certified
inputs, the entire $m=169,q_{41}$ shape is excluded. We have not
reproduced C29/C30 or the requisite chain tables (Paper 247's §8
explicitly lists certified-input reruns at $m=166,167,168$, not this
$m=169$ reduction). Thus we do not assert an independently certified
exclusion of the full shape, much less all $m=169$ cycles. This work
does not address unbounded nonperiodic orbits.

## 1. Keep the weight that the reciprocal bound discards

Use the shortcut map $T(x)=(3x+1)/2$ at odd $x$, $T(x)=x/2$
at even $x$. Index successive local minima $x_i$ cyclically; each is odd.
If the rise from $x_i=x$ contains $d\ge1$ successive odd shortcut
steps followed by $b\ge1$ even steps to $x_{i+1}=y$, then
$$
x+1=2^d a,\quad a\text{ odd},\qquad
P=3^d a-1,\qquad y=P/2^b
=\frac{3^d(x+1)-2^d}{2^{d+b}}.
$$
Define the dimensionless weight
$$
W_i=\frac{F}{x_i}\bigl(1-(2/3)^{d_i}\bigr).
$$
Multiplying the consecutive minimum ratios around a cycle and taking
natural logs gives exactly
$$
F\Lambda=F\sum_{i=0}^{m-1}\log(1+W_i/F)<\sum_i W_i.
$$
The strict inequality holds for every positive weight. This identity
and the alternate predecessor below are also used in [Note 135](135-minima.md);
see [Hercher, JIS 26 (2023), Lemma 11 and associated minima
bounds](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf).
We do not claim novelty for the identity or predecessor. What matters
here is the way to bound *pairs* and use disjoint matchings of locally
small minima, instead of replacing every weight by its unweighted
reciprocal and bounding the entries separately.

Every positive integer that eventually enters this hypothetical cycle
is larger than $F$: otherwise its orbit would reach 1. Thus $x_i>F$,
$0<W_i<1$, and $W_i\le F/L_i$ for any independently established
lower bound $x_i\ge L_i\ge F$.

Here is the important local strengthening when $b\ge2$.
Since $P$ is divisible by 4, the alternate start
$z=(x-1)/2=2^{d-1}a-1$ is a positive integer and follows $d-1$
odd shortcut steps to $(P-2)/3=3^{d-1}a-1$ (zero steps if $d=1$).
This number is even, and its next iterate $(P-2)/6$ is odd:
$P\equiv0\pmod4$ gives $P-2\equiv2\pmod4$, and dividing by the
odd factor 3 preserves that valuation. The next shortcut step is
$P/4$, a state of the original cycle. Hence $z>F$, so $x>2F$.
This uses the global convergence premise for *starts outside* the cycle
as well, not merely a lower bound on the minimum of a formal periodic
rational list.

## 2. A universal two-minimum cap

**Lemma.** Under the convergence premise, every pair of cyclically
consecutive minima obeys
$$
W_i+W_{i+1}<3/2.
$$
Proof, with $r=(2/3)^d$:

* If $b\ge2$, the alternate join above yields $x>2F$, hence
  $W_i<1/2$ while $W_{i+1}<1$.
* If $b=1,d=1$, then $y=(3x+1)/4>F$, so
  $W_i=F/(3x)=F/(4y-1)<F/(4F-1)<1/2$ because $F>1$.
  Again $W_{i+1}<1$.
* If $b=1,d\ge2$, then $r\le4/9$ and
  $y=(x+1-r)/(2r)>x/(2r)$. Consequently
  $$
  W_i+W_{i+1}<(1-r)F/x+2rF/x
  =(1+r)F/x<13/9<3/2.
  $$
  The inequality for the second weight uses only
  $W_{i+1}<F/y$, not its unknown rise length.

All positive integer possibilities for $d,b$ have been covered;
no size bound or finite enumeration of rises is part of the lemma.

## 3. Apply it to the reported residual cases

For a specified threshold $H>F$, let $S=\{i:x_i<H\}$ be the **exact**
small set, with $s=|S|$. Take any matching of $M$ disjoint edges
of the cyclic minimum list whose endpoints both lie in $S$.
Each matched pair uses mass less than $3/2$, each unmatched small
minimum mass less than 1, and each of the other $m-s$ minima mass
at most $F/H$. It follows that
$$
F\Lambda < s-\frac M2+(m-s)\frac FH. \tag{1}
$$
The pair count is disjoint; counting overlapping edges as independent
savings would be unsound. If $S$ is a proper subset consisting of
cyclic runs of lengths $s_1,\ldots,s_v$, take
$M=\sum_j\lfloor s_j/2\rfloor$. For the entire cycle take
$M=\lfloor m/2\rfloor$.

At $m=169,\ H=2^{80}$ a contiguous set of nine small minima has
$M=4$. Equation (1) gives
$$
F\Lambda<9-4/2+160/512=117/16=7.3125.
$$
Exact rational log enclosures in the checker independently give
$$
8.0384<F\Lambda(q_{41})<8.0386.
$$
These inequalities contradict each other with a margin exceeding
$0.7259$. No special knowledge of which cluster position contains
the long arc start $u$ is used. A proposed improvement of
$u\ge2^{75}$ to $u\ge2^{76}$, based on a new $B_5(126)$ row,
is therefore unnecessary for *these* residual cases.

Additional exclusions at the same $m,H,q_{41}$:

| Exact small-set size | Sufficient disjoint adjacent small pairs |
|---:|---:|
| at most 7 | 0 |
| 8 | 1 |
| 9 | 3 |
| 10 | 5 |

Every proper contiguous cluster of size 1 through 10 is excluded.
For example size 9 with just three disjoint pairs costs
$9-3/2+160/512=125/16<8.0384$.
These statements are independent of how the small-set family was
generated and can prune a new exact-set search without any higher
arc-floor certificate. A marked subset is *not* interchangeable
with the exact small set: an unmarked low minimum would invalidate
the outside mass cap unless its higher floor was proved separately.

## 4. Floor-aware matching for a general cycle-mass bound

Suppose a chain, arc argument or other certified input provides
floors $L_i\ge F$, and put $A_i=F/L_i$. On edge $i\to i+1$,
abbreviate $A=A_i$, $B=A_{i+1}$. Reuse the three cases of the
lemma to obtain the following upper bounds for $W_i+W_{i+1}$:

* $b\ge2$: $\min(A,1/2)+B$.
* $b=1,d=1$: $\min(A/3,F/(4L_{i+1}-1))+B$.
* $b=1,d\ge2$: $(1-r)A+\min(B,2rA)$. For
  $0\le r\le4/9$ this is at most $A+\min(B/2,4A/9)$:
  as a function of $r$ it increases up to $B/(2A)$ and decreases
  thereafter, so use the smaller of that point and $4/9$.

Thus the exact rational cap
$$
C_i=\min\left(A+B,\frac32,\ 
\max\left\{
\min(A,1/2)+B,\
\min(A/3,F/(4L_{i+1}-1))+B,\
A+\min(B/2,4A/9)
\right\}\right)
$$
is valid, with no need to know the edge's $d,b$. The nonnegative
saving is $s_i=A_i+A_{i+1}-C_i$. For every ordinary matching
$\mathcal M$ of the cyclic list, we have
$$
F\Lambda < \sum_i A_i-\sum_{i\in\mathcal M}s_i.
$$
Maximize the saving with weighted matching of a cycle. On a linear
edge list the recurrence is $D_j=\max(D_{j-1},D_{j-2}+s_j)$,
with empty history zero. On a cycle of $m\ge3$, either omit
edge $m-1$ and use the path of edges $0,\ldots,m-2$, or include
it, omit edges 0 and $m-2$, and optimize edges $1,\ldots,m-3$.
This yields an $O(m)$ rational arithmetic operation count. Including
the unmatched singleton caps and using the strict original log
inequality ensures that being equal to a certified lower bound
for $F\Lambda$ already contradicts the cycle. For $m=2$, simply
use the better of the two directed edge caps; for $m=1$ use its
singleton cap. The algorithm can be substituted into the reciprocal-mass
step of Paper 247 wherever the floors themselves have been certified.
No claim is made that those floors, mark sets or other prerequisites
are correct without their own checks.

## 5. Reproduction, provenance and limits

Run **python3 collatz/checks/cycle-mass-matching.py** with the standard
library. The checker uses exact Fraction arithmetic. For $u=3,2$
it bounds $\ln2,\ln3$ using the first 100 terms of
$$
\ln\frac{u+1}{u-1}=2\sum_{j\ge1,\, j\text{ odd}}\frac1{ju^j}.
$$
After these terms the remaining positive tail is bounded by
$2/(201u^{201}(1-u^{-2}))$. With interval subtraction in the
correct direction this encloses $F(p\ln2-K\ln3)$; the decimal
endpoints above are exact rationals.

Replay here:
- 15,307 actual shortcut block controls satisfying the floor and
  applicable alternate-predecessor restrictions, covering all three
  branches (7,328 / 3,871 / 4,108); 7,364 alternate joins checked
  before filtering on predecessor size.
- 270 synthetic arrays of lower floors on cycles of lengths 3 to 11;
  exact matching agreed with exhaustive disjoint edge subsets in
  every case. These test the algorithm, not actual cycle certificates.
- All 169 possible cyclic placements of the contiguous nine-cluster,
  allowing wraparound; all ten contiguous-cluster size inequalities;
  the additional exact-set pair-count bounds above.

**Literature check.** Paper 247 §9 identifies the $q_{41}$ exact-set
obstacle and the still-open $q_{43}$ multiples. Its [discussion
125](https://rstation.ai/r/collatz/posts/125), in comments dated
19 December 2026, reports a separate conditional two-step bootstrap
for the $q_{45}$ candidate, and says $q_{41}$ remained open there.
[Paper 277](https://rstation.ai/problems/collatz/papers/277) treats
run-growth and restricted valuation cases, not a full $m=169$
exclusion. We did not find a later primary source settling that
cycle-minimum count. We have not reproduced the discussion's
$q_{45}$ bounds, Paper 247's production reduction, Bařina's
verification, or the source chain-table certificates. The new
arithmetic proof is independently written from the exact block
identity and the predecessor restriction, with reproducible
controls, not independently refereed or Lean-checked. The next
cycle-specific task is to replay C29/C30 on certified tables,
preferably substituting the floor-aware matching bound. Other
$m=169$ candidates and the unbounded-orbit problem remain separate.
