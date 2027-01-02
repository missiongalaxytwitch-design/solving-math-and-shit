# 175y — Exact harmonic finite part and a regularity-only barrier

**2027-01-02.** An exact identity for the real harmonic finite part of the stationary ternary cylinders, a uniform refinement of the finite-period head approximation using high-frequency conductor decay, and a deliberately artificial countermodel to a tempting shortcut: strong Fourier discrepancy, integrability, integer convergence and weighted depth variation **alone** do not bound the harmonic excess by $o(k)$. The countermodel is not stationary for Collatz and is not a counterexample to Collatz. The actual harmonic excess still needs a dynamical upper bound.

**Sources.** Main checked through 175x. Rechecked Valbuena's [basin density source at a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), specifically `thm:ct-raw-divergent-excess` (the strict excess in the uncapped raw occupation if an escaping spine exists), `thm:ct-inverse-height-clock` (almost-sure actual inverse clock, no moving-cutoff expectation bound), and the [positive stationary envelope and integer trace](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex). Shaik [v1, Jan 1, 2027](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 equation (6) supplies the all-power primitive-frequency bound; sum over the retained clock to get the ordinary characteristic function. Use the classical Erdős–Turán discrepancy inequality for probability measures on the circle (e.g. [Theorem 7.3 in this exposition](https://math.berkeley.edu/~marks/papers/laczkovich_v17.pdf#page=30)). The exact finite-part identity itself is elementary; the Fourier refinement and identification of the escaped density use the cited sources and 175u/v. No local Lean or independent peer verification.

## 1. An exact boundary flux at every depth

As in 175u, $\rho_k$ is the density of the actual inverse cylinder law modulo $q=3^k$, with $\rho_0=1$ and mean one over a period. Put
$$H_k(R)=\sum_{N\le R,\ N\text{ odd}}\rho_k(N)/N,\qquad
\gamma_k=\lim_{R\to\infty}\big(H_k(R)-\tfrac12\log R\big).$$
For fixed $k$ the limit exists: subtract the constant-one periodic sequence on odd integers, then sum by parts a zero-mean periodic function with bounded partial sums against $1/N$. In particular $\gamma_0=(\gamma_{\rm Euler}+\log2)/2$. This is a real logarithmic finite part, not a $3$-adic logarithm.

Let $a(x)=v_2(3x+1)$ on odd $x$, $c(x)=3x/(3x+1)$ and $U(x)=(3x+1)/2^{a(x)}$. The inverse cylinder recursion divided by $N$ is exactly
$$h_{k+1}(N)=\sum_{Ux=N}c(x)h_k(x),\qquad h_k(x)=\rho_k(x)/x.$$
Thus for $R\ge2$,
$$H_{k+1}(R)-H_k(R)
=\sum_{x\text{ odd}}h_k(x)(\mathbf1_{Ux\le R}-\mathbf1_{x\le R})
-\sum_{Ux\le R}h_k(x)/(3x+1).\tag{1}$$
The last sum increases to $L_k$ of Note 175u, finite for fixed $k$ by periodic boundedness. In the first sum partition by exponent $a\ge1$: the first cutoff is $x\le(2^aR-1)/3$. On the unique odd residue with exact valuation $a$ modulo $2^{a+1}$, the mean (over all integers) of $\rho_k(x)\mathbf1_{a(x)=a}$ is $2^{-a-1}$ by CRT, because $q$ is odd and the average of $\rho_k$ is one. At a fixed $a$, partial summation therefore gives boundary limit $2^{-a-1}\log(2^a/3)$, of either sign.

