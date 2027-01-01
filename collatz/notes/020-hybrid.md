# Deep drops must also resist repeated blocks

1 January 2027 · Working proof · [Code](../checks/hybrid.py) · [Data](../data/hybrid.csv) · [Log](../LOG.md)

[Note 019](019-drops.md) forced some deep drops between consecutive record highs on a hypothetical escape with particular growth and spacing properties. Could **all** the deep drops be built from the repeated patterns of [Note 018](018-dictionary.md)?

Under the same hypotheses the answer is no. We get a count of gaps in which **both** a deep drop and a lower bound on the size of a dictionary hold. For example, suppose the number of breaks per natural logarithm of the record count approaches 3 along a subsequence. For any fixed number of pieces, over $1.12\ln R$ of the first $R$ gaps along that subsequence must eventually pass both tests below with a drop threshold of one half. We still need a positive lower exponential growth rate for the running maximum.

The dictionary bound concerns exact repetitions of consecutive blocks. It makes no claim about randomness, algorithmic complexity or compression by other methods.

## 1. Definitions and result

Use the shortcut $T$ and the notation of [Note 019, §1](019-drops.md). Along one hypothetical positive escape put

$$h(t)=\log_2(x_t+1),\quad H(t)=\max_{s\le t}h(s),\quad
\gamma=\liminf H(t)/t>0,\quad G=\limsup H(t)/t.$$

Let $t_j$ be the strict record dates starting with $t_0=0$, $H_j=h(t_j)$ and $d_j=t_{j+1}-t_j$. Write

$$\lambda=\log_2 3,\qquad \beta=\lambda-1,\qquad
\delta=\beta/\lambda,\qquad A=\frac{\beta\delta}{1+\delta},\qquad M=\min(G,A).$$

Take $D=1$. More generally we allow any fixed $D$ meeting the graph hypothesis of [Note 016, §1](016-interruptions.md). A long gap has $d_j>D$. Write its parity word as $\mathrm E^{a_j}Y_j\mathrm O^{b_j}$, taking maximal end runs. Define

$$\Delta_j=H_j-\min_{t_j\le s\le t_{j+1}}h(s),\qquad
S_j=\Delta_j-a_j-\lambda b_j,\qquad q_j=\frac{\max(0,S_j)}{H_j+\beta a_j}\in[0,1].$$

Let $L_K(Y)$ be the minimum sum of **distinct** word lengths over partitions of $Y$ into at most $K$ consecutive nonempty pieces. Set $L_K(\varnothing)=0$. For example, four copies of EO have $L_4=2$. Only the middle word enters the dictionary. Put

$$P_{j,K}=\min\left\{\max(0,S_j),\ \max\left(0,\lambda L_K(Y_j)-a_j-\frac{\Delta_j}{\beta}\right)\right\},\qquad
p_{j,K}=\frac{P_{j,K}}{H_j+\beta a_j}\le q_j.$$

**Weighted bound.** Fix $0<\tau<\ln\lambda$ and $\zeta>0$. For **every fixed** positive integer $K$ the following holds. At long gaps $j\ge1$ define

$$\omega_j=
\begin{cases}
\max\{\tau,\ln(1+\beta p_{j,K})\}
  & H_j/t_j\le M+\zeta,\\
\tau & \text{otherwise}.
\end{cases}$$

Then

$$\liminf_{R\to\infty}\frac1{\ln R}
\sum_{\substack{1\le j<R\\ d_j>D}}\omega_j\ \ge\ 1.\tag{1}$$

The onset may depend on $K$. Allowing one piece per letter would make the dictionary test useless. We do not let $K$ grow inside the limit.

**Counting consequence.** Suppose along a subsequence $R\to\infty$ the number of long gaps divided by $\ln R$ tends to a finite $C$. Fix $0<r<(\exp(1/C)-1)/\beta$, and let $\tau=\ln(1+\beta r)$. Let $B_R$ count long gaps with $1\le j<R$ satisfying all three inequalities

$$q_j>r,\qquad H_j/t_j\le M+\zeta,\qquad
L_K(Y_j)>\frac{a_j+\Delta_j/\beta+r(H_j+\beta a_j)}{\lambda}.$$

Along the subsequence,

$$\liminf \frac{B_R}{\ln R}\ge\frac{1-C\tau}{\ln\lambda-\tau}.\tag{2}$$

