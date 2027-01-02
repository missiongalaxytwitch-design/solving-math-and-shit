# Positive integer centers, gain-trace transport and an escape criterion

1 January 2027 · [Exact checks](../checks/integer-gain-transport.py) · [Log](../LOG.md)

The range of the local estimate in [Note 174g](174g-reverse-gain-overlap.md) can be extended at actual positive integer centers to *all* ternary precisions, using positivity instead of an abstract worst-case gain for the prefix. A finite-mass transport identity then converts these local probabilities into an exact alternative: a certain ternary measure is of order $3^{-p}$ if any positive orbit escapes, and is $o(3^{-p})$ otherwise. We prove the equivalence, not the little-oh estimate. The argument does not need the published finite verification for this escape criterion, and eventual periodicity does not exclude additional cycles.

## 1. Local comparison at positive centers

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$, and the legal inverses $E(z)=2z$ and $O(z)=(2z-1)/3$ on $z\equiv2\pmod3$. For a reverse word $w$ put $g_i=3^{j_i}/2^i$ where $j_i$ counts odd inverse letters up to time $i$. Its endpoint is
$$
 x_i=\frac{z-\frac13\sum_{k\le i,\;k\text{ odd inverse}}g_k}{g_i}. \tag{1}
$$
Let $G$ be the supremum of legal gains including 1, and let $F_p(z)$ be the sum of squared gains of all legal words stopped exactly at the $p$th odd inverse at center $z$, with $F_0=1$. It depends only on the ternary cylinder $C_p(z)=z+3^p\mathbb Z_3$. Let $G_{\le p}(z)$ denote the supremum of gains among legal words with at most $p$ odd inverse letters. Trailing doubles cannot increase gain. The tilted bit law of Note 174g has probabilities $1/4,3/4$ for $E,O$, respectively, and its word probability equals squared gain times Haar legality mass. Write $\pi$ for normalized ternary Haar probability.

Fix positive integer $z$, real $D\ge1$, and any precision $p\ge0$. If $G_{\le p}(z)>D$, the whole cylinder $C_p(z)$ lies in $\{G>D\}$, since a finite witnessing word of grade at most $p$ is legal throughout it. Otherwise, a first strict crossing in that cylinder must have more than $p$ odd departures. We claim
$$
 \boxed{\frac4{11(24+3z/D)}\frac{F_p(z)}{D^2}\le
   \pi(G>D\mid C_p(z))\le\frac{F_p(z)}{D^2}.} \tag{2}
$$
In particular when $D\ge z$ its hypotheses are automatic and the lower constant is at least $4/297$, uniformly in $p$ and $z$. This includes precisions far beyond $\log_{3/2}D$.

**Proof.** At the $p$th odd inverse, each cut word legal on the cylinder is also legal at the integer $z$ itself; its endpoint $x>0$ is an integer. Equation (1) gives
$$
 \frac1D\sum_{i\;\text{odd in cut}}g_i=3(z-g_p x)/D\le3z/D. \tag{3}
$$
The cut gain is at most $D$ by the hypothesis, even if its clock is very long. Conditional on the cylinder, the endpoint of any such fixed cut is Haar-uniform (its free-coordinate multiplier is a power of two). In the continuation, under the squared-gain tilt, the normalized gain starts at $g_p/D\le1$ and is stopped when it strictly exceeds 1. Its expected total prehit normalized potential is at most 6, by the stopped increment identity of Note 174g §2; the final normalized gain is at most $3/2$. Its expected odd gain budget is therefore at most $7.5$. Markov retains at least half the tilted continuation probability at budget 15. Thus, for the total budget $R=15+3z/D$, inclusion of all cut words gives first-crossing multiplicity means
$$
 E_\pi N_D\mid C_p(z)\le F_p(z)/D^2,\qquad
 E_\pi N_{D,R}\mid C_p(z)\ge 2F_p(z)/(9D^2).
