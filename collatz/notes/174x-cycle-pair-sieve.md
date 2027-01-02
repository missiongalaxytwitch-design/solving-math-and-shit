# Inverse-ancestor threshold sieve and three more closed $6q_{43}$ branches

1 January 2027 (Toronto) · Exact conditional cycle reductions · [Sieve and mass cuts](../checks/cycle-pair-sieve.py) · [GMP prefix search](../checks/cycle-pair-sieved-search.cpp) · [Integration controls](../checks/cycle-pair-sieved-controls.py) · [Second-rise split](../checks/cycle-pair-second-split.py) · [Log](../LOG.md)

**Result.** The seven residual adjacent-minimum branches of [Note 174w](174w-cycle-pair-census.md) for $m=169$, $(K,p)=6q_{43}$ are now down to **four first-run branches**. A short three-minimum mass inequality excludes the backward $(5,5)$ branch, also confirmed by the plain prefix checker. The inverse-ancestor sieved exact searches fully exclude backward $(6,5)$ and $(7,5)$. The completed backward $(1,1)$ second-rise subcases $e=11,12$ are excluded, and the remaining second-rise exponents in that branch are restricted to $9,10$. The other three first-run branches are forward $(2,1),(3,1)$ and backward $(3,3)$. The full $6q_{43}$ shape remains open here. All exclusions are on the published convergence floor $F=2^{71}$, Paper 206/v1 rise-table and incoming-climb premises and Notes 174v–w's certified arithmetic conditional on those premises. No independent full table enumeration or Lean proof is asserted.

## 1. A sharper three-minimum mass cut

Use the rotated first small minimum $x$, next small minimum $y$, and first exterior minimum $z=z_2$ of Note 174w. The entire admissible progression in **each** of its seven residual branches has $F<y<2F$ (checked exactly from the job endpoints). Consequently the even descent after the rise from $y$ must have length 1: if it had length at least 2, the alternative join of Note 135 would give $y>2F+1$. Let $e$ denote that odd-rise length, and put $r=(2/3)^e$. The block formula gives
$$
 z=\frac{y+1-r}{2r}>\frac{y}{2r},\qquad
 W_y=\frac F y(1-r)<\frac F y-\frac F{2z}.
$$
Since $W_z<F/z$, we have
$$
 W_x+W_y+W_z< W_x+\frac F y+\frac F{2z}.
$$
Here $z\ge2^{75}$ by the certified exterior floor. Write $U_3=\sum_{j=3}^{168}2^{-f_j}$ and let $D_3=\lfloor G(\lambda_--U_3)\rfloor/G$ denote the earlier job's exact lower boundary-mass bracket at grid $G=2^{192}$. Then a necessary inequality is
$$
 W_x+F/y > F D_3 - F\,2^{-76}=1.2247239596663246\ldots.
$$
Every term uses exact rationals. In the backward $(d,b)=(5,5)$ branch, $W_x+F/y$ at the **least** member of its first-pair progression is less than $1.206054687501$, below this required threshold. The left side decreases along the progression, so **the whole branch is impossible** without a prefix search. The plain preceding-note checker independently finishes this one branch with 45 nodes and zero survivors/unresolved; the new sieved version likewise finishes. The other six first-pair progressions shrink by an exact monotone bisection, with fewer initial members than Note 174w.

In the backward $(1,1)$ case $x=(4y-1)/3$ and $W_x=F/(4y-1)<1/4$. If $e\ge13$, then
$$
 W_x+W_y+W_z<5/4+(2/3)^{13}<FD_3,
$$
also impossible. If $e\le8$, even at the new upper endpoint of $y$ the next minimum is below $2^{75}$, since $z<(3/2)^8(y+1)/2$. Thus **$e\in\{9,10,11,12\}$** is necessary. The subsequent even descent is 1. These cuts are analytic implications of the existing floor vector; no inverse-sieve assumption is used.

## 2. Turn inverse words into height cutoffs on residues

