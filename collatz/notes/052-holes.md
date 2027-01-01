# A finite bound for reaching a prescribed ternary class

1 January 2027 · Conditional finite argument · [Checks](../checks/holes.js) · [Qualitative result](049-reach.md) · [Log](../LOG.md)

**Follow-up.** [Note 054, §5](054-reserve.md) gives the derivation of A, using [the digit lemma](053-carry.md).

In [Note 049](049-reach.md) the proof that every unit class contains heads reaching a specified head used two outside inputs. Here we remove the stationary-law hypothesis B from that proof and bound how long a search could take. We still assume input A. The bound is far too large for a practical search.

## 1. What suffices

On ternary units $U$ use the legal steps $I_e(x)=(2^ex-1)/3$ of Note 049. A step must have positive integer $e$ and unit output. A depth-$h$ cylinder fixes $x\bmod3^h$. Give each label the score
$$g(e)=16\log_2 3-15e.$$
A word is a strict record when its final cumulative score exceeds every previous cumulative score including zero. The scores are rescaled from Note 049 by a positive constant.

**Block hypothesis.** For some fixed length $L$ and integer $M<16L\log_2(3)/15$, every root has two distinct legal words of $L$ labels with total cost $\sum e_i\le M$. Each pair can be chosen by inspecting the root modulo $3^{L+1}$, since that suffices to test legality.

