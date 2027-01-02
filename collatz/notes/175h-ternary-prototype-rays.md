# Nonzero ternary prototype rays and genuine extra-depth barriers

2 January 2027 (Toronto) · [Prototype catalogue](../checks/ternary-prototype-catalogue.py) · [Intercept-index matcher](../checks/ternary-prototype-match.cpp) · [Literal matcher](../checks/ternary-prototype-literal.cpp) · [CRT and convergent lifts](../checks/ternary-prototype-lifts.py) · [729-prototype distribution](../checks/ternary-prototype-H22-R6.out) · [Log](../LOG.md)

**Result.** Extend the high-valuation shadow closure of [Note 175g](175g-signed-crossing-closure.md) to any fixed **nonnegative integer** ternary prototype $m$: an extra inverse history of depth $\ell$ is tested on the slice $M\equiv m\pmod{3^\ell}$, not just $3^\ell\mid M$. This allows $v_3(M)=0$ and arbitrarily large $\ell$. For each prototype whose finitely many required positive starts have been verified to reach one, reduce every potential strictly gain-improving extra-depth history on the 52,176 binary survivors at native horizon 22 to a finite set of offset keys. Negative distinct-site keys reuse the previous uniform bound 3430; repeated negative sites reuse the local cycle floor, even for nonzero $m$. Positive sites reduce to starts at most $m+7$. The complete test on $0\le m<729$ finds 254 prototypes with no match on any binary survivor, 357 admitting a match on every survivor, and 118 with partial coverage. The first class includes $m=1$, entirely outside the positive-valuation slice. We also remove the strict-gain restriction for sufficiently large sources on these obstructed rays by an elementary intercept estimate. Consequently, for any fixed binary survivor and any $k$, there are arbitrarily large positive sources (including explicitly convergent ones) agreeing with 1 modulo $3^k$ for which no smaller odd source joins any of the first 22 native shortcut endpoints at odd depth at most native depth plus $k$. This is a limitation of the strategy, not a counterexample to Collatz.