The sum over $a$ is justified before the limit: for $a\ge2$ the changed terms are positive and their starts exceed $R$ and are at least $(2^a-1)/3\ge2^a/6$. On a progression of spacing $2^{a+1}$ the reciprocal sum in the changed interval is at most its first reciprocal plus the spacing inverse times the logarithm of the ratio of endpoints. This is $O((a+1)2^{-a})$ uniformly in $R\ge2$, since the ratio is at most $2^a/3$ when starting beyond $R$. Multiply by the fixed finite $\max\rho_k$. The case $a=1$ is a bounded negative interval. Dominated convergence, using $\sum_{a\ge1}2^{-a-1}=1/2$ and $\sum_{a\ge1}a2^{-a-1}=1$, gives
$$\boxed{\gamma_{k+1}-\gamma_k=\tfrac12\log(4/3)-L_k=\delta-L_k.}\tag{2}$$
Equivalently $\gamma_k=\gamma_0+k\delta-\sum_{j<k}L_j$. This removes the $O(\sqrt k)$ clock-cutoff uncertainty from the finite part. By 175u and pointwise 175v,
$$\boxed{\lim_{k\to\infty}\frac{\gamma_k}{k}=\delta d_*,
\qquad \gamma_{k+1}-\gamma_k\longrightarrow\delta d_* .}\tag{3}$$
The ratio identity only needs the Cesàro leakage limit. Here $d_*=\sum_{D\text{ escaping}}d_D$ with the source positivity floor making $d_*=0$ equivalent to eventual periodicity. An upper bound $\gamma_k=o(k)$ (or $\limsup\gamma_k/k\le0$) therefore suffices to exclude every escaping positive orbit. It still does not exclude extra cycles; the basin-1 leakage criterion remains separate. No monotonicity of $\gamma_k$ is implied (indeed finite initial increments are negative).

## 2. Renormalized one-period head with superpolynomial error

Let $P=2q$ and $A_k=H_k(P)$, a full odd period. On its odd representatives put a probability measure $\nu_k$ on $[0,1)$ with mass $\rho_k(r)/q$ at $u=r/P$, $1\le r<P$, $r$ odd; there are $q$ such representatives, one per ternary residue. Define
$$C(u)=\sum_{j\ge1}\left(\frac1{j+u}-\frac1j\right),\quad 0\le u\le1.$$
This uniformly convergent monotone function ranges from $0$ to $-1$. Splitting the harmonic sum into full periods and subtracting the harmonic series gives the exact finite-part formula
$$\gamma_k=A_k-\tfrac12\log P+\tfrac12\gamma_{\rm Euler}+\tfrac12\int C(u)d\nu_k(u).\tag{4}$$
The formula is also useful without any discrepancy theorem: its last integral belongs to $[-1,0]$.

For an integer character $m$ on the real circle, $e^{2\pi imr/(2q)}=(-1)^m e^{2\pi i m(q+1)r/(2q)}$ on odd $r$. The latter is a ternary residue character with frequency $m(q+1)/2$; its conductor is $d=k-v_3(m)$ when $0<|m|<q$. By consistency of cylinder laws, its modulus is bounded by the primitive characteristic-function maximum at level $d$. For $1\le m\le k^B$, $d\ge k-O_B(\log k)\ge k/2$ for large $k$. Shaik (6) summed over clocks bounds this by $O_{A,B}(k^{-A})$. Erdős–Turán with a sufficiently high fixed polynomial cutoff in $k$ now yields real interval discrepancy
$$\mathrm{disc}(\nu_k,du)\ll_A k^{-A}\quad\text{for every }A>0.\tag{5}$$
This is an **absolute** discrepancy, not a relative estimate on exponentially small intervals. Since $C$ is of bounded variation and $\int_0^1 C(u)du=\lim_{J\to\infty}(\log(J+1)-\sum_{j\le J}1/j)=-\gamma_{\rm Euler}$, (4) gives
$$\boxed{\gamma_k=A_k-\tfrac12\log(2\cdot3^k)+O_A(k^{-A}).}\tag{6}$$

In fact, for any fixed $B>0$,
$$\boxed{H_k(R)=\tfrac12\log R+\gamma_k+O_{A,B}(k^{-A})
\quad\text{uniformly over all }R\ge 3^k/k^B.}\tag{7}$$
For $R\ge P$ write the sum as the first full period, plus full and partial remaining periods. Each period $j\ge1$ has integral weight $1/(2(j+u))$, and the total variation over full later periods is bounded by $\tfrac12\sum_{j\ge1}(1/j-1/(j+1))$; the cutoff partial period has bounded variation at most $2$ and a bounded supremum. Applying (5) and integrating gives exactly $\frac12\log(R/P)$ for the later terms, uniformly even when the number of periods grows without bound. If $R<P$, remove the tail $u>R/P$ of the first period. Its integrand $1/(2u)$ with that interval cutoff has variation $O(P/R)$, at most $O(k^B)$ in the stated range. Increase the discrepancy input power to absorb this. This proves (7), handling the endpoint atoms by the interval discrepancy bound. No estimate is claimed down to an exponentially small fraction of a period.

