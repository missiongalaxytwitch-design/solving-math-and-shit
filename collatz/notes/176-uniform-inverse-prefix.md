# 176 — Uniform inverse-prefix convergence, path profiles and a rare-delay barrier

**2027-01-02.** Extend 175z from a finite-depth marginal tilt to **uniform approximation of entire inverse prefixes of arbitrary length**, with extra terminal depth tending to infinity. This transfers the actual inverse clock to a functional law and integrated empirical gap law for ordinary finite conditioned inverse words. An explicit non-Collatz delayed-path model then shows why even this strong prefix convergence plus packing and correctly normalized finite-word occupation does not by itself imply the moving-height occupation upper bound. The actual inverse-law residual of 175z remains open.

**Dependencies.** Read the current public main and latest notes, Valbuena's [basin-density manuscript, a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), Proposition `ct-time-law` (its transported clock failure cost is only of order a negative power of the logarithm at a lower rung), `thm:ct-inverse-height-clock`, the [stationary envelope](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex) and [Lean map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/envelope-lean-claims.md). The underlying Fourier input for 175v/x is Shaik [v1, January 1, 2027](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 (6), also Valbuena's conductor-deficit theorem. We do not independently replay these inputs or treat the clock failure bound as an expectation estimate. No local Lean executable.

## 1. Uniform approximation of deep inverse prefixes

Use notation of 175z: fix an odd unit root $n$; $P_{K,n}$ is the ordinary finite inverse-word law of depth $K$ (fair geometric word conditioned on the root congruence); $Q_n$ is the canonical actual inverse chain, whose weight for an inverse prefix of length $k$ ending at $y$ is $3^k2^{-S_k(y)}g(y)/g(n)$. Let $P_{k+\ell,n}^{[k]}$ mean the law of the first $k$ inverse edges out of $n$ under the longer finite law. These prefixes are determined uniquely by their endpoint $y$.

The exact finite tilt, using the stationary cylinder recursion for the remaining $\ell$ inverse blocks, is
$$P_{k+\ell,n}^{[k]}(y)
= P_{k,n}(y)\frac{\rho_k(n)}{\rho_{k+\ell}(n)}\rho_\ell(y).\tag{1}$$
Here the canonical tilt is $Q_n^{[k]}(y)=P_{k,n}(y)\rho_k(n)g(y)/g(n)$. Positivity of the fixed root and 175v give $0<\inf_{m\ge0}\rho_m(n)\le\sup_m\rho_m(n)<\infty$ (each finite depth has an actual inverse word, and $\rho_m(n)\to g(n)>0$).

**Claim.**
$$\boxed{\lim_{\ell\to\infty}\sup_{k\ge0}
\mathbb E_{P_{k,n}}|\rho_\ell(Y)-g(Y)|=0,}\tag{2}$$
and therefore
$$\boxed{\lim_{\ell\to\infty}\sup_{k\ge0}
\|P_{k+\ell,n}^{[k]}-Q_n^{[k]}\|_{\rm TV}=0,}\tag{3}$$
where $\|\cdot\|_{\rm TV}$ is half the $\ell^1$ difference of discrete probabilities. The root is fixed; no root-uniformity or specific convergence rate is claimed. The uniformity in **prefix length** is essential.

