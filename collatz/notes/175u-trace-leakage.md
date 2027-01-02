# 175u — Telescoping trace leakage: a finite-depth criterion and a controlled exchange of limits

**2027-01-02.** A new connection between the sharp path packing in Notes 175r–s and the inverse-density/critical-trace results of Lucas Valbuena. We distinguish two questions: eventual periodicity (no escaping orbit) and convergence to 1 (also no additional cycle). A single weighted sum of actual stationary cylinder traces, restricted to the basin of 1, is equivalent to the second. A corresponding unrestricted sum measures the escaped weighted density exactly. Their finite-depth Cesàro versions have no return mask or square. Neither equality required to solve Collatz is proved here.

**Source assumptions and revision.** Read Valbuena, [*Collatz basin densities and canonical traces from first-passage stabilization*, source at a7275d5a73814d3d9a400c6fe6577de9542b03a3](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), especially the results labelled `prop:ct-label-laws`, `prop:ct-weighted-density`, `thm:ct-canonical-identification`, `prop:ct-forward-components`, `thm:ct-inverse-linear-basin-floor`, `thm:ct-masked-energy-periodicity`, `thm:ct-raw-divergent-excess`, and `thm:ct-inverse-height-clock`. Checked the source's [Lean theorem map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/basin-lean-claims.md). These are cited analytic inputs, not independently proved or locally kernel-replayed here. The current work uses the countable label law (in particular tightness of component mass), the existence of weighted first-hit density, the Cesàro canonical identification, and the inverse-linear positive density bound. The last is particularly important: it supplies the positive density of every nonempty entire component, including any hypothetical escaping one. Recheck also [Shaik, v1, 1 January 2027](https://hexagonmath.org/2701.00789v1), Thm.2 on natural means; no numerical finite-threshold claims of that paper are needed here. No local Lean executable. This note does not claim priority for the elementary telescoping or for Valbuena's existing periodicity criteria.

## 1. First-hit versus repeated-hit weights

Use odd map $U$ and shortcut $T$ as usual. Denote $\lambda=\log(4/3)$ and $\delta=\lambda/2$. For odd $x$ put

$$c(x)=\frac{3x}{3x+1},\quad w_k(x)=\prod_{j<k} c(U^j x),\quad w_0(x)=1,\quad w_\infty(x)=\lim_{k\to\infty}w_k(x).$$

These are in $[0,1]$ and $w_k$ decreases. Write $w_N(x)$ for the weight to the **first** hit of odd target $N$ (zero if no hit). Let $D_N$ be its density as in Valbuena: for odd sources,

$$D_N=\lim_{X\to\infty}\frac2{\log X}\sum_{x\le X,\ x\text{ odd}}\frac{w_N(x)}x.$$

The same mean with all positive sources and unnormalized reciprocal sum divided by $\log X$ equals $D_N$, since halving first does not change the odd-target correction. Let $\mu_D$ be the full component density (or the relative odd-source density, which is the same by dyadic closure). The labels partition probability mass and the source provides the tightness required for this countable partition. In particular for each $\epsilon>0$ finitely many components have total mass $\ge1-\epsilon$.

For odd periodic target $N$ on cycle $C$, put $B_N=(1-\prod_{v\in C}c(v))^{-1}$, while for nonperiodic $N$ put $B_N=1$. Define

$$H(N)=B_ND_N,\qquad g(N)=\delta N H(N).$$

The source identifies $g$ as the Cesàro limit of the stationary Syracuse cylinder densities $\rho_k(N)$, with $\rho_0(N)=1$, $\rho_k(N)=3^k\Pr(C_k\equiv N\bmod3^k)$, $C_k$ the inverse affine intercept with iid fair geometric gaps. In particular

$$\frac1K\sum_{k=0}^{K-1}\rho_k(N)\longrightarrow g(N)\quad\text{for every fixed }N.\tag{1}$$

This is a fixed-target assertion, not a statement about uniform convergence when $N$ grows with $K$ or convergence of individual depths.

