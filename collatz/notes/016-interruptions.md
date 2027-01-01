# How often must runs of record highs break?

1 January 2027 · Working proof · [Exact checks](../checks/interruptions.py) · [Previous result](015-forks.md) · [Log](../LOG.md)

Consider a hypothetical positive escape under the shortcut map $T$. A run of consecutive record highs ends at an even record. The next step halves it. How many such runs are needed?

**If the running maximum grows at a steady positive exponential rate, the number of even records through date $N$, divided by $\log N$, must tend to infinity.** The same conclusion holds if the proportion of steps setting new records tends to a positive limit. The argument allows arbitrary drops between highs. We also get necessary bounds when these limits fail to exist.

The distinction between even **steps** and even **records** matters. One long excursion below an old high could contain many even steps and no records at all.

## 1. Statement

Let $x_t=T^t(x_0)$, with $x_0$ a positive integer and $T(x)=x/2$ on even inputs E, $(3x+1)/2$ on odd inputs O. Suppose $x_t$ escapes, so its states are distinct and tend to infinity. Write

$$H_N=\max_{0\le i\le N}x_i,\qquad R_N=\#\{1\le i\le N:x_i>H_{i-1}\}.$$

Write $t_j$ for the date of the $j$-th record, with $t_0=0$ as a baseline. Put $y_j=x_{t_j}$ and $d_j=t_{j+1}-t_j$. Set

$$A_D(J)=\#\{0\le j<J:d_j>D\}.$$

For $D=1$ we have $d_j>1$ exactly when $y_j$ is even. At a date $N$ the count of even strict records differs from $A_1(R_N)$ by at most one because of the baseline and the final uncompleted gap.

We prove the following for $D=1$ with no further condition. It also holds for any fixed positive integer $D$ such that at some depth $k\ge1$ the number $r_k$ of infinitely recurring record residues modulo $3^k$ satisfies $D(r_k+1)\le k+1$. In particular if $\liminf r_k/k=0$, it holds for every fixed $D$ separately.

Let $\beta=\log_2(3/2)$, $\alpha=\log_3 2$ and $q=2-\alpha$. If

$$\liminf_{J\to\infty}\frac{A_D(J)}{\ln J}<\infty,\tag{1}$$

then

$$\liminf_{N\to\infty}\frac{R_N}{N}\le 1-\frac1q=0.269577\ldots,$$

$$\liminf_{N\to\infty}\frac{\log_2 H_N}{N}\le\beta(1-1/q)=0.157692\ldots.\tag{2}$$

Moreover **neither ratio in (2) can converge to a positive number under (1)**. Equivalently, convergence of either to a positive value forces $A_D(J)/\ln J\to\infty$. Then $R_N$ has a positive linear lower bound, so $\ln R_N\sim\ln N$. For $D=1$ this gives the assertion about even records.

We use a classical Diophantine theorem in §3. All constants implicit in the asymptotic assertions may depend on the escape. The proof gives no effective starting date.

## 2. A bound for an interrupted periodic pattern

Consider any sequence of windows on the same escape, with starting date and length $n$ both tending to infinity. Write $x$ for the initial state of a window. Partition its $n$ parity letters into a **bounded number** of pieces. Each piece is either

* any positive power of a word from a fixed finite list, or
* an arbitrary word $W$, called an interruption, of unrestricted length.

For a word of length $d$ with $p$ odd letters put

$$T_W(z)=\frac{3^p z+B_W}{2^d},\qquad B_W=\sum_{j=1}^p 2^{a_j}3^{p-j},$$

where $a_j$ are the zero-based odd positions. For integers $b>0$ let $c(b)$ be what remains after removing all factors of 2 and 3. Set $c(0)=1$ for this estimate. We claim

$$n\le\log_2 x+\sum_{\text{interruptions }W}\log_2 c(B_W)+o(n).\tag{3}$$

This counts the arithmetic contribution of an entire interruption once. A large number of interruptions would change the dimension of the argument below. We make no uniform claim in that number.

## 3. Proof of (3)

Use local states $z_0=x,\ldots,z_n$ and put $M_i=2^i/3^{P_i}$, with $P_i$ the odd count before local time $i$. By [Note 010, §2](010-targets.md) the sum of reciprocal states over the entire escape is finite. Thus uniformly over even arbitrarily long windows beginning sufficiently late,

