# Canonical inverse histories and a near-diagonal gain veto

2 January 2027 (Toronto) · [Exact logarithm certificate](../checks/canonical-gain-horizon.py) · [Residue DP](../checks/canonical-inverse-gain.cpp) · [Independent exhaustive controls](../checks/canonical-gain-controls.py) · [Results](../checks/canonical-gain-results.csv) · [Log](../LOG.md)

**Result.** A least positive member of a hypothetical nonconvergent component must follow a unique, residue-determined, minimum-division-cost and maximum-intercept word at every simple prefix of its odd orbit. Conditional on the published floor $F=2^{71}$ and the distinct-product bound of [Note 170b](170b-odd-unit-packing.md), a strictly greater forward coefficient available from a competing inverse history is forbidden through prefix length 65,971,048,648 if its odd length differs by at most 65,470,613,320. In particular, through the first 65,470,613,320 odd departures, each native prefix must maximize the forward coefficient among all legal inverse histories of at most its own length, including the empty history. These are necessary conditions, not a search to that depth.

A finite exact DP shows that the shorter-depth veto is genuinely stronger than requiring a canonical history with coefficient at least one at every prefix. At depth 14, it leaves 23,294 words out of 41,117 such canonical growth words (51,033 growth words before canonicalization). It does not empty the prefix language. No arbitrary-length descent theorem, integer realization of an infinite failing word, or independent Lean verification is claimed.

## 1. Minimal roots force canonical intercepts

Use the odd map
$$ S(x)=(3x+1)/2^{a(x)},\qquad a(x)=v_2(3x+1). $$
Fix a hypothetical failure component (or take all positive integers that fail to reach 1) and let $M$ be its least positive element. Any positive integer whose forward trajectory merges with that of $M$ also fails and belongs to this component. In particular $M$ is odd, since a positive even minimum has a smaller even-step image. From the published floor, $M>F$. Let $x_i=S^i(M)$. We consider a prefix with $j$ distinct odd departures $x_0,\ldots,x_{j-1}$; $x_j$ need not be distinct from those departures. An escape has such prefixes at all lengths. A cycle or entry into a cycle is considered only up to and including the first repeated landing, not across repeated laps.

Write $a_i$ for the $i$th gap, $s_i=a_1+\cdots+a_i$, $s_0=0$, and
$$ g_i=3^i/2^{s_i},\qquad
 C_i=\sum_{h=0}^{i-1}3^{i-1-h}2^{s_h},\qquad
 \beta_i=C_i/3^i. $$
The native endpoint satisfies
$$
 x_i=g_i(M+\beta_i),\quad
 P_i:=\frac{M+\beta_i}{M}
   =\prod_{h=0}^{i-1}(1+1/(3x_h)).
$$
By Note 170b (including its allowance for an initial odd nonunit), $P_i<25/23$ for every such prefix. The floor and that bound are premises here, not a new computation of the global verification range or packing certificate.

For any competing valid inverse word $w$ of length $k$, total gap $t$, coefficient $g'=3^k/2^t$, and source-coordinate offset $\beta'_k\ge0$, ending at the same positive odd $x_j$, its positive odd source is
$$ b=\frac{g_j}{g'}(M+\beta_j)-\beta'_k. $$
The empty inverse word is allowed ($k=t=0$, $g'=1$, $\beta'_0=0$, $b=x_j$). Minimality $b\ge M$ therefore requires
$$
 \frac{g'}{g_j}\left(1+\frac{\beta'_k}{M}\right)
 \le 1+\frac{\beta_j}{M}<\frac{25}{23}.               \tag{1}
$$
At the same depth $k=j$, reducing the total gap by at least one doubles or more the competing coefficient, which contradicts (1). At equal gap the alternative source is smaller if its intercept $C'_j>C_j$. Thus the native word minimizes cost and, among cost minimizers, maximizes $C_j$.

Here the objective is independent of the magnitude of the target. For an arbitrary positive odd target $z$ and a proposed word of positive gaps, that word is a valid history ending at $z$ precisely when
$$ 2^t z\equiv C_k\pmod{3^k}.                              \tag{2} $$
Indeed the congruence at the last step yields $2^{a_k}z\equiv1\pmod3$, so $(2^{a_k}z-1)/3$ is a positive odd integer; dividing out this step leaves the preceding congruence using $C_k=3C_{k-1}+2^{s_{k-1}}$. Induct down to the source. At each step oddness ensures the stated exponent is the **exact** valuation. Conversely the forward affine identity implies (2). In particular all legal histories at a fixed depth depend only on that ternary residue, not on target size.

There is at least one history at each depth for each unit target residue: among the two exponents of the required parity in $1,2,3,4$, at most one gives a predecessor divisible by 3 (multiplying by 4 cannot preserve the residue 1 modulo 9). Recursing on a unit predecessor bounds the minimum cost by $4k$. At fixed length and cost the intercept determines the word: subtract $3^{k-1}$, recover $s_1$ as the valuation of the remainder (if $k>1$), subtract $3^{k-2}2^{s_1}$, recover $s_2$, and continue. The last gap is the difference between the total cost and the preceding sum. Hence the min-cost/max-intercept word is unique.