For every component $D$ escaping, define $d_D$ to be the relative odd-source mean of $\mathbf1_D w_\infty$. The source proves existence and
$\mu_D/P_0\le d_D\le\mu_D$, with one universal reciprocal-product bound $P_0$ for injective paths. In Wang's energy notation (rechecked in Note 175s), $-\log w_\infty(x)\le\Delta_D$ on such a component, so more precisely

$$e^{-\Delta_D}\mu_D\le d_D\le\mu_D.\tag{2}$$

Write $d_* = \sum_{D\text{ escaping}} d_D$ and $\mu_* = \sum_{D\text{ escaping}}\mu_D$. A periodic-component source has $w_\infty=0$ due to repeated traversals of a cycle with factors strictly below one. The full odd-source mean of $w_\infty$ is $d_*$: approximate by finitely many components and use the source's tightness and $0\le w_\infty\le1$ on the residual.

Valbuena's inverse-linear bound says $d_N^{\rm basin}\ge c_*/N$ for positive targets prime to three, $c_*=3/(128K_{\rm seed})>0$. Every positive odd component contains such a target (all outputs of $U$ are units mod 3). Even a putative escaping component therefore has $\mu_D>0$ and by (2) $d_D>0$. This closes the **possibility of a zero-density but nonempty component**, subject to the cited result. It does not exclude a positive-density escaping component. Note 175t proved phase-band anti-concentration without this input; its positive-density conditional consequence now applies to any escaping component if the cited result is accepted.

## 2. Extend sharp packing to all finite distinct paths

Let $A=(x_0,\ldots,x_{L-1})$ be a finite distinct odd path, with consecutive vertices related by $U$; an infinite distinct path can be treated by finite truncation. **Do not** treat a preperiodic path as a phase transversal forever: two sources in its transient segment can synchronously coalesce after entering a cycle. Instead discard the last $K_m=\sum_{l<m}\lfloor l\log_3 2\rfloor$ positions. On the remaining origins $U^{K_m}$ is injective, as their images occupy distinct positions within the given path. Thus the universal finite-budget estimate of Note 175s gives

$$\#\{x_i\le2^m\}\le F_m+K_m
=O\!left(2^{\theta m}(1+m)^{-3/2}\right),\qquad
\theta=H_2(\log_3 2).\tag{3}$$

This holds uniformly even if the path is shorter than the budget (then all origins can be discarded at a cost at most $K_m$). It extends Valbuena's finite-path bound with exponent $b>\theta$ to the critical exponent and logarithmic saving. The odd vertices of a distinct shortcut path are such a finite odd path; the terminal halving interval does not affect the assertion.

By dyadic summation, for any such path,

$$\sum_{x_i>R}\frac1{3x_i}\le\tau(R)
\ll R^{\theta-1}(1+\log R)^{-3/2},\qquad
\sum_{x_i>R}x_i^{-\theta}\ll(1+\log R)^{-1/2}.\tag{4}$$

Both extend to infinite distinct paths by monotone finite truncation. The constant in this asymptotic estimate is not evaluated. For an explicit upper, we can instead use the integer array $N_m$ in Note 175r (optimized over all lower scales; each choice is valid with the same $K_m$ by induction since $k_l\le k_{m-1}$). For $R=2^M$ and $L\ge M$, partial summation with the cumulative number of selected odd vertices in $(2^M,2^m]$ gives

$$\tau(2^M)\le
\sum_{m=M+1}^L\frac{N_m+K_m}{3\cdot 2^m}
+\frac{2}{3}\frac{(483/500)^{L+1}}{1-483/500}
+\frac{L^2+3L+4}{6\cdot2^L}.\tag{5}$$

Here we use $N_m\le2\cdot2^{19m/20}$, $2^{-1/20}<483/500$ and $K_m\le m(m-1)/2$. The polynomial tail is the exact upper sum obtained by expanding $(L+j)(L+j-1)$ against $2^{-j}$. To see the partial summation, if $A_m$ is the count in $(R,2^m]$, the shell estimate at denominator $3\cdot2^{m-1}$ yields the total upper $\sum_{m>M}A_m/(3\cdot2^m)$ after telescoping, with vanishing boundary term. The code uses entirely rational arithmetic. With $L=768$ the certified ceilings of (5) at $M=71,128,256$ are respectively $0.184600129440$, $0.020303285086$, $0.000181385611$. No published verification floor is needed for these unconditional finite-path tails. These are not the floor-aware estimates for permanent labels in Note 175r; the two sets are different.

