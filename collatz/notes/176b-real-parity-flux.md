# 176b — Real-height parity flux and a signed criterion for escape

**2027-01-02.** The exact binary harmonic identity on positive integers supplies a real-height flux between even and odd trace occupation. Its integrated boundary errors can be controlled in the full component vector without assuming an upper bound on occupation. This independently yields a stronger lower bound than 176a and a signed parity criterion for excluding escaping components. It does not prove the required parity cancellation, and extra cycles remain a separate issue.

**Source check.** Main through 176a (f225cd2). Valbuena's [basin-density manuscript, current revision a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), specifically the critical Green harmonic identity, `prop:ct-forward-components`, `lem:ct-periodic-basin-mean`, natural density upgrade, unit support and `thm:ct-raw-divergent-excess`; its [Lean claim map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/basin-lean-claims.md) rows 8,15,17,19; and the [arithmetic envelope and mass-one theorem](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex). The source already gives a strict odd raw-occupation excess from a single divergent spine with a coefficient involving its weighted basin density divided by log(3/2). The new derivation below does not use that raw-occupation lower bound; it supplies a component-uniform **signed parity** bound and exact real/Mellin flux. Use the component leakage identification of 175u/v. All deductions depend on these cited results; no local Lean executable or independent peer/kernel verification of the new deductions.

## 1. Real-height identity, including the affine endpoint

Set $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Let $g(n)$ be the arithmetic canonical trace (including the cycle factor). Its harmonic identity, divided by $n$, is
$$\frac{g(n)}n=\frac{g(2n)}{2n}+
\mathbf1_{n\equiv2\ (3)}\frac{3x}{3x+1}\frac{g(x)}x,\qquad x=(2n-1)/3.\tag{1}$$
Write $h(n)=g(n)/n$ and $c(x)=3x/(3x+1)$ for odd $x$. The second term when present uses a positive odd $x$. For any union $D$ of tail components, multiply (1) by its indicator: all predecessors of a target belong to exactly its component. Define
$$A_D(R)=\sum_{n\le R,\ n\text{ odd in }D}h(n),\quad
B_D(R)=\sum_{n\le R,\ n\text{ even in }D}h(n),\quad
L_D(R)=\sum_{n\le R,\ n\text{ odd in }D}\frac{h(n)}{3n+1}.$$
Take sums to be zero for $R<1$. Summing (1) on all positive integers $n\le R$ gives an **exact** cutoff formula, for every real $R\ge1$:
$$\boxed{B_D(2R)-B_D(R)=
A_D(R)-A_D((2R-1)/3)+L_D((2R-1)/3).}\tag{2}$$
Both endpoint constraints follow from the integer preimages; no asymptotic replacement of $(2R-1)/3$ by $2R/3$ has been made yet.

There is also a fixed valuation version. Put $H_{p,D}(R)=\sum_{n\le R,\,v_2(n)=p,\,n\in D}h(n)$. Restrict (1) to exact $v_2(n)=p$:
$$H_{p+1,D}(2R)=H_{p,D}(R)-
\sum_{\substack{x\le(2R-1)/3,\ x\text{ odd in }D\\v_2(3x+1)=p+1}}
 c(x)h(x).\tag{3}$$
This is a finite arithmetic equality, not a geometric gap distribution for the actual trace.

For individual components write $\mu_D$ for their ordinary (equivalently relative odd-source) natural densities and $d_D$ for the surviving whole-orbit weighted density in an escaping component, zero in a periodic component. They satisfy $\sum_D\mu_D=1$, $d_*:=\sum_Dd_D$, and by 175u
$$L_D(\infty)=\delta(\mu_D-d_D),\qquad
\sum_D L_D(\infty)=\delta(1-d_*),\qquad\delta=\tfrac12\log(4/3).\tag{4}$$
These sums are finite, including across hypothetical large cycles. Positivity in the basin-density source implies $d_D>0$ for every escaping component.

## 2. Integrate in log height to avoid an unproved local increment bound

Use $u=\log R$, $a=\log2$, $b=\log(3/2)$ and $\lambda=a-b=2\delta$. Abbreviate $P_D(u)=A_D(e^u)$, $Q_D(u)=B_D(e^u)$, with both zero for $u<0$. The cutoff $2R/3$ causes a shift by $b$, but the actual odd branch has an additional positive affine term. Its integrated error is summable:
$$E_D(u):=A_D(e^{u-b})-A_D((2e^u-1)/3)\ge0,$$
$$\int_0^\infty E_D(u)du
\le\sum_{x\text{ odd in }D}h(x)\log(1+1/(3x))
\le\tfrac43 L_D(\infty).\tag{5}$$
Indeed the two cutoffs disagree for a given $x$ only on the log interval from $\log(3x/2)$ to $\log((3x+1)/2)$. The last bound uses $1/(3x)\le(4/3)/(3x+1)$. Thus (5) holds also jointly over the full component partition.

