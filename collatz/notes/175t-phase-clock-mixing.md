# 175t — Phase anti-concentration from clock-retaining ternary mixing

**2027-01-02.** A different use of inverse paths from the maximum-count bounds of Notes 175r–s. There we selected one representative per synchronous phase. Here we bound the total number of **all** integers in a narrow band of phases, uniformly even if we independently choose a band in each escaping component. The argument uses a recent external Fourier theorem; the new deductions are given in full, but neither the external theorem nor the extension has been locally kernel-checked.

Sources checked: Idris Ali Shaik, [*Majority descent below 29·2^91 and an explicit convergence bound for the Collatz map*, v1, 1 January 2027](https://hexagonmath.org/2701.00789v1), particularly Lemma 4 equation (6), §§4.1–4.2 and the formalization discussion in §1. The new paper's main stated percentages concern finite-threshold entry, not universal convergence; its source-reported lower bound for convergence to 1 additionally uses the published verification below $2^{71}$. We do not use those numerical percentages. Also checked Lucas Valbuena's [Fourier theorem description](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/README.md) and [theorem-to-Lean map](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/growing-deficit-lean-claims.md), which identifies the conductor-deficit result as `trap_unconditional_affineTwistedExpectation_deficit_all_powers`. Shaik explicitly cites Valbuena as another source for (6). We rely on that analytic input as a theorem, not on a new independent proof of the Fourier decay. There is no local Lean executable in this run. The remaining derivation below is explicit and its finite algebra is checked independently.

## 1. Statement

As usual let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ otherwise, with odd-accelerated map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Put $\lambda=\log_2 3$ and $t=\log_2 X$. On an escaping component $D$ of the odd map fix a base odd $y_D$. Its odd phase $i(z)$ is the unique integer $n-k$ when $U^kz=U^ny_D$. Uniqueness follows by extending two meetings to a common time on the source path; any different base times would give a cycle. In particular $i(Uz)=i(z)+1$. For an arbitrary positive integer $x$ use the phase of its odd part. Then $i(Tx)=i(x)+\mathbf1_{x\text{ odd}}$.

There are positive constants $c,C$ (not numerically evaluated here) such that for every sufficiently large $X$, choosing an arbitrary interval $I_D$ of at most $c\log(1+\log_2 X)$ consecutive integer phases in **each** escaping component, we have

$$\boxed{\#\{1\le x\le X : x\text{ belongs to an escaping }D,\ i(x)\in I_D\}\le C X(1+\log_2 X)^{-1/4}.}\tag{1}$$

The intervals may depend on $X$ and on the components, and need not contain the bases or any permanent winners. The assertion also holds if only a subcollection of escaping components is used. In particular even the entire synchronous class of a chosen phase, not merely a transversal's single label, has density zero, and the union of one such class from every escaping component has density zero with the stated uniform rate. If there is no escaping component the statement is vacuous.

A second consequence is quantitative mixing for a pair of clock phases, a uniform per-phase bound for long cycles, and uniform asymptotic distribution in any fixed finite phase quotient. These are necessary features of an escaping or periodic component, not an exclusion of the component itself.

## 2. The only external Fourier input, and a finite-prefix reduction

Let $\epsilon_s$ be independent fair bits. Let $t_j$ be the position of the $j$-th one and

$$C_j=\sum_{i=1}^j3^{i-1}2^{-t_i}.$$

Interpret dyadic fractions in a residue ring of odd modulus by inversion of their denominator. The required input is precisely the following special case of Shaik's equation (6) (take conductor excess zero):

$$\sup_{3\nmid \xi}\sum_v\left|\mathbb E\big[\mathbf1_{t_j=v}e^{2\pi i[\xi C_j]_{3^j}/3^j}\big]\right|\ll_A(1+j)^{-A}\quad(A>0).\tag{F}$$

Valbuena's source theorem allows any unit-modulus function of the total exponent and hence gives (F) by aligning the phases of the summands separately. We use (F) for arbitrarily large $j$, not a finite coefficient scan, and no heuristic independence of actual integer trajectories is used.

At modulus $q=3^n$ write $D_{n,v}$ for the density $q\Pr(t_n=v,C_n=y\bmod q)$ on the finite group with uniform probability. Let $\Pi$ be the average over the three lifts of a residue mod $3^{n-1}$, and $\mathcal Q=1-\Pi$. We first prove, by a different elementary prefix estimate, that

$$\sum_{|v-2n|\le n/10}\|\mathcal Q D_{n,v}\|_{L^1(\mathbb Z/q)}\ll_A n^{-A}.\tag{2}$$

In fact the argument works if more clocks are included, using the sum in (F), but the displayed finite selection suffices.

Expose the first $m=\lceil\log_2 q\rceil+3$ bits. Let $J$ be their number of ones and $C^{[m]}=\sum_{t_j\le m}3^{j-1}2^{-t_j}$. For $0\le j\le m$ put $P_j(y)=q\Pr(J=j,C^{[m]}=y\bmod q)$. Here is a simple unweighted second-moment bound, adequate for polynomial losses:

$$\sum_j \|P_j\|_2^2\le2\mathbb E C^{[m]}+q2^{-m}=m/2+q2^{-m}.\tag{3}$$

To prove this, at fixed $j$ the nonnegative integers $z=2^m C^{[m]}$ are distinct over the words of length $m$ with $j$ ones. From $j$ and $z$, its 2-adic valuation gives $m-t_j$, and subtracting $3^{j-1}2^{m-t_j}$ recovers the preceding sum; induction recovers every position. In any residue class mod $q$, sort its $h$ distinct integers $z_1<\cdots<z_h$. Then $z_i\ge(i-1)q$ and $h^2=\sum_{i\le h}(2i-1)\le\sum_i(2z_i/q+1)$. Sum across classes and $j$, multiply by $q2^{-2m}$, to obtain the first inequality. Finally at bit $s$ the expected contribution is $\mathbb E[\epsilon_s 3^{\sum_{u<s}\epsilon_u}2^{-s}]=1/4$ by independence. This proves (3) without a bound on an individual ternary collision weight.

Retain counts $|j-m/2|\le .04(m+1)$. For all sufficiently large $n$ these have $1\le j\le .9n$ and $m<1.9n$. The other prefix counts have exponentially small total probability by a binomial tail; their contribution across all $v$ to the left side of (2) is at most twice that probability, since $\Pi$ is a positive averaging contraction. For a retained $j$, the row at clock $v$ is convolution of $P_j$ with the subprobability law of

$$3^j2^{-m}C_{n-j}'\quad\text{on }\mathbb Z/q,\qquad t_{n-j}'=v-m,$$

using independent suffix bits. Projection $\mathcal Q$ keeps exactly the primitive frequencies $3\nmid\xi$. On such a frequency the suffix multiplier is a clock-slice coefficient of the law in (F) modulo $3^{n-j}$ at unit frequency $2^{-m}\xi$. Applied with an arbitrarily large power, (F) bounds **each** multiplier uniformly by $O_A(n^{-A})$, since $n-j\ge n/10$. Thus Parseval and Cauchy–Schwarz give $\|\mathcal Q(P_j*\mathrm{suffix})\|_1\le \|P_j\|_2 O_A(n^{-A})$. There are $O(n)$ retained $v$ and $O(n)$ retained $j$, and by (3) $\sum_j\|P_j\|_2=O(n)$. Choosing the input power larger than the requested output power by three proves (2). This intentionally bounds the clock slices separately; they need not cancel against a common test at different clocks.

## 3. Vector-valued progression mixing

Let $\mathcal L$ be any countable label set and let $S,R$ be commuting permutations of it, acting by push-forward isometries on $\ell^1(\mathcal L)$. Let $f$ on the positive integers take values in that space with $\|f(x)\|_1\le1$ and

$$f(Tx)=\begin{cases}S f(x)&x\text{ even},\\ SR f(x)&x\text{ odd}.\end{cases}\tag{4}$$

Zero values are allowed. In the application $f(x)$ is the point mass at its component and phase, or zero on unused components. The proof only uses the isometries in (4); constants below are independent of the labels, permutations and $f$.

For real $t$ large and fixed bounded $h\ge0$ put

$$M(t,h)=\frac1{\log2}\sum_{2^t\le x<2^{t+h}}\frac{f(x)}x,\qquad
B(t,h)=\frac1{\log2}\sum_{2^t\le x<2^{t+h}}\frac{(3\mathbf1_{x\equiv2\ (3)}-1)f(x)}x.$$

We prove the uniform estimate

$$\|B(t,h)\|_1\ll_{A,h}t^{-A}\quad\text{for every }A>0.\tag{5}$$

The stopping construction follows Shaik §4.1, with the extra clock-dependent permutation retained. Take $n=\lfloor t/4\rfloor$ and stop just before the $n$-th odd input, at shortcut time $v-1$ with endpoint $y$ odd. Outside $|v-2n|\le n/10$ the total reciprocal mass is exponentially small in $t$: the event is tested from the first $\lfloor2.1n\rfloor$ input bits (with integer endpoints), and their fair-word binomial tails transfer to the interval by the exact bijection between first $l$ shortcut parities and residues mod $2^l$. This bijection follows by induction since changing a lift by $2^l$ preserves the first $l$ parities and changes its endpoint by an odd integer. The error summing one reciprocal boundary contribution per residue is $O(2^{2.1n-t})$. No actual orbit is assigned independent coin flips after the selected precision.

Write $r=n-1$. Reverse the first $v-1$ bits and append the terminal one. The original affine identity is $y=Gx+C_r$ with $G=3^r2^{1-v}$; $C_r$ uses the one positions in that reversed prefix; the appended term for $C_n$ is $3^r2^{-v}$. For odd $y$, the inverse prefix is integral precisely when $y\equiv C_r\bmod3^r$. This suffices for all intermediate inverses by undoing each odd step modulo 3 and removing its contribution, inductively. Parities are then correct, and for positive odd endpoint all legal inverse steps are positive. From the identity,

$$x\equiv2\pmod3\iff y\equiv C_r+3^r2^{-v}=C_n\pmod{3^n},$$

on the eligible lift ($2\cdot 2^{1-v}\equiv2^{-v}\pmod3$). Consequently summing $G(3\mathbf1_{x\equiv2\ (3)}-1)$ over compatible words with that $v$ gives exactly $2\mathcal QD_{n,v}(y)$, because each word has fair probability $2^{-v}$, $q=3^n$ and $G=2q2^{-v}/3$. This is an equality at each ternary residue, not a limiting substitution.

One has $0\le C_r\le(3/2)^r-1$, by placing the $r$ one positions as early as possible. On the real interval of a given prefix replace $1/x$ by $G/y$ and the condition on $y$ by $G2^t\le y<G2^{t+h}$. The relative denominator error is $O(2^{v-1-t-r})$; the total reciprocal sum of the original starts is bounded uniformly in $t$. Each shifted endpoint moves by less than $3^r$, while eligible odd $y$ have spacing $2\cdot3^r$, so at most one term per endpoint changes. Every such term after weighting costs $O(2^{-t})$. There are at most $O(2^{2.1n})$ words by the prefix property, so the real errors are exponentially small. On any retained clock row, (4) gives exactly

$$f(x)=S^{-(v-1)}R^{-r}f(y).$$

The permutation depends only on the row, not on the other bits. It can be taken outside that row before taking its norm, but **not** taken outside the sum of all clock rows.

On the replacement real range $[H,H2^h)$ one has $H=G2^t$ and $H/q=2^{t+1-v}/3$ exponentially large in $t$. Summing an absolute periodic function over full periods and a partial period gives a reciprocal upper bound $O_h(1+q/H)$ times its uniform $L^1$ norm (one can drop the odd restriction for this upper bound). Since $\|f(y)\|_1\le1$, the main sum's norm is at most a constant times the left side of (2). Thus (5) follows with the full uniformity stated above. In particular this vector version does not require a common scalar value of $f$ across different clock rows.

## 4. Approximate translation and a discrete anti-concentration estimate

Fix $h=1$, write $M(t)=M(t,1)$. An exact change of variables on even $x$ gives half the $S^{-1}$-shifted sum at height $t-1$. On odd $x$ let $y=(3x+1)/2\equiv2\pmod3$: $1/x=3/(2y-1)$ and $f(x)=S^{-1}R^{-1}f(y)$. Shifting the real endpoints by $1/2$ and replacing $3/(2y-1)$ by $3/(2y)$ costs $O(2^{-t})$ in norm, by the endpoint and reciprocal-square sum bounds. Use $3\mathbf1_{y\equiv2\ (3)}=1+(3\mathbf1_{y\equiv2\ (3)}-1)$ and (5). Thus

$$M(t)=\tfrac12 S^{-1}M(t-1)+\tfrac12 S^{-1}R^{-1}M(t+\lambda-1)+O_{\ell^1,A}(t^{-A}).\tag{6}$$

All error bounds are absolute, uniform in (4). Also $\|M(t)\|_1\le1+O(2^{-t})$, and comparison of endpoints gives

$$\|M(t+u)-M(t)\|_1\ll |u|+2^{-(t-|u|)}\quad(|u|\le1).\tag{7}$$

Let the operator on the right of (6) without error be $P$. It is a contraction in the supremum norm, and its $k$-th iterate at a height uses heights at least $t-k$. With $k=\lfloor t/4\rfloor$, iterating (6) gives $\|M(t)-P^kM(t)\|_1=O_A(t^{1-A})$ by summing individual errors along the branches. Similarly at $t+\lambda$ and other heights differing from $t$ by $o(t)$.

By commutation,

$$P^kM(t)=S^{-k}\sum_{j=0}^k b_{k,j}R^{-j}M(t-k+j\lambda),\quad b_{k,j}=2^{-k}\binom{k}{j}.$$

Compare it with $R^{-1}P^kM(t+\lambda)$: reindex $j+1$ in the latter expression. The difference in norm is at most $\sup\|M\|_1$ times $\sum_j|b_{k,j}-b_{k,j-1}|=2\max_j b_{k,j}=O(k^{-1/2})$, taking zero weights outside the row. Combining with (6) and taking $A\ge3$ gives

$$\|M(t+\lambda)-R M(t)\|_1\ll t^{-1/2}.$$

Substitute the analogous relation at $t-1$ into (6) and shift the argument by one. The resulting pair of approximate translations is

$$\boxed{\|M(t+\lambda)-R M(t)\|_1+\|M(t+1)-S^{-1}M(t)\|_1\ll t^{-1/2}.}\tag{8}$$

This is quantitative and applies uniformly to every phase measure, not only character tests at a fixed modulus.

By the pigeonhole version of Dirichlet approximation, for each integer $N\ge2$ there are positive integers $b\le N$ and $a$ with $0<|b\lambda-a|\le1/N$. Irrationality of $\lambda$ follows from unique factorization. We have $a=O(N)$; moreover, since $2^a$ and $3^b$ are distinct integers and $|b\lambda-a|\le1$,

$$|b\lambda-a|\ge 1/(2\log2\,3^b),\qquad b\ge\log_3 N-O(1).$$

Indeed $|\log A-\log B|\ge |A-B|/\max(A,B)$, with $\max(2^a,3^b)\le2\cdot3^b$. For $N=\lfloor t^{1/4}\rfloor$, telescope (8) for $b$ translations by $\lambda$ and $a$ translations by one; all heights stay $t+O(N)$. By (7) their end heights differ by at most $1/N$. It follows that

$$\boxed{\|S^aR^bM(t)-M(t)\|_1\ll t^{-1/4},\quad
1\le b\le t^{1/4},\quad b\ge\tfrac14\log_3 t-O(1).}\tag{9}$$

No bound on the irrationality measure of $\log_2 3$ was needed. The shifts $a,b$ depend on the height, not on the labels.

## 5. Consequences for escaping and periodic components

For odd phases set $S=1$ and $R$ the translation by one in every component's phase coordinate. Let $M_D(t,i)$ be the resulting positive measure; it counts all integers with that odd part component and phase, weighted by $1/x$. For escaping components the coordinate group is $\mathbb Z$. For any choice of at most $b$ consecutive phases $I_D$ in each one, set $A=\bigcup_D\{D\}\times I_D$. The sets $R^{jb}A$ ($j\in\mathbb Z$) are pairwise disjoint. Their masses $p_j$ tend to zero as $|j|\to\infty$ because $M$ is finite. The sum of consecutive absolute differences of the $p_j$ is at least $2p_0$ (telescope out to zero in both directions) and at most $\|M-R^bM\|_1$ by disjointness. Therefore

$$\sum_D M_D(t,I_D)\ll t^{-1/4}.\tag{10}$$

In particular the sum of largest individual phase masses across all escaping components obeys this bound, not just the largest mass in a single component. Weight removal on $[2^t,2^{t+1})$ costs at most $2^{t+1}\log2$. To sum dyadically through $X$ with the same chosen bands, discard the integers below $\sqrt X$ at their trivial cost; on the remaining dyadic shells $t\ge(\log_2 X)/2-O(1)$, so the lower bound on $b$ in (9) allows every chosen interval of length at most $c\log(1+\log_2 X)$ for a sufficiently small fixed $c>0$. A partly included shell can be bounded by its full mass. The geometric sum of the remaining shell sizes times $t^{-1/4}$ proves (1).

For an escaping component of **positive** natural density $\mu_D$, (10) forces $\gg_{\mu_D} t^{1/4}$ distinct phases in each sufficiently large dyadic shell. Partition the phases into bands of the guaranteed length and it forces the same lower bound on the number of occupied bands. Existence of the component density is given by the scalar invariant-density theorem of Shaik (Theorem 2(a)), because the component indicator is invariant under $T$. This additional conclusion assumes $\mu_D>0$, which is not proved for any escaping component. An inverse tree lower bound of size $X^\eta$ with $\eta<1$ is too small to contradict (1); the known power lower bounds for predecessors do not furnish such a contradiction.

For a periodic component with odd cycle length $r_D$, phase is defined mod $r_D$ by the same meeting rule. In a shift-by-$b$ orbit of length $L=r_D/\gcd(r_D,b)$, a maximal mass is at most the orbit's mean plus half its total cyclic variation (maximum minus minimum is bounded by half the variation). For one selected phase in each component with $r_D\ge t^{1/2}$, the sum of their means is at most $b/t^{1/2}$ times the total $M$ mass. The sum of their variation contributions is at most half (9). Since $b\le t^{1/4}$, the total mass of these selected long-cycle phases is again $O(t^{-1/4})$. This concerns whole phase classes, including incoming trees; it is not a bound on individual cycle periods.

For the paired shortcut/odd phase, choose a base along the shortcut orbit and define a phase pair by the difference of shortcut times to a common meeting and the corresponding difference in odd-input counts. Extending both meetings to a common source time proves uniqueness in an escaping component. In a periodic component the ambiguity is exactly a multiple of $(s_D,r_D)$, where $s_D$ is the shortcut period and $r_D$ the number of odd inputs in one turn. The paired coordinate group is therefore $\mathbb Z^2$ or $\mathbb Z^2/\langle(s_D,r_D)\rangle$, respectively. The maps $S,R$ add $(1,0),(0,1)$; (4) holds by subtracting the first transition. Equation (9) gives approximate invariance under translation by $(a,b)$. In particular any choice of subsets of the escaping paired phases with disjoint translates by multiples of $(a,b)$ has total reciprocal mass $O(t^{-1/4})$, by the same disjoint-set variation proof. This makes no assertion about the density of an exact phase *difference* orthogonal to $(a,b)$.

Finally, fix an integer $q_0\ge2$ and reduce both coordinates mod $q_0$ (and quotient by the cycle relation on periodic components). Both $S,R$ then have order dividing $q_0$. From (8) the periods $q_0$ and $q_0\lambda$ are approximate translation periods with error tending to zero for fixed $q_0$. Integer combinations of these two numbers are dense in $\mathbb R$. To show $\|M(t+u)-M(t)\|_1\to0$ for a fixed $u$, approximate $u$ by a fixed integer combination to accuracy $\varepsilon$, telescope finitely many approximate periods, use (7), and then let $\varepsilon\downarrow0$. Thus (8) implies $\|SM-M\|_1+\|RM-M\|_1\to0$. Averaging the $q_0^2$ group translations shows that the vector of residue-phase masses tends in total variation to the vector uniformly distributed in the finite phase group of each component, with the same component mass. This conclusion is uniform over all components for a fixed $q_0$ even when the actual component mass varies with height. For an escaping component with positive density it gives joint equidistribution mod $q_0$ in the two clocks. For a fixed periodic component, the same proof for the single odd coordinate modulo its period gives equal densities of its phases. Reciprocal interval mixing implies ordinary-count density cancellation by integration against $x/X$ on fixed multiplicative ranges, then summing dyadic shells; equivalently approximate that weight by step functions and use the entire argument with each fixed $h$ instead of $h=1$. Subtracting even terms using (4) gives the corresponding statement among odd inputs as well. These finite-quotient consequences use a fixed quotient; (9)–(10), unlike them, are uniform on the infinite phase group.

## 6. Controls, limits, next questions

Run `python phase-clock-mixing-check.py`. Exact integer/Fraction controls independently replay the finite prefix intercept decoding and unweighted collision bound (36 parameter cases; 98,262 intercepts counted); literal ternary projection identity (36 rows; 923 words; 1,257 actual affine replays); full clock-sliced convolution from a split prefix (125 checks); and vector binomial shift plus phase-strip total-variation controls (300 randomized fixed-seed checks, using a rational log-height proxy only for the algebra). Dirichlet examples through $N=1024$ locate the pair with decimal arithmetic then certify the logarithmic comparison by **integer powers**. These checks do not verify the Fourier input (F) or any infinite density limit numerically.

The bound in (1) is about a restricted, adaptively chosen set of phases, not all the members of an escaping component simultaneously. It is compatible with infinitely many phases whose bands individually have small mass. It also does not show that every component has positive density. For example, even a bound of $O(X(\log X)^{-1/4})$ for each such strip is much larger than $X^{0.84}$ for large $X$. Thus the inverse-tree lower counts alone do not close the argument. The next useful question is a quantitative link between the global energy/mass of a component and its density or phase distribution, sufficiently strong to exclude even a single escaping component of density zero. A proof controlling those individual components, or an independently verified counterexample, is still required. No conjecture resolution or independently kernel-checked new theorem is claimed.
