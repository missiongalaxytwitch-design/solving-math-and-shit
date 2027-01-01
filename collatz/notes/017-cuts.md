# How much can a better split save?

1 January 2027 · Working proof · [Code](../checks/cuts.py) · [All examples](../data/cuts.csv) · [Why the cost matters](016-interruptions.md) · [Log](../LOG.md)

[Note 016](016-interruptions.md) measured the arithmetic contribution of an excursion between two consecutive record highs. Its example of an expensive excursion had a weakness. Four simple runs reduced the cost to zero.

**We can now bound the best guaranteed saving from splitting a gap.** For length $d$ and a budget of $b$ pieces, the worst cases save only order $\sqrt{bd}$ from the previous upper bound, even with short periodic pieces counted for free. Any budget growing more slowly than $d$ leaves the leading coefficient unchanged.

The hard examples occur between genuine positive record highs. Both ends can even agree in an increasing number of ternary digits. We change the starting integer to realize the examples. We do not know whether one escape could keep generating them.

## 1. Precise claim

Use $T(x)=x/2$ on even inputs E and $(3x+1)/2$ on odd inputs O. A gap word is the sequence of departure parities between consecutive strict record highs. For any piece $Y$ with $p$ odd letters in positions $a_1<\cdots<a_p$ numbered from zero, put

$$B_Y=\sum_{i=1}^p2^{a_i}3^{p-i},\qquad
w(Y)=\log_2 c(B_Y),$$

where $c$ removes all factors of 2 and 3 and $c(0)=1$. If there is an O then $B_Y$ is a unit modulo 3 by its last term, and $v_2(B_Y)=a_1$ by its first. Thus $c(B_Y)=B_Y/2^{a_1}$ exactly.

Fix a positive integer $P$. Partition the word into at most $b$ nonempty pieces. Each piece costs $w(Y)$, except that pieces of period at most $P$ may be free. Period $j$ means letters $j$ places apart agree whenever both belong to the piece. Partial repetitions count too. Let $F_{b,P}(W)$ be the least total cost. This is the logarithm of a minimum product of positive integers.

Write $\lambda=\log_2 3$, $\alpha=1/\lambda$, $\beta=\lambda-1$ and $q=2-\alpha$. Suppose $2\le b=b(d)=o(d)$, possibly constant. For some absolute $c_0>0$ and all sufficiently large $d$, every gap word of length $d$ has

$$F_{b,P}(W)\le qd-c_0\sqrt{bd}.\tag{1}$$

Conversely, at infinitely many lengths $d$ there are gaps $W$ with

$$F_{b,P}(W)\ge qd-O(\sqrt{bd}).\tag{2}$$

In fact at these lengths, **every** partition into at most $b$ pieces, allowing some pieces of arbitrary periods $j_i$ to be free, costs at least

$$qd-O\left(\sqrt{bd}+\sum_{\rm free}j_i\right).\tag{3}$$

In (2) we used $\sum j_i\le Pb=o(\sqrt{bd})$. The variable-budget inequalities here concern the finite optimization only. The Subspace Theorem proof in Note 016 requires a fixed bound on the number of pieces and a fixed finite periodic dictionary.

## 2. An upper bound with an explicit cutting rule

Suppose $W$ has $p$ odd and $e=d-p$ even letters. Since the multiplier just before the final O cannot exceed one, $p\le1+\alpha(d-1)$, as in [Note 016, §4](016-interruptions.md). Thus

$$e\ge(1-\alpha)(d-1),\qquad e+\lambda p\le qd+O(1).$$

Without cuts, $B_W\le 2^e(3^p-2^p)$. Put $I=\lfloor\sqrt{bd}\rfloor$. If $p<I$, even the bound $e+\lambda p\le d+\beta I$ saves order $d$ for large $d$.

Otherwise count the E's before the $I$-th O. If fewer than $e/2$ occur, the offset formula gives

$$\frac{B_W}{2^e3^p}\le2^{-e/2}+(2/3)^I.$$

Indeed the first $I$ terms use $a_i\le i-1+e/2$ and the rest use $a_i\le i-1+e$. Sum the two geometric series. This saves at least $\beta I-O(1)$ bits for large $d$ since $I=o(d)$.

