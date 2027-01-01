# The shape of a path conditioned on a large drop

1 January 2027 · Conditional result · [Finite checks](../checks/drop-shape.js) · [Log](../LOG.md)

[Note 153](153-first-drop.md) studied a weighted experiment in which a large drop becomes harder to qualify for the longer it takes. It located the typical first crossing. Here we ask what happens **on the way**. Does most of the decline occur in one huge halving run, or is it spread through the path?

Under the same estimates, the logarithm of the size relative to the endpoint follows a straight line on the large scale. Every fixed pattern of odd and even shortcuts has a predictable frequency on each sufficiently long part of the path. These assertions apply after conditioning on the rare event. They do not imply independence of steps at a specified starting integer.

## 1. Statement

Keep the two experiments of Note 153, including $p>1$, $d>0$ and $(p-1)d>\chi$. Write $x_j$ for the $j$th odd successor of $x=x_0$. Put
$$
 k=\tau_H=\min\{j\ge1:\log_2(x/x_j)\ge H+dj\},\qquad u=x_k
$$
on a hit. Let $\theta=\log_2 3$ and use binary logarithms. Define $s\in(0,1)$, $b$, $q$ and $a$ by
$$
  P(s)=\theta(s-1)-\log(2^s-1),\quad
  P(s)+\chi=(p-s)d,\qquad
  b=1-2^{-s},\quad q=1/b,\quad a=1/(q-\theta-d).
$$
The forward shortcut word runs from $x$ up to but excluding the endpoint $u$. Record 1 on odd sites and 0 on even sites, where an odd step includes one halving. Thus a gap of $e$ halvings contributes one 1 followed by $e-1$ zeros. Let $t$ be the word length.

Condition on a hit, in the ordinary experiment or along levels attaining the supremum up to factors $2^{o(H)}$ in Note 153. Then
$$
 \begin{aligned}
   k&=aH+o(H), \qquad t=qaH+o(H),\\
   \max_{0\le j\le k}\left|\log(x_j/u)-(q-\theta)(k-j)\right|&=o(H).
 \end{aligned}                                                       \tag{1}