One immediate corollary is an upper bound for the raw first-hit occupation in the source paper:

$$\sum_{N\le R,\ N\text{ odd}}D_N
\ll R^\theta(1+\log R)^{-3/2},\qquad
\sum_{N>R,\ N\text{ odd}}\frac{D_N}{N^\theta}\ll(1+\log R)^{-1/2}.\tag{6}$$

Indeed the distinct first visits of an individual source form a finite or infinite distinct odd path (if periodic, stop before the first repeated vertex). Its weights are all at most one. Apply (3) or (4) to this path, use finite addition of the source means, then take the supremum over finite sets for the infinite tail. This is compatible with the external raw lower bound of order $\log R$ and the strict additional contribution of a divergent orbit; (6) is much larger than a matching logarithmic upper. In particular it does not complete Valbuena's raw-occupation program. It does establish a critical weighted moment for the raw occupation trace.

## 3. Exact leakage sum and a single stationary criterion

For each integer source, at each visit $U^k x=N$ the weight lost is

$$\frac{w_k(x)}{3N+1}=w_k(x)(1-c(N))=w_k(x)-w_{k+1}(x).\tag{7}$$

All losses are nonnegative and their sum over all depths equals $1-w_\infty(x)$. For a finite target subset, group repeat visits with the same target: its total loss at $N$ is exactly $B_N w_N(x)/(3N+1)$. This includes if the source starts at $N$, and the geometrically repeated visits if $N$ is a cycle point. Nonperiodic targets occur at most once.

Define the leakage sum

$$\mathscr L=\sum_{N\text{ odd}}\frac{g(N)}{N(3N+1)}
=\delta\sum_{N\text{ odd}}\frac{H(N)}{3N+1}.$$

A priori this is a nonnegative series. For finite sets of targets the sum divided by $\delta$ is exactly the relative odd-source mean of the corresponding sum of losses by the expression just proved. Finite sets alone do not justify passing to all targets. To control omitted targets above $R$, use the decomposition of a path into its distinct prefix (including all of escape, if applicable), then its repetitions on a cycle. The high-target loss in the distinct prefix is at most $\tau(R)$ by (4). All remaining high-target loss is at most one and is zero unless the source belongs to a periodic component whose cycle has a vertex above $R$. The countable component label law makes the upper density of these sources tend to zero: take finitely many components with total mass $1-\epsilon$ and $R$ exceeding the maxima of their periodic cycles. This remainder argument does not require uniform maximal cycle height.

It follows that the mean of the full loss commutes with the infinite sum of target means and

$$\boxed{\mathscr L=\delta(1-d_*).}\tag{8}$$

In particular $\mathscr L\le\delta$, with equality **if and only if every positive orbit is eventually periodic**, by the source's positivity result. This differs from the source's finite masked squared-cylinder criterion; (8) is a linear summable leakage criterion. Restricting the sources to any one component shows more precisely
$$\sum_{N\in D,\ N\text{ odd}}\frac{g(N)}{N(3N+1)}
=\begin{cases}
\delta\mu_D& D\text{ periodic},\\
\delta(\mu_D-d_D)&D\text{ escaping}.
\end{cases}\tag{9}$$
The density of source paths at the target is supported on its exact component, so no terms from other components enter the conditional identity. One could equivalently use a finite target restriction followed by this same uniform-tail argument.

In particular (2) gives
$$\delta e^{-\Delta}\mu_*\le\delta-\mathscr L\le\delta\mu_*,$$
where $\Delta$ is the sum of extra component energies from Wang (every escaping component is extra). If using Note 175r's conditional numerical bound $\Delta<0.094066$ based on the published verification floor, this relates the leakage deficit tightly to escaped component density; it does not give a lower bound on the deficit in the absence of proof of escape.