$$\frac{M_i z_i}{x}
=\prod_{\substack{h<i\\z_h\ \mathrm{odd}}}\left(1+\frac1{3z_h}\right)
=1+o(1).$$

Also $\min_{0\le i\le n}z_i\to\infty$, so $M_i=o(x)$. For a piece occupying $[i,j)$ write the difference $M_i z_i-M_j z_j$ as follows.

* For an interruption $W$ use one coordinate $-M_i B_W/3^{p(W)}$. It is $o(x)$ since it is the difference of two quantities equal to $x(1+o(1))$.
* For a power of a word $V$, let $a_V=B_V/(2^{|V|}-3^{p(V)})$ be the fixed point of its affine map. All powers have this same fixed point. The difference equals $a_V M_i-a_V M_j$. Use these two signed terms as separate coordinates. Each is $o(x)$ since the fixed points range over a finite list.

Drop zero terms. Denote the remaining coordinates by $Z_i$ with new indices and let $Z_0=x$. The exact relation is

$$Z_0-\sum_{i>0} Z_i=M_n z_n.\tag{4}$$

Take $S=\{\infty,2,3\}$, with the ordinary absolute value at infinity and $|p|_p=1/p$. A product of powers of 2 and 3 has product of absolute values over $S$ equal to one. An interruption contributes exactly $c(B_W)$ to that product, and each periodic coordinate contributes a bounded constant.

**Arithmetic input.** Use the finite-place Subspace Theorem as stated by [Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5). For each place take a fixed system of $m$ independent rational linear forms in $m$ variables. Integer vectors of nonzero maximum norm for which the product of all the corresponding absolute values is bounded by that norm raised to $-\delta$, for fixed $\delta>0$, lie in finitely many proper rational subspaces.

Suppose (3) fails by $\epsilon n$ along a subsequence for some $\epsilon>0$. In particular $x\le 2^n$. Fix the number and types of coordinates by passing to a subsequence. We must allow rational dependencies, for example two adjacent powers can have identical boundary terms up to sign.

Choose a sublist of coordinates of least size that spans all coordinate sequences by constant rational linear combinations on some infinite subsequence, and keep that subsequence. No nonzero fixed rational relation among the selected coordinates can hold on any further infinite subsequence, or we could drop another coordinate. The sublist contains $Z_0$ since all other terms are $o(x)$. In the expansion of any omitted coordinate the coefficient of $Z_0$ is zero, by dividing by $x$ and taking limits.

Use coordinate forms on the selected entries at all places, except at 2 replace the $Z_0$ form by the left side of (4) after substitution. Its coefficient on $Z_0$ remains one, so the forms are independent. The new value has 2-adic norm at most $2^{-n}$ since $z_n$ is an integer. The other two places contribute at most $x$ for the initial coordinate. All remaining selected coordinates together contribute at most a constant times the product over **all** interruptions, since $c(B_W)\ge1$. Thus the product of the forms is at most

$$C x\,2^{-n}\prod_W c(B_W)\le C2^{-\epsilon n}.$$

Multiply the vector by $3^{P_n}$ times a fixed positive integer clearing all periodic denominators. This gives integers, changes the product by at most a fixed factor and leaves maximum norm at most $2^{O(n)}$ since the original entries are $O(x)$ in real size. A sufficiently small fixed $\delta>0$ therefore permits the Subspace Theorem. One proper subspace contains infinitely many vectors, contrary to the minimal choice. In dimension one the same contradiction follows from the product over $S$ of a nonzero integer being at least one. This proves (3).

The leading term $\log_2 x$ reflects a genuine finite obstruction. Starting at $2^m-1$ gives $m$ consecutive O's. A large starting value alone can sustain a long periodic word.

## 4. From arbitrary words to gaps between records

Take a window from one sufficiently late record to another, and suppose the number of gaps longer than $D$ is bounded. Write $L$ for their total duration and $n$ for the window length. We claim

$$n\le\log_2 x+qL+o(n),\qquad q=2-\log_3 2.\tag{5}$$