If at least $e/2$ occur, consider the $I$ runs of E's immediately preceding those O's, allowing empty runs. Cut immediately before the $b-1$ longest nonempty runs, or all if there are fewer. A run already at the start requires no cut. The chosen runs have total length at least

$$\frac{(b-1)e}{2I}\gg\sqrt{bd}.$$

Every chosen run now leads a piece, so its power of two is removed by $c$. A piece with $e'$ even and $p'$ odd letters and $l$ leading E's costs at most $e'-l+\lambda p'$, including an all-E piece. Summing proves (1).

## 3. Building gaps that resist cuts

Choose arbitrarily large $p$ with

$$d=\lfloor\lambda p\rfloor,\qquad 0<\lambda p-d<\beta/2.$$

These exist by density of the fractional parts of multiples of the irrational $\lambda$. Set $e=d-p$, $m=\lfloor\sqrt{d/b}\rfloor$ and $h=\lfloor p/m\rfloor$. Both $m$ and $h$ tend to infinity. In particular $h=O(\sqrt{bd})$.

We will use two lists of $h$ run lengths with prescribed totals. Write $t_i$ for the parity of the binary digit sum of $i$, beginning at index 0. To make a list of sum $S$, choose $A,r$ by

$$S-2\sum_{i=0}^{h-1}t_i=Ah+r,\qquad 0\le r<h.$$

Use entries $A+2t_i+\mathbf 1_{i\ge h-r}$. Thus each entry determines its bit $t_i$, by subtracting $A$ and taking the integer part after division by two.

Make the first list $u_i$ with sum $e-h$ and the second $v_i$ with sum $p-h$. The entries differ from their means by at most three. The means are asymptotic to $\beta m$ and $m$, respectively, so all entries are at least three for large $d$, with maximum $M=O(m)$. Now form the chronological word

$$U=\prod_{i=0}^{h-1}\mathrm E^{u_i}\mathrm O,\qquad
V=\prod_{i=0}^{h-1}\mathrm E\mathrm O^{v_i},\qquad W=UV.$$

These products denote concatenation. There are $e$ E's and $p$ O's overall, and $|U|=e$.

**Why this is a first crossing.** On the base-two log scale the multiplier changes by $-1$ on E and $\beta$ on O. Each complete block of $U$ loses at least $2-\beta$. Each block of $V$ gains at least $3\beta-1>\beta$. Inside either type of block the maximum prefix gain occurs at a boundary. All earlier boundaries in $V$ are therefore more than $\beta$ below the final gain. The penultimate letter leaves the total gain below $-\beta/2$, and the final gain is positive. In particular every nonempty proper prefix has gain at most $-\beta/2$.

**Realizing the gap.** Let $k=v_{h-1}$ be the final odd run length. Fix any positive integer $s$. The parity word $W^s$ specifies one starting residue modulo $2^{sd}$. By the Chinese remainder theorem choose $y$ in that class with

$$2^{sd}\le y\le(3^k+1)2^{sd},\qquad y\equiv-1\pmod{3^k}.$$

For any proper nonempty prefix of one copy, its additive part is at most $(3/2)^p-1$ by dropping the even halvings. This is $o(2^d)$ since $\beta p<d$ with a linear margin. The multiplier is at most $2^{-\beta/2}$. Thus on each copy, beginning at height at least $y$, all intermediate states are below its starting height, and the final state is strictly above. Each endpoint plus one is divisible by $3^k$ because of the last $k$ O's.

Start the actual path $k$ steps earlier at $2^k(y+1)/3^k-1$. This positive integer takes $k$ consecutive odd steps up to $y$. Hence $y$ itself is a strict high and the copies give $s$ consecutive returns to the same record residue. Every one of the $s+1$ highs ends in $k$ digits equal to 2 in base 3. Their depth $k$ grows with $d$.

There is no contradiction with the short-return bound in Note 015. Here $k=O(m)$ and the return takes $d$ steps. Also the chosen starting height depends on $s$.

## 4. Why a long mixed piece cannot have a short period

The bits $t_i$ are the [Thue–Morse sequence](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf). We include the property we need. There is no contiguous repetition of three copies of a nonempty word, called a cube.