**Proof.** Let $e_j$ be the finite-periodic lower envelope approximants of 175z, $e_j\le g$ on integers, $e_j$ constant on depth-$j$ ternary cylinders, $\beta_j=\int e_j\,d\lambda_3\uparrow1$. Since $\rho_\ell$ is the conditional expectation of the stationary density $E$ on its depth-$\ell$ cylinders and $E\ge e_j$ everywhere, $\rho_\ell(y)\ge e_j(y)$ for every $\ell\ge j$, including at integer representatives (these are canonical cylinder values, not pointwise versions of a conditional expectation). Consequently
$$
\begin{aligned}
\mathbb E_{P_{k,n}}|\rho_\ell(Y)-g(Y)|
&\le\mathbb E_{P_{k,n}}[\rho_\ell(Y)+g(Y)-2e_j(Y)]\\
&=\frac{\rho_{k+\ell}(n)+g(n)}{\rho_k(n)}-2\mathbb E_{P_{k,n}}e_j(Y).
\end{aligned}\tag{4}$$
For a fixed $j$ the last expectation tends to $\beta_j$ by 175x (e_j is a finite ternary mask); the first term tends to two uniformly in $\ell\ge j$ as $k\to\infty$, simply from convergence of the fixed-root $\rho_m(n)$ at all sufficiently large $m$. Hence, given $\epsilon>0$, choose $j$ making $1-\beta_j$ small, then $K_0$ large enough that (4) is less than $\epsilon$ for all $k\ge K_0$ and $\ell\ge j$. For each of the finitely many $k<K_0$, $\rho_\ell(y)\to g(y)$ at every source, and the means $\mathbb E_{P_{k,n}}\rho_\ell(Y)=\rho_{k+\ell}(n)/\rho_k(n)$ converge to $\mathbb E_{P_{k,n}}g(Y)=g(n)/\rho_k(n)$. Scheffé's elementary nonnegative-sequence lemma (apply dominated convergence to the pointwise minimum) gives norm convergence for each of these $k$, hence for their finite maximum. This proves (2). No exchange of two unrestricted limits without a uniform bound was made.

Subtract the two exact tilts. Twice the TV in (3) is at most
$$\frac{\rho_k(n)}{\rho_{k+\ell}(n)}\mathbb E_P|\rho_\ell-g|
+\left|\frac{g(n)}{\rho_{k+\ell}(n)}-1\right|.$$
The first coefficient is bounded at the fixed root and the second term tends to zero uniformly in $k\ge0$. This proves (3). In particular for any sequence of prefix lengths $k(\ell)$, even very long ones, the extra-depth law approximates the actual inverse chain on that entire prefix. Since a prefix is equivalent to its endpoint, this statement controls all events in the prefix, including extremely complicated timing events, in absolute TV.

## 2. Functional inverse clock and empirical occupation for finite words

Set $\lambda=\log(4/3)$. Under $Q_n$, 175z (using the source inverse height theorem and its geometric-cycle-exit extension) gives $\log Y_j/j\to\lambda$ and cumulative shortcuts $S_j/j\to2$ almost surely. Consequently, by the elementary uniformization of pointwise sequence convergence,
$$\frac1K\max_{0\le j\le K}|\log Y_j-\lambda j|+
\frac1K\max_{0\le j\le K}|S_j-2j|\longrightarrow0$$
almost surely (the finitely many initial terms cost $o(K)$). Transfer to the prefix $K-\ell$ under $P_{K,n}$ by (3), first with fixed sufficiently large $\ell$ then $K\to\infty$. In the remaining $\ell$ edges, the total number of shortcut steps is tight as $K\to\infty$ for fixed $\ell$: the terminal gap-block theorem of 175z for $P_{K,n}$ gives a limit of $\ell$ independent geometric variables on the countable gap-block set. The change of $\log Y$ per inverse edge of exponent $a$ is bounded in absolute value by $a\log2+\log3+\log2$, from $Y_{j+1}=(2^aY_j-1)/3$ and $2^aY_j\ge2$. Thus the last fixed block contributes $o(K)$ in probability. Sending the error in (3) to zero gives
$$\boxed{\frac1K\max_{0\le j\le K}|\log Y_j-\lambda j|\to0,
\qquad \frac1K\max_{0\le j\le K}|S_j-2j|\to0
\quad\text{under }P_{K,n}.}\tag{5}$$
The convergence is in probability and in every fixed finite $L^p$, because $S_j\le S_K$ and $0\le\log Y_j\le\log n+S_K\log 2$; the exponential conditional clock tail of 175z gives all normalized moment bounds, hence uniform integrability of every fixed power. The statement holds for nonperiodic and periodic unit roots (not a hypothesis that the latter are only in the basin of 1).

For each $s\ge0$ define the inverse-word height profile $F_K(s)=K^{-1}\#\{1\le j\le K:\log Y_j\le sK\}$. The uniform clock in (5) sandwiches its distribution functions by those of the deterministic grid $\lambda j/K$, shifted by the path's maximum normalized error. Thus
$$\boxed{\sup_{s\ge0}|F_K(s)-\min(s/\lambda,1)|\to0\quad\text{in every finite }L^p(P_{K,n}).}\tag{6}$$
The corresponding truncated statement under the actual $Q_n$ is immediate from its almost-sure clock and boundedness of $F_K$, but does not estimate the full infinite-depth occupation at fixed height.

