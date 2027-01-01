# A stopping argument for the missing ternary digits

1 January 2027 · Working proof · [Small checks](../checks/carry.js) · [Earlier input B](049-reach.md) · [Log](../LOG.md)

This note gives a proof of the stationary-law input B used in [Note 049](049-reach.md). The same lemma will be useful in constructing cheap inverse paths. It does not decide whether an individual positive integer reaches 1.

**Attribution.** The inverse rule theorem appears in [Skryl, Uniform inverse pressure, §1](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md). We combine the stationary carry argument of [The exact inverse cost and entropy of Collatz paths, §§1–4](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md) with the stopping functional from [A finite proof of the inverse slope bound, §1](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md). We give the argument here because the alignment of two kinds of information matters for this application. In particular §3 uses a bounded martingale in the revealed digits of the initial state. No claim of priority or formal verification is made.

## 1. A lemma for random digit sequences

Use base $q=3^l$, $l\ge1$. A state in $\mathbb Z_3$ is a compatible system of residues, here grouped into base-$q$ digits starting at position zero. The first $h$ digits give the residue modulo $q^h$. Division by a power of two is interpreted by modular inversion. All entropies use natural logs.

Let $(\Lambda,Z)$ be a random probability measure and a state sampled from that measure. The law of this pair is preserved by our process. Thus the pair $(\Lambda_r,Z_r)$ after $r$ steps has that same law. The measure can be constant. It can also be the conditional law of a hidden state given a public record.

Use $\mathcal F_h=\sigma(\Lambda,Z\bmod q^h)$. Suppose a fixed integer $D\ge0$ works in the following conditions for every $r\ge1$.

1. There are a summary $S$ and a noise term $F\in\mathbb Z_3$ for these $r$ steps. Their joint conditional law given $(\Lambda,Z)$ uses only $\mathcal F_{r+D}$. That is, they are independent of all remaining digits given this information.
2. Write $\mathcal G_h=\sigma(\mathcal F_h,S,F\bmod q^h)$ for $h\ge r+D$. The output has the form
$$Z_r=q^{-r}u(Z+F-B)$$
where $u$ is a unit, the division is exact and $u,B,\Lambda_r$ are determined by $\mathcal G_h$. Thus $\mathcal G_h$ also determines $Z_r\bmod q^{h-r}$.
3. For some constants $c>1,\gamma>0$ and all sufficiently large $r$ the chain rule leaves at least $\gamma r$ nats in the high digits of the noise. More precisely let $U_h$ be the entropy of the conditional distribution of digit $h$ of $F$ given $\mathcal G_h$, a random variable. Require
$$
\sum_{h=r+D}^{\lfloor cr\rfloor-1}
\mathbb E[U_h\mid\mathcal F_{r+D}]\ge\gamma r
\quad\text{almost surely}. \tag{1}
$$
By condition 1 the added input digits beyond position $r+D-1$ have no effect on these noise laws.

**Conclusion.** Almost surely $\Lambda$ has independent uniform digits from position $D$ onward conditional on its first $D$ digits. In particular when $D=0$ the random measure itself is uniform almost surely.

## 2. A finite stopping problem

Let $P_{h,k}$ denote the conditional distribution given $\mathcal F_h$ of the $k$ digits of $Z$ starting at position $h$. Use $Q_{h,k}$ for the same window of $F$ given $\mathcal G_h$. Conditional on $\mathcal G_h$ the two windows are independent with these laws by condition 1. The output window starting at $h-r$ has the convolution law $P_{h,k}*Q_{h,k}$ on $\mathbb Z/q^k$ up to an affine permutation by a unit. This follows from condition 2 since the carry from the lower digits is known.

For a law $p$ on $k$ digits let $p_0$ be its first digit law and $p_a$ its remaining law conditional on first digit $a$. Put $b(v)=\sum_a(v(a)-1/q)^2$. Define
$$
V_1(p)=b(p_0),\qquad
V_{k+1}(p)=\max\left\{b(p_0),\sum_a p_0(a)V_k(p_a)\right\}
$$
where in the second formula $p$ has $k+1$ digits. This is the best expected squared bias if we can score the next digit now, or reveal it and try at a later position within the window.

Each $V_k$ lies in $[0,1]$, is continuous and convex, and is unchanged by affine unit permutations. For convexity mix each conditional law using weights proportional to its parent masses, then use induction and take the maximum. Terms with zero parent mass vanish continuously. An affine unit permutation permutes the first digits and acts by another affine unit permutation on each remaining fiber. A longer window allows all earlier stopping strategies, so the values increase with window length.

Write $W_{h,k}=V_k(P_{h,k})$ and $e_{h,k}=\mathbb E H(P_{h,k})$. Convolution mixes translations. Conditioning down from $\mathcal G_h$ to $(\Lambda_r,Z_r\bmod q^{h-r})$ mixes again. Applying convexity of $V_k$, concavity of entropy and stationarity gives
$$
\mathbb E W_{h-r,k}\le\mathbb E W_{h,k},\qquad
0\le\mathbb E[H(P_{h,k}*Q_{h,k})-H(P_{h,k})]\le e_{h-r,k}-e_{h,k}. \tag{2}
$$
In particular the means of $W_{h,k}$ are nondecreasing in $h\ge D$, and the entropies $e_{h,k}$ are nonincreasing there.

## 3. A conserved conditional expectation