Integrate (2) over $0\le u\le t$ and telescope the shifted cumulative functions. The initial integrals of $P_D$ on $[-b,0]$ and of $Q_D$ on $[0,a]$ are zero (possible endpoint atoms are null in this real integral). Hence
$$\int_t^{t+a}Q_D(u)du-\int_{t-b}^{t}P_D(u)du
=L_D(\infty)t+r_D(t),\qquad
\sum_D|r_D(t)|=o(t).\tag{6}$$
The remainder consists of the integral of (5) and the negative integral of $L_D(\infty)-L_D((2e^u-1)/3)$. The latter is a nonnegative vector of summable total mass tending to zero in $\ell^1$, so its Cesaro mean tends to zero in $\ell^1$. No estimate on the height growth of either cumulative function is needed.

Since $P_D,Q_D$ are nondecreasing, (6) implies the crucial one-sided flux inequality
$$\boxed{aQ_D(t)\le bP_D(t)+\delta(\mu_D-d_D)t+r_D(t).}\tag{7}$$
This step avoids assuming that $P_D(t+1)-P_D(t)=o(t)$, which need not follow from existence of a linear-order lower bound.

## 3. Component-uniform lower bounds for parity imbalance

Use the arithmetic lower envelopes $e_j\le g$ of mass $\beta_j\uparrow1$. Their fixed-period means against components factor: for each fixed periodic mask and each basin this is Valbuena's periodic-basin mean. For an escaping component exhaust by its increasing spine basins with density difference tending to zero (source `prop:ct-forward-components` and natural upgrade); for a periodic component use its whole cycle-point basin. Thus each component has the same fixed-period factorization. By induction on a finite core and then positivity plus convergence of the total, the weighted vector limits converge in $\ell^1$ across components. In particular the mask $e_j(n)\mathbf1_{2\mid n}$ has full-period average $\beta_j/2$ by CRT, and partial summation gives
$$\frac1t\sum_{n\le e^t,\ n\text{ even in }D}e_j(n)/n
\ \longrightarrow\ \beta_j\mu_D/2\quad\text{in }\ell^1(D).
$$
For fixed $j$ this is an ordinary logarithmic mean. Since $g\ge e_j$, take $t\to\infty$ then $j\to\infty$ (no modulus grows in the source limit) to obtain
$$\sum_D\left(\frac{\mu_D}2-\frac{Q_D(t)}t\right)_+\longrightarrow0.\tag{8}$$

Now (7) rearranges to $P_D/t\ge (a/b)Q_D/t-L_D(\infty)/b-r_D/(bt)$. Subtract $Q_D/t$ for the signed version. As $a-b=2\delta$, (8) proves both vector bounds:
$$\boxed{\begin{aligned}
\sum_D\left(\frac{\mu_D}2+\frac{\delta d_D}b-\frac{P_D(t)}t\right)_+&\longrightarrow0,\\
\sum_D\left(\frac{\delta d_D}b-\frac{P_D(t)-Q_D(t)}t\right)_+&\longrightarrow0.
\end{aligned}}\tag{9}$$
For example the second inequality's deficit is at most $(\lambda/b)(\mu_D/2-Q_D/t)_++|r_D|/(bt)$, and the first uses $a/b$ instead. The bounds therefore also hold with a common vanishing lower error for **any union of components, even a union varying with cutoff**. There is no upper bound or assertion of convergence of the full positive trace vector.

Taking all components, write $A=A_{\rm all}$ and $B=B_{\rm all}$. Then
$$\boxed{\begin{aligned}
\liminf_{R\to\infty}\frac{A(R)}{\log R}&\ge\frac12+\frac{\delta d_*}{\log(3/2)},\\
\liminf_{R\to\infty}\frac{A(R)-B(R)}{\log R}&\ge\frac{\delta d_*}{\log(3/2)}.
\end{aligned}}\tag{10}$$
The first improves the log(3) denominator in the lower-envelope argument of 176a; the source's raw excess already supplies a single-spine bound of the corresponding log(3/2) type. The new signed inequality says escaping mass forces an odd-heavy **actual trace**, not just large occupation. A subsequence $R_i\to\infty$ on which $(A(R_i)-B(R_i))/\log R_i\le o(1)$ suffices to exclude escape, without an a priori upper estimate on $A$ or $B$. It does not exclude other cycles. This parity cancellation is not a consequence of periodic equidistribution of the envelopes: their missing trace may carry precisely this imbalance.

## 4. Linear asymptotics and a signed analytic barrier

