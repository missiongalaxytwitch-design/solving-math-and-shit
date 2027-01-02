# 175w — Joint weighted trace variation and a signed-shell error certificate

**2027-01-02.** Upgrade Note 175v from fixed-target convergence to finite **joint** depth variation in a summable target norm. This uses a single bounded vector containing the entire future weighted occupation record of each source. In particular it gives a different justification of individual leakage convergence without using the inverse-linear density floor or the masked-energy cut. There is also an explicit (very loose) infinite-shell error certificate for the leakage limit. Neither the requisite basin-1 limit value nor universal convergence is established.

**Sources and status.** Latest Valbuena main checked, still a7275d5a73814d3d9a400c6fe6577de9542b03a3. Read the [positive stationary envelope manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex), Corollary `cor:integer`, which gives Cesàro mean absolute error at each integer, explicitly not individual convergence. Consulted its [Lean coverage map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/envelope-lean-claims.md) and the [basin manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) for the fixed-target Cesàro identification. Rechecked Shaik [v1, Jan 1 2027](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 equations (5)–(6) including the explicit polynomial clock-slice bound, and Appendix B.1–B.2. The source-reported Lean replays are not new local replays. No Lean executable here. The structural proofs below rely on the Fourier input and, for critical weights, Notes 175s–u's distinct-path packing. Identification of the limits by canonical densities uses the cited basin theorem. The new arguments and explicit estimates have not been independently kernel- or peer-verified.

## 1. A joint variation theorem

As in 175v, let $T$ be the shortcut map, $U$ the odd map, $c(z)=3z/(3z+1)$, $w_k(z)=\prod_{j<k}c(U^j z)$, $s_0(x)=3\mathbf1_{x\equiv2\ (3)}-1$, and $h_k(N)=\rho_k(N)/N$ on odd $N$. Let $a(N)\ge0$ be a weight with $a(N)\ll N^{-\alpha}$ for some $\alpha>0$. Consider either of two assumptions:

* **Repeated occupation:** $\sup_{z\text{ odd}}\sum_{k\ge0}w_k(z)a(U^kz)\le M<\infty$.
* **First occupation:** the same sum restricted to first visits of each vertex is bounded by $M$.

The first assumption need not follow from the second, because repeated cycles can have arbitrarily large period or high vertices. Write $b_k(N)=a_k(N)/N$ for the normalized first-hit trace of 175v, using $a_k(N)$ here for the cited first-hit depth trace (distinct from the weight $a(N)$).

Then, under the clock-retaining Fourier bound (F) of 175t,
$$\boxed{\sum_{k\ge0}\sum_{N\text{ odd}}a(N)|h_{k+1}(N)-h_k(N)|<\infty}\tag{1}$$
under the repeated occupation assumption, with $h$ replaced by $b$ under the first occupation assumption. In particular the weighted sequences converge in $\ell^1$ of the odd targets. There is no reliance here on a uniform lower floor for basin densities. We identify the weighted limits from the fixed-target Cesàro values as $a(N)g(N)/N$ or $\delta a(N)D_N$, respectively, where $\delta=\tfrac12\log(4/3)$.

**Future record.** On an odd source $z$ define the vector in $\ell^1(\mathbb Z\times\{1,3,5,\ldots\})$ by
$$F(z)=\sum_{k\ge0} w_k(z)a(U^kz)e_{k,U^kz}$$
for repeated occupation, or keep only first visits for first occupation. Extend $F(x)$ to all positive integers by oddpart. Its norm is bounded by $M$ uniformly in $x$. Let $R e_{k,N}=e_{k+1,N}$ be an isometry, including negative labels with zero current mass.

Stop the shortcut prefix before its $n$-th odd input, $n=\lfloor t/4\rfloor$, clock $v-1$, odd endpoint $y$ and $r=n-1$ odd inputs, as in 175t. For retained clocks $|v-2n|\le n/10$, all visited states are at least $2^{t-(v-1)}$. The trajectory splitting for the repeated vector is exact: its initial $r$ emissions and $w_r R^r F(y)$, with $w_r$ the prefix product. Hence
$$\|F(x)-R^rF(y)\|_1\le\sum_{z\text{ odd in prefix}}a(z)+M(1-w_r).$$
For first visits the split may add spurious suffix first visits of prefix vertices. Each such vertex contributes at most $a(z)$ and appears at most once in the first-visit suffix record. Thus the same upper bound with factor two on the prefix-weight sum holds without assuming the prefix distinct or the orbit nonperiodic. In either case the error is $O_{M,a,\alpha}(t2^{-\min(1,\alpha)(t-2.1n)})$, since $1-w_r\le\sum_z1/(3z)$.

Use exactly the signed clock-row projection from 175t, retaining the isometry $R^r$ separately for each row, not assuming a common scalar test across clocks. The errors above are exponentially small in the integer shell height $t$. The uniform unit-frequency decay (F), prefix collision estimate and affine real errors of 175t give
$$\sum_{t=0}^\infty\|B_t\|_1<\infty,
\quad B_t=\sum_{2^t\le x<2^{t+1}}s_0(x)F(x)/x.\tag{2}$$
This is signed-shell norm summability, not absolute summation of individual integer contributions.

For fixed depth and target the all-source coordinate sum is finite: by initial halving it is twice the odd-source sum. In fact at each fixed depth, the target vector itself is in $\ell^1$, since $h_k(N)\le3^k/N$ and $\sum_N a(N)/N<\infty$. The exact odd-to-$T$ map $x\mapsto y=(3x+1)/2$ is a bijection onto $y\equiv2\pmod3$, and $c(x)/x=3/(2y)$. Thus with $V_k(N)=a(N)h_k(N)$ in the repeated case, or $a(N)b_k(N)$ in the first case,
$$V_{k+1}(N)-V_k(N)=\tfrac12\sum_t B_t(k,N)-C_{k+1}(N).\tag{3}$$
Here $C=0$ in the repeated case. In the first case remove exactly the spurious first visit of the odd source $x=N$ when the suffix returns to $N$. This occurs only for a periodic odd $N$, at its least odd-clock period $r_N=k+1$, and has weight $C_{r_N}(N)=a(N)\beta_N/N$ with $\beta_N=\prod_{z\in C_N}c(z)$. This handles hypothetical extra cycles too. The correction has total at most $\sum_N a(N)/N<\infty$. Each coordinate of the shell series agrees with its scalar sum by absolute coordinate integrability. Summing (3) in norm over both labels now proves (1). Completeness of $\ell^1$ gives strong convergence; the fixed-target Cesàro identification fixes each coordinate. This is stronger than separately proving (1) for each target then interchanging the variation and target sum.

## 2. Three weights with different scope

**Leakage.** For $a(N)=1/(3N+1)$, the repeated occupation sum is $1-w_\infty(z)\le1$ by exact telescoping. Thus
$$\sum_{k\ge0}\sum_N\frac{|h_{k+1}(N)-h_k(N)|}{3N+1}<\infty.\tag{4}$$
The unrestricted leakage $L_k$ and all target restrictions converge, with errors uniform over *all* target subsets by the norm. In particular the stationary leakage measure is the $\ell^1$ limit, without any need for the uniform first-hit bound, positivity floor, or component countable tightness to prove that limit exists. Canonical identification and 175u then give its value $\delta(1-d_*)$ and basin-1 restriction $\delta\mu_1$. Those values, especially $\mu_1=1$, remain to be proved for the conjecture.

**Critical first visits.** Put $\theta=H_2(\log_3 2)$ and $a(N)=N^{-\theta}(1+\log N)^\eta$ for any fixed $\eta<1/2$. Notes 175s–u give the uniform distinct-path bound $O(2^{\theta m}(1+m)^{-3/2})$ on the count up to $2^m$. Thus every first-visit record has uniformly bounded total weight, by summing $O((1+m)^{\eta-3/2})$ over dyadic shells, and the weight has polynomial decay. Equation (1) yields
$$\boxed{\sum_{k\ge0}\sum_{N\text{ odd}}\frac{(1+\log N)^\eta}{N^\theta}|b_{k+1}(N)-b_k(N)|<\infty.}\tag{5}$$
This implies weighted $\ell^1$ convergence to $\delta D_N$ and controls changes even at targets moving with depth. The borderline $\eta=1/2$ is not obtained by this summation. It also applies to unrestricted traces on any subset of nonperiodic targets.

**Cycle-normalized repeated visits.** Multiply that same weight by $1-\beta_N$ on periodic odd $N$, leave it unchanged on nonperiodic $N$, obtaining $a^\#(N)$. For any odd source the repeated occupation sum with $a^\#$ is exactly its first-visit sum with $a$: once a cycle is entered, geometric repetitions have sum $1/(1-\beta)$, canceled by the multiplier. Thus (1) holds for repeated traces with $a^\#$. Its limit on every target is $\delta a(N)D_N$, since the source cycle factor cancels. This is a weighted joint norm for the unrestricted trace even with unknown extra cycles. One must not silently omit the normalization on all cycles; no uniform bound on their reciprocal product losses away from zero is known.

## 3. Explicit shell tail for the leakage vector

Here use only the weaker clock-sliced polynomial coefficient bound of Shaik Lemma 4 (for $i\ge10$),
$$\sup_{3\nmid\xi}\sum_v|\widehat D_{i,v}(\xi)|\le c_i
=0.066\min(1,(395/(i+130))^3).$$
For the leakage vector $M=1$, and the exact prefix error is at most $2(1-w_r)$, because its prefix emission mass is exactly $1-w_r$.

We give deliberately coarse constants to avoid treating the ineffective constants in all-power decay as explicit. Take integer shell height $t\ge4096$, $n=\lfloor t/4\rfloor$, $q=3^n$, $m=\lceil\log_2 q\rceil+3$. Retain prefix counts $|j-m/2|\le.04(m+1)$ and clock $|v-2n|\le n/10$. Then $m\le1.6n+4$, $j\le.9n$, $1\le j<n$, the number of retained clocks is at most $n/4$ and the number of prefix counts at most $2n$. The elementary collision estimate (3) of 175t gives $\sum_j\|P_j\|_2^2\le m/2+q2^{-m}\le n$.

For fixed $j$ the suffix primitive multiplier at clock $v$ is $M_{j,v}(\xi)$, with $\sum_v|M_{j,v}(\xi)|\le c_{n-j}$ for every primitive frequency. Parseval and Cauchy–Schwarz over the retained clock indices yield
$$\sum_v\|\mathcal Q(P_j*\mathrm{suffix}_{j,v})\|_1
\le \sqrt{n/4}\left(\sum_v\|\mathcal Q(P_j*\mathrm{suffix}_{j,v})\|_2^2\right)^{1/2}
\le\sqrt{n/4}\,c_{n-j}\|P_j\|_2.$$
The intermediate square sum is bounded by $c_{n-j}^2\|P_j\|_2^2$: at each primitive frequency, the sum of squared multiplier moduli is at most the square of their absolute sum. Sum over $j$ using $\sum_j\|P_j\|_2\le\sqrt2 n$. Since $c_{n-j}\le.066(3950/n)^3<4.1\cdot10^9n^{-3}$, the sum of all retained projected row norms is at most $4.1\cdot10^9 n^{-3/2}$. This uses the clock sum before the Cauchy–Schwarz loss, not the number of clock rows times a per-row bound.

For completeness the discarded counts have total probability at most $2e^{-.0032m}\le2e^{-n/420}$ by Hoeffding, and the corresponding projected row norms sum to at most twice that probability. The omitted clocks have probability at most $2e^{-n/420}$: test the binomial count at $\lceil1.9n\rceil-1$ or $\lfloor2.1n\rfloor$ bits; the count differs from its mean by at least $.05n$ and each tested length is at most $2.1n$. These parity tests are exactly uniform on the full integer dyadic shell since their lengths are less than $t$.

As in 175t the signed density is $2\mathcal Q D_{n,v}$ and the replacement endpoint range is $[H,2H)$ with $H=3^{n-1}2^{1-v+t}\ge q$. Dropping the odd restriction for an upper bound and counting full ternary periods plus at most two partial ones bounds the reciprocal absolute sum by $2(1+2q/H)\|\mathcal QD_{n,v}\|_1\le6\|\mathcal QD_{n,v}\|_1$. The real errors can be bounded as follows:
* omitted clocks cost at most $4e^{-n/420}$ since $|s_0|\le2$ and each source reciprocal is at most $2^{-t}$;
* replacing the source record by the rotated endpoint record costs at most $2t2^{2.1n-t}$ (all prefix inputs have size at least $2^{t-2.1n}$);
* the denominator change contributes at most $2\cdot2^{2.1n-t}$ because the affine intercept divided by the slope is at most $2^{v}$;
* each word changes at most one eligible odd endpoint at either end of the real interval: the intercept is less than $3^{n-1}$, the eligible odd spacing is $2\cdot3^{n-1}$, and each term has weight at most $2^{-t}$. At most $2^{\lfloor2.1n\rfloor+1}$ words, times two endpoints and $|s_0|\le2$, cost at most $8\cdot2^{2.1n-t}$.

Combine the sixfold projected bound, discarded counts and real errors:
$$\|B_t\|_1\le 3\cdot10^{10} n^{-3/2}+28e^{-n/420}+(2t+10)2^{2.1n-t}
\le10^{12}t^{-3/2}\qquad(t\ge4096).\tag{6}$$
For the last loose inequality $n\ge t/5$, $5^{3/2}<12$, and $t^{3/2}e^{-t/2100}$ is bounded by $3150^{3/2}$ (differentiate, or maximize at 3150 before dropping the exponential there). The final exponential term times $t^{3/2}$ is less than one for $t\ge4096$, using $2.1n-t\le-.475t$ and monotonicity for that range.

This explicit tail is not optimized. Integrating the power gives, for integer $J\ge4096$,
$$\tfrac12\sum_{t\ge J}\|B_t\|_1\le10^{12}/\sqrt{J-1}.\tag{7}$$

## 4. A signed finite-source estimator of the limiting **whole** leakage measure

In the repeated leakage case (3) has no root term. Summing (3) over depth telescopes in target norm, and summing the shell vectors has bounded operator norm under collapse of the depth coordinate. If $G_x(N)=\sum_{k:U^k(\operatorname{oddpart}x)=N} w_k(\operatorname{oddpart}x)/(3N+1)$ is the total loss distribution of one source, define
$$\widehat V_J(N)=\frac1{N(3N+1)}
+\frac12\sum_{1\le x<2^J}\frac{s_0(x)}x G_x(N).$$
Then
$$\boxed{\|\widehat V_J-V_\infty\|_1\le10^{12}/\sqrt{J-1}\quad(J\ge4096).}\tag{8}$$
All infinite-depth operations for a finite source that is known eventually periodic are exact finite-path plus geometric-cycle sums, rather than an arbitrary stopping-time extrapolation. If its orbit is not known to enter a cycle, truncate after $K_x$ odd steps: the omitted norm of its distribution is at most $w_{K_x}$ by telescoping. This supplies a valid additive error $\frac12\sum_{x<2^J}|s_0(x)|w_{K_x}(\operatorname{oddpart}x)/x$ for those sources. No claim that this error becomes arbitrarily small on a hypothetical escaping source.

For a single depth $k$ one can also bound the remaining variation by
$$\sum_{l\ge k}\|V_{l+1}-V_l\|_1
\le \tfrac12\sum_{x<2^J}\frac{|s_0(x)|}{x}(w_k(\operatorname{oddpart}x)-w_\infty(\operatorname{oddpart}x))
+10^{12}/\sqrt{J-1}.$$
This follows by projecting the signed shell series onto labels $l\ge k$ before applying the triangle inequality. For known periodic sources use $w_\infty=0$ and compute $w_k$ exactly, or bound it after the actual entry. On unknown sources one may replace the difference by $w_k$ for a valid upper bound.

The explicit certificate is intentionally coarse and not usable at presently verified source heights: already $J=4096$ is beyond the published $2^{71}$ verification floor, and making the tail in (8) below even one by this bound requires $J>10^{24}+1$. All-power decay or more sophisticated prefix weights might improve it significantly. Existence of an arbitrarily accurate certificate if all necessary finite source trajectories are known does not imply that any finite calculation establishes equality to $\delta$; the conjecture still needs exact equality or a rigorously different limit.

## 5. Exact finite controls

Run `python joint-trace-variation-check.py > joint-trace-variation-check.out` in `collatz/checks`.

The checker verifies prefix-vector transport inequalities on finite actual first-visit paths and literal finite loss records, the exact deleted-root term, and signed finite-source estimators at cutoffs $2^8,2^{12},2^{16}$ for six targets. It uses rational weights and outward-rounded integer-grid sums. Every sampled source is checked by actual finite trajectory entry into 1; no arbitrary infinite source is inferred convergent. The arithmetic constants in the polynomial envelope are also checked. The finite estimator intervals enclose the **partial estimators**, not the true infinite limit without adding a proved tail. This is a global depth-variation result conditional on the Fourier theorem and existing critical packing, not a complete proof/disproof or independent Lean verification.