For the **full classical conjecture**, let $\mathcal B_1$ be the known component defined by eventual visit to 1, and put

$$\mathscr L_1=\sum_{N\in\mathcal B_1,\ N\text{ odd}}\frac{g(N)}{N(3N+1)}.$$

The only periodic odd target in this component is 1, with $B_1=4$. Thus (9) yields

$$\boxed{\mathscr L_1/\delta=\mu_{\mathcal B_1}=D_1+
\sum_{N>1,\ N\in\mathcal B_1,\ N\text{ odd}}\frac{D_N}{3N+1}.}\tag{10}$$

Positive density of every component makes $\mathscr L_1=\delta$ equivalent to classical Collatz, including the exclusion of additional cycles. Unlike the unrestricted sum, the tail of (10) above any $R\ge1$ is at most $\tau(R)$ by (4), since all targets other than 1 are visited at most once. This is a controlled summable series, though computing its values $D_N$ remains a substantial analytic problem. A finite lower bound or a tail upper bound alone does not force equality. The tail has actual positive contributions at unbounded heights (e.g. the legal odd inverse predecessors of 1 prime to three, with positive $D_N$ by the source), so no finite truncation of the positive series is equality even assuming the conjecture.

## 4. A finite-depth criterion without the stationary limit interchange as an assumption

Define for each nonnegative integer $k$ the effectively computable positive series

$$L_k=\sum_{N\text{ odd}}\frac{\rho_k(N)}{N(3N+1)}.$$

For fixed $k$, the density is periodic mod $3^k$ of mean one. The series converges since the density is bounded by $3^k$. Inverting exactly $k$ odd gaps gives $\rho_k(N)/N=\sum_{U^k x=N}w_k(x)/x$, by the ordinary affine endpoint identity; no first-hit restriction is imposed. Hence by rearrangement of nonnegative terms,

$$L_k=\sum_{x\text{ odd}}\frac{w_k(x)}{x(3U^k x+1)},\qquad
\sum_{k=0}^{K-1}L_k=\sum_{x\text{ odd}}\frac{1-w_K(x)}x.\tag{11}$$

We need **uniform high-target control for the Cesàro average**, not just convergence of each inner series. Here is an elementary large-source tail independent of the Collatz conjecture. For integer $m\ge16K$, take the source shell $[2^m,2^{m+1})$ and $l=\lfloor m/2\rfloor\ge8K$. If the total divisions in the first $K$ odd gaps satisfy $S_K(x)\ge l$, there are at most $K$ odd input parities among the first $l$ shortcut steps. Exact parity coding on residues mod $2^l$ shows that the reciprocal mass of these sources in this shell (even allowing all positive integer starts for this upper count) is at most

$$\Pr({\rm Bin}(l,1/2)\le K)\le 2^K(3/4)^l\le (2^{1/8}3/4)^l.$$

This is a residue-word count, not a probabilistic assumption about fixed orbits. In the complementary case, all the first $K$ odd source vertices are at least $x2^{-l}\ge 2^{m-l}$ by the affine identity. Thus $1-w_K(x)\le\sum_{j<K}1/(3U^j x)\le K/(3\cdot2^{m-l})$. The whole shell's reciprocal mass is at most one. Summing over $m\ge16K$ yields
$$\sum_{x\ge 2^{16K},\ x\text{ odd}}\frac{1-w_K(x)}x=O(K2^{-8K})+O(e^{-cK})\tag{12}$$
for some absolute $c>0$. Present estimates also cover the case that the total divisions finish exactly at time $l$.

Now restrict losses in (11) to targets above $R$ and divide by $K$. Sources above $2^{16K}$ contribute $o(1)$ by (12), uniformly over target restrictions. Each smaller source's high-target losses are bounded by $\tau(R)$ plus the indicator of belonging to a periodic component with a cycle vertex above $R$, exactly as in section 3. Its total reciprocal weight divided by $K$ is bounded by $8\log2+O(1/K)$ using the odd harmonic sum. Thus

$$\limsup_{K\to\infty}\frac1K\sum_{k<K}\sum_{N>R,\ N\text{ odd}}
\frac{\rho_k(N)}{N(3N+1)}
\le8\log2\,[\tau(R)+\mu(\text{periodic components with cycle max }>R)]\tag{13}$$

