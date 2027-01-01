# How much of a climb survives the next drop?

1 January 2027 · Working proof · [Exact checks](../checks/retained.py) · [Log](../LOG.md)

Start at 27 and stop at step 45 of the shortcut map, where the value is 4,616. Part of the path looks like this.

| Date | Value | Least value from here through date 45 |
|---:|---:|---:|
| 3 | 31 | 31 |
| 4 | 47 | 47 |
| 5 | 71 | 71 |
| 6 | 107 | 91 |
| 7 | 161 | 91 |
| 8 | 242 | 91 |

The climb from 31 to 242 takes five odd steps. Only the rise from 31 to 91 survives through date 45. Three of the steps contribute to that rise, the third only in part. Extending the horizon changes the answer. The path from 27 eventually reaches 1.

We bound the share of growth that can survive from long stretches of repeating parity. The stretches may overlap, the pattern may change and its period may grow. For a hypothetical escape whose logarithmic height has a positive lower linear rate, the upper share is **about 36.91%**. There is a finite version with a sharp constant. The statement concerns a single path and requires no equal sums.

## 1. Statement

Let $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. For $x_t=T^t(x_0)$, use binary logarithms and write

$$h_t=\log_2(x_t+1),\qquad L_t=\min_{t\le s\le N} h_s,\qquad c_t=L_{t+1}-L_t.$$

We call $c_t$ the retained rise at step $t$. Put

$$\lambda=\log_2 3,\quad \beta=\lambda-1,\quad
\delta=\frac{\beta}{\lambda}=1-\log_3 2=0.369070\ldots.$$

The height $h_t$ increases by exactly $\beta$ on an odd step and decreases by at most 1 on an even step. Therefore $0\le c_t\le\beta$. A positive $c_t$ requires $h_t=L_t$ and an odd departure. Also $\sum_{t<N}c_t=h_N-L_0$.

Fix $\eta>0$ and an integer period cap $P_N\ge1$ with $P_N=o(N)$. Mark **every** interval of departures $[a,b)\subseteq[0,N)$ satisfying

* $b-a\ge\eta h_a$, and
* its parity word has a period $p\le P_N$. Letters $p$ positions apart must agree wherever both occur.

Let $U$ be their union, counting each step once. As $N\to\infty$, uniformly over positive integer starts,

$$\boxed{\quad \sum_{t\in U} c_t\le\delta h_N+o(N).\quad}\tag{1}$$

The right side uses **final height**, which can include a large starting height. To see sharpness for $0<\eta\le1$, take $x_0=2^N-1$. The first $N$ steps are odd and $x_N=3^N-1$. Thus $h_0=N$, $h_N=\lambda N$, and the whole interval contributes $\beta N=\delta h_N$. This family changes the start with $N$.

**Variant by odd density.** If only marking words that admit a repeating pattern with odd proportion at most $\sigma$, $0\le\sigma\le1$, replace $\delta$ by

$$\delta_\sigma=\frac{g_\sigma}{1+g_\sigma},\qquad
g_\sigma=\max(0,\lambda\sigma-1). \tag{2}$$

For example, at $\sigma=2/3$ the limiting coefficient is below 0.054. Compute the proportion over one complete pattern even when its final copy is incomplete.

## 2. Permanent rises on a hypothetical escape

For one fixed escape take $L_t=\min_{s\ge t}h_s$ instead. Each minimum exists since $x_s\to\infty$. Let $U_\infty$ be the union of **all** finite intervals satisfying the length condition, with period at most $P(a)$ at starting date $a$, where $P(a)=o(a)$ as $a\to\infty$. Then

$$
\sum_{\substack{t<N\\t\in U_\infty}}c_t
\le\delta L_N+o(N). \tag{3}
$$

The variant (2) also holds. If $\liminf h_t/t>0$, then $L_N$ is at least a positive constant times $N$ eventually. Divide (3) by $L_N-L_0$ to get the claimed upper share. Thus at least $1/\lambda=0.630929\ldots$ of permanent growth, in the lower limit, must come **outside** these intervals. A slowly growing escape can still make the error in (3) as large as the quantity being studied.

## 3. A more general way to mark an interval

