# 176i — Uniform basin-density approximation and finite-budget merger laws

**2027-01-02.** A finite antichain of backward basins upgrades fixed-target first-hit density convergence to uniform convergence over *all* positive integer targets, including moving targets on hypothetical escaping spines. The source first-hit clock then gives an exact limiting uniform residual for a logarithmic time budget, and the previous global merger moments become limits of finite-time, asynchronous multiple-source meeting probabilities. These are new approximation and tightness statements, not a proof that the meeting probability tends to one.

**Inputs checked.** Main through 176h (a208b82). Read current [Valbuena a7275d5 basin-density source](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), specifically `prop:ct-label-laws`, `prop:ct-basin-density`, `prop:ct-weighted-density`, `prop:ct-basin-boundary`, `prop:ct-forward-components`, `prop:ct-time-law` and distinct-prefix product bound. Rechecked the current revision, which still states the first-hit time theorem for each **fixed** target and logarithmic source density; we use no uniform-in-target time theorem. Earlier 176h establishes the global merger and high-density spine statements conditional on those sources. No new Fourier or numerical verification-threshold input is needed, and no local Lean executable or independent verification of the deductions.

## 1. Laminarity and a finite small-mass cut

Let $\mathcal B_y=\{x:T^j x=y\text{ for some }j\ge0\}$ for the shortcut map, and put $a(y)=d_{\log}(\mathcal B_y)$ and $D_y$ equal to the weighted first-hit density. Let $H_R=\sum_{1\le x\le R}1/x$ and take the normalized log-uniform law $P_R(x)=1/(xH_R)$ on these sources. Define
$$a_R(y)=P_R(\mathcal B_y),\qquad D_R(y)=\mathbb E_{P_R}[\mathbf1_{\mathcal B_y}(X)W_y(X)],$$
where $W_y(X)$ is the product of odd correction factors $c(z)=3z/(3z+1)$ before the first hit of $y$ (even factors one). These can be defined even if a trajectory never hits $y$, by setting that contribution to zero. The source theorems give $a_R(y)\to a(y)$ and $D_R(y)\to D_y$ for each fixed target, since $H_R\sim\log R$.

The backward basins are laminar: if two have common source, one target lies on the forward orbit of the other, so one basin contains the other. Equality is possible, notably on cycles. No disjointness axiom for arbitrary targets is assumed.

For every $\epsilon>0$, there exists a finite set of nonperiodic cut roots $b_1,\ldots,b_s$ with mutually disjoint backward basins such that
$$\boxed{\sum_{i=1}^s a(b_i)\ge1-\epsilon,\qquad
\max_i a(b_i)\le\epsilon.}\tag{1}$$
To prove this, use the probability label partition of 176h (one escaping component or one off-cycle entry tree): finitely many labels carry mass at least $1-\epsilon/2$. In a periodic entry tree take its nonperiodic entry root; in an escaping component take a sufficiently late spine vertex so its basin mass approximates that label's mass, by component exhaustion. Thus finitely many disjoint nonperiodic basins cover mass at least $1-\epsilon$. In each selected basin, pass to one fixed finite shortcut inverse level. Its masses sum exactly to the root's mass by finite predecessor addition. By the fixed-basin boundary theorem, the maximum of these masses tends to zero as depth tends to infinity (the first-hit levels are disjoint, so eventually avoid each finite set of integers). Choose a sufficiently deep level in each basin. Their combined finite set settles (1). This uses no inverse clock or rate.

Write
$$\Delta_a(R)=\sum_i|a_R(b_i)-a(b_i)|,\qquad
\Delta_D(R)=\sum_i|D_R(b_i)-D_{b_i}|.$$
If $\mathcal B_y$ is contained in some cut basin, both its empirical and limiting mass are bounded by $\epsilon+\Delta_a(R)$. Otherwise by laminarity each cut basin is entirely included in $\mathcal B_y$ or disjoint from it, and the contributions not in any cut basin have mass at most $\epsilon$ in the limit and $\epsilon+\Delta_a(R)$ empirically. We obtain
$$\sup_y|a_R(y)-a(y)|\le\epsilon+2\Delta_a(R).$$