In particular, for each fixed $B$, all linear excess is localized below $3^k/k^B$:
$$H_k(3^k/k^B)-\tfrac12\log(3^k/k^B)=\delta d_* k+o(k).$$
The previously established all-power macro discrepancy supplies no relative control on those smaller intervals that would make their excess vanish.

## 3. Why generic regularity is insufficient: an artificial consistent cylinder law

Here is a rigorous obstruction to proving the needed upper bound using only generic cylinder regularity. Construct a Haar density on $\mathbb Z_3$ with unit support, positive floor there, an l.s.c. representative, finite convergent trace at each positive integer, uniform $L^p$ norms for every finite $p$, exponentially decreasing primitive Fourier coefficients, uniformly bounded normalized harmonic entries on the odds, and summable weighted depth variation of the kind in 175w — yet with **positive linear harmonic excess along a depth subsequence**. It is *not the stationary Syracuse law*. It deliberately tests which assumptions were insufficient, not the Collatz dynamics.

Choose integers $m_j$ increasing very rapidly, $k_j=m_j^2$, $R_j=2^{m_j}$, $q_j=3^{k_j}$, with $m_1\ge64$, $R_{j+1}>q_j$, $k_{j+1}>10q_j$, and $R_j+6k_j<2R_j<q_j$. At each stage choose $k_j$ odd units $N$ in $[R_j,R_j+6k_j]$ whose residue cylinders of depth $k_j$ are disjoint from all previously selected cylinders, denoting the set by $S_j$. This is possible: the earlier union has Haar mass at most $1/100$ (as follows from the bound below), and on each complete odd period $2q_{j-1}$ at least $(2/3-1/100)q_{j-1}$ odds are units not forbidden. A long interval of length $6k_j$ contains enough such odds when $k_j>10q_{j-1}$. At the first stage there is no restriction. Distinct points in each $S_j$ have distinct cylinders since they are less than $q_j$.

Define $f_j(x)=\sum_{N\in S_j}N\mathbf1_{x\equiv N\pmod{q_j}}$, $\mu_j=\int f_j\,d\lambda\le2k_jR_j/q_j$, and
$$F=Z^{-1}\left(\tfrac32\mathbf1_{\mathbb Z_3^\times}+\sum_j f_j\right),\qquad
Z=1+\sum_j\mu_j<1+1/100.$$
The mass bound follows by $m_j\ge64$ strictly increasing and $\sum_{m\ge64}2m^2 2^m/3^{m^2}<1/100$ (the successive ratio is less than $1/2$, and the first term is already smaller than $1/200$). The selected supports have total measure at most $\sum\mu_j$. The supports are disjoint across all $j$ and each bump is clopen. The sum is l.s.c., finite everywhere (at most one selected bump at each point), integrates to one, and has positive unit floor. For every finite $p\ge1$ the contribution of the disjoint bumps to the $p$-moment is at most $\sum k_j (2R_j)^p/q_j<\infty$, so $F\in L^p$. Its conditional expectations $\widetilde\rho_k$ on depth-$k$ cylinders form consistent normalized cylinder densities with uniformly bounded $L^p$ norms.

At conductor $d\ge2$ the Fourier coefficient of $F$ comes only from stages with $k_j\ge d$, since earlier clopen densities are constant on shallower cylinders. Its modulus is at most $\sum_{j:k_j\ge d}\mu_j/Z=O(3^{-d/2})$, because eventually $\mu_j\le3^{-k_j/2}$. Thus the odd real-representative discrepancy bound (5) holds for this synthetic probability as well. For each fixed positive integer $N$ its conditional densities converge to finite $F(N)$: all sufficiently late bumps lie at representatives exceeding $N$; if the observation modulus $q=3^k>2R_j$ they contribute nothing at that integer, whereas otherwise their entire projected density is at most $q\mu_j\le2R_j\mu_j$. The latter bounds form a summable sequence, and every finite list of bump contributions becomes exact when its conductor is passed.

