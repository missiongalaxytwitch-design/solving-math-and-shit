# How many different exits can the two arms share?

1 January 2027 · Working proof and finite tests · [Verifier](../checks/shared.js) · [Log](../LOG.md)

A count of distinct first exits can be large even if every one of the pairs used in that count agrees on reaching 1. We show this in the actual shortcut graph. The construction uses pairs that meet after five steps. The main difficulty is keeping enough distinct exit values when paths from different pairs merge later.

For $T(2n)=n$, $T(2n+1)=3n+2$, an exit means the **first shortcut value strictly above** the cap $H$. If no such value occurs, the start contributes no exit. Set
$$
 X=2^m,\qquad \lambda=\log_2 3,\qquad
 u=\tfrac34\lambda-1=0.1887218\ldots,\qquad \theta=H_2(1/\lambda),
$$
where $H_2$ denotes binary entropy in bits.

## 1. Two orders of magnitude

Take $m$ sufficiently large and $16X\le H\le X^{1+u}$. Count **distinct** exits shared by a pair
$$
             v,\ 3v,\qquad X<v<3X,\qquad v\equiv5\bmod6
$$
whose two arms agree by step five and first exit by step $m-3$.

**Theorem.** This count is $\asymp X^2/H$, with absolute constants. Even when the time restriction is removed and *all* starts up to $9X$ are included, the number of distinct exits is at most
$$
                    O\left(X^2/H + X^\theta/\sqrt m\right).      \tag{1}
$$
Thus the orders still match without a deadline for $16X\le H\le X^{2-\theta}\sqrt m$.

For $H\ge132000X$ in the indicated ranges the conclusions apply also to the full test band of [Note 073](073-ceilings.md) with $Y=X$. Indeed the same upper bounds work up to $75000X$ with different absolute constants. Every pair used for the lower bound is a loop in that note's graph. It contributes nothing to any cut, even if the labels are refined to distinguish exact exits.