The odd inverse of a shortcut step is available at a positive $v$ if $(2v-1)/3$ is integral. Allow preceding even inverses (doublings) and describe the resulting odd ancestor by $J_a(v)=(2^a v-1)/3$, $a\ge1$. For a sequence of $k$ such blocks, let $p=\sum a$, $B=3^k$. Beginning with $(p,C,B)=(0,0,1)$, append a block $a$ by
$$
 (p,C,B)\mapsto(p+a,2^aC+B,3B).
$$
After the blocks the ancestor is $(2^p n-C)/B$. All intermediate inverse steps are integral when $n\equiv C2^{-p}\pmod B$: reduction of the final congruence back along the word gives every earlier congruence because powers of two are invertible modulo powers of three. Each odd inverse is automatically odd when integral. Positivity of the final ancestor implies positivity of every earlier step.

Fix a finite inverse family $1\le k\le9$, $p\le18$, and modulus $m_3=3^9$. For each inverse word retain its exact cutoff
$$
 h=\left\lfloor\frac{BF+C}{2^p}\right\rfloor
$$
if $h\ge F+1$ and $2^p(F+1)>C$. For every lift modulo $m_3$ of its residue modulo $B$, the word gives a positive ancestor at most $F$ for *all* $F<n\le h$ in that residue. Any such $n$ is therefore in the basin of 1 under the convergence premise. In each residue keep the maximum cutoff, together with a word attaining it. This construction is a sufficient basin test; no claim is made that larger values or other residues really fail to converge.

There are 155,382 visits to the word tree (including the empty root) and 2,955 qualifying words. Independently simulate all 9,145 final winning cutoff witnesses that have a representative above $F$: choose the greatest representative at most the cutoff, follow integrally the inverse word and its forward shortcut path back. All passed. Additional controls: 403 excluded starts at five smaller floors, and randomized checks of the pair cutoff and its exact progression count (100 draws; draws whose second minimum is below the test floor are skipped). The cutoff argument is not an asymptotic probability heuristic.