For $D=1$ the gaps of length one form runs of O's. For larger $D$ use the hypothesis in §1. Beyond a finite initial portion only the $r_k$ recurring record classes appear. Short-gap words have the prefix-free first-crossing property from [Note 015, §5](015-forks.md). Form their labelled graph on those residues, keeping only edges of duration at most $D$.

By the two-walk argument in [Note 015, §2](015-forks.md), no strongly connected component can have two internal departures at the same vertex, because $D(r_k+1)\le k+1$. Thus each component is a single directed cycle or a lone vertex without a loop. Each run of short gaps visits each component at most once. It therefore splits into a bounded number of full powers of fixed cycles and bounded connecting or partial words. A partial word of bounded length can itself be included in a fixed finite list with exponent one. Consequently (3) applies with just the long gaps as interruptions.

For any gap word $W$ of length $d$ and odd count $p$, its final step is O. The state before it cannot exceed the old record, so the multiplier of the first $d-1$ steps is at most one and $p\le1+\alpha(d-1)$. Placing all $d-p$ even letters first maximizes $B_W$ by the offset formula. Thus

$$\log_2 c(B_W)\le\log_2 B_W
<d-p+p\log_2 3\le qd+O(1).$$

Summing over the bounded number of interruptions proves (5). If $n$ is much larger than $\log_2 x$, these long gaps must occupy at least about $1/q=73.04\%$ of the window along such a sequence. That fraction requires both the stated scale separation and a bounded number of interruptions.

## 5. The global consequences

Suppose (1) holds. Fix an integer $C\ge2$. There are arbitrarily late groups of consecutive record indices $J\le j<CJ$ containing only a bounded number of gaps longer than $D$, where the bound may depend on $C$. Indeed if the counts on $[C^i,C^{i+1})$ tended to infinity, their averages would tend to infinity, contradicting (1) even between consecutive powers of $C$.

Take a sequence of these groups with $J\to\infty$ and put $n=t_{CJ}-t_J$, $x=y_J$. Each new high satisfies $y_{j+1}+1\le(3/2)(y_j+1)$, so

$$n\ge(C-1)J,\qquad\log_2 x\le\beta J+O(1).$$

Among the $(C-1)J$ gaps, all but $O_C(1)$ last at most $D$ steps and together occupy $n-L$ steps. Consequently (5) gives

$$\frac{(C-1)J}{n}\le 1-\frac{L}{n}+o(1)
\le 1-\frac1q+\frac{\beta}{q(C-1)}+o(1).$$

At date $t_{CJ}$ the record count is $CJ$ and the time is at least $n$. This bounds the lower limiting record frequency by $C/(C-1)$ times the last expression without the $o(1)$. Now let $C\to\infty$. This proves the first bound in (2). The second follows since $\log_2 H_N\le\log_2(y_0+1)+\beta R_N$.

**If either ratio has a positive limit**, let $F_N$ be its numerator. Then $F_N=aN+o(N)$ for some $a>0$, and $F_N$ stays constant from $t_j$ through $t_{j+1}-1$. Comparing the two endpoints gives $d_j=o(t_j)$. Also $t_j=O(j)$ by the positive limit and $F_{t_j}=O(j+1)$. Thus every gap in the selected groups has duration $o_C(J)$ uniformly for fixed $C$. Only boundedly many are long, whence $L=o_C(J)$.

Now (5) gives $(C-1)J\le\beta J+o_C(J)$ since $n=O_C(J)$. Already $C=2$ contradicts $\beta<1$. This proves the regular-growth and regular-frequency assertions in §1.

## 6. A stronger bound when the interruption count is known

Let $\delta=q-1$, $\lambda=\log_2 3$ and $B=\liminf A_D(J)/\ln J<\infty$. Then

$$\liminf_{N\to\infty}\frac{R_N}{N}
\le\frac{\delta}{\delta+\exp(1/B)},\tag{6}$$

interpreting the bound as zero for $B=0$. The lower bound on the number of gaps from [Note 015, §5](015-forks.md) already rules out zero under its hypotheses. The bound for the lower rate of the running maximum improves by multiplying (6) by $\beta$.

Put $T_*=\limsup t_j/j$. If $T_*=\infty$ the conclusion follows at record dates. Otherwise fix an integer $C\ge2$ and $\epsilon>0$. Infinitely many intervals $[J,CJ)$ with $J$ a power of $C$ contain at most $m=\lceil(B+\epsilon)\ln C\rceil$ long gaps. If all sufficiently late intervals had more, summing up to an arbitrary cutoff would contradict the definition of $B$.