Indeed $t_{2i}=t_i$ and $t_{2i+1}=1-t_i$. If a cube had even block length, sampling every second bit would give a shorter cube in the same sequence or its complement, hence also in the sequence after complementing back. For odd block length, each adjacent pair in one cyclic block occurs at two starts of opposite parity inside the three copies. At the even start its entries differ. Thus every cyclic pair would differ, impossible for an odd cycle. This proves the claim by taking a shortest cube.

Each of our run-length lists is cube-free because its entries determine the corresponding bits. Consider a piece containing both letters and having period $j$. If it has length at least $8j$, some $4j$ consecutive letters are entirely in $U$ or entirely in $V$. They are four copies of a length-$j$ word, necessarily mixed since any complete period contains both letters.

In $U$ mark an O in each copy at the same offset. The successive gaps between all O's from the first mark up through the fourth are three copies of the same nonempty list. Subtracting one from each gap gives a cube in the list of $u_i$. In $V$ mark E's and use the $v_i$ instead. Both are impossible. Thus a mixed periodic piece has length less than $8j$. A constant piece has length at most $M$.

## 5. A lower bound for every partition

For any piece $Y$, charge it the auxiliary weight

$$w_*(Y)=|Y\cap U|+\lambda\,\#\{\text{O's in }Y\cap V\},$$

where the intersections refer to positions in the word. This weight adds over pieces.

**Paid pieces.** We show $w(Y)\ge w_*(Y)-(2M+1)$. If $Y$ contains an O in $V$, select the first such O in the formula for $B_Y$. Its position is at least $|Y\cap U|$ and its remaining odd count equals the number in $Y\cap V$ minus one. Removing the leading power of two loses at most $M$ more bits. This gives the desired estimate since $\lambda<2$.

If all its odd letters are in $U$, take the last one. Its zero-based position is at least $|Y\cap U|-M-1$, and again at most $M$ bits are removed. If there is no O at all, $w_*(Y)\le M$.

**Free pieces.** A constant piece has weight at most $\lambda M<2M$. A mixed piece of period $j$ has weight less than $8\lambda j$ by §4.

Summing for at most $b$ pieces gives the lower bound

$$e+\lambda(p-h)-(2M+1)b-8\lambda\sum_{\rm free} j_i.$$

Now $e+\lambda p=qd+O(1)$, $h=O(\sqrt{bd})$ and $Mb=O(\sqrt{bd})$. This proves (3) and hence (2).

One can read this as a limitation on applying Note 016 to the **interior of a gap**. Even a growing but sublinear budget of pieces and a sublinear total of free period lengths cannot improve the worst-case leading coefficient. The construction does not limit what could be gained by using information from a much earlier part of the same positive path.

## 6. Exact checks

```sh
python -B collatz/checks/cuts.py
```

Use Python 3.10 or newer. The script constructs two variants at seven lengths. For stride 2 it uses §3 with $b=2$. For stride 1 it replaces $2t_i$ by $t_i$ throughout the list formula. In the second case each list is cube-free separately on either side of the rounding cut, giving four regions and the weaker length bound $16j$ in §4. Both have the same asymptotic orders.

| Steps | Stride | Single core, bits | Best product, bits | Matching digits |
|---:|---:|---:|---:|---:|
| 206 | 1 | 259 | 229 | 9 |
| 206 | 2 | 260 | 230 | 9 |
| 412 | 1 | 531 | 489 | 13 |
| 412 | 2 | 531 | 487 | 13 |
| 813 | 1 | 1,065 | 1,001 | 20 |
| 813 | 2 | 1,065 | 1,002 | 19 |

The script checks the optimizer against exhaustive splitting on all 1,022 nonempty binary words through length nine, using up to three pieces with periods through two free. For the table above, the dynamic program minimizes the exact product of the charged cores using at most **four** pieces, with periods through four free. For each final piece it multiplies the optimum on the preceding prefix by that piece's contribution, taking the smallest product over all cut positions and allowed piece counts. The table reports integer bit lengths, the floor of log base two plus one. The optimization budget is separate from the parameter used to generate the example.

For the four longer lengths the script skips the quadratic optimization. At all lengths it checks the upper-bound cutting rule on each word and its reversal for budgets 2, 4 and 8. It realizes one and three consecutive copies of each word and replays the positive trajectory step by step. At length 12,984 the three-copy example returns to the same last 79 ternary digits three times. These are finite witnesses to the gap construction. An infinite escaping trajectory would require a separate argument.
