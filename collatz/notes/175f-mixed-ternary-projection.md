# Mixed binary–ternary descent projections and signed-cycle bypasses

2 January 2027 (Toronto) · [Signature search](../checks/mixed-ternary-signatures.cpp) · [Independent verifier](../checks/mixed-ternary-verify.cpp) · [Unsplit controls](../checks/mixed-ternary-controls.py) · [Summary and witness digests](../checks/mixed-ternary-summary.csv) · [Matched-tie audit](../checks/mixed-matched-tie-audit.cpp) · [Negative-cycle bypass](../checks/mixed-negative-cycle-bypass.cpp) · [Cycle controls](../checks/mixed-negative-cycle-controls.py) · [Log](../LOG.md)

**Result.** Extend the 52,176 surviving source residues modulo $2^{22}$ of [Note 175e](175e-directed-and-inverse-descent-cover.md) by ternary source precision $h\le16$. A matched suffix of a competing inverse history induces a small integer shift of a power-of-two multiple of the source. The extra inverse depth then projects to explicit ternary source classes. At $h=16$, the exact union excludes **1,147,127,622,554 of 2,246,005,714,896 mixed classes** (51.0741%); 1,098,878,092,342 remain. Each class is an unbounded CRT progression, not a checked individual integer. All 52,176 binary classes still have ternary survivors. Compression by the set of shift keys groups them into 21,293 signatures instead of explicitly enumerating those trillions of mixed classes. All 302,443 suffix witnesses and the final compressed union at precision 16 passed an independent exact verifier.

For these finite binary prefixes, a separate complete matched-cost tie audit and an elementary signed-shadow argument rule out **positive or zero** signed-shadow offsets for any strict gain improvement with extra depth at most the ternary valuation of the source, without an upper bound on that extra depth. Negative offsets are not ruled out. Exact signed-cycle paths supply conditional high-valuation exclusions in 180 binary classes: 160 at threshold 4, 4 at threshold 7, 10 at threshold 36 and 6 at threshold 60. The last 16 bypasses go beyond the precision-16 scan. This exhaustive suffix test is restricted to the explicitly checked negative-cycle phases, not to all possible negative offsets.

The floor $F=2^{71}$ remains an input. No directed-test premise from Note 175e is used in this increment. No complete proof of Collatz or Lean verification is asserted.

## 1. Projecting a longer inverse history

Use shortcuts $T(x)=x/2$ if even and $(3x+1)/2$ if odd. Let $M>F$ be a hypothetical least positive failure. Use one of the 52,176 binary survivors of Note 175e at precision $H=22$. For a native prefix of $s\le H$ shortcuts containing $q$ odd departures write
$$ x=(3^q M+C)/2^s,\qquad \beta=C/3^q. $$
The prefix may end even, or its parity may vary at $s=H$. Its last halving run is therefore allowed to be partial. As in Note 175e, reversing a positive-gap word from a positive integer is legal when its affine congruence holds: every reconstructed odd predecessor is positive and odd. The earlier odd-to-odd gaps are exact; the last gap need not exhaust the halving run.

Consider a competing history to $x$ of length $q+\ell$, $1\le\ell\le h$, with total halving cost $t$. Split its final $q$ odd departures from its initial $\ell$. Let the final suffix have cost $b$ and intercept $Q$ (same convention as $C$); it begins at
$$ z=(2^b x-Q)/3^q. $$
On the retained binary classes, no matched-depth alternative of cost below $s$ is possible (it would already be excluded by Note 175e), and at cost $s$ no larger intercept is possible. This statement also applies to partial endpoints. Thus $d=b-s\ge0$. Congruence of the suffix gives an integer offset
$$ D=(2^d C-Q)/3^q,\qquad \boxed{z=2^d M+D}.                 \tag{1} $$
The new key is $(d,D\bmod 3^h)$. It is independent of the size of $M$. At $q=s=0$ use the empty suffix, $b=Q=0$, giving key $(0,0)$.

