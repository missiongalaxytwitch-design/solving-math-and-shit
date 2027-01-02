# Arbitrary extra-depth closure on the high-valuation signed-shadow slice

2 January 2027 (Toronto) · [Exact finite bound and catalogue](../checks/signed-crossing-bound.py) · [Trie matcher](../checks/signed-crossing-match.cpp) · [Independent full-leaf verifier](../checks/signed-crossing-verify.cpp) · [Log](../LOG.md)

**Result.** Complete the signed-shadow obstruction of [Note 175f](175f-mixed-ternary-projection.md) on the fixed native horizon $H=22$ and all 52,176 surviving binary classes, for **any** extra depth $1\le\ell\le v_3(M)$, with no uniform upper cap on $\ell$ or on the candidate integer $M$. No gain-improving negative shadow with distinct inverse sites can match these native prefixes. Any gain-improving shadow with repeated inverse sites must start at a phase of one of the three explicitly verified negative cycles; this uses a new local cycle floor, not a hypothesis that all negative integers converge. The previous known-cycle bypasses therefore exhaust the binary classes admitting this kind of competitor at arbitrarily high ternary valuation: 180 admit a bypass by $v_3(M)\ge60$ and 51,996 admit none at **any** depth within $v_3(M)$. The latter is a rigorous obstruction to this restricted strategy on arbitrary integers, not evidence of divergent positive orbits. It leaves competitors of depth exceeding $v_3(M)$, longer native prefixes, cost-gain comparisons involving the affine offset, and the actual Collatz conjecture open.