On these intervals list the long-gap indices $s_1<\cdots<s_l$, $l\le m$. Set $s_{l+1}=CJ$ and $S_i=\sum_{h=1}^i d_{s_h}$ with $S_0=0$. We may pass to a subsequence with fixed $l$. Apply (5) to the prefix from $J$ up to but excluding gap $s_i$. Its duration is at least $s_i-J-(i-1)+S_{i-1}$, and at most $O_C(J)$ since $T_*$ is finite. Thus

$$s_i\le\lambda J+\delta S_{i-1}+o(J)\qquad(1\le i\le l+1).$$

This also holds for a bounded or empty prefix by inspection. All estimates concern a fixed finite number of prefixes for each $C$. For $i\le l$, we have $t_{s_i+1}\ge s_i+1+S_i-i$ by counting at least one step per other gap. Thus $S_i\le(T_*-1)s_i+o(J)$. Iterating and taking $J\to\infty$ gives

$$C\le\lambda\sum_{i=0}^{m}[\delta(T_*-1)]^i.$$

Let $C$ tend to infinity through integers. The base of this geometric sum must exceed one, and taking logs gives $1\le(B+\epsilon)\ln(\delta(T_*-1))$. Now let $\epsilon\downarrow0$. Comparing at record dates yields (6).

## 7. What is sharp and what remains open

The coefficient $q$ in the estimate for **one unpartitioned interruption** cannot be reduced uniformly. Choose large $p$ with $d=\lfloor p\log_2 3\rfloor$ and $3^{p-1}<2^{d-1}$. Infinitely many choices exist by density of the fractional parts of multiples of the irrational $\log_2 3$. Put $e=d-p$ and take

$$W=\mathrm{E}\mathrm{O}\,\mathrm{E}^{e-1}\mathrm{O}^{p-1}.$$

All proper nonempty prefixes have multiplier below one and the final multiplier exceeds one. The affine offset is

$$B_W=2\cdot3^{p-1}+2^{e+1}(3^{p-1}-2^{p-1}).$$

For large $p$ it is divisible by 2 exactly once and is a unit modulo 3. Thus $\log_2 c(B_W)=qd+O(1)$. The word can be realized as a genuine gap. Choose arbitrarily large starts $y$ in its parity class modulo $2^d$ with $y\equiv2\bmod3$. The strict multiplier inequalities then give the required first crossing, and $(2y-1)/3$ is a smaller odd predecessor. This gives a previous strict high at $y$.

This example also exposes the loss in that estimate. The very same word is a concatenation of four powers of one-letter words. When the number of such words is bounded, it is better to treat them as periodic pieces in (3). We have no proof that (2) or (6) is sharp.

A slowly growing escape, or an irregular one with sufficiently many long gaps, remains possible under these results. A second positive cycle remains a separate issue.

## 8. Reproduction and related work

```sh
python -B collatz/checks/interruptions.py
```

The script tests the telescoping identity, the 2-adic residual bound and the product over the three places on 3,150 mixed partitions. It also follows starts 1 through 10,000, stopping before a repeated departure or after 192 steps. Among them 7,435 paths set at least one strict record and have their decompositions checked through the last such high. They include 8,927 completed gaps longer than one step after including each start as baseline. Finally it constructs 298 examples from §7 through $p=512$ and checks every step. These checks do not verify the limiting theorem computationally.

The selection of independent coordinates in §3 is related to [paper 173, §§4–6](https://rstation.ai/problems/collatz/papers/173), which treats complexity of parity factors. The arithmetic input is the classical theorem linked in §3. The calculation here uses the offset of each arbitrary gap directly, and applies the result to record dates.

Recent research manuscripts give other restrictions. [Plasma L16198](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_index.md) counts periodic pieces with a period cap. [L13809](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index.md) treats bounded-length interruptions and a common odd density. [L15467](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index.md) gives bounds on separated even departures. These are points of comparison. The gaps counted in (1) can be arbitrarily long, and for $D=1$ each begins at an even strict record, apart from the baseline convention. We make no claim of priority or formal verification.