The remaining $\ell$ inverse departures have positive gaps of total cost $c=t-b$ and intercept $P$. They are legal on exactly the root class
$$ 2^d M+D\equiv2^{-c}P\pmod{3^\ell},                      \tag{2} $$
and give the positive source
$$ y=\frac{2^c(2^d M+D)-P}{3^\ell}. $$
The gain comparison is strict whenever
$$ d+c\le A_\ell:=\lfloor\ell\log_2 3\rfloor.             \tag{3} $$
Indeed equality of the actual coefficient to one is impossible for $\ell>0$ by unique factorization. Thus (3) is equivalent to the coefficient of $M$ in $y$ being below one. The $A_\ell$ are computed using exact integer powers, not approximate logarithms.

Every such legal competitor on the computed rectangle has $y<M$. To see this without a numerical approximation, $Q,P\ge0$ and
$$ y\le \rho(M+\beta),\quad \rho=2^{d+c}/3^\ell
 \le1-3^{-\ell},\qquad \beta<2^{H-1}. $$
Since $F>3^h 2^{H-1}$ for our choices $H=22,h\le16$, this yields $y<M$ strictly on the whole mixed cylinder. The positivity follows from legality at the positive endpoint $x$. Hence a least failure cannot lie on class (2).

Moreover $c\ge\ell$ implies the exact suffix excess cap
$$ 0\le d\le A_\ell-\ell\le A_h-h.                       \tag{4} $$
The final inequality holds because $\lfloor\ell\log_2 3\rfloor-\ell$ is nondecreasing. Thus it suffices to enumerate all legal matched suffixes of cost at most $s+A_h-h$. This is far smaller than enumerating all words at length $q+h$. No upper bound on the native gaps beyond the chosen shortcut clock is imposed.