The starting ideas are the negative rational paths in [rStation Paper 330](https://rstation.ai/problems/collatz/papers/330), signed occupation packing in [Note 175b](175b-signed-inverse-packing.md), and the mixed suffix splitting of Note 175f; the current primary listings of 330 and [148/v1](https://rstation.ai/problems/collatz/papers/148/v1) were rechecked for this increment. The new bound is a product-loss bound with a finite low-site tail and an infinite analytic high-site tail; the repeated-site reduction is a separate intercept argument. No reliance is placed on a paper claiming convergence of all negative integers. The finite baseline and no-tie results of Notes 175e–f are inputs. No Lean verification is claimed.

## 1. Reflect the negative shadow and remove the depth dependence

Retain the notation of 175f. The positive source $M$ has native prefix $x=(3^q M+C)/2^s$ with $s\le22$, $q>0$ and $3^q/2^s>1$ on each retained nonempty prefix. A matched $q$-departure suffix of a competitor has cost $b=s+d$ and intercept $Q$, hence begins at $z=2^dM+D$ with $D=(2^dC-Q)/3^q$. The finite tie audit forces $d\ge0$ and $D=0$ if $d=0$; the signed legality and positive-shadow obstruction of 175f force $D<0$ and $d\ge1$ for a strictly gain-improving extension of depth $\ell\le v_3(M)$. The empty native prefix cannot yield a nonzero offset.

Write $W=-D>0$. Every cost-$b$ word with $q$ odds has odd positions $0\le t_1<\cdots<t_q<b$, so $t_j\le b-q+j-1$. Its intercept satisfies
$$ Q/3^q=\sum_{j=1}^q 2^{t_j}/3^j < 2^{b-q}. $$
Consequently $W/2^d<2^{s-q}\le256$: if $s-q\ge9$ then $q\le13$ and $3^q/2^s\le3^{13}/2^{22}<1$, a contradiction.

The negative shadow inverse steps in magnitude are $U_0=W$, $U_i=(2^{e_i}U_{i-1}+1)/3>0$, for positive gaps $e_i$. Each is odd, and read in reverse they are exact forward odd steps of $V(u)=(3u-1)/2^{v_2(3u-1)}$. With $c=\sum e_i$ and $J=U_\ell$, multiplying the exact relations gives
$$ J=\frac{2^{d+c}}{3^\ell}\frac{W}{2^d}\prod_{i=1}^\ell(1-1/(3U_i))^{-1}
<256\prod_{i=1}^\ell(1-1/(3U_i))^{-1}.\tag{1} $$
This needs only a strict gain crossing, not necessarily the first one. If the product sites $U_1,\ldots,U_\ell$ are distinct, the product is uniformly bounded by the next calculation, independent of their number. If $U_0$ alone repeats one of them, the product sites are still distinct.

## 2. Exact high/low product bound

Put $F=2^{16}$. For any finite distinct forward odd segment $U_\ell,\ldots,U_1$, split before its first odd site at most $F$ if there is one. Its initial high part, expanded to shortcut vertices with reflected shortcut $p\mapsto p/2$ (even), $(3p-1)/2$ (odd), remains strictly above $F$ and distinct. Indeed, the intervening even halvings are at least their following odd endpoint; an even repeat would force a repeated following odd. Stop at the last high odd site, not after its departure. The low-start remainder may rise above $F$, but its entire future through first repetition is covered by the finite trajectory check below.

For a simple shortcut segment wholly above $F$, let $N_m,O_m$ be upper envelopes of its total and odd vertex counts up to $2^m$. Start both at zero for $m\le16$. As in 175b, a length-$m$ parity word determines one residue modulo $2^m$, and with $k$ odds its endpoint is at most $3^k$ when starting at most $2^m$. At most $m$ starts lack $m$ subsequent steps in the segment. All the other starts with endpoint at most $2^j$ inject into at most $N_j$ sites. For $16< m\le384$, compute
$$ N_m\le\min(2^m-F,m+A_0,\min_{16\le j<m}(N_j+m+A_{k(j)})), $$
$$ O_m\le\min((2^m-F)/2,m+B_0,N_m,\min_{16\le j<m}(N_j+m+B_{k(j)})), $$
where $k(j)=\min\{k:3^k>2^j\}$ and $A_k,B_k$ are cumulative counts of admissible length-$m$ parity words with at least $k$ odds, unrestricted or starting odd respectively. For $m\le80$, count by Pascal addition, dropping a prefix of length $i$ with $h$ odds if $2^m3^h\le F2^i$. This is a necessary condition, since the actual affine correction is negative. Beyond 80 use all binomial words. The recurrence is an upper envelope: an admissible word need not actually occur. It uses no assumption on the number of vertices of the high segment.

The uniform power envelope $N_m\le7\,2^{19m/20}$ from 175b applies because all vertices exceed 1. Its proof uses the rational tilt $94/149$, $94/55$, and the exact integer inequalities reproduced in the checker. Partial summation and the geometric tail give
$$ \sum_{u\text{ high odd site}}\frac1u
\le \sum_{m=17}^{384}\frac{O_m}{2^m}
+\frac{7(483/500)^{385}}{17/500}<5.912.\tag{2} $$
The strict bound is rational arithmetic in the checker (the unrounded value is about 5.91121319). The tail is valid for unbounded height since $2^{19/20}<1932/1000$; it is not an empirical truncation.

Use $-\log(1-1/(3u))\le1/(3u-1)$. For high sites $1/(3u-1)\le [F/(3F-1)]/u$. For the remainder from the first low odd site, directly check all 32,768 odd starts below $F$ by the reflected odd map $V$. Each reaches a previously checked path or one of the three verified cycles with odd phases $(1)$, $(5,7)$, $(17,25,37,55,41,61,91)$. Cache at each visited site a sum of $\lceil 2^{40}/(3u-1)\rceil$ along the path to the cycle plus one full lap. A repeated off-cycle state or failure to terminate is an assertion failure. The maximum cache value among starts below $F$, divided by $2^{40}$, is exactly $5/8$ (at 3; 52,322 distinct memoized sites, maximum magnitude 130,030,819). This bounds the loss on any distinct finite continuation of that low start, even if it includes a whole cycle. No claim is made about larger unvisited starts.

Combining with (1), the exact rational upper bound on the logarithmic product loss is the unrounded right side of (2) times $F/(3F-1)$ plus $5/8$, approximately 2.59541442. For an exact upper bound on the exponential of this rational $a$, evaluate terms through $n=32$ and bound the remainder by
$$ \frac{a^{33}}{33!}\frac1{1-a/34}. $$
Multiplying by 256 and using integrality yields $J\le3430$. All arithmetic deciding this bound is exact; decimals above are explanatory only.

## 3. Complete bounded-source catalogue and absence of matching suffixes

From each positive odd $J\le3430$, follow the reflected odd map until its first repeated state. Consider every positive length prefix, including a final endpoint that repeats once (it is excluded from the product sites). For endpoint $W$, total gap cost $c$ and length $\ell$, include the key $(d,D)=(d,-W)$ for every $d\ge1$ with $2^{d+c}<3^\ell$ and $W<256\,2^d$. For a fixed key keep a least-length witness $(\ell,J,c)$. This enumerates all possible keys in the distinct-product-site case of (1); it may include unnecessary keys but cannot omit a qualifying one.

The exact catalogue contains 65 keys, 58 distinct offsets, maximum $|D|=11071$, maximum $d=6$, and maximum retained witness depth 24. Every listed witness is independently replayed with the reflected odd map, checked for distinct product sites, and checked for a strict gain inequality. [Catalogue](../checks/signed-crossing-catalogue.out).

For every native prefix of length $s$ on the binary survivor trie, evaluate the competitor starting at $2^dM+D$ for $s+d$ shortcuts. Its first $d$ parities are those of $D$: their replay is $3^aM+T^d(D)$ with $a$ signed odd departures. The remaining $s$ parities depend only on $M\bmod 2^s$. Match if the total odd count is $q$ and the final value is the native endpoint. Equal counts guarantee equal affine slope with respect to $M$, so the endpoint equality test at one representative proves equality throughout the residue. The trie matcher checked 114,862 nodes including the root and found **zero** matches. The independent verifier instead visits each of the 52,176 full binary leaves at $M=2^{22}+r$, builds its native prefix trajectory literally, replays every catalogue key and compares every native endpoint. It likewise finds zero matches. Neither requires the original inverse search to be complete beyond the given finite binary baseline.

## 4. Repeated shadows force a locally bounded cycle phase

If the product sites repeat, the deterministic signed forward path from that repeat through $D$ is in a negative cycle, so $D$ is a cycle phase. A priori this could be an unknown negative cycle at enormous magnitude. The matched finite suffix bounds another phase independently of $d$.

Let $a$ be the number of odd departures of $D$ in its first $d$ signed shortcuts, and $D_d=T^d(D)<0$. Those $d$ shortcuts from $z$ give exactly $3^aM+D_d$. The remaining $s$ shortcuts of the matched suffix have $q'=q-a\ge0$ odds and nonnegative intercept $Q'$. Its endpoint is
$$ x=(3^qM+3^{q'}D_d+Q')/2^s. $$
Equality with the native endpoint gives $3^{q'}D_d=C-Q'$. If $q'=0$, $Q'=0$ and this is impossible. Otherwise the same intercept estimate used in section 1 yields
$$ 0<|D_d|=(Q'-C)/3^{q'}<2^{s-q'}\le2^{21}.\tag{3} $$
On a cycle, the next odd magnitude is no greater than $|D_d|$ if it is even, or $|D_d|$ itself if odd. Thus the cycle contains an odd magnitude strictly below $2^{21}$.

The independent verifier checks **every** odd magnitude below $2^{21}$, with exact guarded integer arithmetic, seeding only the three explicitly verified cycles. It follows each orbit until a previously verified odd state, caching only states below the bound, with an assertion cap that must never be reached. All 1,048,576 starts pass; 1,768,215 previously unverified odd transitions were executed and the maximum magnitude encountered before an already verified site was 2,195,383,955,275. Therefore a repeated shadow must be on one of these known cycles. This is not a classification of all negative cycles, only those that could match a finite native prefix.

For each of the ten odd phases $D$ of these cycles, the feasible values of $d$ are finite: if the first $d$ shortcuts from $D$ contain more than $q\le22$ odds, a $q$-departure matched suffix is impossible. For every eligible key, inverse cycle laps eventually make $2^{d+c}/3^\ell<1$ (over a lap the reflected forward coefficient is greater than one). The independent verifier computes the first such cycle-only threshold with exact powers and repeats the full-leaf match. It reproduces the Note 175f distribution:

| First certified cycle-only threshold $\ell$ | Binary classes |
|---:|---:|
| 4 | 160 |
| 7 | 4 |
| 36 | 10 |
| 60 | 6 |
| No feasible phase match | 51,996 |

The thresholds are sufficient; we do not claim they are the least across all extensions with off-cycle departures after some laps. If $v_3(M)\ge60$, the 180 classes with a match admit a strictly smaller actual positive source: the coefficient is less than one and its signed offset is negative, while actual inverse legality and positivity follow from the ternary congruence. On the other 51,996 classes no key is possible at any extra depth within $v_3(M)$, whether the shadow repeats or not. This conclusion is independent of how high the ternary valuation itself is. It says nothing about competitors with depth exceeding that valuation, or gain comparisons outside the hypothesis. In particular it does not force any hypothetical least positive failure into or out of this remaining set.

## 5. Reproduction and status

Run from the repository root, assertions enabled:

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/directed-inverse-control.cpp" -o /tmp/dic
/tmp/dic 22 > /tmp/cross-base.out
sha256sum /tmp/cross-base.out
# dc020382111b33d2370b8f70aaffd49bcd911f67923988d372ace597f682f627
python3 "$C/signed-crossing-bound.py" > /tmp/cross-catalogue.out
g++ -O3 -std=c++17 "$C/signed-crossing-match.cpp" -o /tmp/scmatch
/tmp/scmatch 22 /tmp/cross-base.out /tmp/cross-catalogue.out > /tmp/cross-matches.out
g++ -O3 -std=c++17 "$C/signed-crossing-verify.cpp" -lgmpxx -lgmp -o /tmp/scverify
/tmp/scverify 22 /tmp/cross-base.out /tmp/cross-catalogue.out
sha256sum /tmp/cross-catalogue.out
# b42c347cf4e72f3a97fee17088a40f083843b5a37ae2a82d7aebd61dcab17311
~~~

The analytic reductions are explicit but not formalized in Lean. The two matching programs are independent in traversal and representative evaluation; they share the catalogue and binary baseline. The bound relies on the proved occupation inequality of Note 175b and on the finite no-tie and native slope audits of Note 175f. The negative-floor check is finite only, used solely after (3) reduces the potential cycle phase to that floor. This closes a narrowly defined arbitrary-depth extension strategy, not the classical conjecture. Next investigate depths beyond the source valuation, or change the native horizon and analyze whether the obstruction persists rather than extrapolating this finite binary calculation.