For weights the contained case is again bounded by the corresponding ordinary mass. In the other case, on every included cut basin the first-hit weight to $y$ factors as the first-hit weight to $b_i$ multiplied by the fixed prefix product from $b_i$ to $y$. Here it is important that $b_i$ is nonperiodic: a source hitting $b_i$ cannot have visited a subsequent $y$ before that hit, for this would give a return of $b_i$ or require leaving a cycle. Thus the included contributions to both weighted densities are linear in the cut densities with coefficients in $[0,1]$. Apply the same residual bounds:
$$\boxed{\sup_y|a_R(y)-a(y)|\le\epsilon+2\Delta_a(R),\qquad
\sup_y|D_R(y)-D_y|\le\epsilon+\Delta_a(R)+\Delta_D(R).}\tag{2}$$
Since each cut is finite, both discrepancy terms tend to zero for fixed cut, and then $\epsilon$ is arbitrary. In particular
$$\boxed{\lim_{R\to\infty}\sup_{y\ge1}|a_R(y)-a(y)|
=\lim_{R\to\infty}\sup_{y\ge1}|D_R(y)-D_y|=0.}\tag{3}$$
This is uniform over targets even on an unbounded spine. It does not give a computable rate from the cited pointwise results, or uniform relative error for small density values. It also does not say that the trace $g(y)$ itself is uniformly approximated, since it includes a height and possibly a periodic return multiplier. The estimates apply to exact all-time source basins, so computing their left sides is not automatically a finite computation. This is an independent use of the basin boundary and label compactness, rather than simply an interchange of two pointwise limits.

## 2. Fixed-target clock on a logarithmic source interval

Let $p_y(x)$ and $q_y(x)$ count shortcut steps and odd inputs before the first hit of a fixed $y$. Put $\lambda=\log(4/3)$ with natural logarithms, and $\theta(c)=\min(1,c\lambda/2)$ for $c\ge0$. For $P_R$ sources in $\mathcal B_y$ the cited time theorem says that $q_y(x)/\log x\to1/\lambda$ in logarithmic measure, first for odd sources. It transfers to all sources: truncate the initial dyadic factor $2^h$ at fixed $h\le H$ and use the theorem at the odd source, noting $\log x-\log\operatorname{oddpart}(x)=h\log2$. The omitted dyadic tail has mass $O(2^{-H})$, and sources whose initial halving chain itself hits $y$ lie on a single ray of finite harmonic mass. Take $R\to\infty$ first and then $H\to\infty$.

The exact first-hit affine relation reads
$$\log x=\log y+p_y(x)\log2-q_y(x)\log3+\log W_y(x).$$
First-hit paths to even or odd, periodic or nonperiodic $y$ are distinct before the terminal visit; hence $1/P_0\le W_y(x)\le1$. Thus
$$\frac{p_y(x)}{\log R}-\frac{2}{\lambda}\frac{\log x}{\log R}\longrightarrow0$$
in $P_R$ measure restricted to $\mathcal B_y$. The weighted version follows since $W_y\le1$. Finite small sources have asymptotic mass zero; we used $1+\log3/\lambda=2\log2/\lambda$.

For $0<t\le1$, the source mass reaching fixed $y$ with $x\le R^t$ is
$$\frac{H_{\lfloor R^t\rfloor}}{H_R}a_{\lfloor R^t\rfloor}(y)\longrightarrow t a(y),$$
and similarly $tD_y$ in the weighted version. At $t=0$ the mass tends to zero. This identifies the joint first-hit subprobability law of $\log x/\log R$ on $[0,1]$ as the uniform law multiplied by $a(y)$ (or $D_y$). Let $K_R$ be a nonnegative integer budget with $K_R/\log R\to c\in[0,\infty]$, and define $a_{R,K_R}(y),D_{R,K_R}(y)$ as the same source means restricted to first-hit shortcut time at most $K_R$. The clock relation and continuous uniform limit prove
$$\boxed{a_{R,K_R}(y)\to\theta(c)a(y),\qquad
D_{R,K_R}(y)\to\theta(c)D_y.}\tag{4}$$
Here $\theta(\infty)=1$. The same holds at $K_R-1$ with a negative budget interpreted as no hits. At $c=0$ this also follows directly from the limiting time law. At the critical $c=2/\lambda$ there is no point mass at the boundary. The result is for log-uniform sources, not for ordinary uniform sampling without a separate time theorem.

## 3. Exact asymptotic uniform missing mass at finite time

Define
$$A_*=\max_{D\,\mathrm{escaping}}\mu_D,\quad
B_*=\max_{D\,\mathrm{escaping}}d_D,$$
with zero when there are no escaping components. The maxima exist when the families are nonempty because their masses are positive and summable. Put $A=\sup_y a(y)$ and $B=\sup_y D_y$. Section 4 of 176h proves that the only positive limit points at unbounded integer targets are the escaping component masses and corresponding weighted masses. In particular each set $\{y:a(y)>A_*+\epsilon\}$ and $\{y:D_y>B_*+\epsilon\}$ is finite.