The proof also covers an arithmetic condition that does not require repeating letters. Write $r(a,b)$ for the number of odd inputs on $[a,b)$. Keep the same length threshold. We can include in $U$ every interval for which integers $q>0,z$ satisfy

$$
3^{r(a,b)}\mid qx_b-z,\qquad
0\ne qx_b-z,\qquad \log_2(q+|z|)\le P_N. \tag{4}
$$

Here $P_N$ bounds a bit length and still satisfies $P_N=o(N)$. For $U_\infty$ use $P(a)$ instead. Bound (1) or (3) applies to the combined union. The improvement (2) only concerns the periodic family.

For the same path from 27, the interval $[22,31)$ runs from 890 to 425 with word EOEEOOOEO, where O and E denote odd and even departures. There are five O's. We have $4\cdot425+1=7\cdot3^5$. The reference ending at $-1/4$ starts at $-6$ and follows the same affine formulas through the nine steps. A reference uses the branch chosen by the actual orbit, regardless of the parity of the reference itself.

**Relation to prior work.** The interval estimate below is a specialization of the separate-reference method in [Plasma L15819, equation (1)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index.md). Compare the divisibility bounds in [L13851](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index.md) and the odd-run count in [L13772](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index.md). Here we take the union, weight steps by future minima and allow the terminal test (4). We give the needed argument directly using [Note 016](016-interruptions.md) and the classical Subspace Theorem. We make no claim of priority.

## 4. Obtaining a bounded list of pieces

Fix $\epsilon>0$. Ignore steps with $L_t<\epsilon N$. Their total contribution is at most $\epsilon N+\beta$ by monotonicity, including the last step across the threshold.

If a marked interval $[a,b)$ contains a remaining step $t$, then

$$
\epsilon N\le h_t\le h_a+\beta(b-a)
\le(\eta^{-1}+\beta)(b-a).
$$

Hence each relevant interval contained in $[0,N)$ has length at least a fixed positive multiple of $N$. Take an inclusion-minimal subcover of their union. Its multiplicity is at most two. Indeed if three intervals cover a common step, the two reaching farthest left and right together cover the third, or one contains another. Thus at most $2(\eta^{-1}+\beta)/\epsilon$ intervals are required.

For (3), all intervals continuing past $N$ truncate to nested suffixes. Add just the longest such suffix if any, retaining the original interval as its witness. The maximum of $P(a)$ for $a<N$ is $o(N)$.

Split the union into disjoint pieces contained in selected intervals, for example by cutting at their endpoints. Remove the ignored low prefix. In each piece keep only the span from its first positive $c_t$ to just after its last positive $c_t$, dropping empty pieces. This preserves the remaining contribution exactly. Write these disjoint spans as $[u_i,v_i)$ in time order, for $1\le i\le k$. Put $\ell_i=v_i-u_i$ and $C_i=L_{v_i}-L_{u_i}$. At the endpoints,

$$h_{u_i}=L_{u_i},\qquad L_{v_i}\le h_{v_i}\le L_{v_i}+\beta.$$

Indeed $h_{v_i-1}=L_{v_i-1}$ and the last step is odd. All states from $u_1$ onward through the horizon have height at least $\epsilon N$. If $k=0$ the bound is immediate.

## 5. Short rational references after trimming

For each retained piece there are rational values $y_{u_i},y_{v_i}$, related by the actual affine steps of the piece, with numerators and denominators of size $2^{o(N)}$ in absolute value. The two cases have different reasons.

**Periodic interval.** Take the rational fixed point of one full period from the starting phase. If a period of length $p$ has $r$ odd steps and map $x\mapsto(3^r x+B)/2^p$, its fixed point is $B/(2^p-3^r)$. The denominator is nonzero. The numerator and denominator have $O(p)$ bits by composition. Moving along the repeating branches takes this fixed point to the fixed point for each rotated period. Thus both endpoints have the required bound, even when trimming leaves less than a period.

**Terminal congruence.** For the original interval $[a,b)$ of (4) put $y_b=z/q$ and solve the affine steps backwards. For $a\le s\le b$ we have

$$
q y_s=q x_s-\frac{2^{b-s}}{3^{r(s,b)}}(q x_b-z)\in\mathbb Z.
$$