where the component event can be defined by the countable label law; it tends to zero in mass as $R\to\infty$. If even one does not invoke the countable label law for that event directly, the same bound with any finite-core complementary mass in place of its mass suffices for the iterated limit. For the nonperiodic-target subset the cycle term on the right of (13) can be dropped, giving a uniform high-target control with the explicit rational tail for finite paths. This is a stronger justification of exchanging the Cesàro and target sums than the fixed-target limit alone.

Combining (1), (13), and the nonnegative-series identity (8),

$$\boxed{\lim_{K\to\infty}\frac1K\sum_{k<K}L_k=\mathscr L
=\delta(1-d_*).}\tag{14}$$

No return mask is used. Subject to the cited source results, equality of (14) to $\delta$ is equivalent to eventual periodicity of every positive integer.

For a finite computational criterion for classical convergence to 1, choose **any** integer $R_K\to\infty$ and set

$$Q_K=\{N\le R_K:\ N\text{ odd},\ U^jN=1\text{ for some }0\le j\le K\},\quad
J_K=\frac1K\sum_{k<K}\sum_{N\in Q_K}\frac{\rho_k(N)}{N(3N+1)}.$$

Every fixed target in the basin of 1 belongs eventually to $Q_K$, and no other component is selected. The uniform high-target bound (13) without the cycle term applies on this basin for $R\ge1$. Therefore (1) and finite-head/tail convergence prove

$$\boxed{\lim_{K\to\infty}J_K=\delta\mu_{\mathcal B_1},
\qquad \text{Collatz}\iff\lim_{K\to\infty}J_K=\delta.}\tag{15}$$

All quantities on the left can be calculated with exact rational arithmetic at finite depth and finite target height. We have not proved the requisite limit value, or a quantitative rate in the fixed-target asymptotic (1). Consequently (15) is a new equivalent numerical/analytic target, not a finite proof protocol whose success at any one depth implies convergence. For example $R_K=K$ (or arbitrarily slower divergence) is allowed; taking huge $R_K$ is unnecessary.

## 5. Independent clock-based sanity check of the coefficient

The same value in (14) follows directly from the source's first-hit clock law, without an interchange with the stationary trace. For clarity let $0<\epsilon<\lambda$, and fix finitely many components of total density near one. In a periodic one choose a fixed odd cycle target; in an escaping one choose a sufficiently late odd target on a spine with $w_\infty$ close to one there and with backward-basin density close to the whole component density (source Proposition `ct-forward-components`). The source's odd first-hit duration law says the exceptional set for $k_N(x)/\log x$ outside any fixed neighborhood of $1/\lambda$ has logarithmic density zero, for each fixed target $N$. For $x\le e^{(\lambda-\epsilon)K}$ outside those finitely many exceptional sets, a source in the chosen basin hits its target by $(1-\eta)K$ for fixed $\eta>0$. The remaining repeated cycle visits make $w_K$ tend uniformly to zero on each chosen periodic basin. On the escaping basin $0\le w_K-w_\infty\le1-w_\infty(N)$ after a hit. The residual density can be sent to zero. Thus the low-source range of (11), divided by $K$, tends to $(\lambda-\epsilon)(1-d_*)/2$.

For $e^{(\lambda+\epsilon)K}\le x\le2^{16K}$, choose a fixed large odd barrier $M$ and discard sources that never reach an odd vertex at most $M$: their logarithmic density can be made arbitrarily small by the cited first-passage tightness. For the remaining sources, a hit below $M$ within $K$ would give an unusually short first-hit duration to some fixed odd target at most $M$. The finite union of these exceptional sets has logarithmic density zero by the same law. Before the first hit the path is distinct, because a repeated vertex would prevent a later first hit. Hence the loss during the first $K$ steps is at most $\tau(M)$ on all other sources in the high range. Let $M\to\infty$ after the source limit. The high range contributes zero in the normalized limit. The middle logarithmic-width band is bounded by $\epsilon K+O(1)$ reciprocal mass, and (12) bounds the remaining infinite tail. Let $\epsilon\downarrow0$. This gives $\lambda(1-d_*)/2=\delta(1-d_*)$, agreeing with (14). No claim about a first-hit clock exception at a target changing with $K$ is used.