The finite-budget arrays have finite support, since they involve finitely many starting integers and a finite number of their shortcut iterates. The all-time arrays are not assumed to have finite support. Using (3),(4), we claim the exact limits
$$\boxed{\begin{aligned}
\lim_{R\to\infty}\sup_y[a_R(y)-a_{R,K_R}(y)]
 &=\max\{A_*,(1-\theta(c))A\},\\
\lim_{R\to\infty}\sup_y[D_R(y)-D_{R,K_R}(y)]
 &=\max\{B_*,(1-\theta(c))B\}.
\end{aligned}}\tag{5}$$
For the upper bound in the first formula, on the finite set $a(y)>A_*+\epsilon$ use (4), and elsewhere simply use $a_R(y)\le A_*+\epsilon+o(1)$ uniformly by (3). Let $\epsilon\downarrow0$. The lower bound $(1-\theta)A$ follows from every fixed target's convergence in (4) and then a supremum. For the other lower bound, along any escaping spine with component mass $\mu_D$, all sufficiently late vertices have $a(y)$ arbitrarily close to $\mu_D$. For each $R$, such vertices exist outside the finite support of $a_{R,K_R}$, and the uniform error in (3) tends to zero. Thus the supremum's lower limit is at least every $\mu_D$. The weighted proof is identical with $D_y\to d_D$ on the spine, and its own finite support and uniform convergence. This holds also when $c=\infty$, provided each $K_R$ is finite.

In particular for $c\ge2/\lambda$, the maximal missed basin mass is asymptotically exactly the largest escaping component mass; the first-hit weighted version returns the largest escaped weighted mass. Vanishing in either formula at that budget is equivalent to eventual periodicity, using the source positivity theorem for components. Thus increasing the verification budget on finite source sets, even superlogarithmically, cannot alone prove uniform all-target convergence in the presence of an escaping spine. The unknown all-time densities in (5) are still required for evaluating its residual. Extra cycles are not excluded by this vanishing condition.

## 4. Asynchronous first nonperiodic merger law at finite budgets

Take an integer $r\ge2$ and independent sources $X_1,\ldots,X_r$ of law $P_R$. Give each a separate shortcut budget $K_{i,R}/\log R\to c_i\in[0,\infty]$, and write $\Theta=\prod_{i=1}^r\theta(c_i)$. No synchronous-time requirement is imposed. If the forward paths have a common nonperiodic vertex, they have a unique first common vertex: every later common vertex lies on its forward orbit, so the first is earliest along every path. If an earlier common vertex exists then all paths enter a proposed later nonperiodic merger by the same immediate predecessor; the converse is automatic.

For each nonperiodic $y$ the mass of first merger at $y$ attained within all the budgets is therefore exactly
$$\boxed{F_{R,\mathbf K}(y)=\prod_{i=1}^r a_{R,K_i}(y)
-\sum_{Tx=y}\prod_{i=1}^r a_{R,K_i-1}(x).}\tag{6}$$
The predecessor events in the subtraction are disjoint, and a source starting at $y$ is correctly counted in the first term; the formula also counts possible identical starts. Set $F=0$ at periodic vertices. By (4) the pointwise limit is $\Theta\,[a(y)^r-\sum_{Tx=y}a(x)^r]=\Theta\Phi_r(y)$ using 176h. No approximation of cycle membership by a finite time test is asserted here.

To justify an unrestricted sum over merger vertices, use the all-time merger measure $F_{R,\infty}$ (all budgets infinite). Its mass is exactly $\sum_\ell m_{\ell,R}^r$, where the labels are the escaping components and the periodic off-cycle entry trees from 176h, and $m_{\ell,R}$ is their empirical source mass. Indeed all sources with the same label have a common nonperiodic vertex, and sources with different labels cannot meet at one. Sources on cycles are not assigned such a label, but their total mass tends to zero by tightness of the component law and finiteness of each individual cycle. The finite family approximation using $\sum_\ell m_\ell=1$ shows that $(m_{\ell,R})$ converges in $\ell^1$ to $(m_\ell)$ (or include a cemetery atom for the cycle sources). Its moment sum converges by $|s^r-t^r|\le r|s-t|$ on $[0,1]$.

