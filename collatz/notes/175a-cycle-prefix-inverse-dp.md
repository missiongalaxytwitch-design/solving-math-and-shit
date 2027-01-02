# Exact inverse-height dynamic program and the remaining two-rise cycle prefixes

2 January 2027 (Toronto) · Conditional cycle exclusions, not a proof of Collatz · [DP and splitter](../checks/cycle-prefix-inverse-dp.py) · [GMP checker](../checks/cycle-prefix-sieve-fast.cpp) · [Pinned derived jobs](../checks/cycle-prefix-remaining.in) · [Log](../LOG.md)

**Result.** The backward first $(d,b)=(1,1)$ branch of [Note 174x](174x-cycle-pair-sieve.md) is now entirely excluded: its last two second-rise cases $e=9,10$ completed with zero survivors and zero unresolved progressions. For the three other branches, every nonempty second-rise job with $e\ge35$ (75 jobs) is excluded. Further completed low/middle ranges are recorded below. The new sieve has an exact all-exponent inverse-ancestor recurrence, and combines the necessary cuts from every odd vertex of the fixed two-rise prefix rather than just its two local minima.

**Scope and premises.** This concerns only the specific $m=169$, $(K,p)=6q_{43}$ candidate of Notes 174v–x, conditional on published finite convergence through $F=2^{71}$, Paper 206/v1's rise-table and incoming-climb premises, and those notes' derived arc floors and mass brackets. The seven-job input is the previously derived `--scope remaining` output of Note 174w, not a new independent enumeration of the external table. No other candidate shape or unbounded escape is settled. No Lean proof or independent full production enumeration is claimed. Current [Paper 206/v1](https://rstation.ai/problems/collatz/papers/206/v1) and [discussion 125](https://rstation.ai/r/collatz/posts/125) were consulted; the Paper 247/v1 page was not accessible on this research increment. The source-prefix and inverse-ancestry ideas themselves are not priority claims.

## 1. An exact inverse height threshold without a total exponent cap

Let $J_a(y)=(2^a y-1)/3$ for $a\ge1$ when integral, on positive odd integers $y$. This is a positive odd predecessor under the odd-to-odd accelerated map. Its integrality requires $y\equiv1\pmod3$ when $a$ is even and $y\equiv2\pmod3$ when $a$ is odd. A multiple of 3 has no such predecessor. If $y$ has an odd ancestor at most $F$, then it converges under the floor premise.

Put $T_0(0)=F$. For $r$ modulo $3^k$, define

$$
T_k(r)=\max\left(F,\max_{a\ge1:\;2^ar\equiv1\pmod3}\left\lfloor\frac{3T_{k-1}(p_a)+1}{2^a}\right\rfloor\right),\qquad
p_a=\frac{2^ar-1}{3}\pmod{3^{k-1}}.
$$

An empty inner maximum is omitted. The division in $p_a$ uses any representative $r$ before taking its residue; replacing it by $r+3^k t$ changes the quotient by a multiple of $3^{k-1}$. **For positive odd $y$, $y\le T_k(y\bmod3^k)$ if and only if an inverse path of at most $k$ odd-to-odd steps reaches a positive odd integer at most $F$.** Induct on $k$. The zero-step option is membership in the floor. Otherwise choose the first allowable $a$; the actual positive odd ancestor has residue $p_a$, and by induction is at most its threshold exactly when $2^ay\le3T_{k-1}(p_a)+1$. This is precisely the inner floor inequality. Conversely, if any threshold above $F$ covers $y$, its attaining allowed $a$ leads to an ancestor covered by the previous threshold. Integrality, positivity and oddness hold for the actual integers, not just residue representatives.

This maximum is finite computationally. An exponent contributing a cutoff above $F$ must satisfy
$$
2^a(F+1)\le3\max_p T_{k-1}(p)+1.
$$
There is thus an exact bit-length cap at each level, without an arbitrary bound on total exponent. Larger exponents cannot help with any $y>F$. This does not give a bound on *forward* hitting time or an ancestor for every odd integer.

For $F=2^{71}$, the DP agrees with the previous independent depth-nine word enumeration in every one of the 19,683 residues, comparing the actual greatest odd lift above $F$ (raw integer cutoff floors can differ due to intermediate rounding but not the covered odd integers). The improved odd-residue counts are 9,145 at depth nine, 27,435 at depth ten, 82,429 at depth eleven and 743,667 at depth thirteen. At each tested depth, every greatest covered odd lift above $F$ has its stored inverse witnesses independently replayed as actual accelerated forward transitions; all passed. Smaller positive odd lifts in the same residue are covered by the same induction. The maximum threshold is approximately $57.665F$, $86.498F$ and $194.620F$ at depths 10, 11 and 13 respectively (display ratios only; pruning uses integers). The finite bounds leave arbitrary heights unclassified.

## 2. Splitting and projecting a fixed prefix

Use the temporary rotation and variables $x,y,z_2$ of Note 174w. Every remaining job has $y<2F$, so its next even descent is one (Note 174x). For each possible exact second odd-rise length $e$, the congruence fixing that rise and descent selects one lift of the source progression modulo $2^{e+1}$. The code applies the destination floor, least-root ordering, exact two-boundary mass bracket, and the next-boundary lookahead, as in the earlier splitter. It splits all admissible exponent possibilities, not just selected low values. A floor and mass cut may leave an empty job. Independent small controls compared the exact lifted sets to direct block iteration with randomized floors and mass bounds: 92 instances, 9 positive starts, all matching; endpoint/midpoint direct replays also pass for each nonempty production job.

All fixed odd vertices of the first two odd rises, including $x,y,z_2$, have the form
$$ v=(P(x+1)-D)/B $$
with positive $P$ and $B$ a power of two. The first rise has $(P,D,B)=(3^i,2^i,2^i)$ for $0\le i<d$. Write $P_0=3^d$, $B_0=2^{d+b}$, and $C=2^d(2^b-1)$; then $y+1=(P_0(x+1)+C)/B_0$. During the second rise take $(P,D,B)=(P_0 3^i,B_0 2^i-C3^i,B_0 2^i)$ for $0\le i<e$. At its next local minimum use $(P,D,B)=(P_0 3^e,B_0 2^e-C3^e,B_0 2^{e+1})$. Since $B$ is invertible modulo $3^k$, each source residue determines the residue of every such vertex. If its threshold is $h$, the sufficient basin test is equivalent to
$$ x\le\left\lfloor\frac{Bh+D}{P}\right\rfloor-1. $$
Also every odd vertex of a cycle must be a unit modulo 3, being an odd-to-odd accelerated image. Set its source cutoff to the job maximum $X$ if it is not a unit. Take the maximum of all pulled-back cutoffs and zero, clamped to $X$. Every candidate cycle must pass the strict source inequality on this table. Optionally project it to a coarser modulus by taking the *minimum* cutoff over all finer lifts: this remains necessary, though weaker. This is not a claim about residue equidistribution.

A further optional cut uses an independently forced third rise. If $z_2\le Z$ and the next local minimum must be at least $L$, at least $m$ odd steps are needed, where $m$ is the least positive integer with $3^m(Z+1)\ge2^m(2L+1)$. The first $m$ odd departure vertices are then guaranteed; add their corresponding affine formulas. A vertex can be skipped only if its height at the least source is above the maximum inverse threshold and its affine numerator is guaranteed a unit modulo 3. The direct projection controls checked 42 actual fixed prefixes and 42 forced third prefixes, including the skip and coarser projection. At this depth the forced-third cut gives little additional reduction on the tested backward $(1,1)$ jobs; the full-depth ordinary prefix cut is used there.

## 3. Exact computation

The unchanged search logic uses GMP, the existing mass cuts and exact residue minima trees from Note 174x. The new version only adds a fast endpoint scan (at most eight candidates from either end); if both extrema are found they must be the true extrema, if the whole short range is unsuccessful it is empty, otherwise the exact previous min-tree algorithm runs. The 12,000 range controls, and 12 integration instances totalling 17,336 starts and 284 positive survivors, pass with this version. These controls are independent small tests, not a formal certificate for the full search.

The last backward $(1,1)$ jobs, with full depth-11 cutoff ($177147$ residues, no forced third), finished naturally:

| Second rise | Initial progression members | After source sieve alone | Nodes | Direct gates | Interval prunes |
|---:|---:|---:|---:|---:|---:|
| 9 | 6131397709152547 | 1665369329216167 | 11175197 | 16451710 | 3430875 |
| 10 | 1739143832683274 | 471928082536466 | 10667477 | 13742558 | 3396415 |

Both report zero survivors and zero unresolved. The second uses the old exact checker, the first the endpoint-optimized checker. The preceding depth-nine two-minimum sieve left 1685877376514433 and 478191658917942 respectively. The new sieve also reduces interior states in later lifted progressions. Together with the analytic $9\le e\le12$ restriction and completed $e=11,12$ from Note 174x, this conditionally closes the whole first branch.

For the remaining three first-run branches, enumerate all second-rise jobs with nonempty progression and $e\ge35$ using depth and coarse modulus both 10, no forced third. All 75 finish naturally with zero survivors and zero unresolved:

| First branch | Jobs | Nodes | Direct gates | Interval prunes |
|---|---:|---:|---:|---:|
| Forward (2,1) | 26 | 347646 | 482693 | 106280 |
| Forward (3,1) | 25 | 184299 | 223724 | 54689 |
| Backward (3,3) | 24 | 144388 | 210700 | 39578 |

Each tail input, both backward (1,1) inputs, the backward (3,3) low input and the input lines of all credited middle-range prefixes were regenerated byte-for-byte after the final generator edits. The four low jobs of backward $(3,3)$, $e=9,10,11,12$, also completed with depth 11, full projection, forced third and the endpoint-optimized checker: 15,959,930 nodes, 24,315,259 direct gates, 4,251,491 interval prunes; zero survivors/unresolved.

Further depth-ten, no-forced-third batches use the **old** exact checker with a 30-million-node budget. Record only completed job prefixes, not any unfinished next job:

| First branch | Completed second rises | Cumulative nodes | Direct gates | Interval prunes |
|---|---|---:|---:|---:|
| Forward (2,1) | 14–16 | 24889653 | 34028696 | 7602623 |
| Forward (3,1) | 13–16 | 27451864 | 34953876 | 7872365 |
| Backward (3,3) | 13–19 | 27530243 | 42227791 | 7273547 |

The cumulative lines all report zero survivors and zero unresolved for those completed jobs. Any jobs beyond these completed prefixes are **not** credited in this note. The remaining necessary second-rise ranges are therefore forward $(2,1)$: $8$–$13$, $17$–$34$; forward $(3,1)$: $8$–$12$, $17$–$34$; backward $(3,3)$: $20$–$34$. These are unresolved ranges of this finite relaxation, not observed actual cycles. The finite-shape result itself remains incomplete.

## 4. Reproduction

The small derived input [cycle-prefix-remaining.in](../checks/cycle-prefix-remaining.in) has SHA-256 `5e99314af3d728c266b8fd1a7fa433a663631b9d0319e32a0df53de8dbeed070`. Reconstruct it independently with the `--scope remaining` generator and exact pinned supplement of Note 174w; this run used the already constructed input. The Python program runs small independent controls on launch. The optional cache is a local pickle; use only caches generated by the program, or omit `--cache` for a clean rebuild.

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/cycle-pair-sieved-search.cpp" -lgmpxx -lgmp -o /tmp/old-sieve
g++ -O3 -std=c++17 "$C/cycle-prefix-sieve-fast.cpp" -lgmpxx -lgmp -o /tmp/fast-sieve
/tmp/fast-sieve --controls
python3 "$C/cycle-pair-sieved-controls.py" /tmp/fast-sieve
R="$C/cycle-prefix-remaining.in"
for e in 9 10; do
  python3 "$C/cycle-prefix-inverse-dp.py" --depth 11 --coarse 11 --select 0,1,$e < "$R" > /tmp/b1-$e.in
done
/tmp/fast-sieve 30000000 2 < /tmp/b1-9.in
/tmp/old-sieve 30000000 2 < /tmp/b1-10.in
for spec in 1,2,0 1,3,0 0,3,0; do
  python3 "$C/cycle-prefix-inverse-dp.py" --depth 10 --coarse 10 --select "$spec" --min-e 35 < "$R" > /tmp/tail-$spec.in
  /tmp/fast-sieve 30000000 2 < /tmp/tail-$spec.in
done
python3 "$C/cycle-prefix-inverse-dp.py" --depth 11 --coarse 11 --select 0,3,0 --min-e 9 --max-e 12 --forced-third < "$R" > /tmp/b3-low.in
/tmp/fast-sieve 30000000 2 < /tmp/b3-low.in
# Reproduce only completed prefixes of the larger budget-limited batches:
for row in '1,2,0 14 16' '1,3,0 13 16' '0,3,0 13 19'; do
  set -- $row
  python3 "$C/cycle-prefix-inverse-dp.py" --depth 10 --coarse 10 --select "$1" --min-e "$2" --max-e "$3" < "$R" > /tmp/mid-$1.in
  /tmp/old-sieve 30000000 2 < /tmp/mid-$1.in
done
~~~

Complete input and output SHA-256 digests:

| Batch | Input | Output |
|---|---|---|
| Backward (1,1), e=9 | `5bccc30275b4a1e4a1c705e83f4660f38f10f7d868572f8238e8cf7f256ab9ec` | `141f5689f34664360ad5357731bf7af6086c5571a24b8b9c65d668ec7750e228` |
| Backward (1,1), e=10 | `50b91f08a91365a1ccecd67744156feac05820e3f25c106a73e5804796d8f65b` | `84ce41aae79bc1ce1c85655574af4ca6ec6e50c4ec1b8c3aab4abc6268f6a2dd` |
| Forward (2,1), tail | `b6db68cc18a89822c8afd1e997378db0296813df8d25bdbb4b1ff37e2d4c5ac2` | `5314efed97bc322576112864e1fe7635a42e40f9d7253b78f527036d2f0d55cf` |
| Forward (3,1), tail | `2bbe777fde69956a77cba1ea85733582bdf45fbf171818570c0149619c3b1273` | `5ba40b81ea66544def0b2103e51072ec225cf7ab739674b6738ce96aa786a820` |
| Backward (3,3), tail | `02e27dfc7df4e9a7ad16c7a797c8c17818ba661c83ef7069f68d8387ca4d159f` | `23d81aca49493b7594567718e8d9717ae0d3f0c7c612dba8edd6754854a427d3` |
| Backward (3,3), low | `a6a9bfc87e433c982ab3f6e0202a24b4bd3c5fe14ab1b8f742848b67f4c4515a` | `f03417524912de297ac8ff5b2a8c629da105e1aa818291f1d4030c00b96f1938` |

Next work: the remaining ranges above, and a separate argument for arbitrary integers that does not reduce to finite ancestry thresholds. A complete proof must exclude all nontrivial cycles and escaping orbits. Neither the recurrence nor the specific shape check accomplishes that.
