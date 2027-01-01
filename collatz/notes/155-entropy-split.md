# How much inverse-word information is visible in the ternary root?

1 January 2027 · Working proof · [Finite checks](../checks/entropy-split.js) · [Log](../LOG.md)

An inverse path with $k$ odd steps specifies one residue modulo $3^k$. Many paths can demand the same residue. How large can a family of such paths be when we prescribe the allowed choices separately in successive blocks?

We give a stationary-process proof of the weighted inverse-block estimate used in [Note 145 §3](145-width.md), [Note 151 §4](151-level-mass.md) and [Note 153 §3](153-first-drop.md). The intermediate result is an entropy identity for a stationary **dependent** sequence of choices. In that identity the information rate visible in the ternary digits is the smaller of the information supplied by the choices and the capacity of the digits.

**Attribution and scope.** The counting estimates below are the shortcut-word case of [Plasma AI L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md). We use the translation and consecutive-digit ideas of its [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof.md). Related sources cited there are [Garcia-Labiad](https://doi.org/10.5281/zenodo.24295035) and [singletaps](https://doi.org/10.5281/zenodo.25312361). The argument here uses the ordinary stationary law of two neighboring strings of choices to get the two small mutual informations. It gives a way to check the estimate without taking that manuscript theorem as a premise. No claim of priority or formal verification is intended.

## 1. The two statements

All logs and entropies use bits. A reverse shortcut bit 0 doubles the current site. A bit 1 takes $z$ to $(2z-1)/3$ if integral. For a word $w$ of length $e$ with ones at $a_1<\cdots<a_k$ numbered from 1, put
$$
       Y(w)=\sum_{j=1}^k3^{j-1}2^{-a_j},\qquad \theta=\log 3 .
$$
Work in the ternary integers, equivalently with compatible residues at every power of three. The path is legal at $z$ exactly when $z\equiv Y(w)\pmod{3^k}$, by successive substitution. Its output is $2^e3^{-k}(z-Y(w))$. Concatenation obeys
$$
                Y(wv)=Y(w)+3^k2^{-e}Y(v).                            \tag{1}
$$

**Counting statement.** In a finite ordered list of alphabets, alphabet $i$ contains distinct words of the same length $e_i\ge1$ with the same count $0\le k_i\le K$. Give each alphabet a vector of nonnegative weights $w_i$. Let $F(u)$ sum the products of these weights over concatenations legal at $u$ modulo $3^{\sum k_i}$. With $D=\sum e_i$, uniformly at fixed $K$ and fixed $q>1$,
$$
 \begin{aligned}
 \sum_u F(u)^q
 &\le 2^{o(D)}\prod_i\max\left\{\sum_a w_i(a)^q,\ 
                         3^{-(q-1)k_i}\Big(\sum_a w_i(a)\Big)^q\right\},\\
 \max_u F(u)
 &\le 2^{o(D)}\prod_i\max\left\{\max_a w_i(a),\
                                    3^{-k_i}\sum_a w_i(a)\right\}.
 \end{aligned}                                                       \tag{2}
$$
In particular each unweighted alphabet of size at most $3^{k_i}$ costs a factor of one in the second product.

**Stationary statement.** Use a two-sided stationary ergodic sequence of pairs $(A_i,W_i)$ from a fixed finite menu. The environment $A_i$ specifies an alphabet as above and may carry auxiliary data. The word $W_i$ belongs to it. No independence is required. Write $\mathcal E$ for the entire environment, $\mathcal P_i$ for $\mathcal E$ together with all choices before $i$, and
$$
 M_{i,j}=\sum_{i\le t<j}k_t,\qquad
 Z_i=Y(W_i)+3^{k_i}2^{-e_i}Z_{i+1}.
$$
If $\bar k=\mathbb E k_0>0$, the recursion uniquely defines $Z_i$ from the future by (1) and the ergodic theorem. Put $Z_i^{[j]}=Z_i\bmod 3^{M_{i,j}}$, determined by the words from $i$ through $j-1$. When $\bar k=0$ every word is all zeros and all finite truncations are trivial.

Set $h=H(W_0\mid\mathcal P_0)$ and $b=H(W_0\mid\mathcal P_0,Z_0)$, setting both to zero in the all-zero case. We prove
$$
 \boxed{\displaystyle
    \lim_{n\to\infty}\frac{H(Z_0^{[n]}\mid\mathcal P_0)}n
    = h-b =\min(h,\theta\bar k).}                                   \tag{3}
$$
This concerns an entropy **rate**. It does not assert uniform low digits or existence of an inverse word at every integer.

## 2. Entropy before revealing the root

Write $\mathscr H(B\mid\mathcal G)$ for the random entropy of a conditional law, so its expectation is $H(B\mid\mathcal G)$. Likewise use $\mathscr I$ and $I$ for mutual information. We use the entropy chain rule, convergence of conditional probabilities along increasing fields, the pointwise ergodic theorem for bounded observables and ergodic decomposition for a finite-alphabet shift. See for example [Romik's probability notes](https://www.math.ucdavis.edu/~romik/data/uploads/notes/lecturenotes235b.pdf) for background on stationary processes.

Let $U_{i,j}$ be the list of choices on $[i,j)$. Given $\mathcal P_0$ and a prefix through $i-1$, (1) identifies the unknown higher part of $Z_0^{[n]}$ with $Z_i^{[n]}$ by an affine permutation. The conditional chain rule, first without and then with the root digits, gives
$$
 \mathscr H(Z_0^{[n]}\mid\mathcal P_0)
 =\mathbb E\left[
 \sum_{i=0}^{n-1}
 \big(\mathscr H(W_i\mid\mathcal P_i)
    -\mathscr H(W_i\mid\mathcal P_i,Z_i^{[n]})\big)
                  \ \middle|\ \mathcal P_0\right].                   \tag{4}
$$
The second conditional entropy inside the sum can be replaced by $\mathscr H(W_i\mid\mathcal P_i,Z_i)$ with total $L^1$ error $o(n)$. Indeed the individual errors are a sequence tending to zero as $n-i$ grows, by stationarity, martingale convergence and bounded finite-alphabet entropy. For $\bar k>0$ the available digit count tends to infinity almost surely. Ergodicity and contraction under conditional expectation now give
$$
       n^{-1}\mathscr H(Z_0^{[n]}\mid\mathcal P_0)
                           \longrightarrow h-b\quad\text{in }L^1.   \tag{5}
$$
Also $H(U_{0,n}\mid\mathcal E)=nh+o(n)$ by the chain rule and increasing pasts. The entropies of $U_{0,n}$ given $\mathcal P_0$ and given $(\mathcal P_0,Z_0)$ are exactly $nh$ and $nb$, respectively. For the latter, knowing the prefix permits recovery of the remaining full root by exact division. In particular
$$
  H(Z_0^{[n]}\mid\mathcal E)
       \le H(U_{0,n}\mid\mathcal E)-nb=n(h-b)+o(n),                 \tag{6}
$$
since giving the full past and root can only lower the residual word entropy. We already have $h-b\le\min(h,\theta\bar k)$.

## 3. Two almost independent pairs

Suppose $b>0$, hence $\bar k>0$. Take $r$ past blocks $U=U_{-r,0}$ with $m=M_{-r,0}$ ones and duration $D_0$. Let $u=Z_{-r}^{[0]}$ be the low residue in its ordinary representative and $\mathcal G=(\mathcal P_{-r},u)$. Take $N=\lceil Cr\rceil$ future blocks with $C\theta\bar k>\max e_i$. In the common finite group of residues modulo $3^{M_{0,N}}$ define
$$
   X=2^{D_0}(Y(U)-u)/3^m,\quad Z=Z_0^{[N]},\quad
   V=2^{D_0}(Z_{-r}-u)/3^m=X+Z .
$$
These divisions are exact in the ternary integers. The representative of $X$ before reduction is an ordinary signed integer.

Conditionally on $\mathcal G$, the map $U\mapsto X$ is injective if $3^{M_{0,N}}>2^{D_0}$. Indeed $0\le2^{D_0}Y(U)<2^{D_0}3^m$, so the possible signed shifts differ by less than $2^{D_0}$. For $m>0$ the binary valuation of $2^{D_0}Y(U)$ recovers the last one position. Subtract the last summand and repeat. The environment gives the block cuts. For $m=0$ there is only one word. By the choice of $C$ the exceptional environment has probability $o(1)$, costing $o(r)$ bits.

We claim
$$
 H(X\mid\mathcal G)\ge rb-o(r),\qquad
 I(X;V\mid\mathcal G)+I(X;Z\mid\mathcal G)=o(r).                    \tag{7}
$$
In fact $H(U\mid\mathcal G)=rb+o(r)$ by (5). Conditioning further on the full $Z_{-r}$ leaves exactly $rb$ bits. This proves the first bound by injectivity and the bound for $V$ by data processing. For $Z$ use the **finite** future. The low residue $u$ is a function of the past block $U$ and the environment, so
$$
 \begin{aligned}
 I(X;Z\mid\mathcal G)
 &\le I(U;U_{0,N}\mid\mathcal P_{-r},u)\\
 &\le I(U;U_{0,N}\mid\mathcal P_{-r})
 \le H(U_{0,N}\mid\mathcal E)-Nh=o(r).
 \end{aligned}
$$
This argument would not justify replacing $U_{0,N}$ by the entire infinite future.

## 4. Looking at the same digits with less past information

Fix $L$ and consider all windows of $L$ blocks beginning at $0\le j\le N-L$. Each window consists of the trits from position $M_{0,j}$ up to but excluding $M_{0,j+L}$. Write $A,B,F$ for its digits in $X,Z,V$ respectively, and $\mathcal G_j$ for $\mathcal G$ enlarged by the lower digits of both $X$ and $Z$. The same lower information is given by $X$ and $V$. Thus
$$
      F=A+B+\text{known carry}\pmod{3^{M_{j,j+L}}}.
$$
The carry is fixed in the conditional law. Here $A$ denotes a window, distinct from the environment symbol $A_i$.

First, for either pair $(A,B)$ or $(A,F)$, summing conditional mutual informations over complete windows gives $o_L(r)$ at each fixed $L$. To see this, take a partition into disjoint windows with end pieces. The sum of joint conditional entropies equals the full joint entropy by the chain rule. The separate marginals cost at most their full entropies because both pasts are given. Drop the nonnegative end terms and use (7) separately for all $L$ offsets.

Second, the entropy of $B$ given $\mathcal G_j$, divided by $L$, is close in averaged $L^1$ to $h-b$. More precisely,
$$
 \lim_{L\to\infty}\limsup_{r\to\infty}
 \frac1{N-L+1}\sum_{j=0}^{N-L}
 \mathbb E\left|\frac{\mathscr H(B\mid\mathcal G_j)}L-(h-b)\right|=0.  \tag{8}
$$
Indeed $\mathcal G_j\subseteq\mathcal P_j$, since $U$ gives the shift and the first $j$ future words give the lower trits of $Z$. Given $\mathcal P_j$, $B$ is an affine permutation of $Z_j^{[j+L]}$. Thus the fine-past conditional entropy divided by $L$ is close in $L^1$ to $h-b$ uniformly in $j$ by (5). By concavity,
$$
 \mathscr H(B\mid\mathcal G_j)\ \ge\
     \mathbb E[\mathscr H(B\mid\mathcal P_j)\mid\mathcal G_j].
$$
The sum of the expectations of these nonnegative differences is at most
$$
       L H(Z\mid\mathcal E)-
                    (N-L+1)H(Z_0^{[L]}\mid\mathcal P_0).
$$
For the first term, condition on just the environment and lower digits of $Z$ and sum the chain rule for each offset. Divide by $L(N-L+1)$ and use (6), then (5), in that order. This proves (8).

## 5. Positive residual entropy forces full trit capacity

Let $T_j$ be the conditional entropy given $\mathcal G_j$ of the **first block** of $A$, a random variable in $[0,K\theta]$. Summing its means over complete windows gives at least $rb-o(r)-LK\theta$ by (7) and the chain rule, since even giving all of $Z$ leaves this much entropy in $X$. Hence for some $\delta>0$ independent of $L$, the average probability of $T_j\ge\delta$ is bounded away from zero as $r$ tends to infinity at fixed $L$.

At a fixed past where both window mutual informations vanish and $T_j>0$, two values of $A$ differing already in its first block translate the conditional law of $B$ to the same law of $F$. Indeed $A$ is independent of $B$ and of $F$ separately. The difference has ternary valuation below $K$. Invariance under it forces uniformity on each occupied coset of a subgroup of size at least $3^{M_{j,j+L}-K}$, and hence
$$
           \mathscr H(B\mid\mathcal G_j)\ge\theta(M_{j,j+L}-K).
$$
For fixed $L$, all digit widths and carries range over finite sets. By continuity on compact finite probability simplexes, if $T_j\ge\delta$ and the last bound fails by at least one bit, the sum of the two conditional mutual informations is bounded below by a positive number depending only on the fixed parameters. By §4 the average probability of such a failure tends to zero.

By stationarity and ergodicity $M_{j,j+L}/L\to\bar k$ in $L^1$ uniformly in the choice of $j$. If $h-b<\theta\bar k$, (8) therefore forces the last entropy bound to fail by at least one bit with average probability approaching one, taking $r$ large first and then $L$ large. This contradicts the positive fraction just obtained. We get $h-b=\theta\bar k$ when $b>0$. The case $b=0$ follows from (5) and the capacity bound. This proves (3).

## 6. From a finite list to a stationary law

First fix a finite menu and probability weights $w_i$ on each alphabet, with the weight vector included in the environment. Omit zero entries. For alphabet $A_i$ write
$$
      c(A_i)=\max\{\sum_a w_i(a)^q,\ 3^{-(q-1)k_i}\}.
$$
On a fixed list of $n$ blocks let $P(w)=\prod_i w_i(a_i)$ denote the product probability of a word list $w=(a_0,\ldots,a_{n-1})$, $Y$ its final root residue, and $\mu$ the law of that residue. Give lists the changed probability
$$
       \mathbb Q(w)=P(w)\mu(Y)^{q-1}/\sum_v\mu(v)^q.
$$
The distribution inside each residue class is unchanged. Expanding the entropy of the new law gives the exact finite identity
$$
 \log\sum_v\mu(v)^q
   =q\mathbb E_{\mathbb Q}\log P(w)+H_{\mathbb Q}(w)
                               +(q-1)H_{\mathbb Q}(w\mid Y).         \tag{9}
$$

Suppose the first bound of (2) fails by at least $\epsilon n$ bits along a sequence of such lists as $n\to\infty$. Extend each sampled list to a two-sided sequence with fixed padding. Average its shifts over the $n$ positions in the list and take a weakly convergent subsequence on the compact finite-alphabet shift. The limit is stationary.

For clarity, the word entropy divided by $n$ has limsup at most $h$ of the limiting process. Condition the symbol at a random position on a fixed finite past of choices and a fixed finite window of environment. Further conditioning on the position and all preceding choices can only decrease its average entropy, down to $H_{\mathbb Q}(w)/n$ by the chain rule. Finite-window conditional entropies are continuous in the finite distributions. Pass to the limit and then enlarge the windows.

Likewise $H_{\mathbb Q}(w\mid Y)/n$ has limsup at most $b$. In the preceding argument also condition the symbol at $i$ on $Z_i^{[i+L]}$ for fixed $L$. Except at the last $L$ positions these trits are determined by the initial residue $Y$, the position and preceding choices via (1). Thus conditioning further on this residue and the past suffices for the lower bound on the averaged conditional entropy, up to $O(L/n)$. The trits used are functions of a finite word window, even with zero-count blocks. Enlarge the conditioning windows after taking the stationary limit and send $L$ to infinity.

These two entropy rates average over ergodic components. Indeed the invariant field is contained modulo null sets in the full past field of the pairs, as can be seen by approximating an invariant event by cylinder events and translating those approximations into the past. Thus conditioning on $\mathcal P_0$ already reveals the component. On a component with zero mean count the alphabets are singletons almost surely and both rates vanish.

By (9), failure by $\epsilon n$ requires a stationary limit with
$$
 h+(q-1)b+q\mathbb E\log w_0(W_0)-\mathbb E\log c(A_0)
                                                       \ge\epsilon .
$$
But this expression is nonpositive on each ergodic component.

* If $b=0$, the log-sum inequality at each past gives $h+q\mathbb E\log w_0(W_0)\le\mathbb E\log\sum_a w_0(a)^q$.
* If $b>0$, (3) gives $h+(q-1)b=qh-(q-1)\theta\bar k$. Use $h+\mathbb E\log w_0(W_0)\le0$ and $\log c(A_0)\ge-(q-1)\theta k_0$.

This contradiction proves the first estimate for a fixed finite menu with $o(n)$ loss.

## 7. Uniformity and the maximum

For bounded durations there are finitely many alphabets. After normalizing each nonzero vector to sum one, round each entry **up** to a fine fixed mesh. This only increases the left side of (2). The log of the unnormalized factor on the right changes by an arbitrarily small amount uniformly per block by continuity and the positive lower bound $3^{-(q-1)K}$ before rounding. The rounded vectors after normalization form a finite menu. Homogeneity restores their scale. A zero vector gives a trivial bound.

For unrestricted durations keep probability weights, and fix all choices of length above a cutoff $E$. Expand each fixed long word into deterministic one-bit blocks. The finite-duration bound applies uniformly to the remaining product, with at most $D$ blocks and an $o_E(D)$ loss. To be precise, a bound $\eta n+C_{E,\eta}$ for finite durations gives $\eta D+C_{E,\eta}$ here. Deterministic factors are one. Mix back the fixed choices by convexity of the $q$th power. Restoring their original factors costs at most $(q-1)K\theta D/E$ bits since there were at most $D/E$ long blocks. Send $D$ to infinity, then $E$ to infinity.

Finally for probability weights
$$
  c(A_i)\le\max\{\|w_i\|_\infty,3^{-k_i}\}^{q-1}.
$$
Bound the maximum by the $q$-norm. Taking the $q$th root costs at most $\theta D/q$ additional bits relative to the desired product. Let $D$ tend to infinity before $q$ and use homogeneity. This completes (2).

**Why total duration matters.** In each of $n$ blocks put one inverse odd step at any of the three positions $1,1+T,1+2T$, with $T=2\cdot3^{n-1}$, inside a block of length $1+2T$. Since $2^T\equiv1\bmod3^n$, the three translations are congruent. All $3^n$ concatenations specify the same residue, although every unweighted maximum factor in (2) is one. A uniform error $2^{o(n)}$ in the number of blocks would be false for this family.

## 8. Checks and scope

Run **node collatz/checks/entropy-split.js**. It checks 47,992 root legality tests, 1,022 prefix shifts and 4,088 concatenation identities with exact integers. It also checks the long-block example through ten blocks. Separate floating-point tests check (9) for five powers on 24 weighted lists.

These calculations can catch errors in the finite identities. The passage to a stationary law and the window estimates are mathematical arguments requiring review. Even a correct maximum bound allows a specified positive integer to support rare inverse histories. It alone neither eliminates all escaping orbits nor excludes every nontrivial cycle.