The all-time pointwise limit of (6) is $\Phi_r(y)$ by fixed-basin densities, and the total limit is $\sum_\ell m_\ell^r=\sum_y\Phi_r(y)$, exactly the identity of 176h. Thus the all-time merger measures converge in $\ell^1$: nonnegative pointwise convergence and equality of limiting totals suffice by finite-core approximation. For finite budgets use $0\le F_{R,\mathbf K}\le F_{R,\infty}$ and the pointwise limit. The all-time tightness now bounds the entire tail of every truncated measure, proving
$$\boxed{\sum_y|F_{R,\mathbf K}(y)-\Theta\Phi_r(y)|\longrightarrow0,\qquad
P_R^{\otimes r}(\text{nonperiodic common hit within budgets})\longrightarrow\Theta\mathcal C_r.}\tag{7}$$
In particular merger location is tight in this two-stage sampling regime, even though individual source heights grow and their times grow proportionally to log height. The sum over unknown high first-merger vertices is no longer an unproved truncation error.

The same argument for all finite $c_i$ describes the limiting joint measure of merger vertex and first-hit times at that vertex, divided by $\log R$: it is the atomic measure $\Phi_r(y)$ times the product of $r$ uniform probability measures on $[0,2/\lambda]$. This follows from (6),(7) on rectangles of cumulative clock thresholds and standard uniqueness of measures on rectangles; equivalently use a finite partition of clock intervals, then make mesh small. Thus conditionally on a nonperiodic common hit, the scaled clocks asymptotically have independent uniform laws and are independent of the merger location. This is not an independence assertion for the parity sequences of actual orbits.

## 5. Finite-time meeting anywhere, including cycle vertices

The event that the $r$ finite trajectory prefixes have a common vertex anywhere needs no cycle detection and is entirely finite at each $R$. It can only occur when all sources have the same actual tail component. If they have the same nonperiodic label, meeting anywhere within the budgets is equivalent to meeting at their first common nonperiodic vertex within the budgets: every subsequent common point occurs after that first vertex on each trajectory. Those contributions are handled by (7).

For sources from the same periodic component but with different off-cycle entry roots, the first possible common vertex is on the cycle. Fix a tuple of entry roots $z_1,\ldots,z_r$ in such a component and one fixed cycle vertex $v$. If each source hits its entry root by its budget, that is a necessary condition for a common cycle visit. A sufficient condition is that each hits its entry root by its budget minus a constant depending only on that root and the fixed cycle, enough time to move from it to $v$. By (4) these upper and lower product probabilities have the same limit $\Theta\prod_i a(z_i)$. Sources starting on cycles carry asymptotically zero mass. Sum the now-countable tuple contributions by a finite-label core and the tightness of empirical label masses. It follows that
$$\boxed{
P_R^{\otimes r}\big(\exists y\text{ present in every finite trajectory prefix}\big)
\longrightarrow\Theta\sum_D\mu_D^r.}\tag{8}$$
The difference of the constants in (7),(8) is the sum over periodic components of $\mu_D^r-\sum_{z\in Z_C}a(z)^r$, the probability of merging only after cycle entry. This distinguishes the two kinds of merger without conflating them.

If every $c_i\ge2/\lambda$, the right side of (8) is the component moment, at most one and equal to one exactly when classical Collatz holds by positive mass of the known component and every nonempty other component. Thus one gets an exact finite-prefix **asymptotic criterion** without testing whether any given orbit is periodic or whether any specific integer reaches 1. For instance two independent log-uniform sources and any fixed budget slope exceeding $2/\log(4/3)$ suffice. But proof of the limit *being one* remains the missing step, not a consequence of finite simulations or the clock law. The limiting component weights are unidentified.

## 6. Reproducible controls

Run `python uniform-basin-merger-check.py > uniform-basin-merger-check.out` in `collatz/checks`. Exact rational checks on actual finite traces of positive starts through 256 verify 7,989 first-hit affine records and correction products. For two synthetic probability measures on those finite sources, seven real inverse cuts of the nonperiodic root 4 check laminarity and the two uniform cut discrepancy inequalities at every visited vertex (2,765 cells), with 343 exact weighted-factor cells. Independently enumerate 72,576 actual source tuples (pairs and triples of starts through 24) with eleven unequal finite budget configurations, checking 330 local first nonperiodic merger probability cells against (6). All these paths end in the known cycle; no claim about arbitrary positive integer dynamics or the limiting constants is made from them. The infinite uniform and clock conclusions require the cited source inputs. No independent verification or resolution.
