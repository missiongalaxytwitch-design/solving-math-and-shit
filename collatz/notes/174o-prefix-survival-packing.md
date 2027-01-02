# Two-sided logarithmic parity barriers: a sharper distinct-path packing theorem

1 January 2027 · [Exact controls](../checks/prefix-survival-packing.py) · [Log](../LOG.md)

We revisit the arithmetic packing argument in [Note 170a](170a-distinct-score.md), which used only the **terminal** odd count of a word. By testing every prefix against a carefully chosen time-dependent threshold, we prove a stronger uniform asymptotic:
$$
 \boxed{\#\{v\in\mathcal D: v\le X\}\ll\frac{X^a}{(\log X)^{3/2}},\qquad
 a=H_2(\log_3 2)=0.949955527\ldots.} \tag{1}
$$
Here $\mathcal D$ can be any finite list of consecutive distinct positive shortcut sites, or any forward-invariant set on which the shortcut map is injective, with an absolute implied constant. In particular it applies to an entire hypothetical escaping ray, and simultaneously to disjoint escaping rays and nontrivial cycles. The proof makes no convergence assumption and does not use published finite verification, the correction-product certificate, or probabilistic assumptions about actual integer orbits. It improves the logarithmic factor obtainable from the terminal-count recurrence, not its critical entropy exponent. No effective numerical improvement to the existing finite packing certificate is claimed at the tested heights.