The approach is related in particular to the two-shadow finite criterion and genuine depth barriers of [rStation Paper 65](https://rstation.ai/problems/collatz/papers/65), which concerns prefixes of a specific repeated word on the zero ternary ray, and the inverse-minimum formulations in [Paper 148/v1](https://rstation.ai/problems/collatz/papers/148/v1) and [Paper 330](https://rstation.ai/problems/collatz/papers/330). We rechecked these primary listings and the statement and certificate discussion of Paper 65. The contribution here is the fixed finite native horizon across the full surviving binary list, a general nonnegative prototype, the global distinct-shadow product bound from 175g, and the exact all-depth ray classification. The prior finite baseline, slope and tie audits and signed floor/product certificates are inputs, not independently formalized here.

## 1. Substitute an arbitrary nonnegative prototype

Use the notation of 175f–g. A native nonempty prefix has cost $s\le22$, $q>0$ odds, intercept $C$, endpoint $x=(3^qM+C)/2^s$, and $\beta=C/3^q\le22/3$. Split a longer inverse history into its last $q$ odd departures with cost $s+d$ and intercept $Q$, and its initial $\ell>0$ odd departures with cost $c$. Its intermediate state is $z=2^dM+D$ where $D=(2^dC-Q)/3^q$. On the baseline survivors $d\ge0$ and $D=0$ if $d=0$. The empty native prefix also allows only this latter key. By the same intercept bound as 175g,
$$ -256<D/2^d\le\beta\le22/3.\tag{1} $$
The lower bound follows from $Q/3^q<2^{s+d-q}$ and $s-q\le8$. It is valid even when $D$ is nonnegative.

Suppose $M\equiv m\pmod{3^\ell}$ and $m\ge0$ is fixed. In the extra inverse word replace the actual target $z$ by
$$ Z=2^d m+D. $$
It remains integral at each inverse step: after $i$ inverse odd departures the corresponding actual-minus-prototype difference is $2^{d+c_i}(M-m)/3^i$. All reconstructed inverse predecessor states are odd. The terminal signed prototype source $J$ and actual source $y$ satisfy
$$ y=\rho(M-m)+J,\qquad \rho=2^{d+c}/3^\ell<1.\tag{2} $$
If $Z=0$ no first odd inverse is possible. Unlike the case $m=0$, the key $d=0,D=0$ can now support a direct inverse history to $M$. For $d\ge1$ the signed target $Z$ is odd since $D$ is odd. For $d=0$ it is $m$, which can be either odd or even; the last halving run in the prototype forward path can be partial.

### Positive prototypes

If $Z>0$, all signed prototype inverse predecessors are positive and
$$ 0<J<Z/2^d\le m+\beta\le m+22/3.\tag{3} $$
Thus $J$ is an odd integer at most $m+7$. For $d=0$ the sharper $J<m$ holds. For these finitely many positive odd starts, check termination to 1, and enumerate their forward odd paths with every positive-length endpoint (for $d=0$, all shortcut endpoints, including even ones). Any extension with a repeated positive site can be shortened to a path to the same target by deleting full $1\to2\to1$ shortcut laps: each removed lap changes $2^c/3^\ell$ by a factor $3/4$, strictly improving gain. If the shortened path has no odd departure, the original was a cycle-only history and could not have strict gain improvement with $d\ge0$. Hence first-arrival paths suffice for this existence question. At each positive odd target $Z$ for $d\ge1$ retain every $d$ satisfying (1) and $2^{d+c}<3^\ell$. The bound $d\le\lfloor\log_2(3^\ell/2^c)\rfloor$ makes this finite; use integer comparisons.

### Negative prototypes

If $Z<0$, necessarily $d\ge1$ and
$$ |Z|/2^d<256-m. $$
In particular there are no negative prototypes for $m\ge256$. The distinct-product-site proof of 175g works without change with $W=|Z|$ in place of $|D|$, and $J$ replaced by its magnitude: the extra inverse source has magnitude at most 3430. The 65-key catalogue $(d,Z)$ from 175g is a superset for every $m\ge0$, because the upper bound on $W/2^d$ has only decreased. Retain the keys with $m+|Z|/2^d<256$.

If negative product sites repeat, $Z$ is in a negative cycle. To reduce its phase to the verified local floor, first replay $d$ signed shortcuts from $D$: write $D_d=T^d(D)$ and let $a$ be their odd count. The first $d$ parities of both $Z=2^d m+D$ and the actual $z$ are those of $D$, and $T^d(Z)=3^a m+D_d<0$. In the remaining $s$ shortcuts let $q'=q-a$ and $Q'$ be their intercept. Endpoint equality gives $3^{q'}D_d=C-Q'$. Exactly as in 175g, $q'\ge1$ and $|D_d|<2^{s-q'}\le2^{21}$. Since $m\ge0$, the magnitude of the negative cycle site $T^d(Z)$ is at most $|D_d|$. The cycle therefore contains an odd magnitude below the previously checked floor $2^{21}$. Only the three verified negative cycles can be involved; no assumption about higher unknown negative cycles is needed.

For each such odd phase $Z$, consider all $d$ whose first $d$ shortcuts contain at most 22 odds, filtering (1). The first cycle-only strict gain threshold is finite, and provides a legal witness. A different history may cross sooner after departing a cycle that has already been traversed; the retained cycle-only threshold is sufficient, not claimed globally minimal. Thus for each fixed $m$ the finite catalogue is **complete for the existence of a matching key at some extra depth**, even when the first witness for the key is not the globally earliest one.

After finding a matched key with witness depth $L$, all positive sources on its binary cylinder with $M\equiv m\pmod{3^L}$ have a legal gain-improving history. If $J\le m$, (2) gives strict actual descent whenever $M>m$. If $J>m$, verify at the convergence floor $F=2^{71}$ the exact inequality
$$ (3^L-2^{d+c})(F-m)>3^L(J-m).\tag{4} $$
Every selected improvement in the computations below passes this check (or has $J\le m$). This avoids substituting a derivative comparison for actual descent at the finite floor.

## 2. Match all keys by an intercept index, independently test the result

For a fixed key $(m,d,Z)$ with $d\ge1$, after the first $d$ shortcuts from the actual target the state is $3^a M+v$, where $a$ is the odd count in the first $d$ signed shortcuts from $Z$, and
$$ v=T^d(Z)-3^a m. $$
The remaining $s$ shortcuts must have $q'=q-a$ odd departures. Their intercept $Q'$ must satisfy
$$ Q'=C-3^{q'}v.\tag{5} $$
Conversely, if this is the intercept of a length-$s$ word with $q'$ odds, the word is actually realized by $3^aM+v$ on the native binary cylinder: its affine endpoint is the native one, hence integral; the congruence for that word determines the unique starting residue modulo $2^s$ because its coefficient numerator is odd. Every length-$s$ bit word has one such residue, by successive shortcut parity determination. This also covers an initially even run in the remaining $s$ steps, and $q'=0$ with $Q'=0$. It does not require an odd start for that suffix.

