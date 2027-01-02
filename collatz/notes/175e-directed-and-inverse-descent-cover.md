# Exact inverse-coalescence and directed-test descent covers

2 January 2027 (Toronto) · [Inverse cover](../checks/directed-inverse-control.cpp) · [Independent witness verifier](../checks/directed-inverse-verify.py) · [Small exhaustive control](../checks/directed-inverse-controls.py) · [Directed search](../checks/directed-descent-search.cpp) · [Independent directed verifier](../checks/directed-descent-verify.py) · [Results](../checks/directed-inverse-summary.txt) · [Log](../LOG.md)

**Result.** For a hypothetical least positive integer $M$ failing classical Collatz, retain the published verified floor $F=2^{71}$. Among the $2^{20}=1,048,576$ residues $M\equiv3\pmod4$ at modulus $2^{22}$, an exact finite ordinary shortcut-prefix search excludes 955,354. By admitting competing inverse histories of no greater odd count at **every** endpoint, including even endpoints and the last endpoint of undetermined parity, another **41,046** residues are excluded, leaving 52,176. This is an arithmetic exclusion of full unbounded residue classes above $F$, not an enumeration of starting integers below $2^{22}$. Each of the 41,046 alternative sources was independently verified. It does not exclude all residues or arbitrary escape.