Indeed the first and third tests together say $p_{j,K}>r$. All other long gaps in (1) have weight $\tau$, and these $B_R$ gaps have weight at most $\ln\lambda$. This proves (2) directly from (1). The upper limit on $r$ is at most 1 by [Note 019, §4](019-drops.md).

In particular the dictionary must cost **more than $r H_j/\beta$ letters** in each counted gap, by $\Delta_j>rH_j$ and $(1+1/\beta)/\lambda=1/\beta$. This is also at least $(r\gamma/\beta-o(1))d_j$, since $H_j\ge H_{j+1}-\beta$ and $t_{j+1}\ge d_j$.

| Hypothetical $C$ | Drop threshold $r$ | Limiting coefficient of $\ln R$ |
|---:|---:|---:|
| 2.5 | 0.60 | 1.55215 |
| 3 | 0.50 | 1.12898 |
| 4 | 0.25 | 1.40107 |
| 5 | 0.25 | 0.97991 |
| 10 | 0.10 | 1.06885 |

## 2. Counting each distinct piece once on a high interval

We need the coefficient **one** on the distinct arithmetic costs in place of the factor $1+1/m$ in [Note 018](018-dictionary.md). The key argument is already in [Plasma L15351(b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_proof.md#4-the-high-interval-for-a-rational-source). We give the integer version with its endpoint gain, using the notation and Subspace Theorem setup of Note 018.

Let $J\to\infty$ be a scale. On intervals of length $n=O(J)$ starting at $x$ and ending at $y$, suppose $\log_2 x=O(J)$ and all states exceed $2^{mJ}$ for some fixed $m>0$. For any partition into a bounded number of pieces,

$$n+v_2(y)+\lambda v_3(x)\le \log_2 x+
\sum_{W\ \mathrm{distinct}}\log_2 c(B_W)+o(J).\tag{3}$$

Here $v_p$ is the prime exponent, $2^{|W|}T_W(z)=3^{p(W)}z+B_W$ with $p(W)$ odd letters, and $c$ strips factors of 2 and 3 with $c(0)=1$. Each cost is at most $\lambda |W|$. With $A_W=B_W/3^{p(W)}$, $P_i$ odd departures before local date $i$ and $M_i=2^i/3^{P_i}$, write the exact identity over piece starts $i$,

$$R=M_n y=x+\sum_i M_i A_{W_i}.$$

Every correction satisfies $0\le M_i A_{W_i}\le x\,2^{-mJ+o(J)}$ by [Note 018, §2](018-dictionary.md).

**Proof of (3).** On a putative violating sequence stabilize the equality pattern of the pieces and all fixed rational linear relations among monomials in the $M_i$ and their products with $x,A_W$, as in [Note 018, §3](018-dictionary.md), with scale $J$. We use two facts from there.

* An independent list of sequences of these rational numbers has log product of forms at infinity, 2 and 3 at least $-o(J)$, using independent fixed rational forms at each place. Fixed degrees give heights $2^{O(J)}$. This is the finite-place [Subspace Theorem](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5).
* In an independent list of monomials, every nonzero fixed combination has absolute value at least $2^{-o(J)}$ times the largest magnitude of its participating terms. Use the preceding fact with just this one replacement at infinity.

Let $V_t$ span all monomials up to degree $t$. For any $\epsilon>0$ take a fixed $t$ with $\dim V_{t+1}\le(1+\epsilon)\dim V_t$, possible by polynomial growth. Choose a monomial basis $g_1,\ldots,g_s$ of $V_t$. Start with the independent columns $xg_l$. Extend to a basis by considering **all** nonzero columns $g_l M_i A_{W_i}$ in increasing ordinary magnitude and retaining those that increase dimension. Fix all finite orders on a subsequence. For each distinct $W$, at most $\dim V_{t+1}$ retained columns use $A_W$.

A skipped correction for row $l$ is a fixed combination of the $xg_k$ and retained corrections no larger than itself. Thus the part involving the $xg_k$ has magnitude at most $|xg_l|2^{-mJ+o(J)}$. Divide by $x$ and use the second fact. Each participating $g_k$ must be strictly smaller than $g_l$ eventually. This is the reason for sorting the corrections.

Replace the $xg_l$ forms at 2 by $Rg_l$ using these expansions. Modulo the retained corrections the replacements are triangular with diagonal one in increasing shift size. Leave coordinate forms elsewhere. The product across the three places for each replaced position equals

$$x\,2^{-n-v_2(y)}\,3^{-v_3(x)}.$$

Each other selected position contributes $c(B_W)$. Apply the first fact and divide the logarithm by $s$. The result is (3) with a factor $1+\epsilon$ on the sum. Since the sum is $O(J)$, letting $\epsilon\downarrow0$ proves (3). This also allows an interval of zero length directly by divisibility of $x$ by $2^{v_2(x)}3^{v_3(x)}$.

On any bounded number of powers of fixed words we can make the distinct costs negligible. Split each power into $k$ equal powers and a remainder of fewer than $k$ copies, ignoring empty pieces. The total distinct length is $O(J/k)+O(k)$ for fixed base words. First take the limit in $J$ at fixed $k$, then let $k$ increase. Throughout we can bound a global distinct sum by the sum of separate distinct costs on the designated parts.

## 3. Passing a deep trough

Fix an integer $F\ge2$. Consider record indices $[J,FJ)$ containing a bounded number of long gaps as $J\to\infty$. We have $H_j\le H_0+\beta j$, so $j\le t_j=O(j)$ by $\gamma>0$. Thus times and heights are $O_F(J)$ and all record heights in the window are at least $(\gamma/2)J$ eventually.

End a prefix at any record in this window, including the final one at index $FJ$. Let $U$ be the duration of completed short gaps, $W$ the sum of $P_{j,K}$ over completed long gaps, and $a$ the initial E run of the next gap if it is long and inside the window, zero otherwise. We claim

$$U+a\le H_J+W+o(J).\tag{4}$$

The term $a$ comes from $v_2$ of the final record in (3). It never requires following any of those halvings into small values.

Pass to a subsequence with fixed numbers of completed long gaps and limiting minimum heights divided by $J$ for each, in order. Call a gap low if this limit is zero. All other long gaps are high. The short gaps stay high as they last at most $D$ steps. Runs of short gaps are powers of O for $D=1$, or a bounded number of powers of fixed words by [Note 016, §4](016-interruptions.md) for the other allowed $D$.

**High gap.** Suppress the index. Treat the end runs as powers, and apply (3) with the middle taken either as one piece or in a partition attaining $L_K(Y)$. Its contribution on the right is at most

$$\min\{d+S+O(\log(d+1)),\ \lambda L_K(Y)\}$$

by [Note 019, (4)](019-drops.md). Its full length $d$ occurs on the left. The trough is at or after the initial E run. Recovery needs at least $\Delta/\beta$ more steps, hence $d\ge a_j+\Delta/\beta$. Subtracting $d$ leaves at most $P_{j,K}+o(J)$.

**Low gap.** End the preceding interval at the old record. This gives a credit of $a_j=v_2(x_{t_j})$ on the left of (3). Restart within the gap, using one of the following two choices. Here $H'=H_{j+1}$, $b=b_j$, and $H_j-\Delta=o(J)$.

1. Restart at the beginning of the final O run, with state $z$. Since $2^b\mid z+1$ and $H'=\log_2(z+1)+\beta b$, its log height $\log_2(z+1)$ is at least $H'/\lambda$. The entire remaining run stays high. Those $b$ letters are a power, so the restart contributes at most
   $$H'-\beta b-b-a_j= S_j+o(J)$$
   after subtracting the duration used and the previous credit. Here $0<H'-H_j\le\beta$.

2. Fix a small $\mu>0$ below $\gamma/(4\lambda)$. Restart at the first site after the last one in this gap with height below $\mu J$. Its height is at most $\mu J+\beta$. The restart occurs after the initial E run and no later than the start of the final O run, by the bound on $z$ above. The remaining length is at least $(H'-\mu J-\beta)/\beta$. A suffix of $Y$ still has a partition with total distinct length at most $L_K(Y)$ in at most $2K$ pieces. If the cut splits a piece, split **every** occurrence of that word in the same position before restricting to the suffix. Apply (3) and subtract the remaining duration and the previous credit. The net contribution is at most
   $$\mu J+\beta+\lambda L_K(Y)-\frac{H'-\mu J-\beta}{\beta}-a_j
   \le\lambda L_K(Y)-\Delta/\beta-a_j+O(\mu J)+O(1).$$

Choose the cheaper option separately for each low gap. The intervals from the start or each restart to the next low gap or the final record all have a positive height floor on the scale $J$ for fixed $\mu$. Apply (3) to each and add. Every short gap is covered. No assertion is needed on the skipped parts of the low gaps. Each restart contributes at most $P_{j,K}+O(\mu J)+o(J)$. The number of restarts is bounded, so take $J\to\infty$ first and then $\mu\downarrow0$. This proves (4) since any violating subsequence would allow the same choices.

## 4. Counting the gaps

For a prefix ending at time $t$ and record height $H$, (4) gives

$$H+\beta a\le\lambda H_J+\beta W+o(J),\qquad
H\le A t+\left(1+\frac{\beta}{1+\delta}\right)H_J+o(J).\tag{5}$$

Indeed $H\le H_J+\beta U+O_F(1)$ since each completed long gap adds at most $\beta$. Each drop takes at least $\Delta$ steps and its recovery at least $\Delta/\beta$, and $P_{j,K}\le\Delta_j$. Thus $t-t_J\ge U+W/\delta$. Combining with (4) gives $(1+\delta)U\le\delta(t-t_J)+H_J+o(J)$, proving (5).

Now take any sufficiently late window $[J,FJ)$. If it contains more than $m=\lceil\ln F/\tau\rceil$ long gaps, their weights already sum to at least $\ln F$. In the other windows use (5), which now applies with a fixed bound on the number of long gaps for each fixed $F$.

For a long gap with $H_j/t_j\le M+\zeta$, its increment of $W$ is $p_{j,K}(H_j+\beta a_j)$. By (5),

$$W_{\rm new}\le e^{\omega_j}W_{\rm old}+C_\zeta J+o(J)$$

with a constant independent of $F$, since $H_J\le J$ eventually. The same holds when the rate test fails. If $M=G$, failure is eventually impossible. Otherwise $M=A$, and the second part of (5) gives $\zeta t_j\le 2H_J+o(J)$, so even $H_j$ is $O_\zeta(J)+o(J)$.

Starting with zero, iterate at most $m$ times. By $H_{FJ}\ge(\gamma/2)FJ$ and (5) at the last record, for all sufficiently large $J$ we obtain

$$\sum_{\substack{J\le j<FJ\\ d_j>D}}\omega_j
\ge\ln F-\ln(C'_{\zeta,\gamma}(m+1)).$$

Take $C'_{\zeta,\gamma}\ge1$ independent of $F$. The bound holds in the denser windows as well. Sum over consecutive windows with $J$ a power of $F$, discarding a possible last partial window. Divide by $\ln R$ and take the lower limit at fixed $F$. This gives at least $1-\ln(C'_{\zeta,\gamma}(m+1))/\ln F$. Now let $F$ grow. Since $m=O_\tau(\ln F)$ we obtain (1).

## 5. Checks, sources and limits

```sh
python -B collatz/checks/hybrid.py
python -B collatz/checks/hybrid.py --csv
```

The program checks the two end credits and the recovery time bound at every candidate cut on all 14,927 distinct multi-step record pairs from the sample in [Note 019](019-drops.md). For the 30 with $S_j>0$, it enumerates every partition of the middle into at most four pieces. The [data](../data/hybrid.csv) include the baseline records and give the minimum distinct lengths at each cap. The column sums for caps one through four are 1,494, 1,494, 1,368 and 1,245. For the gap from 83,042 to 83,501 the 81-letter middle costs 72 letters with four pieces. The limiting coefficients in §1 are evaluated separately. The finite sample tests neither (1) nor the existence of an escape.

The high-interval proof adapts [Plasma L15351, proof §4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_proof.md#4-the-high-interval-for-a-rational-source) of 26 December 2026. [Plasma L15472](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index.md) studies initial heights after specified prime factors are removed for segments with small dictionaries and distinct inputs. Both are research manuscripts. We include the argument used here to make the dependence clear and claim no priority or formal verification.

**What remains open.** The estimate does not rule out the required deep and complicated gaps. It does not cover a running maximum with zero lower exponential rate, and the count in (2) needs a finite $C$. The next question is whether the full dictionary cost in (3) can be used on a simple trajectory without a height floor. That would give access to the whole of a deep excursion, including the time before the restart.
