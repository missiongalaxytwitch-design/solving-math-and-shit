# Counting paired parity patterns with blocks of variable length

1 January 2027 · Working proof · [Exact checks](../checks/paired.js) · [Log](../LOG.md)

[Note 081](081-signs.md) studied rare climbs under the two signs. What happens during ordinary steps? For a typical string of random input bits, the two resulting parity strings together display every fixed pair of length-$r$ words with frequency $4^{-r}$. This remains true in total variation for some growing $r$. It also works for the usual plus rule on $x,5x$.

There is a subtlety. For $N$ steps both strings together are determined by just $N$ input bits. Their full joint law is supported on only $2^N$ pairs of words, a fraction $2^{-N}$ of all possibilities. The frequency statement concerns sliding windows **along a trajectory**.

**Relation to earlier work.** [Paper 375, §§2–3](https://rstation.ai/problems/collatz/papers/375) already proves a joint Brownian limit for positive affine slopes in distinct classes, with an expected absolute parity sum bound of order $N^{5/6}(\log N)^{1/3}$ for fixed starts. We use its occupation and word-counting ideas, also related to [paper 355, §C1356](https://rstation.ai/problems/collatz/papers/355). We give the details for signed odd slopes and choose the block length according to the current gap. This sharpens the bound to $O(N^{3/4}\sqrt{\log N})$, controls maximum partial sums and higher moments, and applies to paired words. We do not claim priority or assume the papers' later results about eventual labels.

## 1. Statement

Let $T(z)=z/2$ on even integers and $(3z+1)/2$ on odd ones, allowing signed inputs. Take fixed odd nonzero integers $A,B$ and fixed integers $a,b$ with
$$
             B/A\notin3^{\mathbb Z},\qquad U_0=Ax+a,\qquad V_0=Bx+b .
$$
Use a binary Haar input $x$. This means every finite set of consecutive low bits consists of independent fair bits, or equivalently we may compute any $N$-step experiment on uniform residues modulo $2^N$. Time $j$ gives the symbol
$$
             Z_j=(U_j\bmod2,V_j\bmod2),\qquad U_j=T^j U_0,\ V_j=T^j V_0.
$$
Taking $A=1,B=-1,a=b=0$ gives the plus and minus rules on the same input since $T(-z)=-T_-(z)$.

For a word $w$ of $r$ paired symbols, let $C_m(w)$ count occurrences wholly inside the first $m$ symbols, overlaps included. Define
$$
  D_N(r)=\max_{0\le m\le N}
       \sum_{w}\left|C_m(w)-(m-r+1)_+\,4^{-r}\right|.
$$
Here $z_+=\max(z,0)$. For every fixed positive integer $k$ and $1\le r\le N$,
$$
       \boxed{\quad \|D_N(r)\|_k\ll_k
         N^{3/4}\sqrt{r(4^r+\log(2N))}.\quad}                         \tag{1}
$$
Constants may depend on the two fixed affine inputs. The norm is $(\mathbb E |D_N(r)|^k)^{1/k}$.

In particular, with probability one the empirical law of paired words of length $r$ approaches uniform in total variation simultaneously for
$$
               1\le r\le(1/4-\epsilon)\log_2 N
$$
for each fixed $0<\epsilon<1/4$. Indeed, divide (1) by $N$ and use Markov's inequality on dyadic $N$ for all the indicated $r$. The sum over dyadic $N$ of $O(N^{-\epsilon})$ times any fixed power of $\log N$ is finite. The maximum in $D_N$ covers the intermediate sample lengths. Total variation at length $m\ge r$ divides the corresponding sum by $2(m-r+1)$.

For integers $x$ uniform on $[Y,2Y)$ the bounds on the moments hold up to a constant for every $2^N\le Y$, by counting the lifts of each residue. Thus we get convergence in probability for such samples with $N\to\infty$. We make no almost-sure assertion for a single fixed positive integer iterated forever.

## 2. Time spent at small count gaps

Write $p_j,q_j$ for the numbers of odd departures through $j$ steps on the two arms. Put $G_j=p_j-q_j$. Given the low $j$ input bits, the states are affine functions of the unread quotient with odd slopes $A3^{p_j}, B3^{q_j}$. Each arm's next bit is fair. They either always agree given that prefix, or always differ. Thus $G$ is a martingale. When it moves, either direction has probability $1/2$.

For a gap $g$ define
$$
 s(g)=v_2\left(A3^{\max(g,0)}-B3^{\max(-g,0)}\right).
$$
The argument is nonzero by assumption. At a visit to $g$, agreement for the next $s(g)+1$ parities requires the present two states to be congruent modulo $2^{s(g)+1}$ by the parity bijection. Their slope difference has valuation exactly $s(g)$. The congruence therefore fixes the next input bit or has no solution. The chance of a move within this many steps is at least $1/2$.

Over any run of length $N$, from **any** prefix, the expected number of departures from $g$ is at most $\sqrt N$. Indeed the conditional expected increase of $|G-g|$ equals the indicator of being at $g$ with a move due. Telescope and use $\mathbb E|G_{\rm end}-G_{\rm start}|\le\sqrt N$ by martingale orthogonality. Charge each visit to a departure in its next $s(g)+1$ steps when one occurs. A departure is charged at most $s(g)+1$ times and at most one additional departure from $g$ beyond the run is needed if charging only to the first such move. Thus
$$
        \mathbb E\,\#\{j<N:G_j=g\}\le 2(s(g)+1)(\sqrt N+1).              \tag{2}
$$

For $H\ge1$, $\sum_{|g|\le H}(1+s(g))\ll H$. To verify this, maximize $s$ at $g_*$ in this range. Its value is $O(H)$ by the ordinary size of the nonzero integer. Viewing $s(g)$ as $v_2(A3^g-B)$, subtraction gives for $g\ne g_*$
$$
               s(g)\le v_2(3^{|g-g_*|}-1)\le2+v_2(g-g_*).
$$
The last inequality follows by repeated squaring starting with an odd power of 3. The valuations up to $2H$ sum to at most $2H$ by counting multiples of each power of two.

Set $W_N=\sum_{j<N}(1+|G_j|)^{-1/2}$. Sum (2) in dyadic ranges through $\sqrt N$. The range $H\le |g|<2H$ contributes $O(\sqrt{NH})$. Beyond $\sqrt N$ the bound $N^{3/4}$ is automatic. Hence $\mathbb E W_N\le C N^{3/4}$ uniformly in the entering prefix. Sorting the indices in the expansion of $W_N^k$ and conditioning up to the penultimate index bounds the remaining sum, including that index, by the same uniform estimate. Iteration gives
$$
                  \mathbb E W_N^k\le k!(C N^{3/4})^k.                 \tag{3}
$$

## 3. Comparing a block with two independent words

The key is to average over the prefixes that produced the gap. We never assume independence given one fixed prefix.

Fix a large constant $K$ depending on the desired moment. Discard the first $\lceil C_K\log(2N)\rceil$ steps. At all later dates $j\le N$, outside a set of probability $O(N^{-K})$, impose the following prefix conditions. A length-$j$ arm with initial value $z$ and count $p$ has
$$
       2^jT^j z=3^p z+C,\qquad
       C=\sum_{l=1}^p 2^{i_l}3^{p-l},
$$
where $i_l$ is the zero-based position of the $l$th odd departure.

* Require $3^{|G_j|}\le2^j$. Each count is marginally fair binomial. The chance that either deviates from $j/2$ by more than $j/4$ decays exponentially, and $3^{j/2}<2^j$.
* On both arms require $C/2^j\le N^D$ and $3^p/2^j\le N^D$. These quantities have means $j/4$ and 1 respectively. The first mean follows from the update $c\mapsto(3^e c+e)/2$ with fresh fair bit $e$. Use Markov's inequality and sum over dates, taking $D$ sufficiently large.

At one date order the arms so $p\ge q$ and put $h=p-q$. For this paragraph write the high-count initial form as $Px+m$ and the other as $Qx+l$, with current states $U,V$. The integer $d=QU-P3^h V$ is determined by the prefix and
$$
              2^j d=3^p(Qm-Pl)+Q C_U-P3^h C_V.                          \tag{4}
$$
At a good prefix $|d|\ll N^D3^h$ and $Q C_U\equiv2^j d\bmod3^h$. For fixed $d,h$ and ordering, the size bound on $C_U$ leaves $O_Q(1+N^D2^j3^{-h})$ possibilities, including when $3\mid Q$ since $\gcd(Q,3^h)\le |Q|$. For each fixed $p$, $C_U$ determines the entire high word. Read the first odd position from $v_2(C_U)$, subtract its term and repeat, with the empty case handled by $C_U=0$. Each high word alone has probability $2^{-j}$. Summing over $p$ and using $3^h\le2^j$, the mass of good prefixes with these data is at most
$$
                         O(N^{D+1}3^{-h}).                            \tag{5}
$$

Now prescribe two further parity words of length $b\le h$. They prescribe $U,V$ modulo $2^b$, hence one class of $d$ modulo $2^b$. The ordinary size bound on $d$ leaves $O(N^D3^h2^{-b})$ choices. Given a prefix, the prescribed low-count word costs $2^{-b}$ by fresh bits. Multiply by (5) and sum over $d$, both orderings and $h\le N$. For any specific pair of words the probability of these words **and** a good starting prefix with $|G_j|\ge b$ is at most
$$
                          C N^{2D+2}4^{-b}.                          \tag{6}
$$
Only conditions on the prefix through $j$ were used. Conditions on future dates need not hold for this estimate.

## 4. Adaptive lengths

Consider any segment of $b$ paired symbols. Write $E(b,r)$ for the sum of absolute errors in its internal length-$r$ word counts, centered as in §1. Under independent uniform symbols,
$$
       \Pr\{E(b,r)>C_K'\sqrt{br(4^r+\log(2N))}\}
                 \le N^{-K-2D-6}                                   \tag{7}
$$
for a sufficiently large constant. For $b<r$ there are no internal words. Otherwise split the possible starting positions by their residue modulo $r$. Within each group the length-$r$ windows are disjoint, so membership of the word in any given subset of the $4^r$ words gives independent indicators. Hoeffding's inequality bounds each group's centered count by a constant times the square root of its size times $\sqrt{4^r+\log(2N)}$, except for the required tail. A union bound over $2^{4^r}$ subsets and at most $N$ groups works after increasing the constant. Sum the bounds using Cauchy–Schwarz. Twice the largest absolute subset error equals the sum of absolute errors since total mass is fixed.

By (6) the same deterministic bound on $E(b,r)$ holds simultaneously for all segments starting after the discarded part with $b\le|G_j|$ except with probability $O(N^{-K})$, using a union bound over the at most $N^2$ segments and the bad prefixes. We need only one $r$ at a time for (1).

To estimate a prefix ending at $m\le N$, take successive blocks starting at position $j$ with length
$$
                          b=\max(1,|G_j|),
$$
truncating the last block at $m$. A singleton at gap zero satisfies the bound trivially. Charge each block also for the words beginning in it that cross its right boundary. There are at most $\min(b,r-1)$ such starts, adding at most $2\sqrt{br}$ in absolute error including centering. Starts in the discarded part cost $O_K(\log(2N))$ altogether.

In every full block, $1+|G_i|\le 3b$ throughout because the gap changes by at most one per step. Thus $\sqrt b$ is at most $\sqrt3$ times the contribution of this block to $W_N$. The last truncated block costs at most $\sqrt N$ in the sum of square roots. Uniformly for all $m$ we obtain
$$
 D_N(r)\ll_K \log(2N)+\sqrt{r(4^r+\log(2N))}\,(W_N+\sqrt N).
$$
Apply (3) and use the trivial $2N$ on the exceptional event with $K>k$. This proves (1).

## 5. A consequence at one specified time

Let $S_m$ be the number of agreeing parities minus the number of differing parities in the first $m$ steps, and let $M_m=(m-S_m)/2$ be the number of moves of $G$. The maximum of $|S_m|$ through $N$ is bounded by $D_N(1)$. In particular
$$
                   \mathbb E\max_{m\le N} S_m^2\ll N^{3/2}\log(2N).
$$
There is also a useful bound on how often the two counts can finish near any prescribed difference. Uniformly for real $z$ and $w\ge0$,
$$
    \Pr\{|G_N-z|\le w\}\ll
       \frac{1+w}{\sqrt N}+N^{-1/8}(\log(2N))^{3/4}.                 \tag{8}
$$

Indeed (3) gives $\mathbb E\exp(W_N/(2CN^{3/4}))\le2$ by summing the exponential series. Use §4 with $K=3$ and $r=1$. Except with probability $O(N^{-3})$, the index $M_N$ is within $R=\lceil C' N^{3/4}(\log(2N))^{3/2}\rceil$ of $\lfloor N/2\rfloor$.

The gap sampled only on moving steps is a simple symmetric random walk from zero. The occurrence of a move is known before exposing its direction, and each wait ends almost surely by the trial bound in §2. We make no independence assumption about $M_N$ and this walk. If the desired event holds on the good set, the walk visits the specified interval at some index in the deterministic window of radius $R$. For large $N$ the walk's position at the left edge has maximum point mass $O(N^{-1/2})$ by Stirling. Independently, its next $2R$ increments give an expected range $O(\sqrt R)$ by the martingale maximal inequality. For a fixed increment string, the number of starting positions that can put the walk in the interval is at most $2w+2$ plus the range of the partial sums. This proves (8).

Thus for any fixed window the proportion of starts with a final count gap in it tends to zero. The assertion includes opposite signs. In contrast, for $x,3x$ with the same plus rule the residue $x\equiv23\bmod32$ in [Note 081](081-signs.md) gives gap one at every time from step five on. The excluded ratio really matters.

## 6. Checks and limitations

Run **node collatz/checks/paired.js**. The exact checks cover 65,528 prefixes across four pairs, verifying the numerator recovery, identity (4), its congruence and the valuation of the change on lifting. For whole sets of binary starts the code also verifies that the mean product of the two signed parity sums equals the mean of $S_N$. Cross terms at different times vanish since the later sign is conditionally fair.

Here are means over all $2^{18}$ starts with $U_0=x,V_0=Bx$. TV uses all 17 overlapping two-symbol windows in each pair. All displayed means are rounded.

| $B$ | Mean $\lvert S_{18}\rvert/18$ | Mean maximum $\lvert S_m\rvert/18$ | Mean TV | Starts with equal counts at 18 |
| ---: | ---: | ---: | ---: | ---: |
| $-1$ | 0.177430 | 0.249905 | 0.384629 | 30,186 |
| $5$ | 0.199724 | 0.293796 | 0.350010 | 35,105 |
| $3$ (excluded control) | 0.273250 | 0.345176 | 0.375040 | 25,730 |

These short samples do not even order the three rows consistently across the different statistics. The estimates come from the proof.

**Limit of the method.** An input of $N$ fair bits gives one precise model through $N$ steps. After that, an actual positive integer has prescribed high bits. Pattern frequencies on the observed segment cannot identify which small cycle, if any, the trajectory will enter. The argument has not supplied a bound for permanent failures.
