# Uniform local gain tails and the multiplicity of first-crossing witnesses

1 January 2027 · [Exact checks](../checks/reverse-gain-overlap.py) · [Log](../LOG.md)

The inverse gain tail from [Note 174f](174f-reverse-gain-tail.md) admits a much stronger elementary overlap estimate. The global quadratic lower bound is already in the literature; the purpose here is to prove explicit **relative** bounds simultaneously on ternary cylinders of growing precision, and a uniform bound on all moments of the number of witnesses. Neither gives the needed all-positive-integer pointwise bound.

## 1. Setting and attribution

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$, and its legal inverses $E(z)=2z$, $O(z)=(2z-1)/3$ (when $z\equiv2\pmod3$). A word with $j_i$ odd inverse letters in its first $i$ steps has gain $g_i=3^{j_i}/2^i$, where $g_0=1$. Its endpoint has the affine expression
$$
 x_i=\frac{z-\frac13\sum_{1\le k\le i,\;k\text{ odd inverse}}g_k}{g_i}. \tag{1}
$$
The legal targets comprise a single cylinder modulo $3^{j_i}$. On that cylinder the endpoint is uniform in $\mathbb Z_3$ for Haar-uniform targets, because changing the free coordinate by $u$ changes the endpoint by $2^iu$. Write $\pi$ for normalized Haar probability and $G(z)=\sup_w g_w$ over legal finite words, including the empty word.

