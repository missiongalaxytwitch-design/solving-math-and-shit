# 176c — Spine-only harmonic excess, unmasked soft energy, and cumulative parity

**2027-01-02.** The excess of the true finite-depth cylinder harmonic head can be localized to the first $K$ vertices of hypothetical escaping spines. This gives a uniform microscopic height profile (not just a one-period endpoint), a bounded-observable version of the masked energy criterion that requires no return mask, and an exact asymptotic formula for an entirely finite cumulative parity statistic. They are additional escape criteria, not a bound proving escape impossible.

**Inputs checked.** Main through 176b (01c8d03). Current Valbuena revision remains a7275d5; rechecked [basin-density source](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) forward components, positive unit support and periodic basin means, [positive envelope](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex), and Shaik [v1 Jan 1](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 (6), behind 175v. In particular use 175v (5)–(6), (8)–(12), (15)–(16), which give the summable leakage domination, per-target pointwise limit, uniform interior-spine trace, and component heads at macroscopic cutoffs. Use 176a's mass-one lower periodic envelopes and 176b's binary flux argument. These are deductions from the cited analytic and arithmetic inputs; the new deductions have not been independently verified or replayed in Lean (no local executable). The source masked-square-energy criterion remains prior work.

## 1. Microscopic harmonic profile from positivity

Notation: $h_K(n)=\rho_K(n)/n$ for the canonical periodic cylinder density $\rho_K$ (mean one, period $3^K$). For each tail component $D$ write $\mu_D$ for its density, $d_D$ for its surviving weighted density if escaping, and $d_D=0$ if periodic; $d_*:=\sum_D d_D$. Set $\delta=\frac12\log(4/3)$, $\lambda=2\delta$, $a=\log2$, $b=\log(3/2)$, so $a-b=\lambda$. For each escaping component fix any odd forward spine $(u_{D,j})_{j\ge0}$ under $U$; it is injective, and different components' spines are disjoint.

Define the actual component cylinder head and empirical spine clock by
$$A_{K,D}(R)=\sum_{n\le R,\ n\text{ odd in }D}h_K(n),\qquad
C_{D,K}(s)=K^{-1}\#\{0\le j<K:\log u_{D,j}\le sK\}$$
(with $C_{D,K}=0$ on periodic components). For every fixed $S>0$ the claim is the following uniform vector profile:
$$\boxed{\lim_{K\to\infty}\ \,\sup_{0\le s\le S}
\sum_D\left|\frac{A_{K,D}(e^{sK})}{K}
-\frac{s\mu_D}2-\delta d_D C_{D,K}(s)\right|=0.}\tag{1}$$
In particular it need not have a limiting profile at smaller $s$: the forward spine clocks are unknown, and no convergence of those clocks is assumed.

**Proof.** Use $h_K(n)\ge e_M(n)/n$ for fixed $M\le K$, since $\rho_K$ is the conditional mean of $E$ and $e_M\le E$ on all ternary cylinders, not just odd representatives. Let $\beta_M=\int e_M\uparrow1$. As in 176b, fixed periodic masks factor against every component by the source periodic-basin theorem and increasing exhaustion of escaping components. Positivity and equality of total limits give
$$\sum_D\left|\sum_{n\le R,\ n\text{ odd in }D}e_M(n)/n-
\tfrac{\beta_M\mu_D}2\log R\right|=o_M(\log R)\quad(R\to\infty).$$
For fixed $M$ this divided by $K$ is uniformly $o(1)$ for $1\le R\le e^{S'K}$, for any fixed $S'$ (split into a bounded initial $R$ range and the asymptotic range).

Choose $S'>\max(S,\log3)$, and any finite collection $F$ of escaping components. For each $D\in F$ the growth bound $u_{D,j}+1\le(3/2)^j(u_{D,0}+1)$ places all first $K$ vertices below $R_*=e^{S'K}$ for all sufficiently large $K$. Equation (12) of 175v and its phase bounds (8),(11) imply
$$K^{-1}\sum_{j<K}|h_K(u_{D,j})-\delta d_D|\longrightarrow0.\tag{2}$$
Indeed the interior converges uniformly in the two-limit sense, and all $j<K$ terms have a common bound, by (8),(11) and $w_\infty\ge1/P_0$. Discard a fixed number of endpoint indices, then let that number increase. The subtraction of $e_M(u_{D,j})/u_{D,j}$ costs $O_{M,D}(1)$ by the summable reciprocal mass of a distinct path (175u, or the source packing theorem). Thus the selected spines contribute exactly their indicated clock terms in (1) to the **nonnegative** residual $\rho_K-e_M$, with $o(K)$ error uniform in the cutoff. They do not use any baseline mass at linear order.

By 175v (16) the total residual at $R_*$ divided by $K$ tends to
$$\tfrac{S'}2(1-\beta_M)+\delta d_*.$$
Remove from it the nonnegative residual at the selected first-$K$ spine vertices. By (2) the remaining residual mass at $R_*$ divided by $K$ tends to
$$\tfrac{S'}2(1-\beta_M)+\delta\left(d_*-\sum_{D\in F}d_D\right).\tag{3}$$
It is an upper bound for the corresponding remaining residual mass at every lower cutoff, simultaneously and in $\ell^1$ over components: all terms are nonnegative. The omitted clock terms in (1) cost at most $\delta\sum_{D\notin F}d_D$, and replacing $\beta_M$ by one in the baseline costs at most $(S/2)(1-\beta_M)$. Choose $M$ and $F$ arbitrarily large *after* the $K$ limit to make these errors vanish. This proves (1). No uniform estimate over unbounded conductors in the source periodic-basin theorem is used.

Since for each fixed escaping spine its first $K-O_D(1)$ vertices satisfy $u_{D,j}\le e^{bK}$ by the growth bound, $C_{D,K}(s)\to1$ uniformly for $s\ge b$. The countably many spine terms converge in their $d_D$-weighted $\ell^1$ norm by finite-core approximation. Hence
$$\boxed{A_{K,D}(e^{sK})/K\longrightarrow s\mu_D/2+\delta d_D
\quad\text{in }\ell^1(D),\text{ uniformly for } b\le s\le S.}\tag{4}$$
The head's full linear excess is already present by height $(3/2)^K$, much smaller than the period $3^K$. If $d_*=0$, the baseline profile holds uniformly even for $0\le s\le S$. The result leaves open whether any positive excess exists in the first place.

## 2. Bounded nonlinear tests: an exact unmasked energy limit

In fact (1) extends to any bounded continuous test $f:[0,\infty)\to\mathbb R$:
$$\boxed{\lim_{K\to\infty}\sup_{0\le s\le S}\sum_D\left|
 K^{-1}\!\sum_{n\le e^{sK},\,n\text{ odd in }D}h_K(n) f(h_K(n))
 -\tfrac{s\mu_D}2 f(0)-\delta d_D f(\delta d_D)C_{D,K}(s)
 \right|=0.}\tag{5}$$
On each finite selected spine (2) and the uniform bound on its $h_K$ values imply the analogous absolute-error sum for $h_K f(h_K)$: use uniform continuity on that compact interval and boundedness to handle the vanishing mean proportion of exceptional indices. The selected baseline has $O(1)$ mass as above.

On the complement, write $v(n)=e_M(n)/n$ and $r(n)=h_K(n)-v(n)\ge0$. Then
$$h_K f(h_K)-v f(0)=r f(h_K)+v(f(h_K)-f(0)).$$
The first term costs at most $\|f\|_\infty r$. For each fixed $M$ and tolerance $\epsilon>0$, $v(n)<\epsilon$ at all sufficiently large $n$. If also $h_K(n)\le2\epsilon$, the second term costs at most $v(n)\sup_{0\le x\le2\epsilon}|f(x)-f(0)|$. If instead $h_K(n)>2\epsilon$, then $v(n)\le r(n)$ and the cost is at most $2\|f\|_\infty r(n)$. The finitely many small $n$ have uniformly bounded $h_K(n)$ by pointwise convergence in 175v, so their contribution divided by $K$ vanishes. Use (3), the baseline head bound, and send first $\epsilon\downarrow0$ then $M,F$ large. This proves (5) with no global uniform bound on $h_K$ and no assumption ruling out huge hypothetical cycle factors.

For example, select $f(x)=x/(1+x)$ and $s=\log3$:
$$\boxed{\lim_{K\to\infty}\frac1K\sum_{\substack{n\le3^K\\n\text{ odd}}}
 \frac{h_K(n)^2}{1+h_K(n)}
 =\sum_{D\text{ escaping}}\frac{(\delta d_D)^2}{1+\delta d_D}.}\tag{6}$$
The same limit holds for any fixed $s\ge b$ with cutoff $e^{sK}$. This is a finite, unmasked, rational statistic at cutoff $3^K$; no testing of a positive return to a target is required. It vanishes iff there are no escaping positive orbits, by the source positive component floor. It is a **soft** version of the source's masked square energy, avoiding an unjustified extension to the unbounded test $f(x)=x$ on all targets. More generally the finite measures assigning weight $h_K(n)/K$ to $h_K(n)$ (for $s\ge b$) converge weakly to
$$\tfrac{s}2\,\delta_0+\sum_{D\text{ escaping}}\delta d_D\,\delta_{\delta d_D},$$
where $\delta_x$ in the subscripts denotes a unit point mass, not the scalar $\delta$. Because the limit is a fixed finite positive measure, it is a strengthened concentration statement about the entire harmonic mass, not an extrapolation from the tested depths.

## 3. Finite-depth parity aggregate

Let $B_{k,D}(R)=\sum_{n\le R,\,n\text{ even in }D}\rho_k(n)/n$, and $L_{k,D}(R)$ be the odd leakage $\sum_{n\le R,\,n\text{ odd in }D}h_k(n)/(3n+1)$. These masks are meaningful because a forward basin component is unchanged by the actual map. At finite depth the binary recursion uses $\rho_k(2n)$ in the even branch and $\rho_{k-1}((2n-1)/3)$ in the odd branch. Thus for $k\ge1$ the exact formula is
$$B_{k,D}(2R)-B_{k,D}(R)=
 A_{k,D}(R)-A_{k-1,D}((2R-1)/3)+L_{k-1,D}((2R-1)/3).\tag{7}$$
Unlike (2) of 176b, the odd terms here have different depths.

Choose the common integer cutoff $R_K=4\cdot3^K$, $t_K=\log R_K$. Define a fully computable signed statistic
$$\Xi_K=K^{-2}\sum_{k=1}^K(A_{k,\mathrm{all}}(R_K)-B_{k,\mathrm{all}}(R_K)),$$
and its component analogues $\Xi_{K,D}$ (the unmasked $\Xi_K$ itself requires no component labels). Integrate (7) in $u=\log R$ from $0$ to $t_K$ as in 176b. The new term $A_{k,D}(e^u)-A_{k-1,D}(e^u)$ telescopes across $k$. The shift loss bound (5) of 176b at depth $k-1$ costs at most $4L_{k-1,D}(\infty)/3$; the initial integrals of $A,B$ again vanish. By the summable dominating function in 175v (5), the integral of truncated leakage can be replaced by $t_K L_{k-1,D}(\infty)$ with summed error $o(K^2)$ in $\ell^1(D)$. Indeed choose a fixed real cutoff large enough that the omitted leakage mass is uniformly $\le\epsilon$ at all depths, then split the $u$ integration below and above this cutoff. The integral over the bounded initial interval costs $O(K)$, the remainder at most $\epsilon K t_K$.

The outer windows of $A,B$ of widths $b,a$ can be replaced by their values at $R_K$ with errors $O(1)$ per depth in $\ell^1$. Their total masses are bounded by the unmasked harmonic increments of a nonnegative period-$2\cdot3^k$ sequence of mean $1/2$, with lower cutoff $R_K e^{-b}\ge2\cdot3^k$ for $k\le K$. Partition into periods, each period's unweighted mass is $3^k$, and bound all reciprocal denominators below by the lower cutoff; the resulting fixed multiplicative window costs $O(1)$. Hence the integrated flux is
$$\begin{aligned}
a\sum_{k=1}^K B_{k,D}(R_K)-b\sum_{k=0}^{K-1} A_{k,D}(R_K)
={}&\int_0^{t_K}(A_{K,D}(e^u)-A_{0,D}(e^u))\,du\\
&+t_K\sum_{k=0}^{K-1}L_{k,D}(\infty)+o_{\ell^1}(K^2).
\end{aligned}\tag{8}$$
The notation $o_{\ell^1}(K^2)$ means the sum of absolute errors across all components is $o(K^2)$. No finite-depth trace is treated as actually harmonic.

For each $k\le K$, 175v (15) gives $A_{k,D}(R_K)$ as the reciprocal mass of odd sources in $D$ below $R_K e^{\lambda k}$ minus accumulated leakage plus $O_{\ell^1}(\sqrt{k})$. The source logarithmic component density limit at heights with logs between $t_K$ and $t_K+\lambda K$ is uniform at scale $K$. The leakage vector converges in $\ell^1$ to $\delta(\mu_D-d_D)$ by the same domination. Hence uniformly over $0\le k\le K$,
$$A_{k,D}(R_K)=\tfrac{t_K}2\mu_D+\delta d_D k+o_{\ell^1}(K).\tag{9}$$
Use this in (8), adding the difference of the endpoint depths in the sum of $A$ (which costs $O_{\ell^1}(K)$). The identity $a-b=2\delta$ cancels all baseline terms, yielding
$$a\Xi_{K,D}=\delta d_D(t_K/K+\lambda/2)
 -K^{-2}\int_0^{t_K}(A_{K,D}(e^u)-A_{0,D}(e^u))\,du
 +o_{\ell^1}(1).\tag{10}$$

Apply (1) in the integral with $u=sK$; the baseline for $A_{0,D}$ is $\mu_D u/2+o_{\ell^1}(K)$ uniformly in $0\le u\le t_K$ by the component density law. The remaining integral is exactly the area below the spine count step function:
$$\int_0^{t_K/K} C_{D,K}(s)ds=
K^{-1}\sum_{j<K}(t_K/K-K^{-1}\log u_{D,j})_+.$$
Therefore
$$\boxed{a\Xi_{K,D}=\delta d_D\left[\frac{\lambda}{2}
 +\frac1{K^2}\sum_{j<K}\min(t_K,\log u_{D,j})\right]
 +o_{\ell^1}(1).}\tag{11}$$
On periodic components interpret the entire bracketed term times $d_D$ as zero. The truncation makes the component tail uniformly summable even if the arbitrarily chosen spine bases grow without any integrable log bound.

The bracketed clock contribution is nonnegative. For each fixed escaping component its limsup is at most $b/2$ by $\log(u_{D,j}+1)\le \log(u_{D,0}+1)+bj$. The weighted component tails are at most $(t_K/K)\sum_{D\notin F}d_D$, arbitrarily small. Summing (11) gives
$$\boxed{\frac{\delta d_*\lambda}{2\log2}
 \le\liminf_K\Xi_K\le\limsup_K\Xi_K\le\frac{\delta d_*}{2}.}\tag{12}$$
Thus $\liminf_K\Xi_K=0$ (or any subsequence tending to zero) is another finite-statistic criterion for eventual periodicity. If a forward escape speed $\log u_{D,j}/j\to v_D$ were known for each escaping component, (11) would give a limit $\Xi_K\to\delta\sum_Dd_D(\lambda+v_D)/(2\log2)$; no such speed is assumed or obtained.

## 4. Reproducibility and remaining question

Run `python spine-profile-check.py > spine-profile-check.out` in `collatz/checks`. The two finite unmasked statistics are evaluated with certified outward-rounded cylinder intervals (prior `trace-leakage-check.py`) through $K=10$, using common cutoff $4\cdot3^K$ for both (same soft-energy limit by (4)–(6)). Exact rational interval integration of the finite-depth binary identities at twelve cutoffs through depth four uses an independent finite geometric transfer and log enclosures (scaled atanh series). It also checks 342 exact rational synthetic step-profile area identities. All checks pass. The parity aggregate is positive at $K=1$ and negative at $2$ through $10$; its sign need not be positive at finite depth. The soft energy decreases in this finite table, but neither convergence to zero nor the conjecture follows from the table.

The new concentration conclusion says all linear-order *harmonic* excess is supported on the interior spines up to a small residual selected by fixed lower envelopes and a finite component core. It does not exclude those spines: positive density and the exact interior trace on an escaping spine are precisely what make (6) and (11) nonzero. Proving smallness of either statistic at arbitrarily large depths, rather than just describing its conditional limit, is the outstanding task. Excluding extra cycles still requires the basin-1 equality of 175u/v. No Collatz proof/disproof or independent verification.