To control the real size at $s=u_i$ or $s=v_i$, write $A_{s,j}=3^{r(s,j)}2^{s-j}$. All states from $s$ through $b$ have height at least $h_s-\beta$. For the infinite version we first check that even the untruncated end satisfies $b-s=O(N)$. Since (4) gives a nonzero integer multiple of $3^{r(s,b)}$, we have

$$
3^{r(s,b)}\le 2^{o(N)}(x_b+1),\qquad
x_b\le A_{s,b}x_s\exp\left(O((b-s)2^{-\epsilon N})\right).
$$

The latter follows by multiplying the odd-step corrections $1+1/(3x_j)$. Cancel $3^{r(s,b)}$ using $x_b+1\le2x_b$ and take logs. This gives $b-s\le h_s+o(N)+O((b-s)2^{-\epsilon N})=O(N)$ after absorption, since the escape starts at a fixed integer and $s\le N$.

In both versions the correction product over $[s,j)$ is now $1+o(1)$ uniformly for $s\le j\le b$. Hence $A_{s,j}$ is bounded below by an absolute positive constant, using $h_j\ge h_s-\beta$. Direct composition yields

$$
y_s=\frac{z/q}{A_{s,b}}-
\sum_{\substack{s\le j<b\\x_j\ \mathrm{odd}}}\frac{1}{3A_{s,j}}.
$$

Thus $|y_s|=O(|z/q|+N)$ and its denominator divides $q$. This proves the reference claim.

## 6. The inequality for the selected pieces

We prove, for the trimmed list,

$$\boxed{\quad \sum_{i=1}^k(\ell_i+C_i)\le L_{v_k}+o(N).\quad}\tag{5}$$

We may suppose $h_N=O(N)$, since $\sum\ell_i\le N$ and the main claim is trivial when $h_N/N\to\infty$ in the finite version. In fact for nonempty families of complete qualifying intervals $h_a\le N/\eta$ at their original starts, so $h_N\le(\eta^{-1}+\beta)N$. Then $h_t=O(N)$ throughout, since each height drop is at most 1. In the infinite version use the fixed start.

Let $n=v_k-u_1$ and $x=x_{u_1}$. Between successive selected pieces are gaps $W_i$ of length $d_i=u_{i+1}-v_i$. Allow empty gaps. Write $T_W(w)=(3^r w+B_W)/2^d$ for a gap. Let $c(B)$ denote the positive part left after removing all powers of 2 and 3 from a positive integer $B$, with $c(0)=1$. We need

$$
n\le \log_2 x+\sum_{i<k}\log_2 c(B_{W_i})+o(N). \tag{6}
$$

This is [Note 016, §3](016-interruptions.md) with varying rational references on an exponentially high segment. We give the details because the references and periods can change with $N$.

**Linear forms.** Put $M_j=1/A_{u_1,j}$ on the span. The correction product gives $M_j x_j=x(1+o(1))$ uniformly. For a selected piece $[u,v)$ write $M_u x_u-M_v x_v=M_u y_u-M_v y_v$ and use the two signed terms on the right as separate coordinates. Each is $o(x)$ since $x_u,x_v\ge2^{\epsilon N}-1$ and the references have $o(N)$ bits. For each gap starting at $v$, use its difference $-M_v B_W/3^r$ as one coordinate. This too is $o(x)$. Omit zeros and number these coordinates $Z_j$ starting at 1. With $Z_0=x$ we have

$$Z_0-\sum_{j>0}Z_j=M_{v_k}x_{v_k}.$$

Suppose (6) fails by at least $\kappa N$ infinitely often, $\kappa>0$. Pass to a subsequence with fixed coordinate count and types. Among sublists spanning all coordinates by fixed rational linear combinations on some infinite subsequence, take a shortest one and keep that subsequence. No nontrivial fixed rational relation among the selected entries can hold infinitely often. The list must include $Z_0$ since all other coordinates are $o(x)$. Every omitted entry has zero coefficient on $Z_0$ in its expansion, by dividing by $x$ and taking limits.

