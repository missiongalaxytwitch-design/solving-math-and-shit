# 176g — Conserved escaping-phase flow, whole-path tilt and collision flux

**2027-01-02.** Distinguish the first-hit trace density from the reciprocal phase masses of 175v/176d. For a hypothetical nonperiodic component there is a normalized probability flow of stationary trace mass through *every* absolute phase, with a second, ordinary-density flow. The two entire two-sided path laws differ by the product of the affine correction over the path. At positive phase both flows concentrate on the base spine; at negative phase the trace flow has a diffusive two-clock profile and vanishing largest atom. This gives an exact global quadratic merger identity in the actual trace (and ordinary-density) variables. It does not show that such a component cannot exist.

**Inputs.** Read main through 176f (c7a4fc9). Rechecked [Valbuena current revision a7275d5, basin density source](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), [positive stationary envelope](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex) and [Shaik v1](https://hexagonmath.org/pdf/2701.00789v1) fixed conductor clock-sliced estimate. Required inputs are existence of fixed-target and component densities, canonical identification, harmonic kernel, and boundary estimate; the distinct-path tail (175u), complete two-clock signed shell/Green argument (176d), and envelope tilt (175z/176a). These are cited analytic inputs and prior notebook deductions, not a fresh independent proof of those inputs. No local Lean executable or independent verification of the deductions below.

## 1. Density flows through absolute phases

Use the shortcut map $T$, odd map $U$, correction $c(x)=3x/(3x+1)$ for odd $x$ and $c(x)=1$ for even $x$. Fix an escaping component $D$, base odd vertex $u$, and absolute phases $(p,q)$ as in 175t: $p$ increases by one at each shortcut step, and $q$ increases by one exactly on odd input. Take $p(u)=q(u)=0$. Let $y_j=T^j u$ and $u_j=U^j u$ for $j\ge0$; these spines are distinct and eventually leave every finite set. Every member coalesces with the base spine. For any positive $x\in D$ let
$$
a(x)=d_x^{\rm basin},\qquad b(x)=w_\infty(x)D_x,
\qquad h(x)=g(x)/x=\delta D_x,\qquad \delta=\tfrac12\log(4/3).
$$
Here $D_x$ is the weighted first-hit density from all positive sources, $a(x)$ the ordinary density of its backward basin, and $w_\infty(x)$ the product of corrections on its entire forward path. The nonperiodic identification has no return multiplier (also for an even target). Use logarithmic means, or the natural means when available; the same identities hold by the cited density results. Write $\mu_D$ for the component density and $d_D$ for the density weighted by $w_\infty$.

For a source reaching $x$, its full product factors as $W_x(z)w_\infty(x)$. Thus $b(x)$ is exactly the density of $w_\infty$ restricted to the backward basin of $x$. The universal distinct-path product bound gives
$$a(x)/P_0\le b(x)\le a(x),\qquad \mu_D/P_0\le d_D\le\mu_D.$$
The inverse-linear basin floor guarantees $\mu_D>0$ for a nonempty $D$. In particular $d_D>0$. The nested spine basins exhaust the component with densities tending to the component densities, by the source component exhaustion theorem; alternatively a finite collection of fixed-target basins approximates component density by its countable label tightness. Hence
$$a(y_j)\uparrow\mu_D,\quad b(y_j)\uparrow d_D,$$
and the same holds along the odd spine.

At a vertex $y$ of $D$, its backward basin partitions into the finitely many shortcut predecessor basins and the singleton $y$; there is no positive return. Both densities therefore add exactly:
$$\boxed{\sum_{Tx=y}a(x)=a(y),\qquad \sum_{Tx=y}b(x)=b(y).}\tag{1}$$
For odd $y$ the analogous sum over odd $U$ predecessors is countable. For $b$ use $Sg=g$ (176a) and $b(x)=w_\infty(x)h(x)/\delta$; each predecessor contribution to $h(y)$ is $c(x)h(x)$, and $w_\infty(x)=c(x)w_\infty(y)$. For $a$ the predecessor basins partition the basin except the dyadic lifts of $y$, of density zero. Do not infer countable additivity just from ordinary density: for any finite partial fan the residual weighted density equals $b(y)$ minus the corresponding partial sum. The unweighted residual has upper density at most $P_0$ times this residual, which tends to zero by the $b$ identity. Consequently
$$\boxed{\sum_{Ux=y}a(x)=a(y),\qquad \sum_{Ux=y}b(x)=b(y)}\tag{2}$$
on the odd cross-sections. Initial nonunit sources need not be removed; their individual trace and basin densities are zero.

Write $P_i=\{x\in D:p(x)=i\}$, $I_i=\{x\in D:x\text{ odd},q(x)=i\}$. For fixed $i$, the $(j-i)$-step predecessors of $y_j$ exhaust $P_i$ in increasing sets as $j\to\infty$, because of coalescence and uniqueness of phase. Their $a,b$ sums are exactly $a(y_j),b(y_j)$ by (1). For $I_i$ use $u_j$ and (2); iteration of nonnegative countable sums is legitimate. It follows that
$$\boxed{\sum_{x\in P_i}a(x)=\sum_{x\in I_i}a(x)=\mu_D,\qquad
\sum_{x\in P_i}b(x)=\sum_{x\in I_i}b(x)=d_D.}\tag{3}$$
Thus this is a genuine conserved flow, not the reciprocal phase row of 176d. In subsequent formulas choose either cross-section separately. The probability at phase $i$ is $\widehat\pi_i(x)=a(x)/\mu_D$ or $\pi_i(x)=b(x)/d_D$. The probabilities are consistent by deterministic forward pushforward. In reverse time the kernel, respectively, assigns $a(x)/a(y)$ or $b(x)/b(y)$ to a predecessor of $y$ (arbitrary choices at null states are irrelevant). The second kernel is exactly the actual trace inverse chain $Q$: in the shortcut case its two weights are $g(2y)/(2g(y))$ and $3g((2y-1)/3)/(2g(y))$ when allowed; in the odd case it is the valuation kernel of 175z. Both laws can be constructed by sampling phase zero, then the backward kernels, and following the deterministic future. All paths are bi-infinite and have no repeated vertex. On positive phases the mass of the single base spine vertex tends to one, in both laws.

One source-distribution interpretation: at a fixed phase $i$, start sources in $D$ and assign the vertex at that phase if it is reached (else a cemetery). The source density of an assigned vertex is its backward basin density. The component source distributions, normalized by the component's density, converge in total variation to $\widehat\pi_i$, and similarly with $w_\infty$ weights to $\pi_i$. Indeed finite classes converge and (3) exhausts their total limiting mass, so the cemetery and tail have arbitrarily small residual. No uniform convergence of empirical laws as $i$ grows is asserted.

## 2. Whole bi-infinite path tilt

On either phase indexing define the untwisted trace mass $H_i=\sum_{x\text{ at phase }i}h(x)$. It is at most $\delta P_0d_D$. On sufficiently negative phase no source at or below a fixed $R$ can have reached the current vertex: forward phases are nondecreasing (strict on the chosen clock), and the finitely many integers in $D$ below $R$ have a finite lower bound on their phases. In fact *every* vertex on the first-hit prefix of a source to a current phase vertex then exceeds $R$. On odd cross-sections apply the statement to odd vertices, or use the paired odd phase of all positive integers. By the uniform distinct-path tail (175u),
$$e^{-\tau(R)}a(x)\le D_x\le a(x)$$
uniformly on these sufficiently negative phases, since $-\log c(z)=\log(1+1/(3z))\le1/(3z)$. From (3) this proves $H_i\to\delta\mu_D$ as $i\to-\infty$. At positive phases the $b$-law concentrates on the spine and $w_\infty$ there tends to one by the same distinct-path tail (all eventually visited vertices are large). Since $1\le1/w_\infty\le P_0$, we have $H_i=\delta d_D\mathbb E_{\pi_i}(1/w_\infty)\to\delta d_D$. The decreases in $H_i$ telescope the odd correction loss, consistent with 175u. In particular these limits do not require a uniform polynomial asymptotic at moving targets.

Let $\widehat{\mathbb P}$ and $\mathbb P$ be the two entire path laws above. On the sigma field of coordinates at phases at least $i$ the likelihood ratio is
$$L_i=\frac{\mu_D}{d_D}\frac{b(X_i)}{a(X_i)}
=\frac{\mu_D}{d_D}\frac{D_{X_i}}{a(X_i)}w_\infty(X_i)$$
(with an arbitrary value on common null states). This is enough since the future is deterministic from $X_i$. The increasing sigma fields as $i\to-\infty$ exhaust all coordinates. The preceding uniform negative phase estimate forces $D_{X_i}/a(X_i)\to1$ there. The limit of $w_\infty(X_i)$ is the full two-sided product
$$W_{\rm bi}=\prod_{j\in\mathbb Z}c(X_j)\in[1/P_0,1].$$
For the shortcut law the factors at even vertices equal one; for the odd law the factors are the odd corrections. The product bound follows from the distinct-path estimate on every finite segment (and a monotone limit), not merely a one-sided path bound at a random root. As $L_i\le P_0$, dominated convergence on each cylinder and then uniqueness of probability measures yields
$$\boxed{\frac{d\mathbb P}{d\widehat{\mathbb P}}=\frac{\mu_D}{d_D}W_{\rm bi},\qquad
\mathbb E_{\widehat{\mathbb P}}W_{\rm bi}=d_D/\mu_D.}\tag{4}$$
Thus the survival deficit is the expectation of the complete two-sided loss under the ordinary-density flow. This is strictly a conditional law on an escaping component and is not justified for periodic components by this proof.

## 3. Actual binary path clock limit

For the new shortcut-phase limit we need the binary analogue of 176d (8). At a fixed nonperiodic unit root $N$ (odd or even), let $M_{p,q}$ be the all-source killed first-hit reciprocal row of 176d. It satisfies $M_{p,\cdot}\to\delta D_N\mathsf{Bin}_p$ in the sense of vanishing $\ell^1$ difference, where $\mathsf{Bin}_p$ is the fair binomial law.

Retain a fixed complete binary prefix $v\bmod2^a$ **allowing even sources**, and a ternary source mark $z\bmod3^b$. The same affine-prefix calculation as 176d §3 gives $y=Gx+C$ with $G=3^r2^{-a}$ and $r$ odd inputs, suffix clocks $(p-a,q-r)$. The marked inverse endpoint is selected by $y>C$ and $y\equiv C+Gz\pmod{3^{r+b}}$ (interpret the rational quantities in the ternary ring, whose denominator is a power of two). Remove finitely many sources which first hit $N$ during the prefix, bounded by $2^aN$. The exact reciprocal-weight change is $G$, and the signed marked-row error has summable $\ell^1$ norm over all $(p,q)$ by 176d (1). Therefore at fixed shortcut length $p\to\infty$ the marked row differs by $o(1)$ in $\ell^1(q)$ from
$$G3^{-r-b}\delta D_N\mathsf{Bin}_p=2^{-a}3^{-b}\delta D_N\mathsf{Bin}_p.$$
Here the shifts by fixed $r$ and parameter lag $a$ change the binomial law by $o(1)$. The same proof with no binary mark uses 176d (1) directly. This holds for every fixed periodic ternary mask by finite linear combination.

In the actual binary reverse law (176f), the probability at endpoint $x$ is $g(x)W_N(x)/(x\delta D_N)$. The lower periodic approximation $e_j\le g$ has Haar mean $\beta_j\uparrow1$. By the preceding marked limit its subprobability clock row approaches $\beta_j\mathsf{Bin}_p$ in $\ell^1$. The remaining nonnegative mass tends to $1-\beta_j$ since the actual kernel sums to one. Taking $j\to\infty$ after $p\to\infty$ yields
$$\boxed{\|\mathcal L_{Q_N^{\rm bin}}(q_N(X_p))-\mathsf{Bin}_p\|_{\rm TV}\longrightarrow0.}\tag{5}$$
No bound on the rate is implied. For the odd flow use 176d (8), which gives the analogous negative-binomial law $\mathsf{NB}_k$ of the sum of $k$ geometric$(1/2)$ clocks.

## 4. Negative phase profiles for conserved trace (not reciprocal) mass

Return to $D$ with base phases zero. At shortcut phase $-m$, the subset of ancestors reaching $y_J$ after $m+J$ steps has $\pi_{-m}$ mass $b(y_J)/d_D$, *exactly*, for each fixed sufficiently large $J$ on the unit spine. Its conditional law is the actual binary inverse chain at $y_J$ by the telescoping predecessor ratio. The other clock there is $q(y_J)-q_{y_J}(X_{m+J})$. For fixed $J$ equation (5) and fixed shift/lag stability imply that its law differs in TV by $o(1)$ from the reflected binomial at parameter $m$. The complement mass is $1-b(y_J)/d_D$, which can be made arbitrarily small by first choosing $J$ large. In the odd flow, the analogous ancestor mass is $b(u_J)/d_D$ and the shortcut clock is $p(u_J)-S_{m+J}$, using 176d (8). Hence
$$\boxed{
\begin{aligned}
\|\mathcal L_{\pi_{-m}\text{ on }P_{-m}}(q(X))-\overleftarrow{\mathsf{Bin}}_m\|_{\rm TV}&\to0,\\
\|\mathcal L_{\pi_{-m}\text{ on }I_{-m}}(p(X))-\overleftarrow{\mathsf{NB}}_m\|_{\rm TV}&\to0 .
\end{aligned}}\tag{6}$$
These are for the *conserved density* flow, whose total mass remains $d_D$ in all phases; the reciprocal rows of 176d instead have mass tending to zero on the positive end. Since each phase atom has one other-clock coordinate and the maximum canonical binomial or negative-binomial atom tends to zero, $\sup_x\pi_{-m}(x)\to0$ in both flows. The bound $\widehat\pi_i(x)\le P_0\pi_i(x)$ gives the same vanishing maximum for the ordinary-density flow.

The identity $\log_2 x=\log_2 y_J+(m+J)-\kappa q_{y_J}(x)+\log_2 W_{y_J}(x)$, $\kappa=\log_2 3$, gives the corresponding log-height CLT on negative shortcut phases, centered at $m(1-\kappa/2)$ and scaled by $\kappa\sqrt m/2$. Use the bound on the correction and the preceding fixed-$J$ truncation. On negative odd phases center at $m\log_2(4/3)$ and scale by $\sqrt{2m}$. In both cases the limit is standard normal. This is a condition on the distribution of trace mass, not an upper bound on the largest ancestor height or a uniform rare-event estimate.

## 5. Exact collision flux

Use shortcut phases and define $E_i=\sum_{x\in P_i} b(x)^2$. By (3), this is finite. Forward pushforward gives $E_{i+1}\ge E_i$; each vertex has at most two predecessors. By (6) and normalization, $E_i\to0$ as $i\to-\infty$. Concentration on the spine gives $E_i\to d_D^2$ as $i\to+\infty$. Expand the square of (1) to obtain
$$E_{i+1}-E_i=
2\sum_{y\in P_{i+1},\ y\equiv2\ (3)}b(2y)b((2y-1)/3).$$
Every term is nonnegative, and every vertex has one phase. Telescoping over all integer phases therefore gives
$$\boxed{2\sum_{y\in D,\ y\equiv2\ (3)} b(2y)b((2y-1)/3)=d_D^2.}\tag{7}$$
Equivalently the left side with both $b$ factors replaced by $h(\cdot)w_\infty(\cdot)$ equals $(\delta d_D)^2$. The exact same proof for $a$ (negative atom control by comparison, not a presumed unweighted path CLT) gives
$$\boxed{2\sum_{y\in D,\ y\equiv2\ (3)}a(2y)a((2y-1)/3)=\mu_D^2.}\tag{8}$$
More generally the sum over vertices of $b(y)^r-\sum_{Tx=y}b(x)^r$ is $d_D^r$ for each real $r>1$; at the negative end use $\sum\pi_i^r\le(\sup\pi_i)^{r-1}$ and at the positive end concentration. All summands are nonnegative. There is an analogous $a$ formula. Summing (7) or (8) over escaping components is legitimate and finite since the component densities sum to at most one.

An interpretation of (7): sample two independent two-sided $\mathbb P$ paths. They coalesce eventually (both join the base spine), and the probability they already agree at phase $i$ is $E_i/d_D^2\to0$ as $i\to-\infty$. Their first common vertex is consequently defined almost surely, and its distribution assigns $2b(2y)b((2y-1)/3)/d_D^2$ to a binary merge. This establishes a global nonlinear merger constraint for the actual stationary trace. It is compatible with nonzero $d_D$; proving an independent strict deficit in this full merger mass would be necessary if using it to exclude escape. Neither the fixed-root clock limit nor the finite collision identity provides such a deficit. Extra cycles are also untouched.

## 6. Reproducible controls and scope

Run `python phase-flow-check.py > phase-flow-check.out` in `collatz/checks`. Six exact rational finite first-hit binary inverse trees at depth 16 are constructed independently; arbitrary positive synthetic leaf weights are pushed forward, then independently weighted by the product of actual Collatz correction factors along each full prefix and pushed forward again. 606 leaves, 1,795 conservation cells and 1,795 likelihood/kernel cells pass; 576 phase moment decompositions and quadratic sibling identities pass, including total finite merge flux with the initial same-leaf diagonal removed. These are finite algebra tests using synthetic densities, not evaluation of the unknown arithmetic trace or evidence of a bi-infinite escaping path. The infinite conclusions require the analytic inputs stated above. No proof of Collatz, counterexample, or independent kernel verification is claimed.
