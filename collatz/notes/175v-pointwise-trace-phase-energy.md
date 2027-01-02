# 175v — Pointwise first-hit traces, two-sided phase mass and exact masked energy

**2027-01-02.** Three upgrades to Notes 175t–u: (i) finite total variation in the depth variable for each fixed-target first-hit trace, hence the individual trace limit (not only the Cesàro limit); (ii) a single-depth leakage and classical basin-1 criterion with a summable domination; (iii) the exact coefficient of the linear masked energy, with uniform interior-spine convergence in a hypothetical escaping component. These are conditional on the cited analytic theorems, not on Collatz. None proves the absence of extra cycles or escaping components.

**Source dependencies and verification.** Read Valbuena's [basin-density manuscript at revision a7275d5a73814d3d9a400c6fe6577de9542b03a3](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), especially `thm:ct-canonical-identification` and equation `eq:ct-first-hit-Cesaro`, `prop:ct-first-hit-depth-bound`, `thm:ct-inverse-linear-basin-floor`, `prop:ct-forward-components`, `lem:ct-cylinder-head-mass` and `prop:ct-masked-energy-cut`. Consulted its [Lean coverage map at that revision](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/basin-lean-claims.md) (source-reported compiled declarations, not a fresh local rebuild). As in Note 175t, use the clock-sliced unit-frequency decay of Shaik, [*Majority descent below 29·2^91 and an explicit convergence bound for the Collatz map*, v1, Jan 1, 2027](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 equation (6), or the corresponding Valbuena [Fourier theorem-to-Lean map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/growing-deficit-lean-claims.md). The only Fourier input is (F) of 175t; the source's numerical percentages are not used. The new deductions below have been checked algebraically and with finite controls, but have not been independently peer- or kernel-verified. No local Lean executable.

## 1. First-hit depth has finite total variation

Use the shortcut map $T$, odd map $U$, $c(x)=3x/(3x+1)$ for odd $x$, $w_k(x)=\prod_{j<k}c(U^jx)$, and $\delta=\tfrac12\log(4/3)$. For **any** positive target $N$ let $\mathcal B_N$ be its shortcut first-hit basin (possibly including even integers). For $x\in\mathcal B_N$, let $k_N(x)$ be the number of odd inputs strictly before the first hit, and $W_N(x)$ the product of their $c$ factors; the empty product is one. Define
$$b_k(N)=\sum_{\substack{x\text{ odd},\ x\in\mathcal B_N\\ k_N(x)=k}}\frac{W_N(x)}x=\frac{a_k(N)}N.$$
Here $a_k(N)$ is the source's first-hit trace, including the singleton $a_0(N)=1$ for odd $N$, zero for even $N$. All sums at fixed depth are finite: the inverse exponent series of length $k$ is absolutely summable (each factor is $3\,2^{-a}$ for $a\ge1$), and the normalized weights equal the corresponding inverse affine slopes divided by $N$. Alternatively use the cited first-hit depth bound.

**Claim.** For each fixed $N$,
$$\boxed{\sum_{k\ge0}|b_{k+1}(N)-b_k(N)|<\infty,\qquad
b_k(N)\longrightarrow\delta D_N.}\tag{1}$$
Consequently for the unrestricted depth-$k$ cylinder trace,
$$\boxed{\rho_k(N)\longrightarrow g(N)=\delta B_N ND_N.}\tag{2}$$
This is pointwise in the positive integer target, not uniform over all targets moving with depth. $B_N=1$ for nonperiodic targets and $(1-\beta_N)^{-1}$ for periodic ones, with $\beta_N$ the product of the $c$ factors of one cycle.

**Weighted, killed-label extension of (5) in 175t.** Let $e_j$ be the basis of $\ell^1(\mathbb Z)$, and set
$$f_N(x)=\begin{cases}W_N(x)e_{k_N(x)}&x\in\mathcal B_N,\\0&\text{otherwise}.\end{cases}$$
The labels here are depths **remaining** until first hit, not absolute orbit time. At $x\ne N$ membership is preserved in both directions along the edge $x\to Tx$; an even step preserves the label and weight, an odd step decreases the label by one and removes one factor $c(x)$. At $x=N$ these relations can fail. The crucial point is that the stopped-prefix proof of 175t does not need them at small integers.