This follows from [input A of Note 049](049-reach.md) by choosing either legal label among the first six, then taking a cheap word of length $n$ from the resulting root. Use $L=n+1$, $M=6+\lfloor5n/3\rfloor$ for sufficiently large $n$. The stronger source is [Skryl's uniform inverse slope bound](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md). The argument below adapts the measurement of uncertainty in ternary carries from [its finite transfer proof](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md#5-transfer-from-uniform-sources-to-every-supplied-root).

**Claim.** Given this block hypothesis, from every unit root and for every unit class $C\bmod3^m$, $m\ge1$, some strict record enters $C$ with length and cost at most
$$
\exp(O_{L,M}(9^m)).\tag{1}
$$
The result has a consequence for growing precision in §6.

## 2. A missed class leaves a hole at every scale

At each block boundary choose between the two words by a fresh fair coin. Denote the state after $i$ blocks by $X_i$. The score increases by at least $d=16L\log_2 3-15M>0$ per block. At any boundary the previous maximum exceeds the current score by at most $K=L g(1)$ since block endpoints increase. Put
$$
J=1+\lfloor K/d\rfloor,\qquad C_0=(J+1)L+2,\qquad k=m+C_0 .
$$

Fix $i\ge0$ and $h\ge1$. Suppose no strict record from the initial root enters $C$ within $iL+h+C_0$ labels using individual labels at most $\max(M,2)$. Then **the conditional distribution of the next $k$ trits of $X_i$ after its first $h$ trits misses at least one value**, for every conditioning prefix of positive probability.

Indeed, choose any point of the depth-$h$ cylinder. Continue from it with blocks through the first block boundary at or after $h$ additional labels. During the next $J$ blocks the score must exceed both the maximum so far in this continuation and the inherited deficit bound $K$. Stop at the first crossing of their maximum. This gives a fixed continuation of length
$$h<l\le h+(J+1)L$$
ending in a new record even after accounting for the earlier history. It is legal throughout the smaller cylinder specified by the first $l+1$ trits of the chosen point.

That continuation maps the smaller cylinder onto one class modulo 3 by an affine map dividing differences by $3^l$ and multiplying by a unit. As in [Note 049, §4](049-reach.md), from class 2 append $(1)$ and from class 1 append $(2,1)$. These are strict records. Pulling $C$ back through the appended labels and then the continuation gives a cylinder of depth at most $l+2+m\le h+k$ in the original cylinder. It cannot contain a possible state $X_i$, since that state would give the required record. The continuation only has to be legal. Its selection need not coincide with the coin rule on the whole cylinder.

## 3. A quantitative effect of a missing value

For distributions $p,q$ on the cyclic group of order $D=3^k$, write
$$
F(p)=D^{-1/2}\sum_x\sqrt{p_x},\qquad
\pi(q)=1-\sum_{a=0}^2 q_0(a)^2 ,
$$
where $q_0$ is the first-trit marginal. The function $F$ is concave, lies in $[0,1]$ and is unchanged by permutations. Adding independent noise can only increase it. If $p$ has a zero entry, convolution satisfies
$$
F(p*q)-F(p)\ge\frac{\pi(q)}{16 D^2}. \tag{2}
$$

Set $b=\max p_x$. On $[0,b]$ the function $\sqrt x+x^2/(8b^{3/2})$ is concave by its second derivative and continuity at zero. Thus for $Z$ with law $q$ the left side of (2) is at least
$$
\frac{\sum_x\operatorname{Var}(p_{x-Z})}{8\sqrt D\,b^{3/2}}.
$$
Twice the numerator is the mean squared Euclidean distance between the translates for two independent draws of $Z$. With probability $\pi(q)$ their difference is a unit modulo 3, hence generates the group. Traversing by that difference from a maximum to a zero and applying Cauchy–Schwarz gives squared distance at least $b^2/D$. Now use $b\ge1/D$.

## 4. The coins must affect some high digits

Write $F_{i,h}$ for the expected $F$ of the conditional $k$-trit distribution in §2. Consider $r$ blocks, $t=rL$ labels, following $X_i$. Let $(e_1,\ldots,e_t)$ be their labels, $A$ their sum, and
$$
X_{i+r}=(2^A X_i-B)/3^t,\qquad
B=\sum_{j=1}^t3^{j-1}2^{e_{j+1}+\cdots+e_t}.
$$
Here $0<B<3^{r(L+M)}$ by the geometric sum and $A\le rM$. The pair $(A,B)$ recovers all labels. For $t>1$ the exponent of two exactly dividing $B-3^{t-1}$ gives $e_t$. Subtract and divide by $2^{e_t}$ to repeat, then recover $e_1$ from $A$. Given the first $t+1$ trits of $X_i$ this recovers the coins, since the two choices at each block are distinct.

For $h\ge t+1$ condition on
$$X_i\bmod3^h,\quad A,\quad B\bmod3^h.$$
The higher trits of $X_i$ have their original conditional law given the lower $h$ and are independent of the remaining trits of $B$, because the coins are independent and the labels depend on at most the first $t+1$ input digits and those coins. Write $q_{i,r,h}$ for the conditional law of the $k$ trits of $B$ beginning at position $h$ (positions start at zero). These conditioning data fix the first $h-t$ output trits. The next $k$ are given by independent addition up to multiplication by units and translation. The carries from the lower trits are fixed. Forgetting the extra conditioning increases expected $F$ by concavity. In particular
$$F_{i+r,h-t}\ge F_{i,h}.$$
If §2 applies, the gain is at least $\mathbb E\pi(q_{i,r,h})/(16D^2)$.

Use entropy in bits. Conditional on the first $t+1$ trits of $X_i$, the pair $(A,B)$ has entropy $r$. Revealing $A$ costs at most $\log_2(rM+1)$ bits. The first $t$ trits of $B$ are then fixed by integrality. Discard another $\lceil r/4\rceil$ trits at cost at most $\lceil r/4\rceil\log_2 3$. Conditioning on further input trits does not affect the coin law. The chain rule therefore gives
$$
\sum_{h=t+\lceil r/4\rceil}^{r(L+M)-1}\mathbb E H((q_{i,r,h})_0)
\ge r-\log_2(rM+1)-\lceil r/4\rceil\log_2 3
\ge r/4
$$
for $r\ge r_0(L,M)$.

For any trit distribution with largest entry $1-b$, its entropy is at most $H_2(b)+b\le5\sqrt b$ with $H_2$ binary entropy. Indeed $-b\ln b\le(2/e)\sqrt b$ and $-(1-b)\ln(1-b)\le b$. Also $b\le\pi(q)$ for the marginal of $q$. Cauchy–Schwarz over the at most $rM$ positions and the conditioning data gives
$$
\sum_h\mathbb E\pi(q_{i,r,h})\ge r/(400M).
$$
Consequently when the holes in §2 are present, the sum over this same range of $F_{i+r,h-t}-F_{i,h}$ is at least $r/(6400MD^2)$.

## 5. Adding the gains at different scales

Define nonnegative increments
$$
\Delta_i(s)=F_{i+1,s-L}-F_{i,s},\qquad s>L.
$$
Each difference just estimated equals $\sum_{v=0}^{r-1}\Delta_{i+v}(h-vL)$. Choose a large integer $R$ and sum the estimate over $0\le i<R$ for any $r_0\le r\le R$. A given increment appears at most $r$ times, since specifying $v$ fixes $i,h$.
 Dividing by $r$ gives
$$
R/(6400MD^2)\le
\sum_{0\le j<2R}\ \sum_{L+\lceil r/4\rceil\le s\le r(L+M)}\Delta_j(s).
$$
Take $P=4(L+M)+1$ and $r=r_0P^a$ for $0\le a<Q$ with $R=r_0P^{Q-1}$. These ranges of $s$ are disjoint. By nonnegativity their total is at most
$$
\sum_{0\le j<2R}\sum_{L<s\le R(L+M)}\Delta_j(s)
\le 2RL+R(L+M).
$$
Indeed the differences telescope along lines $(j,s)\mapsto(j+1,s-L)$. Each line contributes at most one since $0\le F\le1$. Such a line starts on the initial row or in the highest $L$ columns of the rectangle.

Choose $Q=1+6400M(3L+M)D^2$. Then the summed lower bound exceeds this upper bound. The required holes would all have been present if no strict record had reached $C$ by
$$
RL+R(L+M)+C_0
$$
labels with each label at most $\max(M,2)$. This is a contradiction. Since $D=3^{m+C_0}$, both the length and cost satisfy (1).

## 6. Consequences for actual heads

For any positive head $z$, a strict record from $z$ ends at a head reaching $z$ by [Note 049, §5](049-reach.md). Thus (1) produces genuine integer witnesses. It does so from every head even if the ambient trajectory is periodic. It also replaces the qualitative bounded extension in [Note 050, §1](050-abundance.md), giving a positive counting exponent under the block hypothesis alone.

In fact there are constants $c,\beta>0$ depending only on the fixed block parameters such that for all sufficiently large $X/z$ and all
$$
1\le m\le\log_9\big(c\,\ln\ln(X/z)\big),
$$
**each** unit class modulo $3^m$ contains at least $(X/z)^\beta$ heads at most $X$ reaching $z$. Here $\log_9$ has base nine.

To prove this put $V=\log_2(X/z)$. Start with $a=\lfloor V/(2M)\rfloor$ arbitrary coin blocks. There are $2^a$ distinct lists of total cost at most $V/2$. From each endpoint follow further blocks up to the first new record, costing at most $JM$, since $Jd>K$. Then append a strict record to the prescribed class by (1), with cost at most $\exp(K_1 9^m)$ for a constant $K_1$. Choose $c$ small enough that this is at most $\sqrt{\ln(X/z)}$. The full cost is at most $V$ for sufficiently large ratios, so the terminal integer is at most $X$ by $I_e(x)\le2^ex$. The appended part has at most $O(1+\sqrt V)$ possible lengths. For fixed final integer and total length there is at most one label list, by deterministic forward odd iteration. Thus the count is at least a constant times $2^a/(1+\sqrt V)$, which suffices with $\beta=1/(3M)$ for large $V$.

These constants are existential until a suitable block is supplied. No test here can exclude a single exceptional orbit.

## 7. Finite checks

Run **node collatz/checks/holes.js**. Taking the two legal labels among the first six at each of 12 steps, it decodes 4,096 paths from each of the roots 1, 5 and 704623. These test the encoding only. They need not have the positive block score assumed in §1. The script checks the squared-distance inequality in §3 for every length-nine list of weights in $\{0,1,2\}$ with a missing entry and positive mass, under all six unit translations. This gives 115,020 comparisons. It also checks the diagonal count and disjoint scale ranges on small rectangles.

**Remaining dependency.** The needed uniform block hypothesis has not been established by these finite checks. In particular, the depth 12 in the decoding experiment is unrelated to the potentially very large $L$ required in the proof.