For any fixed union $D$, suppose the finite limit $z_D=\lim_t(P_D(t)-Q_D(t))/t$ exists. Then (7) gives $P_D(t)=O(t)$: multiply the difference by $a$ and use $a-b>0$. Also $Q_D=O(t)$ by positivity and (7). Integrate (6) once more in $t$ from $0$ to $X$. The integration of fixed-width endpoint windows differs from $a\int_0^X Q_D-b\int_0^X P_D$ by $O(X)$, because $P_D,Q_D=O(t)$ at infinity, and the remainder integral is $o(X^2)$. Consequently
$$\lambda\int_0^X P_D(t)dt
=\tfrac12\big(az_D+L_D(\infty)\big)X^2+o(X^2).$$
Monotonicity of $P_D$ implies $P_D(X)/X\to(az_D+L_D(\infty))/\lambda$: compare its value at $X$ with the difference quotients of its integral over $[(1-\epsilon)X,X]$ and $[X,(1+\epsilon)X]$, then let $\epsilon\downarrow0$. Likewise $Q_D(X)/X$ has the resulting finite slope minus $z_D$. Conversely, if $P_D(t)/t\to p_D<\infty$, (6) and monotonicity squeeze $Q_D(t)/t$ to $(bp_D+L_D(\infty))/a$: bracket $aQ_D(t)$ between the windows of $Q_D$ ending and starting at $t$, using (6) at $t-a,t$. Thus existence of a finite signed linear slope is equivalent to existence of a finite odd linear slope. If $z_D=0$, these slopes both equal $(\mu_D-d_D)/2$, and (9) forces $d_D=0$.

The same flux has an exact Mellin form. At real $s>0$ where the odd and even series converge, put
$$A_s=\sum_{n\text{ odd}}h(n)n^{-s},\quad
B_s=\sum_{n\text{ even}}h(n)n^{-s},\quad
L_s'=\sum_{x\text{ odd}}h(x)x^{-s}(1-c(x)^{1+s}).$$
Using (1) with the factor $n^{-s}$ and absolute convergence gives
$$\boxed{(2^s-1) B_s=(1-(2/3)^s)A_s+(2/3)^s L_s'.}\tag{11}$$
The sum $L_s'$ is finite for all $s>0$ since $1-c^{1+s}\le(1+s)(1-c)$, and tends to $L(\infty)$ as $s\downarrow0$ by dominated convergence. In fact no conditional summation loophole is available at positive real $s$: (7) gives for large $R$
$$\frac\lambda a A(R)-O(\log R)\le A(R)-B(R)\le A(R).$$
For any $s>0$, partial summation of the signed series yields $R^{-s}(A(R)-B(R))+s\int_1^R(A(u)-B(u))u^{-s-1}du$. If the positive odd series diverges, this signed partial sum tends to $+\infty$, since the same formula for $A(R)$ diverges and the log error is absolutely integrable with bounded endpoint term. Conversely if the odd series converges, $B(R)\le (b/a)A(R)+O(\log R)$ implies that the even series converges. Thus the ordinary signed series at positive real $s$ converges **only** where it converges absolutely.

Writing $\Delta_s=A_s-B_s$, (11) becomes
$$(2^s+(2/3)^s-2)A_s=(2^s-1)\Delta_s+(2/3)^s L_s'.$$
By (10) and positive partial summation, $\liminf_{s\downarrow0}sA_s\ge1/2+\delta d_*/b$ along any sequence of positive convergent $s$ values tending to zero. The coefficient of $A_s$ is $\lambda s+O(s^2)$. Therefore along such sequences
$$\liminf_{s\downarrow0} s\Delta_s\ge\delta d_*/b.$$
For this assertion, use $s\Delta_s=[(2^s+(2/3)^s-2)/(2^s-1)]sA_s-[s(2/3)^s/(2^s-1)]L_s'$ and the positive limiting coefficient $\lambda/a$; combine it with (4) and $\lambda+b=a$. In particular $s\Delta_s\to0$ along a convergent sequence approaching zero would suffice to exclude escape. Neither existence of such a sequence of convergent series nor the bound is proved.

## 5. Scope and reproducible tests

For basin 1 alone (6) has limit $L_1(\infty)=\delta\mu_1$: its log-window flux divided by $t$ tends to that mass times $\delta$. Equality to $\delta$ is the separate full-Collatz criterion from positivity, not a consequence of parity cancellation over all components. The new argument isolates a real target — signed cancellation of actual even/odd trace, or an appropriate signed Abel bound — and explains why a formally alternating Dirichlet sum with positive abscissa of divergence does not help. The stationary ternary density has only fixed-modulus approximation; no uniform estimate of the missing integer-trace mass against real-height parity was established. No proof, counterexample, or independently verified resolution.

Run `python real-parity-flux-check.py > real-parity-flux-check.out` in `collatz/checks`. Uses the exact periodic transfer in `envelope-innovation-check.py`. For finite-depth cylinder density the correct binary identity uses $\rho_k$ at even predecessor and $\rho_{k-1}$ at odd predecessor, not an exactly harmonic finite cylinder. Checks include 120 binary recurrence rows, 139 real-cutoff flux comparisons and 556 valuation-section comparisons through depth four. Independently the script constructs finite injected flow by exact summation of weighted forward paths from 512 sources to their recorded cycles, retaining the source defect in the cutoff and Mellin equations. 800 vertices, 798 cutoff comparisons, four exact integer-exponent Mellin comparisons and total leakage/injection conservation pass. These are finite algebra checks, not evidence about all trajectories or the actual unknown signed occupation.
