# Signed inverse packing, sharper probe separation, and actual ancestor-size covers

2 January 2027 (Toronto) · [Exact checker](../checks/signed-inverse-packing.py) · [Log](../LOG.md)

**Result.** A recursive occupation bound for reflected shortcut paths improves the signed packing exponent in [*How many paths cover the Collatz inverse minima?*, rStation Paper 330](https://rstation.ai/problems/collatz/papers/330), from $31/32$ to $19/20$ (indeed any fixed exponent greater than $H_2(\log_3 2)$). For its negative rational cycle construction, we get a much sharper explicit probe-spacing certificate, e.g. $961353695204679$ instead of $375324098854812672$ at allowance 12. We also transfer the resulting lower bound on path counts from division cost to **actual minimum ancestor size at exact depth**. A smaller-source test from one low visit follows, but its required terminal ternary agreements are not guaranteed along an arbitrary positive path. This is an obstruction to compressing exact-depth inverse optimization, not a proof of convergence, and it does not establish the same obstruction for at-most-depth minima of Note 175a.

Paper 330's construction, negative-cycle departure argument, and lift are the starting point, not new priority claims. The recursive count is adapted from the positive-path packing of Notes 170a, 174o and 174y. We reread the current primary Paper 330 and Paper 1/v2 on inverse minima, independently reproduced two small examples of 330, and derive the following bounds without using a density theorem, a verified convergence floor, or a source executable. The optional application to an actual hypothetical failing component below explicitly uses the prior floor and tail certificate. No independent Lean proof or full verification of the source paper is claimed.

## 1. Packing all simple segments of the reflected shortcut map

Fix a positive odd $q$. On integer numerators define $V_q(p)=p/2$ for even $p$ and $(3p-q)/2$ for odd $p$. For a simple finite segment of this map contained strictly in $p>q$, let $N_m(q),O_m(q)$ denote upper bounds on the numbers of all and odd vertices at most $2^m$. This includes the possibility of arbitrarily long segments; the bounds must not depend on their length. Set both to zero if $2^m\le q$. Otherwise the trivial bounds are $2^m-q$ and $\lfloor(2^m-q)/2\rfloor$.

For any start at most $2^m$ with at least $m$ subsequent steps, if its first $m$ parities contain $k$ odds, its endpoint is at most $3^k$, since the signed affine correction is nonpositive. Its parity word uniquely determines its residue modulo $2^m$: two starts with the same word have endpoint difference $3^k/2^m$ times their starting difference, so their starting difference is divisible by $2^m$. Also these endpoints are distinct because the segment is simple. For any $l<m$, define $j(l)=\min\{k:3^k>2^l\}$. There are at most $N_l(q)$ eligible starts with at most $j(l)-1$ odd parities. At most $m$ starts lack the required future steps. These observations give the **recursive** valid bounds
$$
\begin{aligned}
 N_m(q)&\le\min\left(2^m-q,\min_{0\le l<m}[N_l(q)+m+\sum_{k\ge j(l)}\binom mk]\right),\\
 O_m(q)&\le\min\left(\lfloor(2^m-q)/2\rfloor,\min_{0\le l<m}[N_l(q)+m+\sum_{k\ge j(l)}\binom{m-1}{k-1}]\right).
\end{aligned} \tag{1}
$$
Here an upper-bound symbol on the left means we may *choose* the right side as a new upper envelope, not that every looser previously chosen bound is no greater. We may also intersect $O_m$ with $N_m$. Contrast with the single-scale estimate of Paper 330: the number of low endpoints is itself bounded by the occupation envelope, not by the number of all integers up to their height. The terminal exception $m$ is essential for finite segments.

### Uniform power envelope

Take $l=m-1$. The high-odd binomial sum is bounded by a tilted binomial calculation at $\alpha=94/149<\log_3 2$ and $t=94/55>1$, since
$$ \sum_{k>\alpha(m-1)}\binom mk\le t^{\alpha}\left((1+t)t^{-\alpha}\right)^m. $$
The three exact integer inequalities
$$
3^{94}<2^{149},\quad149^{2980}<2^{2831}94^{1880}55^{1100},\quad94^{94}<2^{149}55^{94}
$$
show respectively the slope condition, $(1+t)t^{-\alpha}<B=2^{19/20}$, and $t^\alpha<2$. Thus $N_m\le N_{m-1}+m+2B^m$. Since $B>7/4$, $m\le B^m$ for $m\ge1$ (check $m=1,2$ and then use the step ratio $\le3/2$). Starting with $N_0=0$ and summing the geometric series proves $N_m\le 7B^m$. This envelope is uniform in $q$ and the length of the segment. Replacing the rational slope and tilt by arbitrarily close rational choices proves $N_m=O_\epsilon(2^{(H_2(\log_3 2)+\epsilon)m})$ for fixed $\epsilon>0$ with exponent less than 1; larger exponents are trivial. We use $19/20$ explicitly to avoid an unquantified constant.

Summation by parts then bounds the reciprocal mass of the *odd* visits. If $M=\lfloor\log_2 q\rfloor$, the count $C_M$ of such visits at most $2^M$ is zero, and
$$ \sum_{p\text{ odd visit}}\frac{q}{p}\le q\sum_{m>M}\frac{O_m}{2^m}\le \frac{7q(2^{-1/20})^{M+1}}{1-2^{-1/20}}<206 q^{19/20}. \tag{2} $$
Indeed $q<2^{M+1}$ and the exponent $-1/20$ is negative. The constant follows from $2\cdot199^{20}>206^{20}$. The summation identity uses lower endpoint $2^{m-1}$ in each shell; the boundary term vanishes. This bound does not require a fixed number of odd visits, even if the simple segment is very long.

## 2. Floor-aware exact refinement

For an $i$-step prefix with $k$ odds at positions $0\le b_1<\cdots<b_k<i$, the affine numerator is $3^k p-q\sum_{j=1}^k3^{k-j}2^{b_j}$. Since $b_j\ge j-1$, the latter sum is at least $3^k-2^k$. Consequently every such prefix from a start $p\le X=2^m$ has endpoint at most
$$ D_{m,i}(k)=\frac{(2^m-q)3^k+q2^k}{2^i}. \tag{3} $$
This strengthens the elementary $3^k2^{m-i}$ bound. For $X>q$, the right side is increasing in $k$. All prefixes of length $i\le m$ must therefore satisfy $D_{m,i}(k_i)>q$ if those $m$ future steps exist in the segment. Count the necessary parity words with a DP in $(i,k)$, using the binomial addition rule and setting counts to zero where (3) is at most $q$. Keep one distribution for all words and another whose first bit is odd. For each target floor $2^l$, the counts of surviving words with $D_{m,m}(k)>2^l$ can replace the high-word sums in (1). Include the $m$ possible terminal exceptions once, and use the lower-scale envelope $N_l$ for the low endpoints as before. The code applies this prefix DP through $m\le\operatorname{bitlength}(q)+32$, and the improved total-count threshold (3) at every computed scale. Omitting the prefix DP at other scales only weakens the upper bound.

For finite computation sharpen the coefficient of the first nonempty shell by using $q$ as its lower endpoint instead of $2^M$. With $L\ge M+1$ and the computed $O_m$, an exact bound is
$$
\begin{aligned}
 A(q,L)={}&\left(1-\frac{q}{2^{M+1}}\right)O_{M+1}
          +q\sum_{m=M+2}^{L}\frac{O_m}{2^m}
          +\frac{7q(483/500)^{L+1}}{17/500}.
\end{aligned} \tag{4}
$$
The tail uses $2^{19/20}<1932/1000$ (verified by integer powers), and the first two terms follow by partial summation with nonnegative coefficients. Thus (4) is valid for every segment regardless of how many sites lie beyond the computed scales. We do not replace that tail by a finite numerical observation.

## 3. Apply to the negative-cycle construction, independently check the smaller spacing

Use Paper 330's inverse word $(E,1^{d-1})$ with $E=R+5$, $d=\lceil(E-1)/(\log_2 3-1)\rceil+1$ and $S=d+E-1$. Its fixed negative rational is $r=(2^d-3^d)/(3^d-2^S)$. Write $r=-p/q$ in lowest terms, and $P$ for the maximum numerator magnitude on the reference cycle. For clarity the denominator $q$ here is the same reflected denominator as in sections 1–2, not a continued-fraction convergent. Let $\lambda=\log_2 3$, $\mu=S/d$, and $\delta=\lambda-\mu$. The exact inequality $\log_2 3-1<d\delta<2(\log_2 3-1)$ gives $4/9<2^S/3^d<2/3$ and $\delta>1/(2d)$. The reference has $1<|r|<3$ and all its inverse numerator phases stay in $p>q$ since $(2^e p+q)/3>q$ there. They are odd and ternary units with denominator unchanged: a closed legal affine word forces all phases ternary integral, and a nonunit phase would prevent its next inverse. The one exponent $E>1$ in a period also precludes a shorter period. The first large exponent takes $p/q$ below $2^E+1/3$ and the following exponent-one inverses decrease it, so $P<2^{E+1}q$.

If an inverse word departs from the reference cycle, its subsequent odd vertices $-p_i/q$ ($i=1,\ldots,k$) are distinct: repeating a state would produce a forward cycle whose future meets the reference cycle, so it must be that same cycle. The intermediate shortcut vertices between the last and first departed odd vertices are likewise distinct, all with magnitude numerator $>q$. Thus the signed occupation estimate applies to the off-cycle odd vertices even when the departed path is long. If $s$ is the sum of the $k$ inverse gaps after departure, the exact product identity is
$$ \frac{2^s}{3^k}=\frac{p_k}{p_0}\prod_{i=1}^k\left(1-\frac{q}{3p_i}\right),\qquad p_0\le P,\quad p_k>q. $$
The function $-\log_2(1-u/3)$ is convex on $[0,1]$, so its chord bounds it by $u\log_2(3/2)<3u/5$ (use $3^5<2^8$). Hence, writing $A$ for either bound (2) or (4),
$$ s-\lambda k> -\log_2(P/q)-\frac35 A. \tag{5} $$
Compared to any reference segment of the same length, at most one extra large gap occurs in its incomplete period. Its cost is at most $\mu k+D$, where $D=(E-1)(d-1)/d$; this holds for every rotation and length, by splitting into full periods and a remainder. The excess of a path over the reference prefix after $k$ steps off-cycle therefore exceeds
$$ \delta k-\left(D+\log_2(P/q)+\frac35 A\right). \tag{6} $$

A convenient certified spacing $K$, a positive multiple of $d$, is any one satisfying
$$ K\delta>R+D+\log_2(P/q)+\frac35 A. \tag{7} $$
The checker puts $L=384$ in (4), rounds the log upper $\log_2(P/q)$ up to an integer by powers of two, and encloses $\delta$ below by the largest $v/(4096d)$ for which $2^{4096 S+v}\le 3^{4096d}$. It then chooses the least multiple satisfying the resulting strict rational inequality. No floating-point estimates are used to select $K$.

| Allowance $R$ | $d$ | New certified spacing $K$ | Paper 330's min of its two spacings |
|---:|---:|---:|---:|
| 0 | 8 | 29304 | 3334144 |
| 1 | 10 | 1148120 | 195809280 |
| 4 | 15 | 293527545 | 56225356800 |
| 8 | 22 | 123020027350 | 32408583409664 |
| 12 | 29 | 961353695204679 | 375324098854812672 |
| 20 | 43 | 2562402192524471505909 | 1852068622837752316411904 |
| 32 | 63 | 256111469441336455175607582834 | 224214277605002684783641678528512 |

These are sufficient, not minimal, spacings. The improvement is about 390-fold at $R=12$ and 875-fold at $R=32$. They are still enormous at such allowances. From (2), (7), $q\le3^d$ and $d=O(R+1)$, we can take
$$ K=O\big((R+1)2^{(19/20)\kappa R}\big),\qquad \kappa=\frac{\log_2 3}{\log_2 3-1}. $$
The same argument works for every fixed exponent strictly greater than $H_2(\log_3 2)$ in place of $19/20$, with a corresponding constant; no endpoint asymptotic constant is claimed.

To recall why this results in a lower path-count bound, at a probe depth $h\equiv1\pmod d$ the reference ends with the large gap $E$. From its current unit predecessor target the least legal gap is one or two, and that gap or two larger ends in a unit (since changing an inverse exponent by two sends the ancestor $z$ to $4z+1$). Thus the reference can be shortened by more than $R$ divisions even if the final ancestor must be a unit. A path within $R$ of either exact-depth minimum must already have departed by that probe. It cannot return to the negative cycle in the inverse direction: a cycle point has a deterministic forward route on that cycle. At a later probe at least $K$ deeper, (6)–(7) show its cost exceeds the reference and hence the minimum by more than $R$. The probes $1,1+K,1+2K,\ldots$ up to depth $N$ are pairwise incompatible on a single near-optimal path. This recovers the source theorem's lower path-count conclusion with the sharpened exponent: at least $\lceil N/K\rceil$ paths for the worst-case target. It is a worst-case existence statement, not a property of every target.

The comparison transfers to every positive odd $X\equiv r\pmod{3^{N+1}}$, as the difference after $i$ inverses is multiplied by $2^{s_i}/3^i$, preserving integral admissibility and unit status through depth $N$. Positivity of the actual odd ancestors is automatic. The cycle-based test uses only formal negative rational data plus finite ternary congruences, not the conjecture. Such $X$ can be chosen to reach one in one odd step: solve $4^v\equiv 1+3r\pmod{3^{N+2}}$ (powers of four generate the subgroup congruent to one modulo three) and take $(4^v-1)/3$, increasing $v$ by the subgroup order as needed. Thus the lower path-count examples are not counterexamples to Collatz.

## 4. Transfer to an actual inverse ancestor-size approximation

For a legal inverse word of exact depth $n$ and total division cost $s$, the actual odd ancestor is
$$ b=\frac{2^s}{3^n}(X-h_w),\quad 0<h_w\le (3/2)^n-1. $$
The bound for the intercept $h_w$ is immediate by composing the forward affine maps with gaps at least one. Suppose $n\le N$ and $X>2((3/2)^N-1)$. Then $X-h_w>X/2$. Let $c$ be the minimum division cost among legal words of this depth, optionally with unit terminal source, and $b_*$ the minimum positive ancestor size in the same class. A cost-minimizing word gives $b_*\le 2^c X/3^n$. Any word of cost $s\ge c+R+1$ has
$$ b>2^{s-1}X/3^n\ge 2^R b_*. $$
Therefore any path whose ancestor at a given exact depth is within multiplicative factor $2^R$ of the minimum must also have cost at most $c+R$. In particular exact size minimizers have minimum cost. Cost minima exist: at each stage a unit can choose a next unit predecessor with gap at most four, giving a finite cost cap; size minima exist by well-ordering.

The previous probe incompatibility thus applies unchanged to multiplicative ancestor-size covers, provided we choose the lift sufficiently large. For any $N,R$ a positive odd unit lift can be chosen in $[2\cdot3^{N+1},4\cdot3^{N+1})$ by shifting the least positive odd representative once by the modulus doubled. Alternatively choose an arbitrarily large one-step-to-1 lift as above. This yields the sharpened lower bound $\lceil N/K\rceil$ on the number of separate inverse paths needed to approximate every **exact-depth** smallest ancestor within factor $2^R$, even for explicitly known convergent targets. This transfer does not hold automatically for minima over depths at most $n$; a previously visited small ancestor could remain optimal over many depths. It therefore provides a genuine obstruction to replacing the depth-specific minimizations by a fixed small path family, but not a lower bound on all possible implementations of the at-most-depth DP or a complexity proof against universal convergence.

## 5. One low visit and the remaining global gap

Here is the corresponding sharpened sufficient test from Paper 330's low-visit argument. Suppose an actual inverse path of length $h$ from a positive target $X$ has total cost $s_h$ and homogeneous height $F_h=2^{s_h}X/3^h\le2^{R+1}M_0$, where $M_0$ is a proposed component floor. Assume $X\equiv r\pmod{3^h}$ and the native path has spent $k\ge1$ steps off the signed reference. Let $B_j$ be the reference prefix's cost at depth $j$. Set $C=D+\log_2(P/q)+(3/5)A$ and choose a nonnegative multiple $L'$ of $d$ with $\delta(k+L')>R+1+C$. If $X\equiv r\pmod{3^{h+L'}}$ as well, the extended reference word is legal at $X$, and (6) gives
$$ \log_2\frac{2^{B_{h+L'}}X/3^{h+L'}}{F_h}=B_h-s_h-\delta L'<C-\delta(k+L')<-(R+1). $$
Its actual positive ancestor is smaller than this homogeneous height, hence strictly below $M_0$. The required continuation $L'$ can be chosen with the exact same rational certificates used for (7), after increasing the allowance term by one. For a native path still following the cycle at a probe, directly shortening its last large gap supplies the alternative test as in Paper 330. We do not assert that the required deep ternary agreements occur, or that a native path must depart in this form.

For example if the published convergence floor $2^{71}$ is assumed, the least element $M_0$ of a hypothetical escaping positive component is greater than that floor. Its forward ray has distinct vertices, and the homogeneous height of any native prefix from $M_0$ to $X$ is $M_0\prod_{x}(1+1/(3x))$. The uniform high-site tail of Note 174y's collective positive packing is less than $1/2$ for $M=71,L=1024$ (the exact certificate gives about 0.213024; rerun). Thus the product is less than $\exp(1/2)<2$, and $F_h<2M_0$. Any such native prefix that satisfies the new sufficient test with $R=0$ would contradict minimality, establishing an explicit residue-avoidance condition on its terminal $X$. The avoidance is only necessary. Showing some prefix cannot avoid these congruences, or finding a different argument forcing a smaller source, remains an open step for arbitrary integers. The negative-cycle lifts already show why finite inverse-depth optimality alone is not a convergence argument.

## 6. Reproducible checks

Run `python3 collatz/checks/signed-inverse-packing.py`. For twenty odd denominators 1 through 39, all 40,920 small parity representatives and affine bounds were checked, together with 200 prefix-count cases (both weak and sharpened floor criteria where defined). 480 independently generated finite simple numerator segments supplied 19,200 count-envelope comparisons and 480 reciprocal comparisons, all passed. Exact enumeration at $X=(4^{44}-1)/3$ independently reproduces Paper 330's unit costs 1, 7, 12 and pairwise incompatible allowance-one words at depths 1, 4, 6. At $X=417056191799$ we independently replay its one-gap ancestor 278037461199 and three reference laps reaching 101476225279, below its proposed floor; the modulus $3^{24}$ check passes. Additional actual ancestor-size tests cover 100 unrestricted/unit exact-depth rows, 3,286 leaf words and 5,475 comparisons, with every factor-$2^R$ candidate within the division allowance. The seven spacing rows use exact rational certificates and exact integer powers for the entropy comparison and logarithm enclosures. These are checks of the new proof's finite arithmetic, not formal verification of the mathematical argument. Neither the at-most-depth optimization question, a forced low-visit congruence along every escaping orbit, nor all possible nontrivial cycles are settled.
