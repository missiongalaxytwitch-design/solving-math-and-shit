# What happens at a finite ceiling?

1 January 2027 · Working proof · [Previous test](028-ladders.md) · [Exact checks](../checks/ceiling.py) · [Log](../LOG.md)

The thresholds $K_R$ from Note 028 increase strictly. If they have a finite limit, an escaping orbit exists. We study what the ordinary integers inside the 3-adic test would then reveal. At the limit they would form either a lower half-line ending at an integer at least two, or the entire set of integers. The two cases distinguish uniform growth from arbitrarily long stretches of weak growth on the minimizing paths.

This is a conditional classification. It does not show that a finite ceiling exists. It leaves the question of additional cycles untouched.

## 1. Which starts can keep winning?

Use $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ otherwise. Write $x_i=T^i(m)$, $P_i$ for the number of odd departures before date $i$, $G_i=3^{P_i}/2^i$ and $a=3/2$. For an eligible prefix of length $n$, every $G_i$ with $1\le i\le n$ exceeds one. Its rank counts the dates $0\le i<n$ where $G_i$ is smaller than every subsequent gain through date $n$. Call those dates marks, and include the endpoint as a final boundary. The intervals between successive boundaries are blocks, each with gain in $(1,a]$. Only the one-letter odd block attains $a$.

Recall that $K_R$ is the least $x_n/G_n$ among eligible prefixes of rank $R$ on positive integer starts. Let $K_*=\lim_R K_R$, possibly infinite.