Likewise the bounded empirical local-observation theorem for $Q$ in 175z transfers through the prefix of length $K-\ell$ uniformly in $K$. A bounded observation can depend on any fixed ternary residue quotient and a fixed-length adjacent gap block, so remove at most a fixed additional number of boundary terms. For fixed $\ell$ the terminal contribution is $O(\ell/K)$; then let the uniform-prefix TV error go to zero. This proves convergence under $P_{K,n}$ of these empirical averages to their stationary value, in probability and every finite $L^p$ by boundedness. In particular the empirical gap measure of the whole conditioned inverse word,
$$\widehat\nu_K=K^{-1}\sum_{j=1}^K\delta_{A_j},$$
converges to the fair geometric law in expected Wasserstein-1 distance (distance on the positive integers with cost $|a-b|$). For fixed $M$, the finitely many frequencies $a\le M$ converge in mean to $2^{-a}$, while the first moment $S_K/K$ converges in mean to two by 175z. The expected empirical tail first moment $\sum_{a>M}a\widehat\nu_K(a)$ thus tends to $\sum_{a>M}a2^{-a}$. Bound the Wasserstein distance by the sum of $a$ times absolute frequency differences, split at $M$, and send $M\to\infty$. This is empirical gap convergence, not independence of the full conditioned word (the relative entropy cost of that conditioning remains $k\log3-\log\rho_k(n)$).

## 3. What the uniform-prefix result does not yet control

Let $\eta_n(\ell)=\sup_k\|P_{k+\ell,n}^{[k]}-Q_n^{[k]}\|_{\rm TV}\to0$, and recall $O^Q_n(R)=\sum_{k\ge0}Q_n(Y_k\le R)$ from 175z. The whole-prefix result lets one compare any bounded count on the first $K$ edges, but after division by $\log R$ the TV error for a count of size $K$ is at most a constant times $\eta_n(\ell)K/\log R$. It is small at $K=O(\log R)$ and fixed sufficiently large $\ell$; the rare visits at $K\gg\log R$ require more. A tail of actual inverse clock exceeding a very large multiple of depth can be estimated in terms of $\eta_n$: by event comparison and the independent geometric tail bound for the full finite word,
$$Q_n(S_k\ge vk)\le\eta_n(\ell)+C_n6^{k+\ell}(3/4)^{vk}.$$
Here $S_k$ is measured on the prefix and bounded by the total length of the full finite word, giving the displayed bound for any $\ell$. For $v$ large one can choose $\ell$ proportional to $vk$ with sufficiently small multiplier, so the second term decays exponentially in $vk$. But there is no summable rate for $\eta_n$, and late occupation below a fixed height is not an upper-clock tail anyway.

One might hope that (3), the almost-sure actual height clock and the exact finite-marginal occupation mean in 175z together suffice. The following abstract construction shows that hope is false without further arithmetic control. It has no Collatz recurrence, inverse weight or stationary density tilt; those are precisely constraints that would have to enter a successful argument.

## 4. An abstract rare-delay countermodel

Use an artificial monotone base path of positive odd integers
$$b_t=2\lceil(4/3)^{t+12}\rceil+1,\quad t=0,1,\ldots,$$
so $\log b_t=\lambda t+O(1)$. Put $t_j=2^{j+3}$ for $j\ge0$, $R_j=b_{t_j}$, $L_j=\lfloor\sqrt{R_j}\rfloor$. The gap $b_{t_j+1}-b_{t_j}>2L_j$ for these sizes: the real difference before rounding is about $R_j/3$, and $R_0\ge600$, so the two units of rounding do not invalidate the inequality. Also $L_{j+1}\ge2L_j$, since consecutive $t_j$ differ by at least eight, real heights grow by at least $(4/3)^8$, and the floor errors are negligible under that explicit lower bound.