Generate all intercepts of all parity words of each length $1\le s\le22$ by the recurrence $Q'\mapsto Q'$ (even) or $3Q'+2^s$ (odd), incrementing the odd count in the latter case. Index the rows by the residue of $Q'$ modulo $3^{q'}$. At each retained native trie prefix and each $1\le a\le q$, iterate only intercepts congruent to $C$ modulo $3^{q-a}$; derive $v=(C-Q')/3^{q-a}$ and look up every catalogue key with that $(a,v)$. This is a new matching method; no enumeration of longer inverse compositions is needed for the unbounded-depth catalogue.

All catalogue witnesses are independently replayed by literal signed shortcut steps, checking the final state, exact odd count, and strict gain by integer powers. Every improving key found in the intercept-index traversal is also replayed on a positive binary representative through the entire $s+d$ suffix, checking exact odd count and endpoint equality and (4) where applicable. The independent literal matcher ignores the intercept index and the trie: it follows every catalogue key separately on each full binary leaf, in increasing sufficient depth, and compares native endpoints. On the 43 selected prototypes $0,\ldots,32,63,64,127,128,255,256,511,512,1023,1024$ it gives identical distributions over 2,243,568 prototype/binary pairs (15,398 catalogue keys for the sample).

In addition, use the existing exact finite-depth-six witness rows of Note 175f. Independently enumerate all extra inverse compositions of gain cost up to six odds, project each supplied matched suffix onto the 729 residues, and use a bitset union along each native binary path. Compare **each** of the 38,036,304 mixed cells against the all-depth prototype classification: any old finite certificate must have a matching prototype key, and any new selected witness of depth at most six must be in the old finite cover. This checks compatibility at the class level, not just the total.

## 3. Full 729-prototype result

For an integer prototype $m$ and a surviving binary class, define "matched" to mean at least one gain-improving extension key exists with some finite extra depth on the nested ternary ray $M\equiv m\pmod{3^\ell}$. The recorded least selected depth is a sufficient agreement depth, not necessarily the global minimum. For every unmatched pair, no such competitor exists at any extra depth for which the relevant congruence to $m$ holds.

| Prototype range | All binary classes matched | None matched | Partial | Unmatched prototype/binary pairs | Total pairs |
|---|---:|---:|---:|---:|---:|
| 0–2 | 1 | 1 | 1 | 104,172 | 156,528 |
| 0–8 | 4 | 4 | 1 | 260,700 | 469,584 |
| 0–26 | 13 | 13 | 1 | 730,284 | 1,408,752 |
| 0–80 | 41 | 16 | 24 | 1,818,589 | 4,226,256 |
| 0–242 | 123 | 62 | 58 | 5,613,657 | 12,678,768 |
| 0–728 | 357 | 254 | 118 | 18,058,414 | 38,036,304 |

The 729 positive-prototype checks cover every required odd start through 735, independently tracing each to one. The largest selected sufficient depth across the complete calculation is 60. Thus for any actual $M>F$ and any one of these prototypes, agreement modulo $3^{60}$ is enough to obtain actual descent for every matched binary class; at the unmatched pairs there is no qualifying gain improvement at any depth within agreement. The table does **not** claim a positive Haar measure of never-covered 3-adic rays: each integer prototype gives one nested ray, and only finitely many prototypes were evaluated. In particular the table percentages cannot be interpreted as proportions of divergent orbits.