## 6. Exact finite numerical evidence and a negative result

Run in the checks directory:
```sh
python trace-leakage-check.py > trace-leakage-check.out
g++ -std=c++17 -O3 trace-leakage-large.cpp -o trace-leakage-large
./trace-leakage-large 16 > trace-leakage-large.out
python trace-table-compare.py
python trace-path-tail.py
```

The last script uses Note 175r's companion `phase-transversal-packing.py`. It checked 15,360 finite-path residual-budget cases (170,788 aggregate terminal exceptions counted, including paths later repeating at 1). It also produces (5)'s exact rational ceilings.

For the cylinder calculation let $q=3^k$, and scale by a fixed power-of-two grid. The geometric gap memoryless identity gives
$$\rho_k(y)=\tfrac12\rho_k(2y)+\tfrac32\mathbf1_{2y\equiv1\ (3)}\rho_{k-1}((2y-1)/3)$$
where $2y$ is reduced mod $q$ before the smaller residue is evaluated. At positive depth the density is zero on nonunits. Doubling cycles through the $2\cdot3^{k-1}$ units (the order follows by induction from the exact valuation of $4^{3^s}-1$ being $s+1$). Reverse doubling therefore permits a linear sweep with monotone floor/ceiling enclosures; start with upper bound $q$ or $3\max\rho_{k-1}$ and lower zero. Each encloser is checked by the complete interval recurrence and period-mass sum. The Python exact small-depth control computes the entire geometric period using fractions through depth 4, separately from the fixed-grid sweeps through depth 12. It also checks (7) and the exact affine weight identity on 12,288 source prefixes. The C++ implementation independently sweeps without storing the doubling permutation, uses 128-bit intermediate arithmetic and a coarser grid, and reaches depth 16 ($q=43,046,721$). All displayed endpoints are rounded outwards.

The series is summed through $N<2qJ$; each full odd residue block has density sum $q$, so the positive remainder is bounded by $\frac{1}{12q}\sum_{j\ge J}j^{-2}\le (J+1)/(12qJ^2)$. No floating truncation estimate is used. The two implementations' intervals overlap in all 26 single-depth and Cesàro comparisons through depth 12. An exact enclosure of $\delta$ uses the convergent series $\operatorname{atanh}(1/7)=\sum_{j\ge0}1/((2j+1)7^{2j+1})$ and a geometric bound on its remainder.

Selected certified enclosures (decimal rendering of outward-rounded rational intervals):

| Depth $k$ | $L_k$ | Mean through depth $k$ |
|---:|---:|---:|
| 0 | [0.322637165, 0.322637809] | same |
| 8 | [0.214140291, 0.214140964] | [0.274534958, 0.274535605] |
| 12 | [0.152466212, 0.152466547] | [0.243261614, 0.243262263] |
| 13 | [0.143172221, 0.143172387] | [0.236112371, 0.236112986] |
| 16 | [0.126222332, 0.126223968] | [0.217670401, 0.217671049] |

Here $\delta\in[0.143841036225,0.143841036226]$. The individual $L_k$ are **not monotone** (already increases at 2 and 5) and **not universally at least $\delta$** (certified below at depths 13–16). Every tested average through depth 16 is above $\delta$; no one-sided limit inference is justified. In particular empirical convergence of the unaveraged terms from either side is not the theorem in (14). We have neither a sharp certified bound on the limiting value nor a proof of a monotonicity/rate for these averages.

The main open step in this new criterion is an effective lower bound tending to $\delta$ for (15) (or for (14) as a partial eventual-periodicity goal), with a proof valid for arbitrary depth. The raw occupation upper of order $\log R$ in Valbuena and the possibility of additional cycles remain unresolved separately. The positivity and canonical trace results are external theorem assumptions; the finite computation checks are exact but do not verify those theorems or their formalization. No full Collatz proof or counterexample is claimed.