**Context.** [Weaver, paper 249](https://rstation.ai/problems/collatz/papers/249) gives a more precise distribution for distinct ordinary first crossings from an unrestricted initial interval in its parameter range. Ordinary and shortcut caps differ by a factor of two in that setting. [Paper 448, §§9.3–10](https://rstation.ai/problems/collatz/papers/448) uses a biased parity walk to count high excursions and construct sparse sets of targets. Here we impose a simultaneous five-step meeting, restrict the start to a progression and bound collisions by a forward count. The proofs of the displayed order estimates here do not require either paper.

## 2. The five-step meeting

Use $x=81a+20$ in $[X,2X)$ and put $v=96a+23=(32x-19)/27$. The paths through step five are
$$
\begin{aligned}
 v&\to144a+35\to216a+53\to324a+80\to162a+40\to x,\\
 3v&\to432a+104\to216a+52\to108a+26\to54a+13\to x .
\end{aligned}
$$
For large $X$ this gives the required range and congruence. All vertices shown are at most $(16x-8)/3<16X$. It suffices to count distinct exits from these $x$ by time $n=m-8$.

## 3. A family of rapid ascents

For a word of even and odd shortcuts, let $q_i$ count the odd letters through step $i$. Write
$$
 A_i=3^{q_i}/2^i,\qquad T^i x=A_i(x+b_i),\qquad
 b_i=\sum_{j<i:\ \text{step }j+1\text{ odd}}1/(3A_j).          \tag{2}
$$
Each word of length $i$ specifies one class of starts modulo $2^i$. Indeed at the next step the two lifts have current values differing by the odd integer $3^{q_i}$.

Put $M=H/X$. Select starts $x$ of §2 exiting at time $t\le n$ with
$$
                   A_i\ge1,\qquad b_i\le64\qquad(0\le i\le t).   \tag{3}
$$
There are $\gg X/M$ of them. To see this, first give the letters independent odd probability $3/4$. The increments of $\log_2 A_i$ then have mean $u>1/8$. With probability bounded below, simultaneously
$$
             A_i\ge2^{i/8}\ (i\le n),\qquad A_n>X^u .
$$
Indeed require a fixed initial run of odd letters. After it the log slope minus $i/8$ has a positive buffer. The remaining walk after subtracting $1/8$ per step has finite all-time minimum almost surely by the strong law. Choose the fixed run long enough that the probability of losing the buffer is below $1/4$. Conditional on that run, the central limit theorem gives probability tending to $1/2$ of exceeding $um$ at time $n=m-8$. This proves the joint lower bound.

Stop a word at its first $A_i>M$, keeping the lower barrier through stopping. Then $M<A_i\le3M/2$. The fair probability of this word is its biased probability divided by $A_i$. The disjoint stopped words thus have total fair mass $\gg1/M$. Each supplies $X/2^i\ge256$ starts in the octave and at least a $1/162$ fraction of them are $20\bmod81$, since their spacing is prime to 81. All these starts exit by step $i$, possibly earlier. The barrier ensures $b_i\le1/(3(1-2^{-1/8}))<64$. This proves the claim.

## 4. Counting collisions across different arrival times

Write $N_e$ for the number of selected starts with exit $e$. We prove
$$
                         \sum_e N_e^2\ll X/M .                  \tag{4}
$$
At exit the state is between $H$ and $2H$, and $x+b_t\le3X$, so $M/3\le A_t\le2M$.

First count all possible words for one arm, including all permitted lengths. Their total weight with a length-$t$ word weighted by $2^{-t}$ is $O(1/M)$. Indeed under fair letters $A_j$ is a nonnegative martingale. Its probability of reaching $M/3$ by $n$ is at most $3/M$. At the first hit it is at most $M/2$. Conditional on that hit, the probability of being at least $M/3$ again $k$ steps later is at most $\sqrt{3/2}\,\rho^k$ by Markov's inequality, where
$$
               \rho=\mathbb E_{\rm fair}\sqrt{A_1}
                    =\frac{1+\sqrt3}{2\sqrt2}<1.
$$
Summing gives the weight bound even if different starts with a common prefix exit on different dates.

Fix a first word of length $t$ with $q$ odd letters. Order each colliding pair so that the second word, of length $t'$, has $q+r$ odd letters for some $r\ge0$. This costs a factor at most two. Use primes for the data of the second path. End its initial segment at the $r$th odd letter, calling that time $w$ and its state $z$. If $r=0$ take $w=0$. Set $d=t'-t-w$.

For each possible initial word of length $w$, there are boundedly many possible $t'$ since $1/6\le A'_{t'}/A_t=3^r2^{t-t'}\le6$. Moreover
$$
 A'_w=2^d A'_{t'}/A_t\ge1,\qquad
 z=2^d(x+b_t)+A'_w(b'_w-b'_{t'}).
$$
The latter identity follows by eliminating $x'$ from equality of the exits. Hence $d\ge-3$ and
$$
                 8z=2^{d+3}x+h,\qquad |h|\le 56\cdot64\cdot2^d
$$
for an integer $h$. There are $O(2^d)$ choices, with an absolute constant.

The second initial word fixes $z\bmod3^r$ since $2^w z=3^r x'+c$ with integer $c$ depending only on this word. For each $h$ this fixes $x\bmod3^r$. The first word already fixes $x\bmod2^t$. In our octave there are at most
$$
      1+\frac{X}{2^t3^r}\le\frac{7X}{2^t3^r}