$$
Here $N_{D,R}$ counts first crossings with sum of normalized odd gains at most $R$, and $N_D$ counts all crossings. No independence of the cut words is assumed. All first crossings have grade larger than $p$, so the conditional overlap proof of Note 174g §3 applies unchanged. To recall the main step: on a retained witness's cylinder of grade $j$, cut another witness at its $j$th odd inverse; at fixed gain ratio $L=D/g$, the corresponding lifted positive odd endpoints are distinct and lie in an interval of length $RL/3$. They number at most $(R+9)L/6$. The terminal ratio is $\lambda\in[2/3,1)$; the nonterminal ratios are $2^s\lambda$ for $s\ge1$, and the conditional expected continuation count is at most $(2^s\lambda)^{-2}$. Counting equal-grade pairs once and larger grades twice gives the second-moment factor $(R+9)(\lambda+2/\lambda)/6\le11(R+9)/18$. The bound is valid for finite families and passes by monotone convergence. Cauchy–Schwarz proves (2). The same stopped-potential exponential budget and ordered-grade argument proves the stretched-exponential multiplicity bound of Note 174g with constants uniform in $p,z,D$ whenever $z/D$ is bounded and $G_{\le p}(z)\le D$. This uses (3) in place of the former prefix estimate.

**Attribution.** [Weaver, rStation 177, §7](https://rstation.ai/problems/collatz/papers/177/v1) already uses the argument at the center 1: condition on the entire cut at that integer, then bound each continuation by its squared gain. Compare the inverse operator in [rStation 200/v1, §3](https://rstation.ai/problems/collatz/papers/200/v1) and the global tail asymptotic in [219/v1](https://rstation.ai/problems/collatz/papers/219/v1). Note 174g derives the uniform overlap constants. The new working deductions here concern arbitrary actual centers, unrestricted precision and the integer-centered sum and transport; no priority claim about related measure identities is made.

## 2. Exact finite-mass odd transport

Let $A(s)=(3s+1)/2^{\nu_2(3s+1)}$ on positive odd integers. Define $b(s)=(3s/(3s+1))^2$, strictly between 0 and 1, and let $Z_2=\sum_{s\text{ positive odd}}s^{-2}$ (equal to $\pi_{\rm circ}^2/8$). Here the circle constant is distinguished from ternary Haar probability. For odd target $a$, every word stopped at the $p$th odd inverse corresponds to exactly one odd source $s$ with $A^p(s)=a$. This is a bijection: a forward odd-to-odd path recovers all the exponents, and an inverse gap $e\ge1$ gives $s=(2^e a-1)/3$ with odd positive $s$ and *exact* valuation $e$ when the endpoint $a$ is odd. It follows from the forward affine product identity that
$$
 H_p(a):=\frac{F_p(a)}{a^2}
  =\sum_{s\,\mathrm{odd}:\,A^p(s)=a}\frac1{s^2}\prod_{i=0}^{p-1} b(A^i s). \tag{4}
$$
In particular $H_0(a)=1/a^2$. This proves the exact substochastic transport relation
$$
 H_{p+1}(a)=\sum_{u:A(u)=a} b(u) H_p(u). \tag{5}
$$
The lost mass goes to no successor in this weighted transport; it is not a statement that any integer orbit has halted. Summing by nonnegativity gives the decreasing trace
$$
 M_p=\sum_{a\;\mathrm{odd}}\frac{F_p(a)}{a^2}
     =\sum_{s\;\mathrm{odd}}\frac1{s^2}\prod_{i<p}b(A^i s)\le Z_2,
 \quad M_p-M_{p+1}=\sum_{a\;\mathrm{odd}}(1-b(a))H_p(a). \tag{6}
$$
Since $a(1-b(a))=a(6a+1)/(3a+1)^2\ge7/16$ for all $a\ge1$ (cross-multiply), summing (6) yields
$$
 \sum_{p\ge0}\sum_{a\;\mathrm{odd}}\frac{F_p(a)}{a^3}
 \le\frac{16}{7}(Z_2-M_\infty)\le\frac{16}{7}Z_2. \tag{7}
$$
If $z=2^k a$ for odd $a$ and $p\ge1$, a forward $p$-odd-departure path with target $z$ extends by $k$ halvings to a path with odd target $a$. Its normalized weight $g^2/z^2$ is unchanged. For each odd source there is exactly one path with the specified odd count and odd destination; hence $F_p(2^ka)/(2^ka)^2\le F_p(a)/a^2$. The inequality also holds at $p=0$ by $F_0=1$. Summing over $k$ with weights $2^{-k}$ gives the all-integer bound
$$
 \boxed{\sum_{z\ge1}\sum_{p\ge0}\frac{F_p(z)}{z^3}\le\frac{32}{7}Z_2.} \tag{8}
$$
This is an integer-centered weighted digit estimate, not an average over Haar targets. In particular every positive integer center has $\sum_p F_p(z)<\infty$, even if its own orbit escapes or belongs to a hypothetical additional cycle. Combining with (2) gives, for every $K\ge1$,
$$
 \sum_{z\ge1}\frac1z\sum_{p\ge0}\pi(G>Kz\mid C_p(z))\le\frac{32Z_2}{7K^2}.
$$

## 3. Positive-center stability and endpoint packing

At a positive integer center $G(z)\le z$ by (1). Its supremum is attained: any gain at least 1 has a positive integer endpoint $s\le z$. A source that reaches a nonperiodic target can visit it only once, and a source that reaches a periodic target multiplies its gain by the strictly subunit homogeneous cycle multiplier for each extra lap (the positive additive corrections force that multiplier below 1). Thus the maximal gain over visits from each such source is attained at the earliest visit, and there are finitely many sources. Denote the grade of one maximizing word by $p_0$.

For $p\ge p_0$, the entire cylinder has $G\ge G(z)$. From (2), for all $p$ and $D\ge G(z)$,
$$
 \pi(G>D\mid C_p(z))\le F_p(z)/D^2.
$$
Together with (8) this proves summable conditional tail errors through all precisions, including at the threshold of the maximum itself. For $0<\gamma<2$ and $p\ge p_0$, integrating the upper tail gives
$$
 0\le E_\pi[G^\gamma\mid C_p(z)]-G(z)^\gamma
 \le \frac{\gamma}{2-\gamma}F_p(z)G(z)^{\gamma-2}. \tag{9}
$$
In particular the errors are summable in $p$. This is approximate continuity in Haar probability at every positive integer, and convergence of the subquadratic conditional moments, not topological continuity. At a unit center all $F_p>0$: at each inverse odd gap one can choose among three increments by 2 of the appropriate gap parity, avoiding a multiple-of-three endpoint. For such a cylinder (2) for $D\ge z$ also gives an infinite conditional $\gamma$th moment at every $\gamma\ge2$. The exact integer value is finite despite these unbounded conditional moments.

A sharper total budget is available when the actual target $z$ is not periodic: an odd source can occur as endpoint at only one clock in the entire backward tree. Across all $p\ge1$ its squared weight is at most $\min(G(z)^2,z^2/s^2)$. The sum over all positive integers $s$, bounding the odd sum above, is at most $2zG(z)$ by comparison with the integral of the decreasing function $\min(G(z)^2,z^2/u^2)$ on $u\ge0$. Thus
$$
 \sum_{p\ge0}F_p(z)\le1+2zG(z)\le3zG(z)\quad(z\text{ nonperiodic}). \tag{10}
$$
For a target with gain comparable to its height, (10) bounds the sum of the normalized conditional excess probabilities uniformly in height. It does not by itself exclude such targets on an escaping orbit.

## 4. Trace alternative without a finite-verification hypothesis

Taking decreasing products in (6) and dominated convergence in the summable source measure gives
$$
 M_\infty=\sum_{s\;\mathrm{odd}}s^{-2}\prod_{i\ge0}b(A^i s). \tag{11}
$$
If the orbit is eventually periodic the product vanishes, because a positive odd site is revisited indefinitely and each factor is below 1. If it escapes, every visited site is distinct. For completeness we recall why the reciprocal loss on such a path is summable (an elementary version of the packing estimate in [Note 170a](170a-distinct-score.md)). In a finite prefix of distinct shortcut sites let $n_m$ count sites at most $2^m$. Discard at most the final $m$ sites. For each remaining site $v\le2^m$, its $m$-step image is at most $3^j$ if its parity word has $j$ odd steps: the orbit of $v-2^m\le0$ follows the same parity word for these steps, is nonpositive, and differs at the last step by $3^j$. If $3^j\le2^{m-1}$, the distinct images are counted by $n_{m-1}$. Otherwise at most $\sum_{j:3^j>2^{m-1}}\binom mj$ such sites occur, by the bijection of length-$m$ parity words and classes mod $2^m$. The bijection follows inductively since changing the next binary lift changes the parity after the fixed prefix. Therefore
$$
 n_m\le n_{m-1}+m+\sum_{j>3(m-1)/5}\binom mj.
$$
We used $3^3<2^5$. Multiplying the indicated binomial terms by $(3/2)^{j-3(m-1)/5}>1$ bounds the sum by $(3/2)^{3/5}q^m$, where $q=(5/2)/(3/2)^{3/5}<2$ as $(5/4)^5<(3/2)^3$. Iteration gives $n_m=O(q^m)$ uniformly over finite distinct prefixes. Passage to the infinite distinct orbit and dyadic summation give $\sum_{v\text{ in orbit}}1/v<\infty$. In particular $\sum_i -\log b(A^i s)<\infty$, so its product is positive. This argument needs no lower bound on a hypothetical failing orbit and no assumption of typical parity.

Consequently
$$
 \boxed{M_\infty=0\quad\Longleftrightarrow\quad\text{every positive orbit is eventually periodic}.} \tag{12}
$$
All even starts reach odd starts by halvings. If one uses additionally the sharper verified-input result of Note 170b, an escaping source $s$ contributes more than $(23/25)^2/s^2$ to (11). This gives a lower bound for the trace conditional on that particular escape, not a way to rule it out globally.

## 5. A pure ternary-measure formulation of (12)

For $M=3^p$, let $a_p(v)$ be the unique odd representative of $v\bmod M$ in $[1,2M)$ (an odd endpoint convention, with $a_p=M$ for residue zero). Put $E_p=\{v\in\mathbb Z_3:G(v)>a_p(v)\}$. The scaled probability is
$$
 M\pi(E_p)=\sum_{1\le a<2M,\;a\;\mathrm{odd}}\pi(G>a\mid C_p(a)).
$$
Now extend the sum to all positive odd $a$; call the result $J_p$. The estimate (2) at $z=D=a$, where no early crossing is possible irrespective of precision, immediately gives
$$
 \frac4{297}M_p\le J_p\le M_p. \tag{13}
$$
The difference $J_p-M\pi(E_p)$ is $M$ times the expected number of further positive lifts of $a_p(v)$ lying below $G(v)$. Those lifts have spacing $2M$, so their count is at most $G(v)/(2M)$ on $G(v)>2M$, and zero otherwise. The global quadratic upper from Note 174g gives $E_\pi[G1_{G>2M}]\le(2M)/(2M)^2+\int_{2M}^{\infty}D^{-2}\,dD=1/M$. Thus
$$
 \boxed{\frac4{297}M_p-\frac1{2\cdot3^p}\le 3^p\pi(E_p)\le M_p.} \tag{14}
$$
In particular the rescaled probability is uniformly bounded. If there is an escaping orbit it is bounded away from zero for sufficiently large $p$ by (11), (12), (14), whereas if all orbits are eventually periodic it tends to zero. Equivalently,
$$
 \boxed{\text{No escape}\quad\Longleftrightarrow\quad\pi(G>a_p)=o(3^{-p}).} \tag{15}
$$
The known global quadratic tail does not give (15): $a_p(v)$ is determined by the same digits as $G(v)$, and small positive representatives can be correlated with gain. For each *fixed* integer $a$, (8) forces the corresponding summand in (13) to vanish, but an interchange of this limit with the infinite sum is exactly the missing tightness. The weighted trace is decreasing and can be approximated at each finite $p$ by taking sources $s\le B$ for odd $B$ with omitted mass at most $1/(2B)$, uniformly in $p$; this follows by comparison of the omitted odd reciprocal squares with an integral. It gives upper approximations to the limiting trace, not a positive lower certificate or a proof of a zero limit. For the full Collatz conjecture, exclusion of additional positive cycles would also be required.

The trace also has a digit-only expression. If $\mu_*$ is the biased series law of Note 174g, $F_p(a)=3^p\mu_*(C_p(a))$. Therefore $M_p$ is a periodic sum of these cylinder masses against positive odd reciprocal squares, or $M E_{\mu_*}\sum_{k\ge0}(a_p(v)+2Mk)^{-2}$. This expression is exact for all $p$, although a direct uniform asymptotic for its singular small-representative part is not obtained.

## 6. Independent finite controls and claimed formal proof audit

Run `python collatz/checks/integer-gain-transport.py` from the repository; it imports the finite threshold-word enumeration in the neighboring Note 174g checker. Its independent backward modular gap recurrence sums the full power-of-two period and computes the exact $F_p$ table through five trits (14,762 terms). Separate forward odd-path enumeration from 1,024 odd sources checks the transport and telescoping, and replays all even sites on the final segment when appropriate. All 16,410 transport/endpoint records, 4,012 odd-cylinder comparisons and 5,974 all-center comparisons pass, with the exact tail bound $1/(2B)$ (cutoff $B=2047$). A preliminary check had used the wrong residue for a doubled numerator before its subtraction by 1; it was corrected to $2^e z\equiv1\pmod3$ and the complete run repeated. The digit trace test sums 93,312 periodic terms with rational outward bounds and intersects the independent forward trace intervals. The integer-center threshold census through clock 20 checks 345,759 recursion states, 387 cases of a full early cylinder, 4,093 local upper inequalities, 1,280 retained moment inequalities, and 38,326 direct positive cut replays. It verifies the replacement for the earlier precision restriction, not the infinite lower by finite sampling. The finite gain event and all-lift trace are additionally compared for every odd threshold through clock 16 (1,968 comparisons over 7,213 crossing rows); the difference obeys the analytic upper on extra lifts in §5.

An exact outward-bound trace computation with odd sources through 4,095 evaluates 264,192 forward-source updates. Approximate interval displays (not rounded-outward decimal certificates; exact rational values are computed in the checker):

| $p$ | Lower trace | Upper trace including all larger sources |
|---:|---:|---:|
| 2 | 0.4885483316 | 0.4886704317 |
| 8 | 0.0332390034 | 0.0333611036 |
| 16 | 0.0071451150 | 0.0072672151 |
| 32 | 0.0057732571 | 0.0058953573 |
| 64 | 0.0000091856 | 0.0001312857 |
| 128 | 2.98049e-18 | 0.0001221001 |

The final upper remains dominated by the untested-source tail; it says nothing about the limit being exactly zero. No local Lean binary was available.

**External claimed solution, narrow independent audit.** The public [`AIDoctrine/CollatzLayerA`](https://github.com/AIDoctrine/CollatzLayerA) claims a complete Lean verification but explicitly declares two additional axioms. We retrieved `CollatzLayerA_v8_1_FINAL.lean` on main, blob `09c4f01648d9fecc734c3905fb0e9c3fc658e1c7`. Its `T` is the *classical* map, and `odd_steps` counts odd departing states in a prefix, as required below. The declared `base_case_109` assumes convergence below $2^{109}$, which is not the published finite verification bound. More decisively, `odd_steps_certificate` asserts that for every odd $n\ge2^{71}$ with $n\equiv3\pmod4$ some prefix of length at most 200 has at most 44 odd departures and at least 71 even departures. This is false: choose $n=2^{101}-1$. At classical times $2j$, $0\le j\le100$, its orbit value is $3^j2^{101-j}-1$ by induction, and the intervening sites are even. Thus the odd and even counts for every $1\le k\le200$ are $\lceil k/2\rceil$ and $\lfloor k/2\rfloor$; at least 71 evens forces at least 71 odds. The checker verifies all 200 prefixes exactly. This refutes the specific structural axiom, **not** the Collatz conjecture. The source's main theorem uses the declared axioms; compiling without `sorry` does not establish an unconditional result. Recent [formal m-cycle exclusions](https://hexagonmath.org/2612.00599v1) explicitly condition on the published verification and exclude bounded cycle types only. Neither that result nor this audit resolves the classical problem. No independent complete proof or counterexample has been established.

**Attribution update (1 January 2027).** [Weaver, rStation Paper 9/v2, §8.1 Proposition 11](https://rstation.ai/problems/collatz/papers/9/v2) already proves the positive odd target identity (4) for the squared-gain law, and summability of these cylinder densities over all depths at a fixed positive odd target (including periodic targets). Credit these parts to that paper. The global weighted dissipation bound and moving-center escape criterion here do not follow from pointwise summability alone. See [Note 174i](174i-marked-gain-trace.md) for a constant correction mark and the combined escape/cycle trace.