$$
Fix a nonempty binary word $v$ and $\delta>0$. Put $\pi_v=b^{\#1(v)}(1-b)^{\#0(v)}$. Uniformly over consecutive intervals $I$ of the shortcut word of length at least $\delta t$,
$$
   \#\{\text{occurrences of }v\text{ wholly inside }I\}
                                      =\pi_v |I|+o(t).               \tag{2}
$$
Overlaps count. Each little-oh statement here means the conditional probability of an error above any fixed positive fraction of its scale is exponentially small in $H$.

For instance, at $p=2,d=1/5$ in the ordinary experiment, $q=2.797167\ldots$ and $b=0.357504\ldots$ approximately. Among odd gaps, the proportion with exactly $e$ halvings tends to $b(1-b)^{e-1}$ for every fixed $e\ge1$. Indeed use the pattern consisting of two ones with $e-1$ zeros between them and divide by the one frequency. Only the endpoint gap may be uncounted.

The argument uses [Note 145 §3](145-width.md) with an extra restriction on pattern counts. That proof uses the weighted inverse-block bound of [Plasma L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md), for which [Note 155](155-entropy-split.md) gives a separate working proof. The matching lower probability is taken from Note 153. All of these deductions remain subject to review.

## 2. A pattern restriction at a single root

At a fixed odd unit root consider legal reverse shortcut words of length $n$. Let $j_i$ count ones through date $i$. Call the word strict if $i-\theta j_i>0$ at every positive date. Give it weight
$$
                     (3b)^{j_n}(1-b)^{n-j_n},\qquad 0<b<1/2 .
$$
For fixed $\delta,\epsilon>0$ and $v$, the total weight of strict words having **some** interval of length at least $\delta n$ with pattern count differing from $\pi_v$ times its length by more than $\epsilon$ times its length is at most
$$
                              2^{-c n}                              \tag{3}
$$
for all sufficiently large $n$, with $c>0$ independent of the root. We may assume $0<\delta,\epsilon<1$.

We detail the modifications to Note 145. Define
$$
 \gamma=-\max_{0\le z\le1/\theta}
              \{z\log(3b)+(1-z)\log(1-b)\}>0 .
$$
For the endpoint $z=1/\theta$ the expression increases to zero as $b$ increases to $1/2$, and at $z=0$ it is negative. Consequently every block with $j$ ones and length $l\ge\theta j$ has individual weight $w\le2^{-\gamma l}$.

For any alphabet of $N$ such words with the **same** $l,j$, its factor in the block bound is
$$
      \max(w,wN/3^j)=\max(w,\Pr_b(\text{alphabet})) ,
$$
where $\Pr_b$ uses independent binary digits of one probability $b$. If every member has internal count of $v$ differing from $l\pi_v$ by at least $\epsilon l/4$, this factor is at most $2^{-\gamma' l}$ for all sufficiently large $l$, for some $\gamma'>0$. Indeed split occurrence starts by residue modulo $|v|$. Each group tests disjoint strings and has independent indicators. The missing $|v|-1$ boundary starts cost a bounded error. A fixed fractional deviation forces one of the finitely many groups to deviate by order $l$, with exponentially small probability by the binomial tail bound.

As in Note 145 §3, split the word at dates where $j_i-i/\theta$ strictly exceeds all later values, including dates zero and $n$ as cuts. Every resulting piece has count at most length divided by $\theta$. At length $l$ with $j$ ones, its possible endpoints at a given entering site lie in an interval of length $j/3$. Thus its total weight at that site is at most $(1+j/3)2^{-\gamma l}$, at most $2^{-\gamma l/2}$ for large $l$.

Here are details of the error budget. Fix a small $\eta>0$ separately from the pattern tolerance. Take the finite sequence of length bands in Note 145, starting sufficiently far out that the preceding exponential estimates hold and $(1+\log K)/K\le\eta$ for every lower band endpoint $K$. For each word choose a band $(K,R]$ containing at most $\eta n$ letters of its pieces. Take $R$ in each band so large that $K+\log\max(1,C(2K,\eta))\le\eta R$ for the block constant in Note 145 (7).

* Keep pieces longer than $R$ separate, with the exponential bound just proved.
* Group consecutive pieces of length at most $K$ greedily into blocks of lengths in $[K,2K)$, with a short remainder in each run. The medium pieces and remainders together have length at most $K+3\eta n$.
* In addition to the group boundaries and one counts, specify the exact internal count of $v$ in each complete grouped block. There are at most $2K+1$ choices per block. Allow all binary words with those two counts in the corresponding alphabet. Fix the exceptional medium and remainder bits, using singleton letters. Their total individual weight is at most one because each entire piece has weight at most one.

For each such specification apply the block bound in the gaps between long pieces. Sum from the last portion backwards to multiply the estimates at any root. As in Note 145, the number of specifications, the exponential slack in the block bound and its constants over at most $1+n/R$ gaps together cost at most $2^{O(\eta n)+o_\eta(n)}$. The additional count costs $O(n\log(2K+1)/K)$ bits. These constants in $O(\eta n)$ are independent of the band choices.

Fix one offending interval $I$. If long pieces occupy at least $\epsilon\delta n/16$ letters anywhere, their exponential penalty suffices. Otherwise discard from $I$ the long pieces, exceptional letters and at most two partial grouped blocks at its ends. The error in comparing its deviation with the sum of the retained internal deviations is at most the number of discarded letters plus $O(|v|(1+n/K))$ for boundary starts. For sufficiently small $\eta$, large initial $K$ and then large $n$, this is at most $\epsilon|I|/2$. Hence retained blocks with deviations at least $\epsilon l/4$ must occupy at least $\epsilon |I|/4$ letters, since other blocks contribute at most $\epsilon|I|/4$. Their alphabet factors give a fixed exponential penalty. Choose $\eta$ small enough to absorb the overhead in both cases. Summing over at most $n^2$ intervals proves (3).

## 3. Transferring the bound to a first drop

Write $J=\log(x/u)-H-dk\ge0$ for the overshoot and $G=3^k2^{-t}$. By the first-crossing argument of Note 153 §3 the reversed path is strict, with
$$
        G\le2^{-H-dk-J},\qquad
        t=H+(\theta+d)k+J+O_d(1).                                  \tag{4}
$$
For any fixed $\epsilon>0$ the mass of hits with $J\ge\epsilon H$ is exponentially smaller than the total hit mass. In fact the upper estimate in Note 153 (5) applies with $H+\epsilon H$ in its exponential bound on the gain, keeping the original strictness and correction estimates. Take the power just above $s$ and sum the resulting geometric decay over $k$. For the ordinary experiment, the same is true of $\log u\ge\epsilon H$ since the sum of $u^{-p}$ there costs an extra factor $O(2^{-(p-1)\epsilon H})$.

By Note 153 the exceptions to $k=aH+o(H)$ already have the required exponential bound at every fixed tolerance. Applying (4) gives $t=qaH+o(H)$, so we can now restrict both $k$ and $t$ to fixed positive multiples of $H$ with upper and lower cutoffs.

At fixed $k,t$ the identity
$$
              G^s=2^{P(s)k}(3b)^k(1-b)^{t-k}
$$
allows (3) to be used directly for atypical patterns. Reverse the pattern and interval to convert from forward to reverse order. In the ordinary experiment use $x^{-p}\ll_{p,d}u^{-p}G^p$. In the level experiment use $W(x)^{-p}=W(u)^{-p}G^p$ and the ratio estimate (3) in Note 153. In either case the exceptional mass at these dates is at most
$$
  O_\eta(1)\,2^{-(p-s)H+[P(s)+\chi-(p-s)d+\eta]k-ct}
        = O_\eta(1)\,2^{-(p-s)H+\eta k-ct}.
$$
Choose $\eta<c/2$ since $k\le t$. The polynomial number of date pairs costs only $2^{o(H)}$. Divide by the matching hit mass in Note 153 to obtain (2) with the stated strength.

## 4. Reading off the trajectory

Apply (2) to the one-bit pattern 1 on all suffixes. For suffixes shorter than $\delta t$ the error is bounded by $\delta t$ without a pattern estimate. Taking $\delta$ small enough for a given tolerance, we get $k-j=b(t-t_j)+o(H)$ uniformly, where $t_j$ counts shortcuts through the first $j$ odd gaps. On each suffix the log of the additive correction product is bounded by the same constant as on the whole first passage. Therefore
$$
 \log(x_j/u)=t-t_j-\theta(k-j)+O_d(1)
                 =(q-\theta)(k-j)+o(H).
$$
This proves (1). In the ordinary experiment we may also replace $\log(x_j/u)$ by $\log x_j$ since $\log u=o(H)$. Any later date $k'$ satisfying the same drop inequality obeys $d(k'-k)\le\log u+J$, so in that experiment all witnessing dates lie in a window of width $o(H)$ with the same interpretation of probability.

## 5. Checks and limits

Run **node collatz/checks/drop-shape.js**. The script enumerates all 39,915 strict binary strings of length 17 before imposing a root. It checks 301,053 pieces, 285,533 bounds on individual affine corrections and 199,575 pattern boundary comparisons. On actual integer paths at $H=2$ and $d=1/5$ it checks the suffix inequalities and shortcut counts at 167,259 sites across 14,166 first crossings.

The finite tests do not establish an asymptotic error rate. In particular (2) concerns macroscopic intervals and fixed patterns. It cannot be applied to the entire infinite future of any exceptional integer. The same conditional shape in every component is a reason to look for a test involving which **specific** starting values can share the path.