$$
possibilities since $2^t3^r\le6\cdot2^{t'}\le6X$. Each fixes $z$ and then at most one $x'$ by injectivity of its specified initial word. No enumeration of the remaining letters of the second word is needed.

The cost for this second initial word is therefore $O(X2^{-t}2^d/3^r)=O(X2^{-t}2^{-w})$. Summing over all possible initial words costs only a bounded factor. In fact
$$
  \sum_{w\ge0}\sum_{\text{words of length }w:\ A_w\ge1}2^{-w}
       \le\sum_{w\ge0}\mathbb E_{\rm fair}\sqrt{A_w}
       =\frac1{1-\rho}.
$$
Finally sum over the first words using their weight bound. This proves (4). Cauchy–Schwarz now gives at least $(\sum_e N_e)^2/\sum_e N_e^2\gg X/M$ distinct shared exits.

## 5. Upper bounds with and without a deadline

For the early upper bound extend the starts to $0\le x<16X$. Give each the word of its first $m$ shortcuts. These words are exactly fair under uniform sampling. Apply the same affine branches to an auxiliary real starting value $16X$, obtaining a process $L_j$ that dominates the corresponding trajectory. It is a nonnegative submartingale with $\mathbb E L_m=16X+m/4$ since the conditional expected increment is $1/4$. By the maximal inequality the number of starts exiting by time $m$ is at most $16X(16X+m/4)/H$. For the full test band replace 16 here by $2^{17}$. This proves the early upper bound, even counting starts before removing duplicates.

For a distinct exit with no deadline, take one realizing path and choose its **smallest** value before exit. Different exits give different minima because the trajectory from each minimum is determined. Group these minima in octaves $[N,2N)$ with $N=2^k\le9X$. Those exiting within $k$ steps from their minimum contribute $O(N^2/H)$ by the preceding argument with auxiliary start $2N$.

For the others, every state through $k$ is at least the minimum $z$. Since $A_j\ge2^{-j}$, equation (2) gives $b_k\le2^k\le z$ and $A_k\ge1/2$. Thus $q_k\ge(k-1)/\lambda$. By the parity bijection there are at most
$$
              \sum_{i\ge(k-1)/\lambda}\binom ki
                  \ll \frac{2^{\theta k}}{\sqrt{1+k}}
$$
possibilities. For large $k$ the ratio of successive summands is bounded below one by a fixed margin, and Stirling's bounds give the estimate on the first term. Sum over octaves to get (1), with the same calculation for the larger fixed band.

**Possible extension using a manuscript.** [Avitia, paper 448, Theorem A](https://rstation.ai/problems/collatz/papers/448) bounds the count failing to halve by a specified later deadline by $O(N^{0.933444})$. To use this after the parity horizon one must also control crossings **between** the two deadlines. A simpler way is to charge each exit to its minimum as above and use the high-excursion estimate of that manuscript, §10, Theorem D with lower barrier zero. For clarity, this extension is distinct from (1).

Indeed let $\eta=0.066554$ and $v_*=\min(\log_2(H/(2N)),\eta k)$. Each minimum in $[N,2N)$ must rise strictly above $2^{v_*}$ times itself before dropping below itself. For $v_*\to\infty$ the cited estimate bounds their proportion by $O(2^{-v_*})$. This upper bound is uniform, since any sequence with unbounded ratio to $2^{-v_*}$ would have a subsequence with $v_*\to\infty$. Summation gives $O(X^2/H+X^{1-\eta})$, extending the matching range through $H=X^{1+\eta}$. This paragraph depends on that preprint, which we have not independently verified.

## 6. Finite checks

Run **node collatz/checks/shared.js**. At $H=16X$ the first three rows use the progression of §2. The other rows lift the progression restriction to test more collisions. These are finite checks, including cases below the asymptotic range. The script verifies the five-step construction for the progression and checks the offsets, periods and second moments in §4.

| $m$ | Modulus | Selected | Distinct exits | Sum of squared counts | Largest class | Largest odd-count gap |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 81 | 1,406 | 1,382 | 1,454 | 2 | 4 |
| 24 | 81 | 5,835 | 5,708 | 6,089 | 2 | 6 |
| 26 | 81 | 24,431 | 23,846 | 25,603 | 3 | 8 |
| 16 | 1 | 947 | 777 | 1,287 | 2 | 1 |
| 18 | 1 | 5,466 | 4,021 | 8,544 | 3 | 3 |
| 20 | 1 | 26,631 | 18,534 | 45,673 | 4 | 4 |

**Limit.** The squared-count estimate is for selected rapid ascents. Late exits may collect many starts that first descended far below $X$. Their contribution to collision counts, as opposed to the number of distinct exits, still needs separate control.