These are elementary affine and residue mechanisms, related to the extra-depth congruences in [Paper 148/v1](https://rstation.ai/problems/collatz/papers/148/v1), the ternary-depth/cost examples in [Paper 65](https://rstation.ai/problems/collatz/papers/65), and the shielding/one-step escape results in [Paper 1/v2](https://rstation.ai/problems/collatz/papers/1/v2). In particular Paper 148's example $1731\to2597$ with native gap 1 and the rival $1215\to2597$ with gaps $(1,1,1,1,1,2,3)$ splits here as $d=2,D=1$ and an extra six odd departures of cost seven. Our separate control reproduced the exact paths and the strict gain inequality $2^9<3^6$. We do not claim priority for deeper inverse congruences or signed shadows.

## 2. Exact finite projection union

For each $d=0,\ldots,A_h-h$, collect all unit residue classes $2^{-c}P\bmod3^\ell$ of legal extension words with $1\le\ell\le h$ and $c+d\le A_\ell$. Remove classes already covered by a shorter class in the collection. This yields a finite prefix-free list of ternary cylinders in $z$. The projection through any key $(d,D)$ is the cylinder list in $M$ obtained from (2), using modular inverse powers of two.

The search enumerates every first-$q$ inverse word with budget (4) using exact inverse recursion. Minimum costs from the previous 4,194,303-word cost-22 table give lower bounds and safe pruning. When the remaining budget exceeds 22 and a row is absent, it does not prune on that absence. A positive representative of the endpoint modulo $3^q$ recovers the exact intercept $Q$ from the reversed word. Because the first $q$ endpoint digits depend only on the native prefix, the same enumeration applies to every ternary refinement of its binary source class.

Visit the binary prefix trie of the 52,176 baseline survivors. Only a key's first occurrence on a binary path needs to be recorded; later equivalent keys give identical projections. At a leaf collect the sorted distinct keys of its entire prefix path. Group leaves with equal key signatures and evaluate the exact union once per signature, weighted by its binary multiplicity. A rollback ternary trie stores cylinder occupancy, not individual starts. This grouping/pruning does not drop any different projection, and is complete for competitors within the depth and derivative rectangle. The program also asserts that all first-$q$ costs are $\ge s$ and that equal cost has intercept at most $C$.

| Extra-depth cap $h$ | Distinct signatures | Mixed classes covered | Mixed classes remaining | Binary classes remaining on $3^h\mid M$ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 52,176 | 104,352 | 52,176 |
| 4 | 8 | 1,982,848 | 2,243,408 | 52,016 |
| 6 | 28 | 18,217,336 | 19,818,968 | 52,016 |
| 8 | 113 | 168,790,590 | 173,536,146 | 52,012 |
| 10 | 549 | 1,537,117,902 | 1,543,822,722 | 52,012 |
| 12 | 6,562 | 14,057,743,881 | 13,670,721,735 | 52,012 |
| 14 | 13,481 | 127,120,620,689 | 122,435,569,855 | 52,012 |
| 16 | 21,293 | 1,147,127,622,554 | 1,098,878,092,342 | 52,012 |

The denominator in each row is $52,176\cdot3^h$. Each remaining mixed class is one CRT residue modulo $2^{22}3^h$. In particular the last row is a necessary residue sieve at modulus 180,551,034,077,184, not a verified-convergence bound of that size. At precision 16 the search enumerates 61,143,451 first-suffix recursion nodes, 8,346,812 completed first-$q$ suffixes, and 2,999,301 qualifying extension compositions (1,611,359 distinct depth/residue rows); 1,648 distinct keys are used.

**Independent verification.** The second C++ program does not use the suffix search's forward residue DP or ternary trie. It enumerates the qualifying extension compositions directly by sets of cumulative cuts and their exact integer intercepts. It peels each supplied suffix intercept to reconstruct its gap word, verifies the congruence and replays actual inverse steps at a high positive lift of the native prefix, checking the signed identity (1). It independently reconstructs key signatures for every binary leaf. Reversing ternary digits turns low-digit cylinders into disjoint ordinary integer intervals; a separate rollback interval union then computes coverage and valuation counts. All 302,443 witnesses at $h=16$ passed, including 4,342,279 direct inverse steps. All reported precision runs $1,2,3,4,5,6,7,8,10,12,14,16$ (540,855 witness rows in total) match the verifier's exact union. A direct rollback trie without signature grouping also matched the precision-eight counts. The small control compared 11,307 mixed classes to 259,381 direct **unsplit** inverse-depth queries on smaller horizons, independently establishing agreement class by class for those cases. There is no independent exhaustive large first-suffix search; every large exclusion is supported by a checked suffix plus the independently generated projection cylinders.

## 3. Positive-shadow obstruction at high ternary valuation

For this section keep the finite native prefix clock $s\le22$ and its surviving binary classes, but impose **no finite cap** on extra depth $\ell$. Suppose $\ell\le v_3(M)$ and there is a legal competitor with strictly smaller derivative (3). Its suffix satisfies (1) and $d\ge0$. At $d=0$ it in fact has $Q=C$: a separate direct cut-composition audit of all 4,194,303 words through cost 22 found zero equal-cost intercept ties on the full list of 1,147,872 prefix visits (114,861 distinct nonempty prefixes). It checked the native coefficient $3^q/2^s>1$ and the min cost and both extreme intercepts on all those prefixes. This is a finite statement about the retained prefixes, independent of $\ell$.

Also $\beta\le q/3\le22/3$. In the sum for $C/3^q$, every term is one third times the reciprocal of the native coefficient immediately before the respective odd departure, and that coefficient is at least one on each retained prefix.

Because $3^\ell\mid M$, the additional inverse word in (2) is legal not only from $z=2^dM+D$ but on its *signed shadow* starting from the ordinary integer $D$. At each inverse step the difference between the actual and the shadow states is an integral multiple of the remaining power of 3. Write $j=(2^c D-P)/3^\ell$ for the signed source. If $D=0$, no first odd inverse is legal (the target is divisible by 3). If $D>0$, then $d\ge1$ by the no-tie audit, so $D$ is odd since $Q$ is odd. The shadow inverses are positive odd integers, and
$$ 0<j < D/2^d \le \beta\le22/3. $$
Consequently $j\in\{1,3,5,7\}$. Their complete odd-to-odd trajectories to one are respectively $1$, $3\to5\to1$, $5\to1$, and $7\to11\to17\to13\to5\to1$. None can have a terminal odd $D$ with $2^d j<D\le2^d\,22/3$ for $d\ge1$: only $j=7,D=17,d=1$ could even satisfy the strict lower bound, and then $D/2=8.5>22/3$. This rules out all positive shadows, regardless of the extra depth.

Thus **any such gain-improving extra inverse history within the source's ternary valuation must have $D<0$** for these finite native prefixes. The restriction is not an arbitrary-depth exclusion of actual smaller sources with derivative above one, nor a statement for native prefixes beyond 22. Negative shadows remain a distinct obstruction; for first gain crossing during the additional inverse history, its final exponent is one and the signed-source offset has a useful crude bound. Writing the reverse factors $f_i=2^{c_i}/3^i$, first crossing means $2^d f_i\ge1$ before crossing and $2/3\le2^d f_\ell<1$ at crossing. The inverse correction is $\frac13\sum_{i=1}^\ell f_\ell/f_i\le\ell/3$. Since $Q/3^q<2^{b-q}$ by the positive-gap cost bound, $|D|/2^d<2^{s-q}$ for $D<0$. Hence a crossing negative shadow has magnitude less than $2^{s-q}+\ell/3$. This does not bound it uniformly as $\ell$ grows.

## 4. Exhaustive suffix test for known signed-cycle phases

We can go beyond precision 16 for a particular class of negative shadows. Verify directly the three signed shortcut cycles through $-1,-5,-17$, with respective odd-departure counts and shortcut periods $(1,1),(2,3),(7,11)$. Use their odd phases $D$ as possible offsets in (1). This is **not** a claim that these are all negative cycles or possible negative offsets.

For fixed native prefix $(s,q)$ and such $D$, the first $d$ parities of $2^d M+D$ must match the signed orbit of $D$. If $d$ is at least the shortcut date of its $(q+1)$-st odd departure (counting that departure), the proposed suffix of $q$ odd departures is impossible. This gives a finite exact bound on all $d$ for each fixed phase, even without bounding the extra depth. The search checks every $d\ge1$ below it (or skips a candidate if its threshold cannot improve an already proved one). At precision $s$ the signed affine representative $2^d r+D$ must have the same endpoint as $r$ after $s+d$ versus $s$ shortcuts, with the same odd count $q$. That suffices for equality on every positive lift, since the slopes agree. The no-tie audit handles $d=0$.

For each match, reverse the known signed cycle at phase $D$ for as many odd departures as needed for the first strict crossing $2^{d+c}<3^\ell$. This threshold $L(d,D)=\ell$ is finite (the signed cycle coefficient per lap is greater than one), evaluated using exact integer powers; partial laps are allowed. For any actual $M$ divisible by $3^L$, the same reverse cycle word is legal from $z$, and its source is
$$ y=D' + \frac{2^{d+c}}{3^L}M<M, $$
with signed phase $D'<0$. Positivity is guaranteed by the actual positive inverses. No large-$L$ coefficient-gap estimate or numerical tolerance is needed.

The finite suffix search over **all** these phase offsets and feasible $d$ (restricted as above) yields:

| Minimal certified ternary valuation threshold $L$ | New binary classes |
|---:|---:|
| 4 ($d=2,D=-1$) | 160 |
| 7 ($d=4,D=-1$) | 4 |
| 36 ($d=3,D=-5$) | 10 |
| 60 ($d=5,D=-5$) | 6 |
| No such certified phase bypass | 51,996 |

For example the class $M\equiv690687\pmod{2^{22}}$ uses the native prefix of length 20 and the shift $z=8M-5$. Its signed-cycle continuation provides a shorter source whenever $3^{36}\mid M$. The 164 classes at thresholds 4 and 7 agree in count with all high-valuation losses visible at precision 16; the other 16 are farther-depth certificates, not guesses based on observed behavior. A separate Python checker directly verifies every chosen affine coalescence, lowest cycle crossing, and actual positive inverse and forward lifts satisfying the mixed residue conditions. All 180 replays (1,388 inverse odd steps) passed. It also exhaustively compared 117 small-horizon surviving classes using direct full signed trajectories instead of the prefix shortcut optimization. We did not independently exhaust the complete production-horizon suffix search. [Summary](../checks/mixed-negative-cycle-summary.txt) · [Independent output](../checks/mixed-negative-cycle-verified.txt).

## 5. Reproduction

Run from the repository root with assertions enabled:

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/directed-inverse-control.cpp" -o /tmp/dic
/tmp/dic 22 > /tmp/mixed-base.out
sha256sum /tmp/mixed-base.out
# Expected dc020382111b33d2370b8f70aaffd49bcd911f67923988d372ace597f682f627
g++ -O3 -std=c++17 "$C/mixed-ternary-signatures.cpp" -o /tmp/mts
g++ -O3 -std=c++17 "$C/mixed-ternary-verify.cpp" -o /tmp/mtv
python3 "$C/mixed-ternary-controls.py" /tmp/dic /tmp/mts
for R in 1 2 3 4 5 6 7 8 10 12 14 16; do
  /tmp/mts 22 "$R" /tmp/mixed-base.out > "/tmp/mixed-$R.out" 2> "/tmp/mixed-$R.summary"
  /tmp/mtv 22 "$R" /tmp/mixed-base.out "/tmp/mixed-$R.out" > "/tmp/mixed-$R.verified"
  sha256sum "/tmp/mixed-$R.out"
  tail -2 "/tmp/mixed-$R.summary"
  tail -2 "/tmp/mixed-$R.verified"
done
g++ -O3 -std=c++17 "$C/mixed-ternary-gain.cpp" -o /tmp/mtg
/tmp/mtg 22 8 /tmp/mixed-base.out > /tmp/mixed-direct-trie.out

g++ -O3 -std=c++17 "$C/mixed-matched-tie-audit.cpp" -o /tmp/mmta
/tmp/mmta 22 /tmp/mixed-base.out
g++ -O3 -std=c++17 "$C/mixed-negative-cycle-bypass.cpp" -lgmpxx -lgmp -o /tmp/mncb
/tmp/mncb 22 /tmp/mixed-base.out > /tmp/mixed-cycles.out 2> /tmp/mixed-cycles.summary
sha256sum /tmp/mixed-cycles.out
# Expected 10875d24a60c47cf57ffc60f87821a35aa615b8f4f3fb5752e7a600cd0fb12bf
python3 "$C/mixed-negative-cycle-controls.py" /tmp/dic /tmp/mncb /tmp/mixed-base.out /tmp/mixed-cycles.out
~~~

The large mechanically generated witness streams are omitted from Git but authenticated by the [recorded digests](../checks/mixed-ternary-summary.csv); the precision-16 [search](../checks/mixed-signature-summary-H22-R16.txt) and [verification](../checks/mixed-verified-R16.txt) summaries, and [matched audit output](../checks/mixed-tie-audit.txt), are included. All arithmetic used by exclusion tests is integral. The gain comparison is exact in powers of two and three. The explicit precision and cost bounds keep the suffix and intercept operations within 128-bit arithmetic; the cycle threshold powers use GMP.

We consulted the source context of Papers 148/v1, 1/v2 and 65; the coalescence example was independently reproduced. No source review certifies an arbitrary-integer convergence proof. The 51,996 high-valuation binary classes not covered by these signed-cycle bypasses, all other surviving mixed classes, possible negative offsets outside these cycle phases, and longer native prefixes remain unresolved. The next structural question is how to control those negative shadows (including unbounded input magnitudes and signed paths not on the three cycles) or extend the native prefixes without leaving ordinary integers for a formal p-adic argument. No Lean executable was available here.