Moreover, a canonical word has canonical prefixes. Otherwise replace a noncanonical prefix with its better positive history to the same intermediate endpoint and append the original suffix. With lower prefix cost, this lowers full cost. With equal cost and larger prefix intercept, the full cost stays equal but its intercept increases by $3^{\text{suffix length}}$ times the prefix increase, a contradiction.

The minimum-cost DP itself is related to [Paper 127](https://rstation.ai/problems/collatz/papers/127); compare the exact minimum-cost recurrence and the lexicographic representative in [Growth constants for Collatz iteration](https://hexagonmath.org/2612.10637v1) (December 2026). The tie objective here is chosen to minimize the actual source at a fixed cost, not to select a lexicographic word. We make no claim that the inverse cost recurrence or ordinary coefficient tests originate here.

## 2. A uniform linear offset cap

Since $x_i\ge M$, for each departure
$$
 \frac{2^{s_i}}{3^i}=\frac{M+\beta_i}{x_i}
 \le P_i<25/23.
$$
Consequently
$$
 \beta_j=\frac13\sum_{i=0}^{j-1}\frac{2^{s_i}}{3^i}
 <\frac{25j}{69},\qquad \beta_j<\frac{2M}{23}.           \tag{3}
$$
Both bounds hold simultaneously; the second follows directly from $P_j$. Equation (1) shows that **any** strict forward gain improvement with $g'/g_j-1\ge\beta_j/M$ is impossible if the inequality is strict or the alternative offset is positive. In particular a simpler sufficient veto is
$$ g'>g_j,\qquad g'/g_j-1\ge\frac{25j}{69F}.              \tag{4} $$
This statement applies to any competing depth with a legal word. It does not require knowing its intercept.

For same-depth alternatives, (1) already handles all cost gaps. For different depths at distance $\ell>0$, the logarithm of the gain ratio is an integer combination of $\ln2$ and $\ln3$, with coefficient of $\ln3$ of absolute value $\ell$. To bound all small distance gains below simultaneously, use the two integer pairs
$$
 (p,q)=(10439860591,6586818670),\qquad
 (P,Q)=(103768467013,65470613321).
$$
The exact rational certificate verifies $|pQ-Pq|=1$, and the quantities $e=p\ln2-q\ln3$ and $E=P\ln2-Q\ln3$ have opposite signs. It gives an explicit rational lower bound $\delta>0$ on $|e|$, approximately $1.01231253206774\cdot10^{-11}$ (the displayed approximation is not used as a bound).

**Elementary gap lemma.** For all integers $a$ and $0<\ell<Q$,
$$ |a\ln2-\ell\ln3|\ge |e|\ge\delta. $$
To see this, use unimodularity to write $(a,\ell)=u(p,q)+v(P,Q)$ with $u,v$ integers. If $v=0$ then $u\ne0$. If $v\ge1$, the condition $\ell<Q$ forces $u\le-1$; if $v\le-1$ then $\ell>0$ forces $u\ge1$. In the latter two cases $ue$ and $vE$ have the same sign. Thus in all cases their sum has magnitude at least $|e|$.

If $g'>g_j$ and $1\le|k-j|<Q$, its positive log-ratio is at least $\delta$, hence $g'/g_j-1\ge\delta$ by $\exp y\ge1+y$. Set
$$ J=65971048648,\qquad L=Q-1=65470613320. $$
The rational certificate checks $25J/69<F\delta$. Thus (3)–(4) exclude every strict gain improvement with $j\le J$, $|k-j|\le L$. In particular for $j\le L$, **all** competing depths $0\le k\le j$ are covered. The empty word implies $g_j\ge1$ throughout this horizon, with strict inequality for $j>0$ by unique prime factorization. This includes checking a full cycle lap if all its departures are distinct and it fits the horizon.

Different depths may offer different cost-minimizing words. It is sufficient to compare the maximum coefficient $3^k/2^{A_k(r)}$ at each depth $k$, where $A_k(r)$ is the minimum legal cost at the terminal residue modulo $3^k$. In the native word, (2) determines all these residues for $k\le j$, even when $M$ is divisible by 3. The same congruence determines up to $j+v_3(M)$ digits if later-depth comparisons happen to be desired.

This bound uses ordinary exact two-log arithmetic, not a claim that all near-critical parity words up to this horizon have been enumerated. [Paper 139/v2](https://rstation.ai/problems/collatz/papers/139/v2) pursues critical balanced-word obstructions and reports much longer finite tests on its own family. Those tests and the present inverse-gain restriction have different hypotheses; their depths should not be compared as coverage of all starts.

## 3. Finite prefix-language check

For each depth $n\ge1$ and unit residue $r\bmod3^n$, store the canonical pair $(s,C)$. At depth zero use residue 0 with cost and intercept zero. Extend each preceding canonical pair $(s_0,C_0)$ by all exponents $1\le a\le4n-s_0$, setting
$$
 r\equiv(3r_0+1)2^{-a}\pmod{3^n},\qquad
 s=s_0+a,\qquad C=3C_0+2^{s_0}.
$$
The target residue is well defined from $r_0\bmod3^{n-1}$. Select minimum $s$ and maximum $C$ per target. The cost cap and canonical-prefix property above prove completeness for the optimum. Independently store the best coefficient across all depths $0,\ldots,n$ using the best at $r\bmod3^{n-1}$ for depths below $n$. The comparison is the exact integer cross-product of powers of 2 and 3, with no logarithmic approximation.

The **growth** filter requires the canonical prefix at every earlier depth to have coefficient at least one; the **gain** filter also requires each prefix coefficient to be at least the best legal coefficient across all shorter depths at its own endpoint. Both are prefix-closed. These checks concern formal gap words. They do not assume that an odd positive integer can realize an infinite admissible word.

| Depth | Canonical words | All growth words | Canonical growth | Gain-good |
|---:|---:|---:|---:|---:|
| 5 | 162 | 12 | 10 | 10 |
| 6 | 486 | 30 | 24 | 20 |
| 8 | 4374 | 173 | 137 | 101 |
| 10 | 39366 | 961 | 768 | 544 |
| 12 | 354294 | 8045 | 6459 | 3626 |
| 14 | 3188646 | 51033 | 41117 | 23294 |

The growth count without canonicalization is a separate integer count over all positive-gap compositions with $2^{s_i}\le3^i$ at every prefix. For a fixed gap word of total $s$, there is one odd source residue modulo $2^{s+1}$ (solve the exact forward parity constraints, or lift (2) back to the source); thus its conditional density among the odd source residues is $2^{-s}$. Different words of the same odd length describe disjoint source classes. At depth 14 the exact total dyadic weights of the canonical growth and gain-good languages are respectively
$$
 \frac{2371887099281408}{2^{56}},\qquad
 \frac{1737090932932608}{2^{56}},
$$
approximately 0.03292 and 0.02411. These are finite word-cylinder weights, not bounds on the existence of positive integers in an infinite intersection.

**First extra veto.** The canonical word $(1,1,1,1,2,3)$ at depth six, residue 410 modulo 729, has $s=9$, $C=697$, and coefficient $729/512$. All its prefixes are growing, and all five proper prefixes pass the gain test. A one-step inverse with exponent 1 is legal at the final residue and has coefficient $3/2>729/512$. For example, the positive ordinary start 799 follows the six gaps to 1139, while 759 follows the one-step gap to the same endpoint. This verifies that the extra test is not merely another expression of the ordinary growth filter. The concrete starts are not alleged counterexamples.

**Persistent obstruction.** For all $n$, the word consisting only of ones has cost $n$ and its coefficient $(3/2)^n$ is maximal among every word of length at most $n$, so its prefixes pass both canonical and gain tests at every depth. Its source residue is $-1\pmod{2^{n+1}}$: the odd map with gaps one obeys $S^n(x)+1=(3/2)^n(x+1)$. The compatible infinite residue is the 2-adic integer $-1$, not a positive ordinary integer. In particular a proof via emptiness of this formal prefix language is impossible without further restrictions. The finite DP neither extends the gain theorem to long distances beyond (4) nor supplies the missing ordinary-integer obstruction.

## 4. Reproduction and limitations

From repository root:
~~~sh
C=collatz/checks
python3 "$C/canonical-gain-horizon.py"
g++ -O3 -std=c++17 "$C/canonical-inverse-gain.cpp" -o /tmp/cig
python3 "$C/canonical-gain-controls.py" /tmp/cig
/tmp/cig 14 > /tmp/canonical-gain-results.csv
diff -u "$C/canonical-gain-results.csv" /tmp/canonical-gain-results.csv
~~~
The logarithm certificate encloses both logarithms with 120 positive terms of the atanh series and a rational geometric tail, checks unimodularity and the opposite error signs, and uses rational arithmetic for the strict bound on $J$. The small-depth control exhaustively enumerates 1,336,212 compositions through cost $4n$ for depths 1–7, without the canonical extension recurrence. Its comparisons cover all 2,186 residue rows, both Boolean filters and best coefficients; it also directly replays the canonical inverse and forward words on 6,558 positive odd target lifts. The witness is checked independently. All passed. The depth 14 DP uses unsigned 128-bit integers: the powers of 3 have at most 23 bits, costs at most 56, and the cross-products and intercepts are within the representable range. As a separate aggregate cross-check, its maximum minimum cost at depth 14 is 33 with multiplicity three, matching Appendix C.2 of Silva’s Growth constants paper. Its full output is recorded; we did not independently exhaust all compositions at depth 14.

No Lean executable was available in the research environment. The derivation is elementary conditional mathematics with separate finite numerical controls, not a formal proof of the premises or classical Collatz. Rechecked the inverse recurrence and current balanced-word/growth-constant source context; no source supplies the needed argument excluding every positive ordinary integer from the infinite admissible histories. The next unrestricted task is to exploit canonicality and gain dominance together with positivity/ternary endpoint compatibility without replacing ordinary integers by arbitrary 2-adic words.
