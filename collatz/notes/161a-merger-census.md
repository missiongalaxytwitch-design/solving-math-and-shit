# How late can the first counted merger occur?

1 January 2027 · Working proof and finite census · [Python checks](../checks/merger-census.py) · [Log](../LOG.md)

A bound on odd departures alone forces a deadline for the **first** simultaneous merger with equal counts. That makes it possible to count all blocks in the late-clock regime of [Note 161](161-land-blocks.md), including ones built from different mergers. Throughout, width and odd budget are fixed as the clock tends to infinity.

[Paper 307](https://rstation.ai/problems/collatz/papers/307) gives the leading term for one specified merger and a finite classification at width five, budget four. [Paper 287](https://rstation.ai/problems/collatz/papers/287) gives bounds for the all-horizon capacity and the exact value 23 at budget eight. We use the classical parity-word representation as in those papers. The proof below does not depend on their computations or on the asymptotic steering and mixing estimates in Notes 160–161.

## 1. A deadline independent of width

Use shortcuts $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Track the pair (current value, number of odd departures) from each start. A counted merger means equality of these pairs. Once equal they stay equal.

**Claim.** For $D\ge2$ consecutive starts, if a counted merger occurs with at most $J\ge1$ odd departures per path, the first such merger occurs within
$$
                  B_J=(2J+1)(4J+2)
$$
shortcuts.

It suffices to consider adjacent starts $x,x+1$ and take the maximum of their first merger times. At date $s$ write the sites as $X,Y$ with counts $i,j$. Consider
$$
                 A=3^iY-3^jX .
$$
Before their counted merger this integer cannot vanish. For example if $j>i$, vanishing forces $3\mid Y$, impossible since the last odd shortcut produced $2\bmod 3$ and subsequent halvings preserve being a unit. The other ordering is symmetric.

In the expression $X/3^i$, the initial term is $x/2^s$. Each odd departure at date $u$ (numbered from zero), the $l$th odd departure, contributes $2^{u-s}/3^l$. Their sum is in $[0,1/3)$. Applying the same expansion to $Y$ gives
$$
                |A|<2\cdot 3^{2J}<2^{4J+1}.
$$
Every simultaneous even step halves $A$, so at most $4J$ such steps can occur consecutively before merger, including any final run since halving a nonzero value cannot make zero. There are at most $2J$ other steps. This proves the claim with slack.

## 2. A finite list of disjoint classes

At depth $t$ in the low-bit tree write the block's first member as $r+2^t v$, $0\le r<2^t$. At offset $i$ the site is
$$
             T^t(r+i)+3^{q_i}v
$$
with count $q_i$ independent of $v$. This follows by induction since the perturbation is even before each of the $t$ steps. Stop at the first equality of all intercepts and counts, recording $(t,r,q,y)$ for common count $q$ and intercept $y$. The accepted cylinders are disjoint. Prune any node exceeding budget, or with two distinct sites already at count $J$ since these must now both always halve until merger. Section 1 makes the list finite. Even an unpruned first-merger search need never extend past $B_J$.

Let $m_q(D)$ count the recorded classes at count $q$. These numbers are independent of any larger budget. A nonempty list through $J$ is equivalent to the existence of a merger at **exactly** $J$, because one can choose further common odd steps one bit at a time using the odd slope and then take a positive lift.

## 3. All strict first arrivals at a late clock

For positive $a$ prime to three let $F_D(H,J;a)$ count blocks by first member, allowing overlap. Require each member to reach $a$ in $H$ ordinary steps with exactly $J$ odd departures and all earlier sites strictly above $a$. An odd step cannot be last since its output exceeds its input. Thus every such path has $N=H-J$ shortcuts. All blocks lie in the list from §2 for $N\ge B_J$.

Put $P=2\cdot3^{J-1}$. For fixed $D,J,a$ the count is **eventually polynomial on each residue class of $H$ modulo $P$**, with an onset bounded independently of $a$. An empty list gives zero. Otherwise let $q_*$ be the least count recorded. If $k_*=J-q_*>0$, then
$$
 F_D(H,J;a)=\frac{m_{q_*}(D)}{P\,(k_*)!}H^{k_*}+O_{D,J}(H^{k_*-1}).
$$
If $q_*=J$ the eventual count is the number of listed classes satisfying $2^{N-t}a\equiv y\bmod 3^J$.

**Proof.** Fix a recorded class, let $k=J-q$ and $n=N-t$. Reverse $n$ shortcuts from $a$. Encode the odd inverses by dates $1\le d_1<\dots<d_k\le n$, numbering reverse steps from one. The endpoint must be $u=y+3^q v$. Unrolling gives the single condition
$$
             2^n a-\sum_{i=1}^k3^{i-1}2^{n-d_i}
                         \equiv 3^k y\pmod{3^J}.
$$
Indeed the left side is $3^k u$. Reduction modulo $3^i$ and cancellation of $2^{n-d_i}$ gives integrality through each odd inverse. Each integral odd inverse $(2w-1)/3$ is odd. The endpoint congruence gives an integral lift, and the forward path determines the dates uniquely.

Use gaps $d_1,d_2-d_1,\ldots,d_k-d_{k-1},n-d_k$, the last nonnegative and the rest positive. For $k=0$ use just $n$. The congruence depends only on the gap residues modulo $P$. Classify each gap by its exact value below $K=2J+4$, otherwise by its residue and the fact it is at least $K$.

For $n\ge(k+1)K$ some gap is large. Strictness before the first large gap in reverse order is decidable from the exact small gaps and $a$. In a large gap there are at least $K-1$ doublings before any odd inverse. From then on, every integral odd inverse on a site $w\ge2$ gives at least $w/2$. Even counting the prefix there are at most $J$ odd inverses. In particular $u\ge 2^{K-1-J}a$ if the earlier strictness tests passed, and all intervening sites after those doublings exceed $a$. For the prefix of each block member the same bound by successive factors of $1/2$ applies going back from $u$ for the remaining $q$ odd inverses (the total loss over both parts is at most $2^J$). This also ensures positivity of the starts. Intermediate ordinary sites omitted by shortcuts are twice the next site. Thus each gap type is accepted or rejected as a whole.

With $l\ge1$ large gaps and total minimal length $b$ of this type, the contribution is zero unless $n\ge b$ and $n\equiv b\bmod P$, and otherwise equals
$$
                    \binom{(n-b)/P+l-1}{l-1}.
$$
This proves eventual polynomiality, for example once $H\ge J+B_J+(J+1)(K+P)$. Only types with all $k+1$ gaps large can contribute degree $k$. For fixed $n\bmod P$ and $k\ge1$, prescribe $d_2,\ldots,d_k$ freely modulo $P$. The congruence then specifies a unit for $2^{n-d_1}$ modulo $3^J$, hence exactly one residue for $d_1$. Here 2 has order $P$ since $4^{3^s}-1$ has exactly $s+1$ factors of three by induction on cubing. Date residues and the fixed total specify gap residues bijectively. All $P^{k-1}$ such types pass strictness. Each contributes leading coefficient $1/(P^k k!)$. Summing proves the formula, including uniformity of the error since only finitely many types can occur. The no-odd-tail case follows directly.

**Disjoint version.** For the maximum number of disjoint qualifying width-$D$ blocks use
$$
                \sum_{m\ge1}(F_{mD}-F_{mD+1}).
$$
Each maximal run of $s$ qualifying integers contributes $\lfloor s/D\rfloor$ by taking successive differences. This sum truncates because a run of length $2^{J+1}$ contains a start equal to $-1\bmod 2^{J+1}$, forcing $J+1$ odd steps for $N\ge J+1$. Thus the packing number also has eventual period dividing $P$ in its polynomial coefficients. It has the same growth order as $F_D$ by greedily taking the leftmost available block, losing at most $D$ possible first members per choice.

## 4. Checks

Run `python3 collatz/checks/merger-census.py` with assertions enabled. At each budget the two searches agree on the full first-merger lists at the indicated width and return empty lists at width one larger. Subblocks inherit counted equality. The second search recomputes paths on positive lifts from scratch. Both use the same low-bit partition and pruning logic.

| $J$ | Maximum width | Classes through $J$ there | Earliest $(t,r,q,y)$ in sorted order |
|---:|---:|---:|:---|
|1|2|1|(3,4,1,2)|
|2|3|1|(5,4,2,2)|
|3|5|1|(8,98,3,11)|
|4|6|1|(11,944,4,38)|
|5|7|1|(13,3988,5,119)|
|6|11|1|(16,10640,6,119)|
|7|12|2|(17,7088,7,119)|
|8|23|1|(20,614402,8,3845)|
|9|25|1|(22,819202,9,3845)|
|10|25|6|(22,819202,9,3845)|
|11|26|5|(26,1671169,11,4412)|

Thus at width 25 and budget 10, the eventual count increases by exactly one when $H$ increases by 39,366. Width 26 is impossible at that budget. The plateau in width conceals an increase in the number of available placements.

As a separate check at width two and budget three, the leading coefficient is $1/36$ on every clock class. The script enumerates ordinary strict predecessors directly and takes the second difference at spacing 18. All 16 triples tested give 18. These examples test the prediction at particular clocks, without using the coarse onset bound.

This analysis fixes $J$ before sending $H$ to infinity. Its period and onset bound grow exponentially in $J$. It does not give the central-clock estimates of Note 161 or force any prescribed integer into a successful block. The quadratic deadline leaves open how long the slowest first counted merger at budget $J$ actually takes.