Separately, we explore the directed test of [Papers 345/v1](https://rstation.ai/problems/collatz/papers/345), [348/v1](https://rstation.ai/problems/collatz/papers/348) and [370/v1](https://rstation.ai/problems/collatz/papers/370):
$$ R(81s+2)=1\ \Longrightarrow\ R(729s+20)=1\quad(s\ge0), $$
where $R(x)=1$ means the positive integer reaches one. Paper 370's appendix reports a linear comparison of the first failed test with the least nonconvergent integer, with parameter cap $32768M$. We did not recover or replay its supplement's full 1,229-row certificate. Instead we generated independent finite covers with several smaller parameter caps and verified the actual identities on all successful rows. For the subset of the 52,176 remaining classes covered with cap $M$, the existence of a hypothetical $M$ implies a failed directed test at some parameter $s\le M$. This subset contains 30,658 classes (58.76% of the remainder). At cap $64M$, the cumulative union leaves 15,252 classes; at $32768M$ it leaves 14,234. These are **partial, conditional** covers. They do not improve the published global bound, reproduce its full cover, prove every directed test or resolve Collatz.

## 1. Exact inverse comparisons at a finite shortcut clock

Use the shortcut map $T(x)=x/2$ for even $x$, $T(x)=(3x+1)/2$ for odd $x$. Even $M$ and $M\equiv1\pmod4$ are excluded by one and two ordinary shortcuts respectively, since $M>F$.

Write $M=r+2^H v$ with $H=22$, $r\equiv3\pmod4$, $0\le r<2^H$. Then $v\ge v_0=F/2^H$. For any $s\le H$, the first $s$ parity decisions are fixed on this cylinder. The exact endpoint is $x=a+d v$, with
$$ d=3^q2^{H-s} $$
where $q$ is the number of odd departures. The endpoint need not be odd, and when $s=H$ its parity is not specified by the source cylinder. Ordinary descent is verified by $d\le2^H$, $a+d v_0<r+F$. These inequalities imply $x<M$ for all $v\ge v_0$; positivity follows from the actual shortcut transitions.

Consider a competing word of $k$ odd departures, positive elapsed halving gaps $g_1,\ldots,g_k$, total cost $t$, and intercept
$$ C=\sum_{i=0}^{k-1}3^{k-1-i}2^{g_1+\cdots+g_i}. $$
As usual the putative source is
$$ b=(2^t x-C)/3^k. $$
The congruence $2^t x\equiv C\pmod{3^k}$ is sufficient to reverse the steps: for the final prescribed gap $g_k$, $(2^{g_k}x-1)/3$ is a positive odd integer, and its integer congruence for the earlier gaps follows from $C=3C_{k-1}+2^{t-g_k}$. Iterating proves legality. **If $x$ is even, the last gap is merely a partial halving run.** The forward trajectory still reaches $x$ in the stated $t$ shortcuts, even if further halvings would occur before the next odd departure. No endpoint parity assumption is required. Earlier departures are from odd integers. This permits comparisons at all $s\le H$, including $s=H$.

Restrict competing $k\le q$. Every relevant legal cost is determined by $a\bmod 3^k$ because $3^k\mid d$. The derivative of $b$ relative to $M$ is $2^{t-s}3^{q-k}$. If it is at most one, then $t\le s\le H$; a larger derivative cannot give descent on the whole unbounded cylinder. At fixed $k$ and residue, choose minimum $t$ and maximum $C$ among minimum-cost words, as in [Note 175d](175d-near-diagonal-gain-veto.md). This choice suffices throughout the floor cylinder: at equal cost the intercept decides, and decreasing cost strictly decreases the source for $M>F$. Indeed $C/3^k<2^{H-1}$ for every word of cost at most $H$, while $x/3^k\ge 2^{-s}M>2^{71-H}$ for $k\le q$. Thus the change of the leading term when reducing cost by at least one dominates any intercept difference. This also follows from direct comparison of the exact affine functions.

Generate every positive-gap composition of total cost at most $H$, preserving $(k,t,C)$ and residue $r_k\equiv2^{-t}C\pmod{3^k}$. Appending a gap $e$ replaces residue by $(3r_k+1)2^{-e}\pmod{3^{k+1}}$ and intercept by $3C+2^t$. Store only the best pair per depth and unit residue. At $H=22$ there are $2^{22}-1=4,194,303$ words and 889,179 stored rows. For each of the $2^{20}$ input residues, use the ordinary trajectory through $H$ and test every prefix against the stored row at each competing depth $1,\ldots,q$ (stop searching for further inverse certificates after the first successful one, but prioritize any ordinary descent within the entire horizon). The candidate affine source must be positive at $v_0$ and satisfy the same slope and endpoint inequalities as ordinary descent. This proves smaller coalescent sources, which reach one by the minimality of $M$. There is no distinct-product or inverse cost asymptotic premise here.

| Method | New excluded classes | Remaining out of $2^{20}$ |
|---|---:|---:|
| Ordinary descent through 22 shortcuts | 955,354 | 93,222 |
| Plus earlier comparison restricted to odd endpoints before date 22 (exploratory) | 36,405 | 56,817 |
| Plus all prefix endpoints incl. partial halving run and date 22 (final) | 41,046 relative to ordinary | 52,176 |

Thus 44.03% of the ordinary survivors are eliminated by this finite inverse comparison, without using the directed implication. The exact output is reproducible from [the checker](../checks/directed-inverse-control.cpp). Its SHA-256 and the independent verifier's output are recorded in [the summary](../checks/directed-inverse-summary.txt). The independent verifier reconstructs the gap word from $(k,t,C)$ by subtracting successive terms and taking valuations, replays every affine reverse step on the full source cylinder, checks positivity and exact integrality, and checks descent. This covers 41,046 inverse cases (201,529 symbolic inverse steps) plus all 955,354 ordinary certificates. A separate small exhaustive control, using compositions generated by subsets of cuts rather than the forward residue recursion, compared 511 full classifications at horizons 2–10 using 1,243,832 actual composition comparisons. All passed. We did not independently enumerate all words for the large horizon in the second implementation.

## 2. Exact directed replacement

Define $A(s)=81s+2$, $B(s)=729s+20$. On the parameter class $s=s_0+2^l w$, $0\le s_0<2^l$, exact parity fixes
$$ T^l B(s)=b+m w,\qquad T^h A(s)=c+e w,\quad 0\le h\le l, $$
with $m=729\,3^{q_B}$ and $e=81\,3^{q_A}2^{l-h}$. A failing affine state $x=a+d v$ can be represented by the first arm whenever $m\mid d$ and $a\equiv b\pmod m$. Substitute
$$
 w=(a-b)/m+(d/m)v,
 \quad s=s_0+2^l w,
 \quad y=c+e w.                                           \tag{1}
$$
If $s\ge0$ and the directed test at that parameter holds, the contrapositive implies $y$ fails as well: $B(s)$ fails because it joins the current state, so $A(s)$ fails, as does its indicated forward image. We require the actual $s$ and $y$ to be nonnegative and positive respectively for every $v\ge v_0$. The bound $s\le K M$ for rational $K$ is equivalent to two affine inequalities: the derivative of $s$ does not exceed $K2^H$ and the comparison holds at $v_0$. Formula (1) holds even when the symbolic representative $w$ at $v=0$ is negative; actual nonnegative $s$ and $0\le s_0<2^l$ ensure the realized $w$ is nonnegative on the high cylinder.

First consider single replacements with $e/m\le1/3$ and parameter coefficient $2^l/m\le K$. For any positive target $x=b+mw$, the parameter is strictly below $(2^l/m)x$ because the shortcut intercept is nonnegative and the initial constant of $B$ is 20. For sufficiently large targets, one such rule also gives a smaller failing state provided its test holds. These candidates cover classes modulo $m$, a power of 3; a finite ternary trie counts their exact union among units. Exhausting all parameter residues $s_0$ for $0\le l\le20$ gives a covered unit fraction
$$ 449496881743/1694577218886\approx26.53\% $$
for $K=32768$ (already the same for $K=64$). This is far from full coverage at that depth. The [single-rule checker](../checks/directed-ternary-cover.cpp) uses the least slope among $0\le h\le l$ on the A arm. The independent direct-lift [control](../checks/directed-ternary-controls.py) checks 2,047 parameter residues through depth ten and 77 exact union counts using a residue set rather than a trie. The full sweep output is [here](../checks/directed-ternary-cover.out). The fraction is relative to unit target residues and not to actual failing trajectories.

## 3. Chaining replacements and reporting only verified coverage

The independent search starts at $r=3,h=2$ for $M=r+2^h v$. It refines dyadic parity cylinders as needed and tries ordinary shortcuts and conditional replacements (1). It generates all paired rules through parameter precision 18 and a restricted subset through precision 32: after 18 retain only $q_B\le6$. At each node it selects a smallest available slope among shrinking replacements within a given parameter cap. It also tries limited chains of slope-preserving translations (up to five, with at most 512 inspected nodes) to reach a shrinking replacement. These are **heuristics**, not an exhaustive search over all possible chains. Ordinary descent is preferred when already forced by the current dyadic precision. Exact revisited-state tests omit replacements that merely undo an earlier path, including forced ordinary steps afterwards. For illustration a naive greedy path on $M\equiv667\pmod{2048}$ reaches $6425+19683v$ after eleven ordinary shortcuts; the replacement with $(l,s_0,h)=(23,2738028,22)$ returns to $4283+13122v$, and one ordinary step reaches the very same state again. This shows why a local slope drop is not necessarily a descent algorithm.

Every search output consists of terminal `OK` or `FAIL` cylinders. The verifier trusts only an `OK` row after checking the exact affine identity of every ordinary or directed operation, the parameter and positivity bounds, and a final strict descent for the whole high cylinder. It also verifies disjointness and exact dyadic coverage by **all** rows (including failures); every skipped/limited/failed search is counted as uncovered. The union of successful rows from different runs is taken at precision $2^{22}$; larger cap runs need not contain all earlier successes because their greedy choices differ. Caps below $1/729$ are special: if $K=1/730$ or $1/1024$, then $729 K M+20<M$ for $M>F$. The directed tests in these certificates already hold by minimality since their B arm is below $M$. In this experiment all such successful classes were also covered by the independent all-endpoint inverse search.

Here are the cumulative unions, **including** the independent unconditional inverse cover, with the remaining classes in the right column. A cap-$K$ certificate means that a least failure in its class implies at least one failed directed test with $s\le K M$ (unless the class was already excluded by ordinary/inverse descent, or automatically true tests). It does not say the particular tested parameters are verified to reach one.

| Parameter cap $K$ | Union of excluded-or-bounded classes | Remaining |
|---:|---:|---:|
| 0 (inverse + ordinary only) | 996,400 | 52,176 |
| 1/730 | 996,400 | 52,176 |
| 1/256 | 996,500 | 52,076 |
| 1/16 | 997,699 | 50,877 |
| 1 | 1,027,058 | 21,518 |
| 64 | 1,033,324 | 15,252 |
| 32768 | 1,034,342 | 14,234 |

The independent verifier checked 104,087 successful rows across the eight separate runs, comprising 2,270,174 exact operations (62,154 of them directed replacements). All passed. [Per-cap counts and output digests](../checks/directed-descent-summary.csv) and [union counts](../checks/directed-inverse-summary.txt) are saved. We omit the large mechanically generated witness streams, which are regenerated by the exact commands below and can be authenticated against those digests. The ordinary baseline in the two separate implementations agrees on every residue class. No conditional result is credited as unconditional except the caps whose B arms necessarily lie below $M$.

## 4. Reproduction and remaining problem

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/directed-ternary-cover.cpp" -o /tmp/dtc
/tmp/dtc 20 > /tmp/ternary.out
diff -u "$C/directed-ternary-cover.out" /tmp/ternary.out
python3 "$C/directed-ternary-controls.py" /tmp/dtc

g++ -O3 -std=c++17 "$C/directed-descent-search.cpp" -o /tmp/dds
mkdir -p /tmp/directed-replay
for cap in 0 1/1024 1/730 1/256 1/16 1 64 32768; do
  fname=$(printf '%s' "$cap" | tr / _)
  /tmp/dds 32 22 "$cap" > "/tmp/directed-replay/$fname.txt"
done
python3 "$C/directed-descent-verify.py" /tmp/directed-replay > /tmp/directed-descent-summary.csv
diff -u "$C/directed-descent-summary.csv" /tmp/directed-descent-summary.csv

g++ -O3 -std=c++17 "$C/directed-inverse-control.cpp" -o /tmp/dic
python3 "$C/directed-inverse-controls.py" /tmp/dic
/tmp/dic 22 > /tmp/directed-inverse-control.out
# Run after directed-descent-verify.py, which establishes the directed certificates.
python3 "$C/directed-inverse-verify.py" /tmp/directed-replay /tmp/directed-inverse-control.out > /tmp/directed-inverse-summary.txt
diff -u "$C/directed-inverse-summary.txt" /tmp/directed-inverse-summary.txt
~~~

All numeric exclusion tests in the verifiers are exact affine integer/rational calculations. Tightening the heuristic signed-representative magnitude cap to $2^{70}$ and rerunning all eight search configurations produced byte-identical outputs. The search uses bounded signed and unsigned 128-bit arithmetic and explicit search limits; the independent Python verifier, not the heuristic, is the credited certificate check. We consulted the December source pages of Papers 345 and 348, the full visible appendix and optimization context of Paper 370, and the matched-depth context of [139/v2](https://rstation.ai/problems/collatz/papers/139/v2). We do not claim priority for the directed-test mechanism, elementary word affine comparison, or general descent-cover concept. No Lean executable was available, no independent full large enumeration or earlier source supplement reproduction is claimed, and the published floor is not independently reverified here. In particular the remaining residues at each finite cutoff are neither counterexamples nor evidence for one. The complete arbitrary-integer proof would need to eliminate the residue survivors at all scales (or prove the directed implication for every parameter and supply a complete valid reduction). This increment does neither.