[Results and threshold distributions](../checks/ternary-prototype-H22-R6.out). The full catalogue has 142,709 rows (including direct witnesses), 75,699 distinct $(a,v)$ pairs, and candidate thresholds as large as 2,561 before matching. The matcher visits 114,862 trie nodes, 1,727,453 intercept buckets and 100,281,365 intercept rows, with 18,371,387 key events and 16,064 improving key matches directly replayed. The independent finite-six control uses 1,205 supplied suffix rows: every one of its 18,217,336 covered mixed cells has a selected threshold at most six, and vice versa, with zero mismatches on all 38,036,304 cells. In addition, 1,760,554 distinct previously uncovered prototype/binary pairs have sufficient agreement depths greater than six. Each yields a single deeper cylinder; because the prototypes are different modulo $3^6$, those cylinders are disjoint within a binary class. At precision 60 their total exact weight is 12,989,848,551,263,595,959,903,170,316,556 out of $52,176\cdot3^{60}=2,211,801,074,167,680,634,561,826,346,695,376$. This adds about 0.5873 percentage points to the finite-depth-six cover of the baseline survivors. It is an explicit partial cover, not a comparison claiming improvement over the previously computed full depth-sixteen sieve. The exact histogram is in [the summary](../checks/ternary-prototype-summary.txt).

## 4. Genuine smaller-source depth barrier, not only a derivative barrier

Let $m=1$, which has zero matches on all 52,176 binary survivors. Fix any $k\ge1$ and a positive source $M\equiv1\pmod{3^k}$ in one of these classes. Then for any legal extra odd depth $1\le\ell\le k$, there is no strictly gain-improving competitor at any native prefix $s\le22$, regardless of its division cost. In particular this is an obstruction even at $v_3(M)=0$.

We can rule out actual smaller sources of the same extra depth with a nonimproving gain when $M$ is sufficiently large. For an arbitrary competitor of $p=q+\ell$ odds and total cost $t$, write its full intercept $P$:
$$ y=\rho(M+\beta)-P/3^p,\quad \rho=2^{t-s}/3^\ell,\quad P/3^p<2^{t-p}. $$
Consequently $y>\rho(M-2^{s-q}(3/2)^\ell)$. For $\ell>0$, $\rho\ne1$ by unique factorization. If $\rho>1$, then
$$ \rho/(\rho-1)=2^{t-s}/(2^{t-s}-3^\ell)\le3^\ell+1. $$
Here $t>s$ is forced by $\rho>1$. It follows that $y>M$ provided
$$ M>256(3/2)^k(3^k+1).\tag{6} $$
Thus no actual smaller source of extra odd depth at most $k$ exists, even if its total halving cost is unrestricted.

For $p\le q$, any strict coefficient decrease would have cost $t\le s$ and is excluded by the exact finite baseline of 175e: the minimum-cost word at that depth would have coefficient below one and yield a smaller source on the whole binary cylinder for $M>F$ (the coefficient gap is at least $2^{-s}$, while $\beta\le22/3$). Equality of coefficient forces $p=q,t=s$, and the no-tie audit of 175f forces the native intercept. If instead its coefficient $\rho=2^{t-s}3^{q-p}>1$, then the normalized intercept is less than $2^{s-p}3^{p-q}\le2^s$, and $\rho/(\rho-1)\le2^s+1$. This rules out actual descent when $M>2^s(2^s+1)$, which follows from $M>F$. The zero-departure case is just the native endpoint, which is no smaller than $M$ on these prefixes. Combining the two cases, every smaller odd source reaching any native endpoint before or at shortcut 22 must use more than $q+k$ odd departures.

For every $k$ and every retained binary residue $r$, let $A_k$ be the maximum of $F$ and the ceiling of the right side of (6). The CRT gives a least $M>A_k$ in the class $M\equiv r\pmod{2^{22}}, M\equiv1\pmod{3^k}$, with $M\le A_k+2^{22}3^k$. This constructs arbitrary large explicit sources with the stated depth barrier, and along this sequence $\log_{9/2}M=k+O(1)$ as $k\to\infty$.