Indeed take the shell $2^t\le x<2^{t+1}$, $n=\lfloor t/4\rfloor$. In that proof stop before the $n$-th odd input at time $v-1$, $y=T^{v-1}x$, omit the exponentially small clock tails, and retain $|v-2n|\le n/10$. All states of a retained prefix are at least $2^t/2^{v-1}$ since $Tz\ge z/2$. For sufficiently large $t$ depending only on $N$, this lower bound exceeds $N$ everywhere on that prefix. Thus, with $R e_j=e_{j-1}$ and $r=n-1$,
$$f_N(x)=P^{-1}R^{-r}f_N(y),\qquad
P=\prod_{\text{odd inputs }z\text{ in prefix}}(1+1/(3z)).$$
Uniformly $0\le1-P^{-1}\le\sum_z1/(3z)\le O(t2^{-t+2.1n})$. Replacing $P^{-1}$ by one in the shell sum costs only this bound times a bounded harmonic mass and the maximum $2$ of $|s_0|$, where $s_0(x)=3\mathbf1_{x\equiv2\pmod3}-1$. The exponentially small clock tails, denominator and interval errors, and vector-valued primitive-frequency projection of 175t now apply unchanged, with $S=1$, and the isometry $R^{-r}$ taken separately on each clock row. The same argument works even for a root on a cycle, because the prefix never visits the root at all. Hence for every $A>0$,
$$\left\|\sum_{2^t\le x<2^{t+1}}\frac{s_0(x)f_N(x)}x\right\|_1
\ll_{A,N}(1+t)^{-A}.\tag{3}$$
No independence is assumed for parity after the retained binary prefix. This makes the needed extension explicit: (3) is **not** obtained by applying a globally covariant bounded-observable theorem directly to a first-hit label.

For the finitely many small shells, their vector norms are finite. Consequently the vector series over integer shells converges absolutely in norm.

**Depth differences.** Write
$$M_k=\sum_{x\in\mathcal B_N,\,k_N(x)=k}W_N(x)/x,\qquad
Q_k=\sum_{x\in\mathcal B_N,\,k_N(x)=k}s_0(x)W_N(x)/x,$$
where now $x$ ranges over **all** integers. Each $M_k$ is finite: initial halving lifts of odd sources multiply their sums by at most two, and the only possible starts that hit $N$ before their odd part are dyadic lifts of $N$, with total reciprocal weight at most $2/N$. Thus each coordinate of the shell series equals the full absolutely convergent scalar sum $Q_k$. It follows from (3) that $\sum_k|Q_k|<\infty$. This is summability over **signed shell vectors**, not absolute summability before the signed projection.

Doubling gives a bijection from all $y$ to all even $x=2y$, with weight ratio $1/2$ and unchanged first-hit label except at $x=N$. The possible exception has label zero at the removed root and, if the root is periodic, the full odd-cycle length at its spurious continuation. Hence $M_k=2b_k(N)$ for all sufficiently large $k$ (indeed except possibly these finitely many labels). The odd map $x\mapsto y=(3x+1)/2$ is a bijection onto positive $y\equiv2\pmod3$. At $x\ne N$, its inverse has weight ratio exactly
$$\frac{W_N(x)}x=\frac{3W_N(y)}{2y},\qquad k_N(x)=k_N(y)+1.$$
If $N$ is odd and periodic, the inverse at $x=N$ creates one spurious full-return term at cycle length $r_N$, of weight $\beta_N/N$; remove it. For odd nonperiodic roots there is no spurious term. For even roots this odd inverse never equals $N$. Thus for all sufficiently large $k$,
$$b_{k+1}(N)-b_k(N)=\tfrac12 Q_k.\tag{4}$$
This proves finite variation, with the finite exceptional initial terms harmless. The Cesàro identity $\sum_{k\le K}b_k(N)/K\to\delta D_N$ from the cited source fixes the individual limit and proves (1). No limit of the Cesàro means was assumed to be an individual limit before (4).