At the real place and at 3 use the selected coordinates as linear forms. At 2 keep these forms except for $Z_0$, replacing it by the displayed left side after substitution. These forms are fixed and independent at each place because the replacement retains coefficient 1 on $Z_0$. Use the usual absolute values with $|p|_p=1/p$.

The replacement has 2-adic norm at most $2^{-n}$. The real and 3-adic factors from $Z_0$ cost at most $x$. A selected gap coordinate contributes $c(B_W)$ to the product over the three places, since powers of 2 and 3 cancel. A selected reference coordinate contributes at most $2^{o(N)}$ by its rational height. Thus the total product is at most

$$
2^{o(N)}x\,2^{-n}\prod_{i<k}c(B_{W_i})
\le 2^{-\kappa N+o(N)}.
$$

Clear denominators with $3^{r(u_1,v_k)}$ times the product of the reference denominators. The power of 3 cancels across places and the other factors cost $2^{o(N)}$ since $k$ is bounded. The resulting integer vector has maximum norm at most $2^{O(N)}$. By the [finite-place Subspace Theorem, Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5), the product bound puts the vectors in finitely many proper rational subspaces. This contradicts the choice of sublist. In dimension one the product for a nonzero integer is at least one, also impossible. This proves (6).

**Telescoping.** By [Note 019, §2](019-drops.md), for the gap from $v_i$ to $u_{i+1}$,

$$
\log_2 c(B_{W_i})\le d_i+\log_2(d_i+1)+h_{u_{i+1}}-L_{v_i}.
$$

Indeed, each odd step at a value $w$ adds $1/2$ before subsequent multiplication. Its final contribution is at most $x_{u_{i+1}}/(3w+1)$, since later offsets are nonnegative. Use $w+1\ge2^{L_{v_i}}$ and sum these contributions to $B_{W_i}/2^{d_i}$. A zero offset satisfies the estimate directly.

Cancel $\sum d_i$ from (6). Using $h_{u_i}=L_{u_i}$ gives

$$
\sum_i\ell_i\le L_{u_1}+\sum_{i<k}(L_{u_{i+1}}-L_{v_i})+o(N)
=L_{v_k}-\sum_i C_i+o(N).
$$

This is (5).

## 7. Finishing the bound

We have $C_i\le\beta\ell_i$. Combining with (5) yields $\sum_i C_i\le\delta L_{v_k}+o(N)$. A more precise calculation shows the effect of even steps. Let $E_i$ count them in the retained piece and $D_i=h_{v_i}-L_{v_i}$. Since departures here are at exponentially large states, every even step changes height by $-1+O(2^{-\epsilon N})$. Hence

$$C_i=\beta\ell_i-\lambda E_i-D_i+o(1).$$

Consequently (5) gives

$$
\sum_i C_i+\sum_i E_i+\frac{1}{\lambda}\sum_i D_i
\le\delta L_{v_k}+o(N).
$$

For (2), any substring of a repeating word with odd proportion at most $\sigma$ has at most $\sigma\ell_i+P_N$ odd letters, by taking full periods and one remainder from its starting phase. The same holds with $\max_{a<N}P(a)$ in the infinite version. Thus $\sum_i C_i\le g_\sigma\sum_i\ell_i+o(N)$, which gives (2) via (5).

Finally $L_{v_k}\le L_N$. Restore the ignored contribution of at most $\epsilon N+\beta$, take the upper limit after dividing the excess by $N$ and then let $\epsilon$ decrease to zero. This proves (1) and (3).

## 8. Checks and open question

```sh
python -B collatz/checks/retained.py
```

The script checks every parity word of length 14 on its least positive representative modulo $2^{14}$. With $\eta=1/2$ and period cap 3, 5,156 words give positive covered growth and 861 leave more than one piece under the script's trimming rule. It checks coverage, the affine identities, the gap cost and the telescoping calculation with exact fractions. It also checks the equality family for $2\le N\le256$ and 954 terminal congruence cases with positive retained rise on the path from 27 through step 45.

These computations do not certify an onset for the asymptotic estimate. The Subspace Theorem argument here supplies none. A natural next question is whether one can still bound the share when a long interval contains many scattered deviations from a repeating word. The proof needs a bounded number of pieces after trimming.