**Prior work and scope.** The negative-lift identity and terminal-count injection are already in Note 170a §2 and related earlier packing notes. Parity-cylinder counting and first coefficient descent go back to Terras and Everett (the elementary parity bijection is all we need from that theory). For perspective on language constraints, [Dubickas (2009)](https://doi.org/10.1017/S0017089508004655) proves the usual linear subword-complexity lower bound for a nonperiodic positive trajectory; the October 2026 [De Jesús preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7662483) explicitly credits Dubickas and Pham for its rational extension. The November [rotation-coding paper 216/v1](https://rstation.ai/problems/collatz/papers/216/v1) uses parity-cylinder separation in a different problem, a specified class of rational cycles. We checked the latter manuscripts' relevant statements, not their complete proofs. We do not claim novelty for ballot estimates, coefficient-stopping-time counts, or the elementary complexity bound. The working deduction here is their use with a **two-sided logarithmic barrier** and a summable family of fixed-time injections to obtain (1). A constant barrier at every time would incur an unnecessary growing multiplicity charge.

## 1. All-prefix deterministic packing

Write $T(2v)=v$, $T(2v+1)=3v+2$. For a word of length $m$ record its first $k$ odd departures as $J_k$, and set $\alpha=\log_3 2$, $S_k=J_k-\alpha k$. For $1\le v\le 2^m$, the integer $v-2^m\le0$ has the same first $m$ shortcut parities. The nonpositive integers are closed under $T$, and the difference after $k\le m$ prescribed moves is exactly $3^{J_k}2^{m-k}$. Hence
$$
 T^k(v)\le 2^m 3^{S_k}\qquad(0\le k\le m).                \tag{2}
$$
The comparison at **each** prefix (not just $k=m$) is important. No bound on the additive correction is needed.

Fix an integer threshold shift $r_k\in[1,m]$ for each $1\le k\le m$. Let $B_m(r_1,\ldots,r_m)$ count the binary words satisfying
$$
                  S_k\ge-\alpha r_k\quad(1\le k\le m).    \tag{3}
$$
For a finite distinct segment $\mathcal D$, put $N_j=\#(\mathcal D\cap[1,2^j])$. From consideration at height $2^m$ discard at most its last $m$ sites, so the rest have all $m$ following moves in the segment. If the word of a retained site violates (3) at any $k$, (2) gives $T^k(v)<2^{m-r_k}$. Charge that site to one such violating time (e.g., the first). For each **fixed** $k$ the map to its image is injective on the retained segment because all the sites are distinct. Charge counts at different $k$ need not be disjoint at the image, so keep their sum. The remaining sites have distinct allowed words, by the parity bijection on $1,\ldots,2^m$. We get the exact bound
$$
 \boxed{N_m\le m+\sum_{k=1}^m N_{m-r_k}+B_m(r_1,\ldots,r_m).} \tag{4}
$$
For an invariant set $\mathcal D$ with $T$ injective on it, the same proof has no discarded endpoints and removes the leading $m$. All cardinalities at bounded height are finite even if $\mathcal D$ is infinite. A distinct escaping orbit can alternatively be obtained by passage through finite prefixes.

The old terminal bound follows instead by testing only $k=m$, with high-binomial count at most $O(2^{am}/\sqrt m)$ for any fixed shift. Iterating gives $O(2^{am}/\sqrt m)$ for all distinct paths. Testing all $k$ at a single common shift $r$ incurs the crude coefficient $m$ of $N_{m-r}$: to absorb it requires $r\asymp\log m$. A terminal-weighted ballot count then loses a factor from allowing the endpoint far below the critical line. To avoid both losses we let the shift grow only in the interior and shrink it again near the terminal clock.

## 2. An elementary logarithmic-boundary ballot estimate

We give the probability estimate used here to specify exactly the needed regularity, instead of relying on an unproved survival heuristic. Let $Z_i$ be independent identically distributed, bounded, mean-zero real increments with positive variance. Denote their partial sums by $U_j$. For $h\ge0$, a fixed $L>0$ and $f(j)=L\log(1+j)$ (natural log),
$$
 \boxed{P(U_j\ge-h-f(j)\text{ for }1\le j\le n)\le C_L(h+1)/\sqrt{n+1}.} \tag{5}
$$
The constant may depend on the increment law and $L$, but not on $h,n$. The same holds for $-Z_i$.

First, the flat-boundary estimate $f=0$ is elementary. Start a centered walk at $h$ inside $[0,H]$, $H=\sqrt n\ge1$. If $h\ge H$, the desired bound is trivial. Otherwise stop at its first exit $\tau_H$ from that interval. Its overshoot is bounded by the increment bound $D$. Optional stopping at $\tau_H\wedge N$ in the squared-walk martingale gives a uniform bound $E(\tau_H\wedge N)\ll (H+D)^2$, because the stopped position is bounded. Thus $E\tau_H<\infty$, and optional stopping and bounded convergence give $E U_{\tau_H}^{(h)}=h$ and $\sigma^2 E\tau_H=E[(U_{\tau_H}^{(h)})^2]-h^2$, where the superscript denotes the walk started at $h$. The first equality gives upper-exit probability at most $(h+D)/(H+D)$ by the lower bounds $H$ and $-D$ on the two exit values. The second gives $E\tau_H\ll (h+1)H$ from the overshoot bound and the upper-exit probability. Survival to date $n$ is contained in upper exit or $\tau_H>n$. Markov's inequality proves the flat estimate. The argument permits equality at the boundary, using strict exit.

For (5), let $\tau$ be the first strict crossing below $-h-f(j)$ and $p_n=P(\tau>n)$. Take $k=\lfloor n/2\rfloor$ for $n\ge2$. Conditional on survival to $k$, survival through $n$ requires the independent final $n-k$ increments to stay above the constant boundary $-h-f(n)-U_k$. Applying the flat estimate yields
$$
 p_n\le\frac{C_0}{\sqrt n}E[(U_k+h+f(n)+1)1_{\{\tau>k\}}].
$$
The stopped mean at $\tau\wedge k$ and exit overshoot bound give
$$
 E[U_k1_{\{\tau>k\}}]\le h+D+E f(\tau\wedge k)
      =h+D+\sum_{j=1}^k\big(f(j)-f(j-1)\big)p_{j-1}.
$$
In particular
$$
 p_n\le\frac{C_0}{\sqrt n}\left(2h+D+1+f(n)p_k+
           \sum_{j=1}^k\Delta f(j)p_{j-1}\right).            \tag{6}
$$
For clarity, close induction on $p_n\le A(h+1)/\sqrt{n+1}$ as follows. Choose a fixed $J$ so $C_0\sum_{j>J}\Delta f(j)/\sqrt j<1/8$; this is possible since $\Delta f(j)=O(1/j)$. Choose $n_0$ large so $C_0 f(n)/\sqrt{\lfloor n/2\rfloor+1}<1/8$ for $n\ge n_0$. The induction hypothesis bounds those two tail terms on the right of (6), including the factor $C_0$, by $A(h+1)/4$. The terms with $j\le J$ are bounded by $f(J)$ using $p_j\le1$. Choose $A$ sufficiently large that $C_0(2h+D+1+f(J))\le A(h+1)/4$ for all $h\ge0$, and also $A\ge\sqrt{n_0+1}$. Then $p_n\le A(h+1)/(2\sqrt n)\le A(h+1)/\sqrt{n+1}$ for $n\ge n_0$; the earlier dates are trivial. This proves (5). The proof uses only bounded-increment optional stopping and independence, and specifically works at the irrational Bernoulli slope below.

## 3. The two-sided barrier and the critical word count

Let $a=H_2(\alpha)$ and $\theta=\log(\alpha/(1-\alpha))>0$. Choose a fixed integer $R$ large enough, and at height $2^m$ take
$$
 r_{m,k}=R+2\left\lceil\log_2(1+\min(k,m-k))\right\rceil
                     \quad(1\le k\le m).                    \tag{7}
$$
For all sufficiently large $m$ these shifts lie in $[1,m]$. For integer controls at small levels we cap at $m$. Two properties of (7) are crucial:
$$
 \sum_{k=1}^m 2^{-a r_{m,k}}\le 2^{1-aR}\sum_{d=0}^{\infty}(d+1)^{-2a},\qquad
 \max_k r_{m,k}=O(\log m).                                  \tag{8}
$$
Since $2a>1$, take $R$ so the upper bound in (8) is at most $1/4$. The endpoint shift is just $R$. Let $B_m$ denote the allowed word count (3) for these thresholds.

Under the auxiliary Bernoulli probability making each bit odd with probability $\alpha$, $S_k=J_k-\alpha k$ is a centered walk with bounded increments, and a particular word has probability $2^{-am}e^{\theta S_m}$. Put $h=\alpha(R+2)$ and $f(j)=2\alpha\log_2(1+j)$. The survival boundary in (3) is at least $-h-f(\min(k,m-k))$, and $S_m\ge-\alpha R\ge-h$. Partition surviving paths by $S_m+h\in[l,l+1)$, $l=0,1,\ldots$.

Split the $m$ increments into three consecutive blocks of lengths within one of $m/3$. In the first block (3) implies the moving-boundary survival event of (5) with buffer $h$. In the last block read the increments backwards with their signs negated. For a reversed length $j$ within that block, $S_{m-j}\ge-h-f(j)$ and $S_m+h<l+1$ imply $S_{m-j}-S_m>-(l+1)-f(j)$. Thus the reversed walk must survive its moving boundary with buffer $l+1$. This is a necessary event involving **only** the final block, even though it was derived using the endpoint interval. By (5) the two independent outer-block events have probabilities at most $C(h+1)/\sqrt m$ and $C(l+2)/\sqrt m$. Conditional on both outer blocks, the middle block must have its sum in a specified interval of length one. A binomial point mass is uniformly $O(m^{-1/2})$ at the fixed parameter $\alpha$ by Stirling's formula; such an interval contains at most two lattice points. Consequently
$$
 P_\alpha(\text{survival},\ S_m+h\in[l,l+1))
                      \ll (h+1)(l+2)m^{-3/2}.
$$
Multiply by the word-count likelihood $2^{am}e^{-\theta S_m}\le 2^{am}e^{\theta h-\theta l}$ and sum over $l\ge0$. The exponential series is finite and $h$ is fixed. We obtain
$$
                         \boxed{B_m\ll 2^{am} m^{-3/2}.}    \tag{9}
$$
In contrast, keeping a large negative shift at the final clock would pay an exponential likelihood cost in that shift. Here the summable fixed-time injections (8) and the endpoint ballot bound (9) hold simultaneously. The probability calculation counts formal parity words; it never treats the bit sequence of a fixed positive integer as random.

## 4. Closing the deterministic induction

Put $F_m=2^{am}(m+1)^{-3/2}$. For $r_k=r_{m,k}$, (8) implies for all large $m$
$$
 \sum_{k=1}^m F_{m-r_k}/F_m
 =\sum_{k=1}^m 2^{-ar_k}\left(\frac{m+1}{m-r_k+1}\right)^{3/2}
 \le 1/2,
$$
since $\max_k r_k=O(\log m)$ and the ratio in parentheses to the power $3/2$ is eventually at most two. The inhomogeneous contribution $m+B_m$ in (4) is at most a fixed constant times $F_m$ by (9). Induction from the trivial bounds $N_j\le2^j$ at the finitely many earlier heights now gives $N_m\ll F_m$, uniformly over all distinct segments and all injective invariant sets. Rounding an arbitrary $X\ge2$ upward to its next power of two proves (1). This improvement uses no numerical estimate for the onset of (5) or (9), so its implied constant may be large.

Some consequences:

* The maximum $M_N$ of the first $N$ consecutive distinct shortcut sites of **any** positive orbit obeys
  $$M_N\gg N^{1/a}(\log N)^{3/(2a)}\qquad(N\to\infty),$$
  with an absolute constant. Invert the eventually increasing function $X^a/(\log X)^{3/2}$, or substitute this expression times a sufficiently small constant in (1). Numerically the exponents are $1/a\approx1.05268$ and $3/(2a)\approx1.57902$. Thus a hypothetical escape with $T^j(s)=O((j+1)^{1/a})$ is impossible; more generally a little-oh upper bound relative to the displayed scale is impossible. This controls the maximum up to time $N$, not each individual landing.
* For a distinct visited set, integrating the counting bound gives the uniform high-height reciprocal tail
  $$\sum_{v\in\mathcal D,\ v>X}\frac1v\ll\frac{X^{a-1}}{(\log X)^{3/2}}.$$
  This also bounds the high-height logarithmic correction loss and tail of the distinct-product moment in Notes 170a–c, with a better asymptotic logarithmic factor than terminal-count packing. It does not supply a sharper explicit numerical product gap at present. An entire eventual periodic visited set can be read as one consecutive distinct list up to its first repeat. A union of disjoint whole escaping rays and cycles with no mergers is covered by the injective-set case, even for infinitely many components.
* For future minima in a dyadic shell $(2^{m-1},2^m]$ (positive sites which never subsequently fall below themselves), (2) itself forces $S_k>-\alpha$ for all $k\le m$. The same three-block estimate with the flat boundary gives $O(2^{am}m^{-3/2})$ such sites, without a recurrence. This is the usual stopping-time type word bound; the new induction extends the scale to **all** distinct visited sites, including those that will later descend or have already climbed above the shell.

## 5. Language-sensitive obstruction for a slow escape

The argument also retains actual parity factors. On an escaping orbit let $\mathcal L_m$ be all its length-$m$ binary factors, and let $B_m^{\mathcal L}$ count only those satisfying (3). In (4) use this count instead of the full word count. Suppose for some finite $d>0$ the escape satisfies $T^j(s)\le C_s(j+1)^d$ for all $j$. Because its sites are distinct, $N_m\gg_s 2^{m/d}$. For any $0<\eta<1/d$, take (7) with the coefficient two replaced by a fixed positive integer $K>1/\eta$. Choose $R$ sufficiently large that $2^{1-\eta R}\sum_{d'\ge0}(1+d')^{-\eta K}<1/2$. The recurrence now absorbs its shifted terms at the test scale $2^{\eta m}$. If $\limsup_m m^{-1}\log_2 B_m^{\mathcal L}<\eta$ (zero count interpreted as logarithm $-\infty$), then $B_m^{\mathcal L}\ll2^{\eta m}$ and induction in (4) yields $N_m\ll2^{\eta m}$, a contradiction. Thus for these fixed barriers
$$
                 \limsup_{m\to\infty}\frac{\log_2 B_m^{\mathcal L}}m\ge\eta. \tag{10}
$$
The count here is not merely of arbitrary words or factors of a uniformly random sequence: it consists of actual factors of the individual orbit with **all prefix odd counts above the logarithmic barrier**, and a terminal count $J_m\ge\alpha(m-R)$. This demands a large supply of high-odd-count factors for a polynomially bounded escape. In particular zero topological entropy of the parity orbit closure is incompatible with any polynomial upper growth bound. Conversely an arbitrary escape need not have such a polynomial bound, and (10) supplies no upper restriction on the complexity of its factors. This is distinct from the classical linear lower bound on all factors and from the sampled Hankel results in Notes 174j–m.

There is also a measure-theoretic necessary consequence of (10). Let $X_w$ be the compact one-sided shift orbit closure of the actual parity word. It supports an invariant probability $\mu$ satisfying
$$
                       \mu([1])\ge\alpha,\qquad h_\mu(\sigma)\ge (\log2)/d. \tag{11}
$$
For a self-contained derivation, fix $\eta<1/d$ and take a sequence of lengths from (10) with $\log B_m^{\mathcal L}\ge(\eta-o(1))m\log2$. Choose one shifted orbit word for every allowed factor, and let $\nu_m$ be uniform on them. Let $\mathcal P$ be the partition by first bit and $\mathcal P^j$ its length-$j$ block refinement. Then $H_{\nu_m}(\mathcal P^m)=\log B_m^{\mathcal L}$. The Cesàro averages $\bar\nu_m=m^{-1}\sum_{i=0}^{m-1}\sigma_*^i\nu_m$ have weak subsequential limits which are shift invariant (the initial and final terms differ by $O(1/m)$). Their one-bit odd mass is at least $\alpha(1-R/m)$. For each fixed $\ell$, partition the first $m$ bits into successive $\ell$-blocks for each of the $\ell$ possible offsets, leaving at most $2\ell$ singleton positions per offset. Subadditivity of entropy, followed by summing offsets and concavity of entropy, gives
$$
 \frac{H_{\nu_m}(\mathcal P^m)}m\le
 \frac{H_{\bar\nu_m}(\mathcal P^\ell)}\ell+\frac{2\ell\log2}{m}.
$$
Passing to a weak limit uses continuity of the probabilities of the finitely many clopen cylinders and of their entropy. Thus the limit has one-bit odd mass at least $\alpha$ and every normalized finite block entropy at least $\eta\log2$. The entropy rate is the infimum of these block entropies for an invariant measure. Finally let $\eta\uparrow1/d$ and take another weak limit, preserving those same finite inequalities, to get (11). As $\alpha>1/2$, the entropy of the one-bit marginal is at most $a\log2$; this recovers $d\ge1/a$, while (1) excludes its pure polynomial boundary. The measure in (11) is on the symbolic orbit closure, not a stationary distribution of positive integers. No claim about the existence of an escape with this measure is made.

## 6. Exact controls and limitations

Run `python collatz/checks/prefix-survival-packing.py`. The checker uses integer comparisons $3^{J_k}2^{r_k}\ge2^k$ (no approximation of $\alpha$), enumerates all parity words through length 14 via actual positive representatives, and replays the prefix negative-lift identities. It separately counts the allowed words by dynamic programming over $(k,J_k)$ and tests finite-segment injections and recurrence envelopes on actual paths through their first repeat. It checks both the preliminary constant-shift approach and the stronger two-sided moving barrier, including exact equality conventions (survivors include equality). The latter counts use the cap $r_{m,k}\le m$ for small levels, which is not used in the asymptotic argument. For transparency the terminal-only envelope remains **stronger at all finite heights tested in the initial combined arrays**, through 768 for the constant-shift version and through 256 for the moving-barrier version. Thus the improvement claimed here is asymptotic, not a false claim of a smaller existing numerical certificate. The tests do not prove the moving-boundary probability lemma or the asymptotic induction. These arguments are written working proofs without local Lean or independent mathematical review. Neither the necessary growth bound nor the language obstruction excludes arbitrary escape or extra cycles. Classical Collatz remains unresolved.