**Literature correction to the scope of Note 174f:** The global quadratic lower, not just upper, is prior work; see [Weaver, rStation Paper 207/v1, §3](https://rstation.ai/problems/collatz/papers/207/v1) using the shell-moment bound of [Paper 146/v1](https://rstation.ai/problems/collatz/papers/146/v1). [Paper 219/v1, §3](https://rstation.ai/problems/collatz/papers/219/v1) and [Discussion 94, revision 2](https://rstation.ai/r/collatz/posts/94) report an exact global quadratic asymptotic and a fixed-class asymptotic given by the squared-gain biased law. The discussion attachment itself could not be retrieved in this run, so its full proof has not been independently replayed. See also [Papers 177/v1](https://rstation.ai/problems/collatz/papers/177/v1) and [178/v1](https://rstation.ai/problems/collatz/papers/178/v1) for the upper bound and transfer to integers. The global bound, biased series law, fixed-class asymptotic, and entropy dimension are not claimed as new. The following proof adapts the cylinder overlap argument of [Note 130, §3](130-arrival-mass.md) to the first strict gain crossing, with an exponential budget tail and ordered multigrade moments. This is an independent quantitative working derivation, not a priority claim about all related work.

Fix $D\ge1$. Count every legal word at $z$ whose gain first strictly exceeds $D$ at its final step; call this count $N_D(z)$ (possibly infinite initially). This word collection is prefix-free as abstract binary strings, ends in $O$, and has final gain in $(D,3D/2]$. In particular $\{G>D\}=\{N_D\ge1\}$.

Let $P_2$ be iid binary letters with probabilities $P_2(E)=1/4$, $P_2(O)=3/4$. For a word of length $t$ and grade (odd count) $j$,
$$
 P_2(w)=3^j/4^t=g_t^2\,3^{-j}. \tag{2}
$$
Its log-gain has positive drift $(3/4)\log3-\log2>0$, so the first crossing of any finite threshold occurs almost surely. The expected number of legal first crossings lies between $4/(9D^2)$ and $1/D^2$, and in particular $\pi(G>D)\le D^{-2}$.

For a precision $p\ge1$ and residue $r$, let $F_p(r)$ be the sum of $g_w^2$ over all words ending at their $p$th odd inverse, legal on $C=r+3^p\mathbb Z_3$. For $p=0$ take $F_0=1$ with just the empty word. Each word has a unique such legality class. These sums are finite since summing over all gap patterns $e_1,\ldots,e_p\ge1$ gives $(\sum_{e\ge1}9/4^e)^p=3^p$. We prove, for the **whole range** $D\ge(3/2)^p$,
$$
 \boxed{\frac{2F_p(r)}{165D^2}\ \le\ \pi(G>D\mid C)\ \le\ \frac{F_p(r)}{D^2}.} \tag{3}
$$
In addition there are absolute constants $c,C_0>0$ such that for every integer $m\ge1$ throughout the same range,
$$
 \boxed{\pi(N_D\ge m\mid C)\le C_0 F_p(r)D^{-2}e^{-c\sqrt m}.} \tag{4}
$$
The constants in (3) need not be optimal. If $F_p=0$ both sides vanish. The range ensures no crossing is possible until more than $p$ odd steps. The proof below works for real $D$ and includes arbitrarily large precision $p$ as $D$ grows.

## 2. Stopped potential budget, also after conditioning

For a $P_2$ continuation started at any deterministic normalized gain $0<M_0\le1$, let $M_i$ be the normalized gain after $i$ letters, $\tau$ its first strict crossing of 1. Every stopped gain is at most $3/2$. The expected multiplier is $5/4$, hence summing stopped increments through finite $n$ gives
$$
 E_2 M_{n\wedge\tau}-M_0=\tfrac14 E_2\sum_{0\le i<n\wedge\tau}M_i.
$$
Thus for $A=\sum_{i<\tau}M_i$ one has $E_2 A\le6$, uniformly in the initial state. Expand $A^k$ into ordered nondecreasing time indices with multiplicity at most $k!$. At the first index the process is still alive, and the sum over subsequent indices, allowing equal indices, conditionally has expected ordered weight at most $6^{k-1}$ by induction and the Markov property. The same argument with a finite horizon and then monotone convergence avoids any moment assumption. It follows that $E_2 A^k\le k!6^k$ and $E_2 e^{A/12}\le2$.

For each full crossing word put $Q=D^{-1}\sum_{i\text{ odd inverse}}g_i$. At its cut after precisely $p$ odd steps, the prefix has $g_w\le(3/2)^p\le D$, and its normalized odd sum is at most $D^{-1}\sum_{j=1}^p(3/2)^j\le3$. The continuation, started at $M_0=g_w/D$, contributes at most $A+3/2$ to $Q$. In particular its expected contribution is at most $7.5$ and $E_2 e^{Q/12}\le 2e^{3/8}$ for this fixed cut with its fresh independent continuation. These hold for every fixed cut word, not just average cuts.

Define $N_{D,R}$ by retaining the crossings with $Q\le R$. Each first crossing decomposes uniquely at this cut, and on its legality cylinder $C$ the cut endpoint has free Haar law. For each cut, divide the threshold by $g_w$, use (2) on the continuation, and sum over cuts. The continuation final gains are between $D/g_w$ and $3D/(2g_w)$; the lower endpoint is strict. The resulting count identities give
$$
 E_\pi[N_D\mid C]\le F_p(r)D^{-2},\qquad
 E_\pi[N_D-N_{D,R}\mid C]\le 2e^{3/8-R/12} F_p(r)D^{-2}. \tag{5}
$$
For $R=18$ Markov's inequality retains at least half the tilted continuation probability (continuation budget at most 15). Each retained continuation's Haar weight is at least $4g_w^2/(9D^2)$ times its tilted probability. Thus
$$
 E_\pi[N_{D,18}\mid C]\ge\frac{2F_p(r)}{9D^2}.\tag{6}
$$
The upper bound in (3) follows from (5). Overlap among cut words was not assumed absent; all expectations here count multiplicity.

## 3. Conditional overlap estimate

Fix a retained first crossing $u$ of grade $j$ and condition on its legality cylinder $C_u$ (within any coarse $C$ it meets). Another retained first crossing of grade at least $j$ has a unique prefix ending at its $j$th odd inverse; call the length of this prefix $t$. Its legality class of precision $j$ must equal $C_u$. Write $L=D2^t/3^j$. The first crossing $u$ supplies the unique possible terminal clock for this grade, with $L=\lambda\in[2/3,1)$. The other prefixes have $L=2^s\lambda$, $s\ge0$: there can be none earlier as every prefix gain is at most $3D/2$. For $s=0$ the prefix must itself be terminal; for $s\ge1$ it is nonterminal.

At a fixed clock $t$ choose a sufficiently large positive lift $z$ of $C_u$. There are only finitely many prefixes at this clock. Their legal endpoints are odd integers, distinct for distinct prefixes because $T$ determines the whole length-$t$ history from the endpoint. By (1) and $Q\le R$ for their full crossing, their endpoints lie in
$$
 [z/g_t-RL/3,\ z/g_t].
$$
Odd spacing gives at most $RL/6+1\le (R+9)L/6$ possible prefixes, as $L\ge2/3$. If such a prefix is nonterminal, conditioning on $C_u$ leaves a uniform endpoint, and the expected number of further legal first crossings is at most $L^{-2}$ by (2), even without retaining the budget. Terminal prefixes contribute exactly 1 each. Consequently the conditional expected number of all retained crossings of grade at least $j$, including $u$, is at most
$$
 K_R=\frac{13(R+9)}{36},\qquad
 \frac{R+9}{6}\left(\lambda+\sum_{s\ge1}\frac1{2^s\lambda}\right)\le K_R. \tag{7}
$$
Here $\lambda+1/\lambda\le13/6$ over $[2/3,1)$. No distribution of the prefix endpoints is assumed; the count follows solely from spacing and the deterministic map. In conditional counting, the uniform law in a prefix endpoint is unaffected by $u$ because both prefixes have the *same* legality class.

For the second moment count ordered pairs by grade: equal-grade pairs count once, strictly higher grades twice. The same estimate, replacing $\lambda+1/\lambda$ by $\lambda+2/\lambda\le11/3$, gives
$$
 E_\pi[N_{D,R}^2\mid C]\le \frac{11(R+9)}{18} E_\pi[N_{D,R}\mid C]. \tag{8}
$$
Indeed every retained crossing has grade greater than $p$, so $C_u$ is contained in the coarse conditioning cylinder if they intersect. Conditional estimates (7) and (8) can be summed first over finite collections, before monotone convergence. With $R=18$ the factor in (8) is $33/2\le55/3$. Cauchy–Schwarz and (6) therefore prove the lower bound in (3): the probability that a retained crossing exists is at least $(2/9)/(55/3)$ times $F_p/D^2$. For $p=0$ this also removes the square-root logarithmic loss in Note 174f's elementary global lower. In the literature the global asymptotic is stronger.

## 4. Higher moments without independence

Expand the $k$th power of the retained count and order tuples by nondecreasing grades, allowing repetition. There are at most $k!$ permutations for each ordered tuple. Every compatible tuple of legality cylinders is nested, and its intersection is exactly the deepest cylinder. Conditional on the preceding tuple the target is uniform there; (7) bounds the mean number of possible next extensions of nondecreasing grade by $K_R$. Iterating the innermost sum gives, first for finite families and then by monotone convergence,
$$
 E_\pi[N_{D,R}^k\mid C]\le k!K_R^{k-1} E_\pi[N_{D,R}\mid C],\quad k\ge1. \tag{9}
$$
In particular $E_\pi[e^{N_{D,R}/(2K_R)}-1\mid C]\le E_\pi[N_{D,R}\mid C]/K_R$. For $m\ge1$ take $R=18+\lceil\sqrt m\rceil$. The event $N_D\ge m$ is contained in the union of the event of a discarded crossing and $N_{D,R}\ge m$. From (5) and (9) it has probability at most
$$
 \frac{F_p(r)}{D^2}\left(2e^{3/8-R/12}+\frac{1}{K_R(e^{m/(2K_R)}-1)}\right). \tag{10}
$$
As $K_R=O(1+\sqrt m)$, the bracket is bounded by $C_0 e^{-c\sqrt m}$ for absolute constants (enlarge $C_0$ on any bounded initial range). This proves (4), and in particular $N_D$ is Haar-almost surely finite. All raw positive integer moments satisfy $E_\pi[N_D^k\mid C]\le C_k F_p(r)/D^2$, by summation of (4). Conditional on $G>D$ in any cylinder with positive $F_p$, (3) cancels the rarity factor so that the conditional count has a uniform stretched-exponential tail. No independence between witnesses is invoked.

## 5. Exact tilted prefix law, and localization

Write $\mu_*$ for the law on $\mathbb Z_3$ of the convergent series $\sum_{i\ge1}3^{i-1}2^{-H_i}$, with $H_i=e_1+\cdots+e_i$ and independent gaps $P_2(e)=3/4^e$, $e\ge1$. This is the target of the infinite $P_2$ word: the affine recurrence (1) determines the cylinder after each $p$ odds, with residue given by the partial series. The mass of a cut word is $g_w^2 3^{-p}$ by (2); the disjoint cut-word events on bit space have total probability 1. Hence $\mu_*(C)=3^{-p}F_p(r)$ and $F_p$ is a mean-one Haar martingale (cylinder density of the consistent biased measure).

The gain-weighted measure
$$
 \eta_D(B)=\int_B \sum_{u\;\mathrm{first\ crossing}}g_u^2\,1_{C_u}(z)\,d\pi(z)
$$
has total mass 1 by prefix-freeness and (2). If $D\ge(3/2)^p$, the first crossing necessarily extends the entire cut after $p$ odds; summing the probability of all tilted continuations gives $\eta_D(C)=\mu_*(C)$ **exactly** at precision $p$. In addition (3), summed over disjoint cylinders, now gives the abstract comparison uniformly for *any* union $B$ at that precision:
$$
 \frac2{165}\mu_*(B)\le D^2\pi(G>D,\ z\in B)\le\mu_*(B). \tag{11}
$$
This controls relative error in the sense of fixed multiplicative constants, even for cylinders whose biased mass is very small, as opposed to an additive approximation at fixed precision. The actual first-crossing weighted density is between $D^2N_D$ and $(9/4)D^2N_D$ on its support; (3)–(4) also give uniform moments of its Radon–Nikodym ratio against the normalized Haar conditional law on $G>D$. They do not bound the density pointwise by an absolute constant.

One consequence is a finite-depth concentration on few ternary classes. The expected gap is $4/3$ and for every $\delta>0$ the probability that $H_p>(4/3+\delta)p$ is exponentially small in $p$ (Chernoff, since the gap has a moment generating function near zero). There are at most $\binom{\lfloor(4/3+\delta)p\rfloor}{p}$ possible positive gap patterns up to that sum. Thus for any $\epsilon>0$, choosing $\delta$ small, there is a union of at most $\exp((s+\epsilon)p)$ such classes for sufficiently large $p$, where
$$
 s=\tfrac43\log4-\log3,\qquad s/\log3\approx0.68247934.
$$
By (11), after division by $\pi(G>D)$, the high-gain conditional Haar law puts all but $O(e^{-c_\epsilon p})$ of its mass on this union for every $D\ge(3/2)^p$. This is the standard biased entropy-cover exponent (compare [rStation Paper 9/v1](https://rstation.ai/problems/collatz/papers/9/v1)); we use it here only as a finite-depth consequence of the relative comparison. Independently, under the tilted bit law the gain diverges by the strong law, and every nested prefix remains legal at the series target, so $\mu_*(G=\infty)=1$. Haar gives that event zero mass by (3) at $p=0$ and $D\to\infty$.

## 6. Exact checks and limitation

Run `python collatz/checks/reverse-gain-overlap.py`. The checker computes rational biased digit tables to depth 6 using the full modular period of $2$; all masses, marginals and first-step recurrence identities agree over 132,860 convolution terms. It tests cover cardinalities and mass lower bounds for 170 gap words. A separate inverse-word recursion through clock 22 enumerates 118,978 terminal crossings across six thresholds ($1,3/2,9/4,27/8,4,8$), visiting 1,145,798 prefix states. For every corresponding coarse class it measures the truncated union and raw moments exactly using nested cylinder summation; 2,484 conditional moment inequalities through fifth order pass (orders 2–5, budgets 2, 5 and 18), as do all upper-count comparisons. The finite cutoff may miss all crossings in some classes: the resulting lower ratios are **not** tests against the infinite lower bound. The code also checks 56,876 prefix/group endpoint records at $D=9/4,4$, $R=5$, directly comparing distinct odd endpoints on large lifts with the interval in §3 and summing the group bounds from (7). Separate exact stopped-potential dynamics through 48–96 steps verify moment bounds through order four on 7,317 states. These are algebra and finite enumeration checks, not formal certification of the infinite argument. No Lean executable was available in this run.

For positive integer $z$, (1) and positivity of every legal endpoint imply $g_w\le z$ and hence $G(z)\le z$. To rule out escape one would need the strict *pointwise* improvement $G(z)=o(z)$, by the escape criterion of Note 174f (using its stated distinct-path correction bound). Relative local Haar tail estimates, even on growing precision $p\lesssim\log D$, do not imply such an improvement: there may be a positive integer in a rare cylinder, and the Haar conditional probability in that cylinder cannot distinguish a particular integer. The biased measure is supported on infinite-gain ternary targets, none of which is a positive integer. The exceptional orbit-scale comparison and exclusion of nontrivial cycles remain unresolved. No proof of Collatz, counterexample, or independent complete formal verification is claimed.