The congruential inverse-word identity is elementary and not new. For related work on inverse-minimum histories see [rStation paper 1/v2](https://rstation.ai/problems/collatz/papers/1/v2) and the recently posted [Optimal Inverse Histories and Component Energies](https://hexagonmath.org/pdf/2612.09500v1#page=6). The latter reports a Lean formalization of its different energy/order results; we have not checked its formal project or used its theorems. The present contribution is the exact two-minimum threshold, its integration into the prefix progressions, and the ensuing verified finite branches.

### Joint two-minimum sieve

For fixed first $(d,b)$, put $P=3^d,D=2^d,B=2^b$. The second minimum satisfies
$$
 y=\frac{P(x+1)-D}{DB}.
$$
Modulo $m_3$ this is an affine map of the residue of $x$, since $DB$ is a power of two. If the inverse cutoff at the corresponding residue of $y$ is $h_y$, the same condition $y\le h_y$ is obtained from the integer bound
$$
 x\le \left\lfloor\frac{DBh_y+D}{P}\right\rfloor-1.
$$
Take the larger of the cutoff for $x$ and this transformed cutoff (and zero); neither minimum can be divisible by 3, since the preceding odd rise has peak $3^ka-1$ followed by division by powers of two. For such impossible residues one may set the cutoff to the job's maximum $x$. In all other residues clamp the cutoff above by that maximum as well. The resulting table $c[r]$ means that a necessary condition is
$$ x>c[x\bmod m_3].$$

Even before tighter mass cuts, the exact reductions in initial progression counts are:

| Orientation, first $(d,b)$ | Initial members | Members surviving this sieve |
|---|---:|---:|
| backward $(7,5)$ | 103221727334917549 | 32267308422350056 |
| backward $(6,5)$ | 178074820157902728 | 69965570005512417 |
| backward $(5,5)$ | 51213710524381832 | 27390475572329802 |
| forward $(3,1)$ | 6357029622679647448 | 1278475236654288146 |
| backward $(3,3)$ | 3788330783259240248 | 1194315367752322313 |
| forward $(2,1)$ | 31032689169363375788 | 6979441851775943112 |
| backward $(1,1)$ | 18638633050954718974 | 5124842862966363822 |

These are counts of integers in necessary initial progressions, calculated residue by residue with arithmetic progression counts, not an exhaustive orbit test of those integers.

## 3. Exact range clipping without multiplying the number of jobs

Splitting every job into $3^9$ ternary residue classes would increase overhead. Instead use the fact that its source progression always has power-of-two stride $A=2^s$, and search its periodic inequality exactly. For a node $x=a+A t$, $0\le t\le T$, let
$$
 j_0\equiv A^{-1}a\pmod {m_3},\qquad
 b_*=a-Aj_0,qquad v_j=c[Aj\bmod m_3]-Aj
 \quad(0\le j<m_3).
$$
For unwrapped index $j_0+t=\ell m_3+j$, that candidate survives precisely when
$$ v_j<b_*+A\ell m_3.$$
For each stride exponent cache a binary interval tree of minima of the $v_j$; it can find the first or last index in any interval whose $v_j$ is strictly below the threshold. Full periods have monotonically increasing thresholds. After testing the first partial period, the first possibly successful full period has index
$$
 \max\left(1,\left\lfloor\frac{\min_j v_j-b_*}{Am_3}\right\rfloor+1\right).
$$
The last partial period is tested separately. To find the last admissible member, test the last partial period and, if necessary, its immediate predecessor (earlier complete periods have smaller thresholds). This characterizes exactly the first and last surviving parameters. Clip to these endpoints or prune the whole node; internal holes need not be split immediately. The sieve is called again on lifted odd-rise progressions and checked for every direct candidate. If a wide progression remains at the depth limit its count is an unresolved **upper** count, not a claim that all its interior members pass.

The primary prefix arithmetic remains the previous GMP exact search. In the weighted interval tree all source values are guarded to at most 85 bits, periods are at most $3^{12}$, and a stride with more than one admissible parameter is no larger than the maximum source value. These guard the signed 128-bit weighted-index arithmetic; a singleton is tested separately. The 120-bit sentinel exceeds all represented tree weights. No floating-point pruning. The range search passed **12,000** randomized comparisons against direct enumeration at moduli $3$ through $3^6$. Independent integration controls compare direct shortcut iteration and arbitrary or inverse-derived residue cuts: 12 instances, 17,336 starting integers, 284 positive survivors, all matching the C++ search, without unresolved progressions. These checks do not constitute a second production enumeration.

## 4. Completed branch searches

Reconstruct the previous note's seven jobs from the same pinned Paper 206/v1 archive. The executed $d=6,7$ backward searches used the original intervals, i.e. the inverse sieve only, without the improved section-1 cut. The $d=5$ branch is now analytic, so its small search is corroboration only.

| Backward first $(d,b)$ | Nodes | Direct candidate gate visits | Full outcome |
|---|---:|---:|---|
| $(5,5)$ plain checker | 45 | 3 | zero survivors/unresolved |
| $(6,5)$ inverse-sieved | 10872422 | 21723723 | zero survivors/unresolved |
| $(7,5)$ inverse-sieved | 6368483 | 12472803 | zero survivors/unresolved |

The $d=6$ search also records 2,148,711 sieve prunes and 9,265,142 clipped ranges; $d=7$ records 1,342,886 and 5,661,921. A direct gate visit is a candidate checked for the inverse cutoff and, if permitted, directly simulated; it does not mean that every such candidate was simulated. Both completed runs terminated naturally before depth 8, with no budget/power/conversion failure. The latter two searches used the same default depth-one algorithm now in the checker; the optional nondefault boundary-start argument was added separately for the next subcase.

For backward $(1,1)$, split by the four possible exact second odd lengths. The following even descent is 1, so using the exact oddness congruence of Note 174w gives a unique lift of the first-pair progression modulo $2^{e+1}$. The source, root and current strides are updated at the second boundary, and mass-interval cuts are applied before the search. The splitter independently enumerates the entire lifting residue modulus for each $e$ and checks the direct first two blocks, mass bounds and lookahead at endpoint representatives. The completed $e=12$ job has 66,298,452,089,430 starts prior to the new prefix cuts. Its boundary-two search finished with 12,717 nodes, 6,607 direct gates, 10,347 interval prunes, 832 sieve prunes and 5,384 clips: **zero survivors and zero unresolved**. The completed $e=11$ job has 427,386,909,043,970 starts before further prefix cuts; the boundary-two search finished with 10,691,659 nodes, 13,819,185 direct candidate gates, 3,400,701 interval prunes, 2,279,936 sieve prunes and 7,946,373 clips: **zero survivors and zero unresolved**. An exploratory $e=10$ run was interrupted before completion; no unfinished $e$ subcase is excluded.

## 5. Reproduction

From the project root using the same Paper 206 ZIP as Note 174v:

~~~sh
g++ -O3 -std=c++17 collatz/checks/cycle-pair-sieved-search.cpp -lgmpxx -lgmp -o /tmp/cycle-pair-sieved
/tmp/cycle-pair-sieved --controls
python3 collatz/checks/cycle-pair-sieved-controls.py /tmp/cycle-pair-sieved
python3 collatz/checks/cycle-pair-census.py /path/to/supplement.zip --scope remaining > /tmp/remaining.in
for d in 6 7; do
  python3 collatz/checks/cycle-pair-sieve.py --select 0,$d < /tmp/remaining.in > /tmp/sieve-$d.in
  /tmp/cycle-pair-sieved 30000000 < /tmp/sieve-$d.in
done
python3 collatz/checks/cycle-pair-sieve.py --tighten --select 0,1 < /tmp/remaining.in > /tmp/back1.in
for e in 11 12; do
  python3 collatz/checks/cycle-pair-second-split.py $e < /tmp/back1.in > /tmp/e$e.in
  /tmp/cycle-pair-sieved 30000000 2 < /tmp/e$e.in
done
~~~

Pinned job input SHA-256 digests: backward $d=6$ `d8bffbcf2d78a44c3701550cac4da8f8236de0e6de8a7599512bb695033fabce`, $d=7$ `5ca78c9c7258f438d5d1bfc42007a07db7f1952b5932bd221251d42d364b5c5c`; backward $(1,1),e=12$ `26118d5d4cd91899d56862f08cf2932209b7dd6d4bb74cf1250302459d76a07e`. The $e=11$ input digest is `cafbaaef574aedb7ab66b6619afc824297ba0e97bca8ed6ab1f540b01713067a`. Output digests respectively `62982578234b9e02debc79e062efefb21626e5257c82803b6b0a3d074b4de908`, `754e670028aad4ca62faa0739ab9905c6d76275b68fa3ad8a5b9e7cfcc5d9a9e`, `50f33f23a21f83cf292d46793d9ba3bf7aa3d74de922864431b0ca69a13f9141` and `052c6da160f91b4ec6a2a3bb0e4d4c7196da69bf9f9c1d819c8fdddaa0762d96` (the last is $e=11$).

Incomplete jobs can be run with `--tighten --select orientation,d`, or by changing the second split to 9 or 10 for the backward $(1,1)$ branch. Other initial branches are $(1,2),(1,3),(0,3)$ in (orientation, odd-length) notation. A node-budget failure is explicitly PARTIAL and exits nonzero. The inverse sieve only certifies basin membership up to finite residue-dependent heights, so no inference is made about arbitrarily high states. Numerical or finite-shape checks do not address nonperiodic escaping orbits. In parallel with the remaining finite cases, further work on arbitrary escaping paths is necessary for the original conjecture.