There are also explicitly convergent sources in every such CRT class. For its full native prefix $s=22$ with parameters $q,C$, choose an even exponent $b$ satisfying
$$ 2^{22}(2^b-1)-3C\equiv3^{q+1}\pmod{3^{q+1+k}}.\tag{7} $$
A solution exists: after dividing by $2^{22}$ the required residue of $2^b$ is 1 modulo 3, and $4$ generates that subgroup modulo every power of 3. Indeed the binomial expansion gives $v_3(4^{3^j}-1)=j+1$ by induction, so the exponent can be lifted one ternary digit at a time. Increase $b$ by a multiple of $2\cdot3^{q+k}$ to ensure arbitrary magnitude and (6). Then
$$ M=\frac{2^{22}(2^b-1)-3C}{3^{q+1}} $$
is an integer with $M\equiv1\pmod{3^k}$ by (7), and $M\equiv-C3^{-q}\equiv r\pmod{2^{22}}$. Its actual native endpoint is $(2^b-1)/3$, which reaches one in one accelerated odd step. The sources are therefore known to converge even though the earlier depth barrier holds. This avoids inferring anything about counterexamples from the inverse-certificate obstruction.

The lift checker constructs CRT representatives at $k=1,2,4,8,16,32,64,128$ on four binary residues and independently verifies (7) with modular exponentiation without materializing enormous powers. It also searches every legal inverse word that could yield an actual smaller source for two of those residues at $k=1,2,4$: for a target $x$ and depth $p$, any $y<M$ must satisfy $2^t(2^px-3^p)<2^p3^pM$, giving an exact finite cost cap even without a gain restriction. The six controls passed (15,766 recursion nodes, 132 completed words; no smaller source). The analytic proof, not those six examples, gives the arbitrary-$k$ result.

## 5. Reproduction

From the repository root, with assertions enabled:

~~~sh
C=collatz/checks
g++ -O3 -std=c++17 "$C/directed-inverse-control.cpp" -o /tmp/dic
/tmp/dic 22 > /tmp/pbase
# same SHA-256 as Notes 175e–g
g++ -O3 -std=c++17 "$C/mixed-ternary-signatures.cpp" -o /tmp/mts
/tmp/mts 22 6 /tmp/pbase > /tmp/pfinite
python3 "$C/ternary-prototype-catalogue.py" "$C/signed-crossing-catalogue.out" $(seq 0 728) > /tmp/pkeys
g++ -O3 -std=c++17 "$C/ternary-prototype-match.cpp" -lgmpxx -lgmp -o /tmp/pm
/tmp/pm /tmp/pbase /tmp/pkeys /tmp/pfinite > /tmp/pout
cmp /tmp/pout "$C/ternary-prototype-H22-R6.out"
python3 "$C/ternary-prototype-catalogue.py" "$C/signed-crossing-catalogue.out" $(seq 0 32) 63 64 127 128 255 256 511 512 1023 1024 > /tmp/psample
g++ -O3 -std=c++17 "$C/ternary-prototype-literal.cpp" -o /tmp/pl
/tmp/pm /tmp/pbase /tmp/psample > /tmp/psample1
/tmp/pl /tmp/pbase /tmp/psample > /tmp/psample2
cmp /tmp/psample1 /tmp/psample2
python3 "$C/ternary-prototype-lifts.py" /tmp/pbase > /tmp/plifts
cmp /tmp/plifts "$C/ternary-prototype-lifts.out"
~~~

The prototype catalogue can be regenerated rather than storing its large intermediate key table. SHA-256 of the 729-prototype catalogue is `6ad0ae93b1e97ddce09f2251643c27f28fb01d7e4a44e236e06c8d254b405be9`; the distribution digest is `14297a35b28c89338f04d9e1b749558c70edee058cb7f1435ab5bbf281ce719f`. The checks have independent matching traversals and direct integer replays, but share the baseline, product bound, signed floor, and generated catalogue. The analytic argument is not Lean-verified. This does not prove convergence of arbitrary positive integers, control arbitrary native horizons, or exclude deeper coalescence beyond the ternary agreement length. In particular the finite prototype list is not a covering argument for all of $\mathbb Z_3$. A useful next target is a principled method for histories whose required agreement is exhausted, not a larger enumeration of the same fixed rays.