If the orbit escapes to infinity then [Note 028, §2](028-ladders.md#2-why-an-escape-gives-these-blocks) gives $G_i\to\infty$ and

$$
\Lambda(m)=\lim_{n\to\infty}x_n/G_n
=m+\sum_{j\ge0,\ x_j\ \mathrm{odd}}\frac{1}{3G_j}<\infty,
\qquad \Lambda(x_i)=G_i\Lambda(m). \tag{1}
$$

Every escape has infinitely many odd and even departures. An infinite even tail is impossible for a positive integer. An odd run of length $d$ from $x$ requires $2^d\mid x+1$, by iterating $T(x)+1=a(x+1)$.

**Claim.** With the minimum of the empty set taken to be infinity,

$$
K_*=\min_{m\ \mathrm{escaping}}\Lambda(m).
$$

If any escape exists the minimum is attained, since $\Lambda(m)>m$ leaves finitely many starts below any given bound. At a minimizer every nonempty prefix has $G_i>1$ by transport in (1), minimality and the impossibility of $3^{P_i}=2^i$ for $i>0$. Every tail of the gains has a minimum. There are infinitely many **permanent marks**, dates with gain smaller than every later gain. Each survives on every longer prefix. Thus rank tends to infinity, and since it can rise by at most one per step it visits each positive integer. Every $K_R$ is bounded by this minimizing potential.

Conversely if $K_*<\infty$, the winning starts all satisfy $m<K_*$. Some fixed start wins along a subsequence of unbounded rank. All its prefixes are eligible, which forces escape since repetition of a positive cycle drives gain to zero. Taking limits along the subsequence proves $\Lambda(m)=K_*$. The same argument for each of the finitely many starts proves that **every sufficiently late winner belongs to**

$$
\mathcal M=\{m\ \mathrm{escaping}:\Lambda(m)=K_*\}.
$$

For $m\in\mathcal M$ let $\tau_R(m)$ be its first hitting date of rank $R$. It is an odd departure that raises the rank, since an even step removes at least the old endpoint before appending the new one. The normalized height is nondecreasing, so for all sufficiently large $R$,

$$
K_R=\min_{m\in\mathcal M}\frac{x_{\tau_R(m)}}{G_{\tau_R(m)}}. \tag{2}
$$

## 2. Exact ties force a common future

At a first hit, write $x_n=2^v z$ with $z$ odd. The last step was odd, so $x_n\equiv2\bmod3$ and $3\nmid z$. The reduced score

$$
x_n/G_n=\frac{2^{n+v}z}{3^{P_n}}
$$

determines $n+v$, $P_n$ and $z$. At date $n+v$ the trajectory reaches $z$ by halving, without changing its odd count. Thus equality of scores at two first hits forces the same state at the same date with the same odd count. This statement is finite and requires no escape assumption.

Suppose now that two starts in $\mathcal M$ share a future state. Equation (1) at that state makes the two gains equal. Unique factorization makes their dates and odd counts equal. From that point on the two gains coincide. The surviving marks from before the meeting eventually stabilize, as each can be deleted at most once. All later marks are shared. Thus the two ranks eventually differ by a constant integer.

Within each group sharing a future, the starts with largest eventual rank offset win every sufficiently late comparison in that group. Equal offsets give ties. For a positive offset, the higher rank path reaches any sufficiently late target strictly earlier, since ranks rise by at most one. The lower rank path still needs an odd departure to reach the target, so the score strictly increases between the two dates. First hits in distinct groups never tie. We have no argument excluding infinitely many strict switches between different groups.

## 3. Exactly which integers occur?

For an eligible word $W$ of length $n$ write $T_W(x)=G_nx+c_W$ for its affine formula. As in [Note 028, §1](028-ladders.md#1-parity-words-and-the-test), the integer $z$ lies in $E_R(K)$ if for some rank $R$ word and integer $c_W<t\le KG_n$,

$$
z\equiv t-c_W\pmod {3^{P_n}}.
$$

The denominator of $c_W$ is a power of two. The congruence says exactly that $m=(t-z-c_W)/G_n$ is integral. Then $T_W(m)=t-z$ is an integer, so $m$ actually follows the word. In terms of this start the real window becomes

$$
-mG_n<z\le KG_n-x_n. \tag{3}
$$

Let $E_\infty(K)$ mean membership at infinitely many ranks. For $K>1$ we have the following classification.

| Cutoff | $E_\infty(K)\cap\mathbb Z$ |
| --- | --- |
| $K<K_*$ | Empty |
| $K=K_*<\infty$ | All integers $z\le H$, possibly with $H=+\infty$ |
| $K>K_*$ | All integers, each present at every sufficiently late rank |

Here, when $K_*<\infty$, define

$$
D_i(m)=G_i K_*-x_i,\qquad
H=\max_{m\in\mathcal M}\limsup_{i\to\infty}\lfloor D_i(m)\rfloor. \tag{4}
$$

The floor belongs **inside** the limit superior. Approaching an integer only from below would not produce a hit at that integer.

To prove the classification, fix $z$. At a hit we have $G_n>R/(3K)$, by [Note 028, equation (5)](028-ladders.md#4-a-growing-interval-of-integer-shifts). Thus $m>-z/G_n$ and $m<K-z/G_n$ leave only finitely many possibilities as $R$ grows. Eventually $m\ge1$, since $m>-1$ and every eligible word begins with an odd departure. If hits persist, some fixed start realizes unbounded ranks. It escapes by §1 and has $\Lambda(m)\le K$ by (3). This excludes all hits at sufficiently late ranks below $K_*$. At equality every start producing infinitely many ranks must minimize.

For $K>K_*$ use first hits on any minimizing path. The upper bound in (3) is at least $(K-K_*)G_n$, tending to infinity, and the lower bound tends to minus infinity. For $K=K_*$ use all sufficiently late dates on each minimizing path. The lower inequality becomes automatic and the upper one reads $z\le D_n(m)$. Since rank tends to infinity on each such path, infinitely many dates are equivalent here to infinitely many ranks. This proves (4).

## 4. A finite endpoint means uniform expansion

Fix a minimizing start. In sums indexed by $O$ or $E$ include only odd or even departures respectively, and put $F_i=\sum_{j\ge i}G_i/G_j$. This converges by (1) and the summability of $1/x_j$ in Note 028. The ratios telescope to give

$$
D_i=\frac13\sum_{j\ge i,O}\frac{G_i}{G_j}
=1+\sum_{j\ge i,E}\frac{G_i}{G_j},
\qquad F_i=4D_i-1. \tag{5}
$$

Indeed the difference $G_i/G_j-G_i/G_{j+1}$ equals $G_i/(3G_j)$ on odd steps and $-G_i/G_j$ on even steps. At an even date $D_i>2$, as there will always be another even date. In particular $H\ge2$.

For each minimizing path the following three conditions are equivalent.

1. Its sequence $D_i$ is bounded.
2. There exist $c>0$, $b>1$ such that $G_{i+d}/G_i\ge cb^d$ for all $i,d\ge0$.
3. The lengths between consecutive permanent marks are bounded.

For the first implication use $F_i=1+(G_i/G_{i+1})F_{i+1}$. If $F_i\le M$ for all $i$, then

$$
\frac{G_{i+d}}{G_i}
=\frac{F_{i+d}}{F_i}\prod_{s=i}^{i+d-1}\frac{F_s}{F_s-1}
\ge M^{-1} e^{d/M}. \tag{6}
$$

Here $-\ln(1-1/F_s)\ge1/F_s$. Between consecutive permanent marks the gain is at most $a$, giving length at most $M\ln(aM)$. More generally condition 2 bounds each length by $\ln(a/c)/\ln b$. For the converse, if lengths are bounded by $B$, each complete block has gain at least some $\rho>1$ by finiteness. Removing at most two partial blocks leaves at least $d/B-2$ complete ones, and each discarded step gains at least $1/2$. This gives condition 2, which bounds $F_i$ by a geometric series and proves condition 1.

Since $\mathcal M$ is finite, the critical integer set has a finite upper endpoint exactly when **all** minimizing paths satisfy these conditions. A single minimizing path with arbitrarily long permanent blocks puts every integer in the critical limsup.

For example, if the endpoint is 2, then eventually each pair of consecutive even departures has at least two odd departures between them. Indeed at an even date $i$ with $t$ intervening odds before the next even date $j$,

$$
D_i-1=1+2(2/3)^t(D_j-1).
$$

For $t\le1$ this forces $D_i>3$. Conversely, if eventually all such $t$ are at least four on every minimizing path, (5) gives $D_i\le1+1/(1-2(2/3)^4)<3$ at those even dates. The intervening odd dates have smaller $D$ since $D_{i+1}-1=a(D_i-1)$ on odd steps. That spacing would give endpoint exactly 2. These implications do not assert the existence of either pattern on an escape.

## 5. A constraint on approach to the ceiling

Suppose $K_*<\infty$ and $H$ is finite. Then for some $b>1$ and for every fixed $C>0$,

$$
K_*-K_R=O(b^{-R}),\qquad
\lim_{R\to\infty}\frac{a^R(K_*-K_R)}{R^C}=+\infty. \tag{7}
$$

For the upper bound, (2) gives the maximum of $D_{\tau_R}/G_{\tau_R}$ over finitely many minimizing paths. Use uniform expansion on each path and $\tau_R\ge R$. For the second assertion fix just one minimizing path. We have $K_*-K_R\ge D_{\tau_R}/G_{\tau_R}>1/G_{\tau_R}$ at every rank.

Let $s_j$ be its permanent marks, starting at $s_0=0$, and let $U(J)$ count nonsingleton blocks among the first $J$ permanent blocks. Their lengths are bounded by $B$. We show that

$$
U(J)/\ln J\longrightarrow\infty. \tag{8}
$$

Otherwise take arbitrarily large $J$ with $U(J)\le A\ln J$ for some fixed $A$. Among disjoint index intervals $[k,2k)$ for powers of two $k$ between $\sqrt J$ and $J/2$, one contains a bounded number of nonsingleton blocks, by averaging over order $\ln J$ intervals. The parity word from $s_k$ to $s_{2k}$ consists of a bounded number of odd runs and a bounded number of interruptions of length at most $B$. Its length $n$ is $k+O(1)$, and its initial state satisfies $x_{s_k}\le K_* a^k$.

Apply [Note 016, equation (3)](016-interruptions.md#2-a-bound-for-an-interrupted-periodic-pattern) along these windows, treating odd runs as powers of the word $O$. The finite list of interruptions contributes only $O(1)$. We obtain

$$
k\le n\le\log_2 x_{s_k}+o(k)\le k\log_2 a+o(k),
$$

a contradiction since $\log_2 a<1$. This step uses the finite-place Subspace Theorem through Note 016. It gives no effective starting index.

Take $s_j\le \tau_R<s_{j+1}$. The first $j$ permanent blocks remain intact in the finite decomposition, since their endpoints are permanent and the intermediate gains exceed the next endpoint. There are at most $B$ more blocks, so $R-B\le j\le R$. Every nonsingleton permanent block has log loss $\ln(a/A_W)$ at least a fixed $\eta>0$ by the length bound. Thus $G_{\tau_R}\le a^R e^{-\eta U(j)}$. Equation (8) proves (7).

## 6. Finite checks and provenance

Run **python -B collatz/checks/ceiling.py** from the repository root. The script checks (3) in 6,182 word, cutoff and shift combinations through length 11, including cases with nonpositive starts. It checks (5) and (6) on the 281 eligible words by appending a formal all-odd tail with $D_n=1$. That tail tests identities only. No positive integer has this infinite itinerary.

Among 122,290 first hits with score at most 100,000 scanned through rank 64, no score repeated across distinct hits. Here is a deliberately constructed tie that exercises the other case.

* The starts 127694167035 and 127694167039 meet after 34 steps with 22 odd departures at $z=233248473821$. The respective ranks are 4 and 2.
* Add $2^{35}k$ to both starts. This preserves the first 34 parities and raises the shared endpoint by $2\cdot3^{22}k$. Taking $k=31570$ gives the common continuation $OEOE$ followed by twelve odd departures. The four initial letters of that continuation reduce both ranks to 1.
* The lifted starts 1084864634444795 and 1084864634444799 both first reach rank 13 at date 50, at state 144624189649537961. The scores coincide. These two starts are far above the [global rank-13 minimum](../data/thresholds.csv).

[Plasma L4721](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L4721_positive_potential_minimum/_index.md) gives the potential-minimum argument. [Paper 207, §2](https://rstation.ai/problems/collatz/papers/207) treats equal-gain sources within a component. The depth-22 example draws on [Plasma L15342](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index.md), which studies shortest odd-return ties. These are research manuscripts. The integer checks here do not depend on a general shortest-path assertion.

**Next question.** Can one obtain a quantitative restriction on the thresholds using only finite winning prefixes, even when the permanent blocks in a hypothetical escape would be unbounded?