Take independent Bernoulli variables with success probability $p_j=(j+2)^{-2}$. On success insert the $L_j$ distinct odd vertices $R_j+2, R_j+4,\ldots,R_j+2L_j$ *between* $b_{t_j}$ and $b_{t_j+1}$; otherwise leave the gap unchanged. Denote the resulting random infinite path law by $Q^*$.

There are only finitely many selected delays almost surely by the first Borel–Cantelli lemma. Thus the shifted path has $\log Y_k^*/k\to\lambda$ almost surely, with the uniform functional clock limit as well. In fact all paths have normalized log heights bounded above by $\lambda+O(1/k)$, because inserting vertices only delays the base index. All its paths are distinct and monotone; the number of selected or possible vertices below height $R$ is $O(\log(R+1)+\sqrt R)$: the base count is logarithmic and the $L_j\le\sqrt R$ for stages below $R$ grow at least geometrically, so their sum is at most twice the largest. This satisfies even the stronger-than-here critical distinct-path packing from 175s/u (since $\theta>1/2$). The forward growth upper bound in reverse order is trivially satisfied by this monotone path.

Nevertheless, at $R=b_{t_j+1}$,
$$\frac{\mathbb E_{Q^*}\#\{k:Y_k^*\le R\}}{\log R}\ge\frac{p_jL_j}{\log b_{t_j+1}}\longrightarrow\infty.$$
So even bounded normalized log heights plus almost-sure clock and strong distinctness do not give the full moving-height expectation.

Now define a finite-horizon law $P^*_K$ using the same Bernoulli variables but suppressing all stalls with $L_j>\sqrt K$ and taking the resulting first $K$ edges. The total retained delay on every path is at most $2\sqrt K$ by geometric growth of the lengths. In particular the endpoint satisfies $\log Y^{*,K}_K=\lambda K+O(\sqrt K+1)$ uniformly, and the entire functional clock holds deterministically with normalized error $O(K^{-1/2})$. Consequently
$$\sum_{K\ge0}P_K^*(Y_K^{*,K}\le R)
=\frac{\log R}{\lambda}+O(\sqrt{\log R}+1),$$
since depths up to $\log R/\lambda-O(1)$ are all below the cutoff and those beyond $\log R/\lambda+O(\sqrt{\log R}+1)$ are all above. The count has the desired finite-law coefficient.

Under the natural coupling the finite prefixes agree unless at least one of the suppressed Bernoulli variables succeeds. For any $k$ and extra depth $\ell$,
$$\|(P_{k+\ell}^*)^{[k]}-(Q^*)^{[k]}\|_{\rm TV}
\le\sum_{j:L_j>\sqrt{k+\ell}}p_j\le\sum_{j:L_j>\sqrt\ell}p_j\longrightarrow0.$$
This is *uniform* in the prefix length, as in (3), and even the whole horizon can be coupled with small error. Yet the actual occupation upper fails arbitrarily badly. The failure is a rare-delay contribution, not a high endpoint-clock moment. The example does **not** model the exact canonical tilt (1), geometric-word conditioning, or the arithmetic Collatz recurrence. Its purpose is to rule out an inference from the listed abstract controls alone, not to claim that the actual inverse law has rare delays of this type.

## 5. Reproducible controls

Run `python inverse-prefix-law-check.py > inverse-prefix-law-check.out` in `collatz/checks`. It uses the exact-grid cylinder evaluator of 175u and the literal inverse enumeration of 175z. For five roots, prefix lengths one through four and pairs of terminal depths $(0,1),(1,2),(2,3)$, check the finite prefix normalization with an explicit negative-binomial total-exponent tail and outward enclose TV distances (60 comparisons, 4,926 literal inverse words). These are finite-to-finite prefix comparisons, not numerical claims about the canonical unknown limit. The rare-delay checker verifies insertion gaps, length doubling, selected truncated-path height bounds and the coupling union bound on 896 finite choice/horizon cases. No independent kernel replay, no actual occupation expectation upper and no Collatz resolution.

The next frontier is tighter arithmetic control of the residual in 175z (8), rather than another abstract consequence of finite-prefix convergence. In particular the uniform approximation here can be used at a moving cutoff only with a rate or a direct tail estimate that accounts for rare long occupation counts.
