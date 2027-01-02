# 175x — Source-residue equidistribution at individual inverse depths

**2027-01-02.** A strengthening of the marked Cesàro trace and Notes 175v–w: for every fixed modulus of the form $2^a3^b$, the source-residue proportions in the actual inverse traces converge at individual odd depths. Their deviations from uniformity are absolutely summable jointly over depths and weighted targets. This includes nonunit source residues and first hits, and applies even to hypothetical extra components. It also gives the analogous result for escaping synchronous classes. It is a restriction on any conjectural extra component, not an exclusion of it.

**Dependencies and scope.** Rechecked the Valbuena [positive stationary envelope manuscript at a7275d5](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex), especially Proposition `prop:marked` (marked Cesàro first-hit means for bounded periodic masks supported on odd units); the [basin source](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex) and [Lean coverage map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/basin-lean-claims.md); and Shaik [v1, January 1, 2027](https://hexagonmath.org/pdf/2701.00789v1), Lemma 4 equation (6). The crucial stronger feature of (6) is that it permits **any fixed conductor excess** $e\ge0$, rather than solely excess zero as used in 175t–w. The deductions below use that theorem and the explicit vector proof of 175t/w, not independent coin flips beyond tested binary precision. No new Lean replay or independent peer verification. The proof here does not handle primes of the marking modulus coprime to six; the general marked Cesàro law in the source has a different scope.

## 1. Higher-ternary projection with clock retained

Use the shortcut map $T$, odd map $U$, $c(z)=3z/(3z+1)$, $w_k(z)=\prod_{j<k}c(U^j z)$, and the notation of 175t. Let $F(x)$ be either joint future record of 175w, extended to even $x$ by oddpart, with norm at most $M$ and polynomially decaying weight. The same argument works for $F(x)=w_\infty(x)e_{D,i(x)}$ in escaping components, extended by oddpart and zero in periodic components. In each case the retained prefix allows replacement of $F(x)$ by a clock-dependent isometric shift of $F(y)$ with exponentially small norm error (the loss product and initial emissions of 175w, or just the product for the phase record).

Fix $b\ge1$, $L=3^b$, and let $\sigma$ be a bounded mean-zero function mod $L$. We claim the extension
$$\boxed{\left\|\sum_{2^t\le x<2^{t+1}}\sigma(x)F(x)/x\right\|_1
\ll_{b,A,F,\sigma}(1+t)^{-A}\quad(A>0).}\tag{1}$$
The all-source sum includes even starts. This uses the fixed higher conductor; the earlier $3\mathbf1_{x\equiv2}-1$ estimate alone does not prove it.

Take $n=\lfloor t/4\rfloor$, $r=n-1$, stop before the $n$-th odd input at shortcut time $v-1$ with odd endpoint $y$ and retain $|v-2n|\le n/10$, as in 175t. Reverse the first $v-1$ bits and append one; the affine endpoint is $y=Gx+C_r$, where $G=3^r2^{1-v}$, $C_n=C_r+3^r2^{-v}$ on the reversed word. Work now modulo $q=3^{r+b}$. Eligible endpoints satisfy $y\equiv C_r\pmod{3^r}$ and, for $z$ a residue mod $L$,
$$x\equiv z\pmod{L}\quad\Longleftrightarrow\quad
y\equiv C_n+3^r(2^{1-v}z-2^{-v})\pmod q.$$
These are exact congruences in the odd residue ring (negative powers of two inverted). Each stopped word has fair mass $2^{-v}$. Let $D_{n,v}$ be its normalized clock-row density on modulus $q$, i.e. $q$ times the subprobability mass of $C_n$. Summing $G\sigma(x)$ over the eligible reversed words gives the exact signed density
$$\mathcal H_{n,v}(y)=\frac{2}{L}\sum_{z\bmod L}\sigma(z)
D_{n,v}\bigl(y-3^r(2^{1-v}z-2^{-v})\bigr).\tag{2}$$
All shifts are multiples of $3^r$; their coefficients sum to zero. Thus the projection $\Pi_r$ averaging the $L$ lifts of a residue mod $3^r$ is killed, and
$$\|\mathcal H_{n,v}\|_{L^1(\mathbb Z/q)}
\le2\|\sigma\|_\infty\|(1-\Pi_r)D_{n,v}\|_1.\tag{3}$$

To bound this projected clock row expose $m=\lceil\log_2q\rceil+3$ reversed prefix bits as in 175t. The counts $j$ within $|j-m/2|\le.04(m+1)$ have $1\le j\le.9n$ for all sufficiently large $n$ (depending on fixed $b$); discarded counts have exponentially small total probability. The collision estimate $\sum_j\|P_j\|_2^2\le m/2+q2^{-m}$ is unchanged, as it was proved by distinctness of the unmodded intercept numerators at fixed count and their first moment, for **any** such integer modulus. The independent suffix convolution on modulus $q$ has multiplier given by the clock slice of the $n-j$ remaining ones.

The projection $1-\Pi_r$ retains conductors $d$ with $n\le d\le n+b-1$. For each such frequency, after removing the factor $3^j$ of the convolution, the suffix frequency is primitive modulo $3^{d-j}$; its conductor excess above its length $n-j$ is $d-n\in[0,b-1]$. Shaik (6) therefore bounds the multiplier by $O_{b,A}(n^{-A})$ at each retained clock, uniformly in frequency. Parseval with the prefix L2 estimate, followed by the polynomial sum over $j$ and $v$, proves $\sum_v\|(1-\Pi_r)D_{n,v}\|_1\ll_{b,A}n^{-A}$ for all $A$ (increase the input power to absorb the row counts). The bad prefix count contribution is bounded by twice its mass; the retained clock failures are exponentially small in $t$ via exact parity-residue bijection.

The real endpoint range replacement $[G2^t,G2^{t+1})$, the reciprocal denominator error and changed odd endpoint count are the same as in 175t. Only $q$ is now larger by the **fixed** factor $3^{b-1}$; the real lower endpoint divided by $q$ is still exponentially large. Thus the periodic absolute sum bound and the row-dependent vector isometry apply as before, separately on each clock. Equations (2)–(3) now prove (1). In particular the mask depends on a fixed ternary precision; we did not assume any uniform bound as that precision grows with $t$.

## 2. Summable all-source ternary marking error

Let $F_{k,N}(x)$ denote the depth-target coordinate of the repeated or first-visit record in 175w, with a weight $a(N)$ satisfying its corresponding uniform occupation assumption and $a(N)\ll N^{-\alpha}$ for some $\alpha>0$. Thus for odd $x$, $F_{k,N}(x)=w_k(x)a(N)$ if $U^kx=N$, zero otherwise, with the first-visit restriction if selected. Set
$$V_k(N)=\sum_{x\text{ odd}}F_{k,N}(x)/x.$$
These are $a(N)h_k(N)$ or $a(N)b_k(N)$ and are in $\ell^1(N)$ at each fixed depth. Each all-source sum is twice $V_k(N)$ by halving. In (1) take $\sigma(x)=\mathbf1_{x\equiv z\pmod {3^b}}-3^{-b}$. The series of signed shell vectors converges absolutely in norm; each coordinate sum equals its full signed all-source sum, since the coordinate has finite reciprocal mass. Consequently for every fixed $b,z$,
$$\boxed{\sum_{k\ge0}\sum_N
\left|\sum_{x\equiv z\ (3^b)} F_{k,N}(x)/x-2\,3^{-b}V_k(N)\right|<\infty.}\tag{4}$$
Here $x$ runs over **all** positive integers in the marked sum. This avoids assuming a probability of a source congruence independent of its inverse trajectory. The statement for $b=0$ is exact by halving.

## 3. Binary source marks and all mixed $2$–$3$ marks

Fix $p\ge1$, $b\ge0$, an odd residue $u$ mod $2^p$, and a residue $z$ mod $3^b$. Among odd sources select the joint class
$$\mathcal A=\{x:x\equiv u\ (2^p),\ x\equiv z\ (3^b)\}.$$
Let $r$ be the number of odd inputs in the fixed first $p$ shortcut parity word of residue $u$; its affine endpoint is $y=T^p x=Gx+C$, $G=3^r2^{-p}$ and $C\ge0$ depends only on the word. The word is the unique one for this binary residue by parity-residue bijection. The affine inverse is valid exactly for positive endpoint $y>C$ with $y\equiv C\pmod {3^r}$: integer inverse steps and their parities follow inductively by removing the final odd contribution, or by the unique integer affine inverse within the given binary residue class. More explicitly the inverse rational $(2^py-2^p C)/3^r$ is integral precisely under that congruence, and its residue mod $2^p$ is $u$, because the numerator differs from the same affine numerator for a representative of $u$ by a multiple of $2^p$. Its positivity is equivalent to $y>C$. To select the ternary residue $z$, impose the single endpoint congruence $y\equiv C+Gz\pmod {3^{r+b}}$. The denominator $2^p$ is invertible there. This CRT step holds even if $y$ is even.

For $k\ge r$, the remaining odd depth from $y$ (after initial halving to its oddpart) is $k-r$. The exact weight identity over the prefix is $w_r(x)/x=G/y$, since $c$ factors occur at odd steps and the even steps preserve the corresponding affine ratio. In the repeated-occupation case, if $V_k^{\mathcal A}(N)=\sum_{x\in\mathcal A}F_{k,N}(x)/x$, one has the exact identity
$$V_k^{\mathcal A}(N)=
G\sum_{\substack{y>C\\y\equiv C+Gz\ (3^{r+b})}}F_{k-r,N}(y)/y.\tag{5}$$
For the first-visit record there is one additional deletion for each vertex visited in the prefix and then marked as a first visit by the suffix. Its total absolute error over **all** $k,N$ is finite: per odd $x$ it is bounded by $x^{-1}\sum_{j<r}a(U^jx)\ll_{p,a}x^{-1-\alpha}$ since every prefix odd input is at least $x/2^p$, and the carried weights are at most one. Removing $y>C$ in (5) costs another finite total norm, at most $GM\sum_{1\le y\le C}1/y$ because each finite source record has norm at most $M$. Initial depths $k<r$ are finitely many with finite target norm.

Now apply (4) at precision $r+b$, multiply by $G$, and use $2G3^{-r-b}=2^{1-p}3^{-b}$. This gives summable norm error from $2^{1-p}3^{-b}V_{k-r}$. By 175w, $\sum_k\|V_{k+1}-V_k\|_1<\infty$, so any fixed depth lag $r$ contributes a summable error by telescoping each lag across at most $r$ successive differences. We conclude
$$\boxed{\sum_{k\ge0}\|V_k^{\mathcal A}-2^{1-p}3^{-b}V_k\|_1<\infty.}\tag{6}$$
This is the full weighted source-residue equidistribution result. For any bounded periodic mask of period $2^p3^b$ on the odd sources, a finite linear combination of (6) gives summable error relative to its mean on the odd residues. There is also finite joint depth variation for the marked trace, by (6), the unmarked variation theorem, and the triangle inequality for two consecutive errors.

The weights allowed are exactly those of 175w: for repeated trace one can use $a(N)=1/(3N+1)$ unconditionally from telescoping; for first visits use the critical weights $N^{-\theta}(1+\log N)^\eta$, $\eta<1/2$, using 175s–u. The cycle-normalized repeated weights of 175w also work. None of these deductions requires the inverse-linear density floor to obtain the marked convergence itself.

In particular at a fixed unit odd target $N$, choose a strictly positive weight and invoke the source's canonical mean identification:
$$h_k^{\mathcal A}(N)\longrightarrow 2^{1-p}3^{-b}g(N)/N,\qquad
b_k^{\mathcal A}(N)\longrightarrow2^{1-p}3^{-b}\delta D_N.$$
Here superscripts mean the unweighted normalized traces restricted to odd sources in $\mathcal A$. If one uses the positive source density floor, both limiting target values are positive. Dividing the marked errors by the corresponding unmarked trace, which tends to a positive limit, yields summable relative errors (apart from finitely many initial depths where the denominator might be zero). Therefore **each residue class of odd sources contains an actual depth-$k$ first-hit predecessor of $N$ for every sufficiently large $k$**, simultaneously across any fixed finite set of such classes. For instance this applies both to the known basin and, conditionally, to a target of a hypothetical escaping component; it requires neither knowing the latter nor inferring its existence.

For completeness, for nested moduli $2^j3^j$ sum (6) over all their finitely many classes. The resulting sequence of joint errors is summable for each fixed $j$. Choose increasing cutoffs $K_j$ so that the tail for modulus $j$ from $K_j$ is at most $2^{-j}$. Then along $K_j\le k<K_{j+1}$ the marking modulus can grow unboundedly while the joint errors still sum to a finite number. This is a diagonal existence statement, not an effective rate at a prescribed depth or a uniform relative result for arbitrary moving targets.

## 4. Synchronous phases of hypothetical escaping components

For the escaping-component record $F(x)=w_\infty(x)e_{D,i(x)}$ used in §1, each coordinate has finite harmonic mass by 175v (8) and the joint norm over components at a fixed phase is bounded. Thus (1) gives (4) with $(k,N)$ replaced by $(i,D)$ and $V_i(D)=m_{D,i}$. The affine-prefix formula (5) holds here at every integer phase $i$, with $i-r$ replaced by $i+r$, since the forward prefix advances the phase by $r$. The product identity is exact, there are no first-visit deletions, and the finite omitted endpoints cost a finite joint norm over all phases. By the summable phase variation proved in 175v, replacing $i+r$ by $i$ costs a summable error. Consequently
$$\boxed{\sum_{D\text{ escaping}}\sum_{i\in\mathbb Z}
\left|m_{D,i}^{\mathcal A}-2^{1-p}3^{-b}m_{D,i}\right|<\infty.}\tag{7}$$
In particular, in the backwards phase limit $i\to-\infty$ the marked class mass is $2^{1-p}3^{-b}\delta d_D$, with convergence jointly in $\ell^1(D)$ via (7) and 175v. In the positive direction both limits are zero. An escaping phase class of sufficiently negative phase thus has positive reciprocal mass in *every* fixed mixed residue if $d_D>0$.

This necessary equidistribution is more restrictive than ordinary component density, but it also demonstrates why a finite binary/ternary congruence classifier cannot isolate a hypothetical escaping component: roots in different components would have distinct ancestry yet their arbitrarily deep inverse levels meet every fixed odd residue class. There is no contradiction for an irregular label depending on indefinitely many digits. The result does not control arbitrary other prime factors of a mask or prove the stationary leakage deficit is zero.

## 5. Reproducible finite controls

Run `python marked-source-trace-check.py > marked-source-trace-check.out` in `collatz/checks`.

The exact finite checks enumerate 75 higher-conductor clock rows, 753 reversed words and 92,565 residue projection identities, using centered point-mass masks for several residues at precisions $3,9,27$. They test 8,176 binary-prefix/ternary CRT and exact rational weight identities, and 1,533 positive inverse parity replays. An independent fixed-grid recurrence propagates three seed residue indicators modulo 3 to conductor $k+1$, verifies interval invariants and the sum back to the unmarked cylinder on every lift, and encloses observed mark-0 proportions at five odd targets through depth 9. The marked finite distributions fluctuate substantially and do not themselves verify the limiting result or its summable error. The analytic deductions rely on the cited Fourier theorem; no local Lean or independent peer validation and no solution of the underlying conjecture.

A separate line to pursue is quantitative control of the leakage deficit / harmonic constants rather than merely distribution of its inverse sources: this note establishes stronger source mixing, not a numerical lower bound forcing the deficit to vanish.