Take the pointwise limit $W_h=\lim_{k\to\infty}W_{h,k}$ before averaging. Monotone convergence in the recursion gives
$$
W_h=\max\{b(P_{h,1}),\mathbb E[W_{h+1}\mid\mathcal F_h]\}.
$$
Thus $W_h$ is a bounded supermartingale in the number of digits revealed. For $h\ge D$ its means are also nondecreasing by (2), so all equal a constant $v$. The nonnegative difference $W_h-\mathbb E[W_{h+1}\mid\mathcal F_h]$ has mean zero. Hence $W_h$ is a martingale there. Moreover,
$$
\sup_{h\ge D}\mathbb E[W_h-W_{h,k}]
\le v-\mathbb E W_{D,k}\longrightarrow0. \tag{3}
$$

Fix $k$ and apply (2) to windows of length $k+1$. For $h\ge r+D+\lceil\sqrt r\rceil$ the upper bound for the expected entropy gain tends uniformly to zero as $r\to\infty$, since the monotone sequence $e_{h,k+1}$ converges.

For two distributions $p,s$ on $k+1$ digits, zero entropy gain under convolution means all translates of $p$ by the support of $s$ coincide, by strict concavity. If $H(s_0)>0$, two shifts differ by a number not divisible by $q$. Since $q$ is a prime power, the cyclic subgroup generated by this difference contains every multiple of $q$. Thus conditional on each first digit of positive mass, the remaining $k$ digits under $p$ are uniform. It follows that
$$
H(s_0)\sum_a p_0(a)V_k(p_a)
$$
vanishes whenever the entropy gain vanishes. This is a bounded continuous function on a compact pair of simplices. Its expectation tends to zero whenever the expected gain does, by bounding it separately on small gains and their complement.

Apply this to $p=P_{h,k+1},s=Q_{h,k+1}$. Given $\mathcal G_h$ the conditional mean of $W_{h+1,k}$ is exactly the sum above, since the next hidden digit has law $p_0$. We deduce $\mathbb E[U_hW_{h+1,k}]=o(1)$ uniformly in the indicated range. By (3) and $U_h\le\ln q$ this also holds for $W_{h+1}$, taking the large-$r$ limit first at fixed $k$.

For each $h\ge r+D$, condition 1 makes $U_h$ independent of the higher digits of $Z$ given $\mathcal F_{r+D}$. The martingale identity now gives
$$
\mathbb E[U_hW_{h+1}]=\mathbb E[U_hW_{r+D}].
$$
Sum over (1). The right side summed is at least $\gamma r v$. The first $O(\sqrt r)$ terms on the left are bounded by $\ln q$ each, and the others total $o(r)$. Thus $v=0$. In particular $b(P_{h,1})=0$ almost surely for every $h\ge D$. This proves the conclusion by successive conditioning.

## 4. Application to the legal inverse rules

Take $q=3$. Write $U=\mathbb Z_3^\times$. At $x\in U$ choose a legal label $e\le M$ and move to $(2^ex-1)/3\in U$. As in input B assume $M\ge6$, every legal choice up to the cap has positive probability, and the rule depends only on $x\bmod3^{D+1}$, with $D\ge1$ fixed.

There is a stationary probability $\mu$ on $U$. Indeed the transition operator takes continuous functions to continuous functions by the finite cylinder rule. A subsequential weak limit of average laws exists by compactness and is stationary by telescoping. Apply §1 to $Z\sim\mu$ and the constant measure $\Lambda=\mu$.

For $r$ labels put $s_j=e_1+\dots+e_j$. Take
$$
S=s_r,\quad F=-\sum_{j=1}^r 3^{j-1}2^{-s_j},\quad
u=2^S,\quad B=0.
$$
The label choices use only $Z\bmod3^{r+D}$ and fresh randomness. Direct iteration gives the required formula, and $F\equiv-Z\bmod3^r$.

At every state at least two labels among the first six are legal. The minimum one-step entropy $\xi$ is positive by finiteness of the rule. Given $\mathcal F_{r+D}$ the labels therefore have joint entropy at least $\xi r$. The pair $(S,F\bmod3^{cr})$ for $c=M+2$ recovers them. Indeed $-2^S F$ is a positive integer below $3^r2^{Mr}$, and removing the last term recursively recovers the labels as in [Note 052, §4](052-holes.md). Revealing $S$ costs at most $\ln(Mr+1)$. Given $S$ and the initial low digits, the first $r+D$ noise digits cost at most $D\ln3$. Thus the chain rule gives (1) with $\gamma=\xi/2$ for large $r$.

Consequently every stationary law has uniform higher digits given the first $D$. Its depth-$D$ marginal is stationary for the finite transition matrix that supplies one extra uniform digit and then applies the rule. The $D$th power of this matrix is positive. From any source residue choose a legal list of $D$ labels at a lift. Pull back any desired terminal unit by applying $v\mapsto(3v+1)/2^e$ in reverse order. This gives a source with the original $D$ digits since each pullback contracts differences by a factor of three in the ternary metric. Every projected edge has positive probability in the matrix.

A positive power gives a unique stationary vector with strictly positive entries. The uniform tails give uniqueness of $\mu$. The Cesàro averages of expectations of each continuous function converge to its stationary integral uniformly over starting units. Otherwise a sequence of violating roots and growing horizons would give a different stationary law by the same compactness and telescoping argument. This proves input B.

## 5. Checks and remaining work

Run **node collatz/checks/carry.js**. The first calculation chooses uniformly among the legal labels through six. For $1\le D\le5$ it builds the finite transition matrix by counting the six equiprobable choices per row, verifies the uniform stationary vector in this example and checks that the $D$th power has full support. The second calculation uses exact fractions for mass times the stopping value on two trits. All 511 nonempty support sets with uniform weights pass the indicated convexity test and all 27,594 affine comparisons agree.

These are finite checks on the construction. The argument for arbitrary precision is in §§1–4. The other required ingredient is a cheap supply of legal words. The lemma allows a random, updated conditional measure precisely to handle that setting.