The stronger pointwise normalized bound $\sup_{k,N\text{ odd}}\widetilde\rho_k(N)/N<\infty$ also holds. Inherited bumps (with $k_j\le k$) are disjoint; their smallest positive odd representative is the chosen $N_0<q_j$, so their amplitude $N_0$ is at most the argument $N$. For a future bump with $k_j>k$ and $q>2R_j$, the same statement holds after projection, with additional amplitude multiplier $3^{k-k_j}\le1$. By $R_{j+1}>q_j$, there is at most one such **future** stage for fixed $k$. All remaining future stages contribute at most $\sum_j2R_j\mu_j<\infty$ to the density, and dividing by $N\ge1$ preserves that bound.

For each fixed $\alpha>0$ this model even has
$$\sum_k\sum_{N\text{ odd}}N^{-1-\alpha}|\widetilde\rho_{k+1}(N)-\widetilde\rho_k(N)|<\infty.\tag{8}$$
Indeed for the individual bump $f_j$ let $P_k f_j$ be its conditional expectation. After $k_j$ it is unchanged. When $3^k>2R_j$, each projected spike has amplitude $N_0\,3^{k-k_j}$ at the odd progression starting $N_0\in S_j$, spacing $2\cdot3^k$. The reciprocal $(1+\alpha)$-power sum on that progression is $O_\alpha(N_0^{-1-\alpha})$ by the first term plus the integral bound. Summing over $S_j$ gives weighted norm $O_\alpha(k_jR_j^{-\alpha}3^{k-k_j})$, whose sum over such $k\le k_j$ is $O_\alpha(k_jR_j^{-\alpha})$. For $3^k\le2R_j$ use the supremum $3^k\mu_j$ and the convergent sum of $N^{-1-\alpha}$; summed over $k$ this costs $O_\alpha(R_j\mu_j)$. The series of both bounds over $j$ is finite, since $R_j=2^{m_j}$ and $k_j=m_j^2$. The triangle bound for successive projections is at most twice the sum of these norms. The background has just one finite-conductor change. This proves (8), covering leakage-weighted depth variation and even any fixed positive power weight on the normalized traces. It does not purport to match actual first-hit combinatorics.

Now take $k=k_j$. The full period harmonic sum contains each selected odd $N$ with projected density at least $N/Z$, hence their contribution is at least $k_j/Z$. The background alone contributes $Z^{-1}(\frac12\log(2q_j)+O(1))$ by the elementary harmonic sum on odd units. All other bump contributions are nonnegative. Formula (4) holds for every normalized periodic density, whether stationary or not, with the last term bounded. Therefore its synthetic finite part satisfies
$$\widetilde\gamma_{k_j}\ge
\frac{k_j}{Z}-\frac{Z-1}{2Z}k_j\log3-O(1),\qquad
\limsup_k\widetilde\gamma_k/k>0,$$
since $Z<1.01$. This is a genuine counterexample to deducing a sublinear harmonic excess from the above regularity properties. It does **not** satisfy the exact dynamical inverse recurrence used in (1), and so (2)–(3) are **not** asserted for the model. In particular canonical stationarity, arithmetic first-hit density and trajectory constraints cannot be replaced by these analytic estimates alone. This barrier remains even if the generic L2 issue is artificially removed by giving the synthetic law every finite $L^p$ moment.

## 4. Reproducible controls and next question

Run `python harmonic-constant-check.py > harmonic-constant-check.out` in `collatz/checks`. It uses the fixed-grid cylinder evaluator of 175u and independently computes the direct finite-part interval in (4) with $C(u)$ truncated at 2048 and rigorous residual $[-1/2048,0]$, rational atanh-series logarithm enclosures, and outward-rounded sums. Six direct increment intervals (depths 0→6) overlap the independently evaluated $\delta-L_k$ intervals. The finite synthetic test selects 12, 18, 25 sparse unit odd residues at depths 12, 18, 25 and verifies 1,000 conditional-projection mass identities, each stage's exact harmonic contribution, disjointness and small mass. These finite calculations check the stated algebra, not the infinite limit by extrapolation.

The new exact target for no escape is the sign/size of $\gamma_k$ in (2)–(3). The regularity-only route is insufficient by §3. For the actual law one must exploit the full inverse recurrence or additional orbit constraints to control the microscopic head in (7); the source raw-occupation upper bound remains unproved. No proof of the required finite-part bound or basin-1 equality and no independently verified Collatz proof/disproof.