For a nonperiodic root each source hits at most once, so $\rho_k(N)=a_k(N)$ at positive depth. For a periodic root at positive depth,
$$\rho_k(N)=\sum_{j=0}^{\lfloor k/r_N\rfloor}\beta_N^j a_{k-r_Nj}(N),$$
where $r_N$ is the number of odd inputs in a cycle (the source's even-target depth-zero singleton is separate). Boundedness from (1) and geometric dominated convergence give (2). No uniform rate in $N$ or $k$ is asserted. In particular a finite first-hit table cannot certify that all its future fluctuations are small.

## 2. The leakage now converges at individual depths

Use $h_k(N)=\rho_k(N)/N$ for odd $N$ and the loss $L_k=\sum_{N\text{ odd}}h_k(N)/(3N+1)$ from 175u. The source's first-hit bound gives $b_k(N)\le L_*D_N$ for $k\ge1$. The weighted first-hit density satisfies $D_N\ge d_N^{\rm basin}/P_0$ with $d_N^{\rm basin}\ge c_*/N$ for units $c_*=3/(128K_{\rm seed})$, $P_0$ the universal reciprocal product bound on distinct paths. Thus for odd periodic $N$ (necessarily a unit) $b_0(N)=1/N\le (P_0/c_*)D_N$. Increase the constant to $C_*=\max(L_*,P_0/c_*)$. For $k\ge1$,
$$h_k(N)\le
\begin{cases}C_*D_N&N\text{ nonperiodic},\\
C_*D_N/(1-\beta_N)&N\text{ periodic}.
\end{cases}\tag{5}$$
These upper bounds divided by $3N+1$ are summable over all odd targets. For nonperiodic targets use 175u (4): any individual first-hit path has total high-target reciprocal loss at most $\tau(H)\to0$. Taking relative odd logarithmic means over each finite set of nonperiodic targets, then its increasing union, gives $\sum_{N>H,\ \rm nonperiodic}D_N/(3N+1)\le\tau(H)$.

For one odd cycle $C$ in component $D$, write $a_v=1/(3v+1)=1-c(v)$ and $\beta=\prod_{v\in C}c(v)$. Distinct-path packing gives $\beta\ge1/P_0$. The elementary telescoping product yields $1-\beta\ge\beta\sum_{v\in C}a_v$. Since $D_v\le\mu_D$ on this cycle, its total upper envelope in (5), after division by $3v+1$, is at most $C_*P_0\mu_D$. Sum over the disjoint periodic components; their masses sum to at most one. This is a single summable dominating function independent of $k$, including hypothetical unknown cycles, not a Cesàro tail.

By (2) and dominated convergence, the stationary leakage identity of Note 175u now gives
$$\boxed{L_k\longrightarrow\mathscr L=\delta(1-d_*),\qquad
d_*=\sum_{D\text{ escaping}}d_D.}\tag{6}$$
Here $d_D$ is the relative odd log mean of $\mathbf1_D w_\infty$, $w_\infty=\lim w_k$, zero on periodic components. With the same finite sets $Q_k=\{N\le R_k:\ N\text{ odd},\ U^jN=1\text{ for some }0\le j\le k\}$ as 175u, for **any** $R_k\to\infty$,
$$\boxed{\sum_{N\in Q_k}\frac{h_k(N)}{3N+1}\longrightarrow\delta\mu_{\mathcal B_1}.}\tag{7}$$
Thus, under the source's positive component floor, classical Collatz is equivalent to (7) having value $\delta$. Equation (6) with value $\delta$ excludes escape only, not extra cycles. The Cesàro step is no longer necessary in either numerical criterion. The limiting equalities to $\delta$ remain open.

## 3. Finite harmonic mass in each synchronous class; a two-sided limit

In an escaping component $D$ fix an odd base $u$, $u_j=U^ju$, and the integer phase $i(x)$ satisfying $i(Ux)=i(x)+1$, $i(u_j)=j$ (175t). Let
$$m_{D,i}=\sum_{x\text{ odd},\,x\in D,\,i(x)=i}w_\infty(x)/x.$$
For any finite set of distinct unit targets of the same phase the full backward basins are disjoint: a shared ancestor would force one target to reach another, impossible at equal phase. The inverse-linear floor and addition of their logarithmic densities give $\sum 1/x\le\mu_D/c_*$. To include nonunits group all odd predecessors by their successor $y$ of phase $i+1$. Necessarily $3\nmid y$. They have $x=(2^a y-1)/3$, $a\ge1$, and $x\ge2^{a-1}y/3$, so the entire fan has reciprocal mass at most $6/y$. The first two legal exponents $a_0,a_0+2$ have $a_0\in\{1,2\}$; the two starts $q,4q+1$ cannot both be multiples of 3. Choose a unit $s(y)$ among them, at most $16y/3$. Thus $6/y\le32/s(y)$; chosen starts are distinct unit targets of phase $i$. Finite-set addition and monotone passage give
$$0\le m_{D,i}\le\sum_{x\in D,\ i(x)=i,\ x\text{ odd}}1/x\le 32\mu_D/c_* .\tag{8}$$

A useful localized version: if $i<j$, every odd phase-$i$ target not in $\mathcal B_{u_j}$ has a basin disjoint from $\mathcal B_{u_j}$ (otherwise it reaches $u_j$ or $u_j$ reaches it; the latter contradicts phase). Every sibling in its predecessor fan is also outside $\mathcal B_{u_j}$. Repeat the fan comparison inside that complement to obtain
$$m_{D,i}(D\setminus\mathcal B_{u_j})\le (32/c_*)(\mu_D-d_{u_j}^{\rm basin})\qquad (i<j).\tag{9}$$
This controls the *whole* residual class even at arbitrarily high source integers.

In the basin of $u_j$, phase $i<j$ is exactly first-hit depth $j-i$. By factorization,
$$m_{D,i}(\mathcal B_{u_j})=w_\infty(u_j)b_{j-i}(u_j).$$
Apply (1) at fixed $j$ as $i\to-\infty$, and then $j\to\infty$. The source proves $d_{u_j}^{\rm basin}\to\mu_D$, $w_\infty(u_j)\to1$ and $D_{u_j}\to d_D$. Inequality (9) therefore identifies the backward phase limit. In the positive direction, for phase $i\ge0$ the fan with successor $u_{i+1}$ contributes at most $6/u_{i+1}$. All other chosen unit predecessors are distinct from $u_i$ and have disjoint basins also disjoint from $\mathcal B_{u_i}$, by equal phase. Thus their total weight is at most $(32/c_*)(\mu_D-d_{u_i}^{\rm basin})$. Because the spine is distinct its vertices tend to infinity. We obtain
$$\boxed{\lim_{i\to-\infty}m_{D,i}=\delta d_D,\qquad
\lim_{i\to+\infty}m_{D,i}=0.}\tag{10}$$
Both limits hold also in $\ell^1$ over escaping components, by the summable majorant (8).

In fact $\sum_{D,i}|m_{D,i}-m_{D,i+1}|<\infty$: use the same prefix proof as (3) with $f(x)=w_\infty(\operatorname{oddpart}x)e_{D,i(x)}$ on escaping components and zero elsewhere (no killed root now). Each shell's signed phase vector again has summable norm. The all-source phase mass is $2m_{D,i}$ by doubling. Exact odd-to-$T$ change of variables gives $m_{D,i}-m_{D,i+1}=\tfrac12\sum_{y\in D,\ i(y)=i+1}s_0(y)w_\infty(y)/y$. Each coordinate is finite by (8); summation of norms gives the claim. Thus the net phase flux summed across all escaping components is $\delta d_*$, not a proof that the flux vanishes.

**Uniform moving-target interior.** For $0\le j<K$ the set $\{x:U^Kx=u_j\}$ consists exactly of depth-$K$ first-hit sources in its phase $j-K$ (an escaping target has no repeat). Hence
$$0\le m_{D,j-K}-w_\infty(u_j)h_K(u_j)
\le(32/c_*)(\mu_D-d_{u_j}^{\rm basin}).\tag{11}$$
Combining (10)–(11) proves
$$\boxed{\lim_{A\to\infty}\limsup_{K\to\infty}
\sup_{A\le j\le K-A}|h_K(u_j)-\delta d_D|=0.}\tag{12}$$
This is uniform in the interior of a single fixed escaping spine, even if individual $u_j$ are very large. It uses (9), not a uniform version of (2). For each fixed $j$ or each fixed distance $K-j$, no such interior limit is claimed.

## 4. Uniform harmonic head cutoff and component masses

Here is a useful elementary control of the upper end of the cylinder period. All logarithms below are natural except $\log_2$. Let $R\ge3^k$, $d=\log_2(R/3^k)\ge0$, $Y=R(4/3)^k=2^{2k+d}$. Write $S_k$ for the sum of the first $k$ odd valuations, so
$$U^kx=3^k2^{-S_k}x+b,\qquad 0\le b\le(3/2)^k-1.$$
Uniformly in $R,k\ge1$,
$$\sum_{x\text{ odd}}\frac{|\mathbf1_{U^kx\le R}-\mathbf1_{x\le Y}|}x=O(\sqrt k).\tag{13}$$
Here and below the absolute constant does not require any orbit bounds.

To prove this, on the integer shell $2^m\le x<2^{m+1}$, if $x\le Y$ but the target exceeds $R$ then $3^k2^{-S_k}x>R/2$ (since $b<R/2$ or at most $R/2$), hence $S_k<m+2-d$. For $\ell=\lceil m+1-d\rceil$ this implies $S_k\le\ell\le m+1$; a nonpositive $\ell$ is impossible. The first $\ell$ shortcut bits contain at least $k$ ones. The exact parity-word/residue bijection bounds the shell reciprocal mass of these sources by $2\Pr(G_k\le\ell)$, where $G_k$ is the time of the $k$-th one in independent fair bits. The factor 2 allows $\ell=m+1$ when the shell may contain only half a complete residue block; otherwise the factor 1 suffices. For $m\le\lfloor\log_2Y\rfloor$, $\ell\le2k+2$. Each successive $m$ increments $\ell$ by one. Summing the probabilities costs at most a constant times $\mathbb E(2k+3-G_k)_+=O(\sqrt k)$, since $\mathbb EG_k=2k$, $\operatorname{Var}G_k=2k$.

Conversely if $x>Y$ but the target is at most $R$, then $S_k\ge m-d$. Put $\ell=\lceil m-d\rceil\le m$. The first $\ell$ shortcut bits contain at most $k$ ones (no $(k+1)$-st odd step before time $S_k$). On relevant shells $\ell\ge2k-1>0$. Sum the shell probabilities $\Pr(G_{k+1}>\ell)$ over successive $\ell\ge2k-1$; the expected positive excess is again $O(\sqrt k)$. These counts on the whole shell bound its partial-shell contributions. This proves (13). It applies to every subset and every vector source weight of norm at most one.

Also,
$$\sum_{x>4^k,\ x\text{ odd}}(1-w_k(x))/x=O(\sqrt k).\tag{14}$$
For a shell $m\ge2k$, set $\ell=\lfloor(m+2k)/2\rfloor$. If $S_k\ge\ell$, the same upper-clock tail as above costs $\Pr(G_{k+1}>\ell)$; sum over $m$, at most twice per $\ell$. Otherwise all visited shortcut states are at least $2^{m-\ell}$, so $1-w_k(x)\le\min(1,k/(3\,2^{m-\ell}))$. Summing these dyadic bounds costs $O(1+\log(1+k))=O(\sqrt k)$. This is sharper in source cutoff than the far-tail estimate of 175u.

For each component $D$ set $A_{k,D}(R)=\sum_{N\le R,\ N\text{ odd in }D}h_k(N)$ and $L_{j,D}$ the leakage restricted to that component. The affine inverse identity gives $h_k(N)=\sum_{U^kx=N}w_k(x)/x$. By (13), the exact telescoping loss (175u), and (14) since $Y\ge4^k$,
$$A_{k,D}(R)=\sum_{x\le Y,\ x\text{ odd in }D}1/x-\sum_{j<k}L_{j,D}+O(\sqrt k).\tag{15}$$
The error holds in the joint $\ell^1$ norm over components because the source partition is disjoint and the absolute mismatch/loss bounds were on all sources. Apply (6) componentwise or the Cesàro identity of 175u. With $d_D=0$ for periodic components and any fixed $s\ge\log3$,
$$\boxed{\frac{A_{k,D}(e^{sk})}{k}\longrightarrow\frac{s}{2}\mu_D+\delta d_D.}\tag{16}$$
The limits are in $\ell^1$: the component harmonic means converge coordinatewise and their totals converge, so finite-core approximation gives norm convergence; the leakage limits have the same property by (5). In particular the unmasked one-period harmonic mass satisfies $k^{-1}\sum_{N\text{ odd},\ N<3^k}h_k(N)\to\tfrac12\log3+\delta d_*$ (the omitted endpoint $3^k$ has zero density at positive depth). Formula (16) is not the assertion that the head is equal to the harmonic sum for a stationary uniform residue; it retains the loss due to the affine intercept.

## 5. Exact masked energy coefficient

Use exactly the source's mask: $E_K=\sum h_K(N)^2$ over odd $N<3^K$ with $U^jN\ne N$ for $1\le j\le K$. (Including $3^K$ changes nothing.) The cited cut says that terms with no ancestor at most $M$ have total at most $5L_*\varepsilon(M)(K+1)$, where $\varepsilon(M)\to0$.

For one escaping spine $u_j$, $u_j+1\le(3/2)^j(u+1)<3^K$ for $j<K$ once $K$ is large. The finite-return mask includes every such vertex; all $h_K(u_j)\le L_*\mu_D$. The uniform interior estimate (12), with at most $2A$ excluded boundary positions, gives
$$\frac1K\sum_{j=0}^{K-1}h_K(u_j)^2\longrightarrow\delta^2 d_D^2.$$
It remains to control spine vertices with $j\ge K$ inside the period, which cannot simply be discarded. Their sources have phase $\ge0$. This set of sources has relative odd logarithmic density zero: for fixed $L$, sources of nonnegative phase in $\mathcal B_{u_L}$ have phases among $0,\ldots,L$, so finite total harmonic mass by (8); the complementary basin density is at most $\mu_D-d_{u_L}^{\rm basin}\to0$. By (13) with $R=3^K$, the total $h_K$ mass of these post-$K$ spine targets is at most the reciprocal mass of that zero-density source set below $4^K$, plus $O(\sqrt K)$, hence $o(K)$. Their squared mass is also $o(K)$ by the uniform first-hit bound. Thus the entire masked spine has the same limit coefficient.

For fixed $M$, the small-ancestor set is the union of finitely many forward orbits. In a periodic component their contribution consists of finitely many targets, bounded in the mask by $L_*^2$ per target. In each escaping component meeting the small-ancestor set the union of the relevant forward paths differs from a chosen single spine by a finite set of vertices, because the paths coalesce (including if some seed is even: first take its odd part). Their difference in masked square mass is bounded independently of $K$. Therefore the small-ancestor coefficient is the finite sum of the above spine coefficients. The cut remainder is nonnegative and bounded by $5L_*\varepsilon(M)$ after normalization in the limit. Letting $M\to\infty$ yields
$$\boxed{\lim_{K\to\infty}\frac{E_K}{K+1}
=\delta^2\sum_{D\text{ escaping}}d_D^2.}\tag{17}$$
The right side converges, since $0\le d_D\le\mu_D$ and $\sum_D\mu_D\le1$. This sharpens the source's equivalence of vanishing normalized energy to eventual periodicity, and its one-spine Jensen lower estimate. In combination with the leakage deficit $\delta d_*$, the normalized masked energy supplies the second moment of the nonnegative numbers $\delta d_D$. E.g. it is at most the square of the leakage deficit, with equality if and only if at most one escaping component has positive mass. Neither moment is proved zero. The given positivity theorem would imply every escaping component is positive-mass; additional periodic components still require the basin-1 criterion.

## 6. Reproduction and limitations

Run in `collatz/checks`:
```sh
python trace-phase-front-check.py > trace-phase-front-check.out
```
The exact controls use the sibling `trace-leakage-check.py` from 175u for certified finite-cylinder intervals. They test 98,292 first-hit edge identities and two actual root-return exceptions (both odd and even roots), 655,360 affine cutoff comparisons (54,561 and 46,217 mismatches in the two directions, with their necessary binomial count bounds), and 81,017 high-source short-clock loss bounds. The certified individual first-hit trace intervals for seven odd targets through depth 10 include the periodic-root geometric subtraction. The finite sample deliberately includes first-hit roots in the known component of 1, rather than presupposing an escaping example. No convergence rate, finite verification of the infinite Fourier decay, new Lean proof, or counterexample is claimed.

The next mathematical frontier has changed: fixed-target trace convergence and a Cesàro-to-single-depth issue no longer need to be assumed beyond the cited clock-sliced mixing theorem. What is still needed is a proof of the numerical limit value in (7), or another argument excluding all extra components, not merely the existence of the limits in (2), (6), (7), (16), (17).
