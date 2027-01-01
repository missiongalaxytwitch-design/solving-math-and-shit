# Predicting a plus outcome from a minus trajectory

1 January 2027 · Conditional extension of manuscript arguments · [Integer checks](../checks/prediction.js) · [Log](../LOG.md)

Take the same positive integer on two paths. On even inputs both halve. On odd inputs one uses $(3x+1)/2$ and the other uses $(3x-1)/2$. Call these shortcuts $T_+,T_-$. The minus path can enter the cycle through 5 even when the plus path reaches 1.

How much of a plus outcome can we predict given detailed information about the end of a minus descent? We obtain a conditional answer for the extra information beyond the leading bits of the input. The word-count bound in [Note 082](082-paired.md) by itself would be insufficient.

## 1. The prediction experiment

Choose an integer $x$ uniformly in $[Y,2Y)$ with $Y=2^M$. Fix $0\le\alpha<1$. Observe

* $P$, the first $\lfloor\alpha M\rfloor$ bits of $x-Y$ padded on the left to $M$ bits,
* $J$, the first site at most $R_M$ on the minus path, its arrival time $\tau$, and the number of odd departures before that visit. A path never making the visit receives one distinct symbol.

Take any integers $R_M\ge1$ with $\limsup M^{-1}\log_2 R_M\le\alpha$. One may also include in $J$ the last $w_M=o(M)$ path steps before this first entrance, or all available steps if there are fewer.

Let $f$ be a **fixed** binary function of positive integers, with natural mean $p$, satisfying $f(z)=f(T_+z)$ outside some finite set. Examples under the cited density results include reaching 1 and visiting 5. Use exact group averages on each finite sample to measure prediction.

**Conditional claim.** With the inputs below,
$$
 \boxed{\quad
 \mathbb E\big(\mathbb E[f(x)\mid P,J]-\mathbb E[f(x)\mid P]\big)^2
                          \longrightarrow0 .\quad}                     \tag{1}
$$
Equivalently the explained variance using both observations has the same limit as that using $P$ alone,
$$
                       p(1-p)\,\frac2\pi\arcsin\sqrt\alpha .           \tag{2}
$$
For binary outcomes this also controls every adaptive yes/no prediction. For each observed $(P,J)$ the total variation distance between the two predicted Bernoulli laws is the absolute difference of the two means. Its average tends to zero by (1). This is an average over all starts, with no guarantee on individual rare groups.

For $\alpha=0$ the leading observation is empty. One can choose $R_M=17$, for example. Membership in any specified minus cycle with minimum at most 17 is determined by the first site or its absence. Thus for its basin $B$,
$$
                \Pr(f=1,\ x\in B)=p\Pr(x\in B)+o(1).                  \tag{3}
$$
We do not need existence of the minus density for this formula. For positive $\alpha$ the centering on $P$ in (1) matters.

## 2. Dependencies and scope

We adapt recent proofs. We have checked the statements and the changes described here. These manuscripts and their underlying dependencies have not been independently verified in full.

* The [Plasma leading-digits theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/erased_digits.tex#L35-L69) already gives (2) for $P$ alone on the full range from zero. For our octave, consider the first $j+1$ digits of a uniform $(M+1)$-bit number. On its lower half the remaining $j$ digits give the $M$-bit version, and on its upper half they give our observation. Subtract the lower half's conditional second moment from twice the full one. Both input means tend to $p$ and both precision ratios tend to $\alpha$. The same law therefore holds on our octave.
* We use the translated-interval count estimate and the same-slope order, fusion, and grid arguments of [paper 355, §§C1355–C1357](https://rstation.ai/problems/collatz/papers/355).
* We use the conditional reversal and transition arguments in [paper 375, §§4–5](https://rstation.ai/problems/collatz/papers/375). Its stated results concern positive slopes. We describe the change to opposite signs and a moving observation below. The two signs are separate families of paths. Within a family paths can merge. The limiting motions across the families must be independent even after conditioning on coarse real coordinates.

The source arguments give much more than marginal normal counts. **Unconditional** convergence to independent Brownian motions would not license multiplying probabilities by arbitrary observations made at a later stage of the descent.

## 3. Indices for the two signs

Put $d=2-\log_2 3$, $\theta=(\log_2 3)/d$, $r_k=\lfloor\theta k\rfloor$ and $N=\lfloor M/d\rfloor$. Let $V$ be uniform real on $[1,2)$, set $x=\lfloor YV\rfloor$ and $U=2^{M-dN}V$. At level $l$ and index $k$ use the signed integers
$$
              X_l^\pm(k)=\pm\lfloor 2^{dl}U(4/3)^{\{\theta k\}}\rfloor .
$$
Both evolve under $T_+$ extended to signed integers, since $T_+(-z)=-T_-(z)$. The two top starts at $(N,0)$ are $x,-x$.

Let $\mathcal D_l$ reveal the first $\lfloor dl+l^{4/5}\rfloor$ fractional bits of $V$. This aligns the partitions exactly with $P$. The source uses $U$ for this precision. The deterministic factor relating the two is in $[1,4/3)$, changing log widths only by $O(1)$ and preserving the nested cells and the bounds on cells meeting floor discontinuities.

The common date and initial exponent are
$$
             D_l(k)=2(l-r_k),\qquad e_l(k)=k-l+r_k.
$$
The unrounded initial magnitude is $2^{D_l(k)}3^{e_l(k)}U$. After $j$ steps with $q_j$ odd departures the date is $D'=D_l(k)-j$ and position is $K=k+q_j-j/2$. Thus $K-D'/2=e_l(k)+q_j$. The order comparisons in the manuscripts are comparisons of **positions** inside each sign family. No order between positive and negative magnitudes is needed.

## 4. Why the conditional comparison extends to the two signs

We need the following version of (D) in paper 375. From level $n$ go to $m$ with $q=n-m$ a fixed positive fraction of $m$ less than $1/40$, up to rounding. Start at any bounded list of indices $k=O(\sqrt m)$. The incoming positions
$$
                         k+q_{2q}(X_n^\pm(k))-q
$$
on division by $\sqrt m$ have the conditional flow limit given $\mathcal D_m$ of that paper, in mean against bounded continuous tests. In particular a single position from each sign has independent Gaussian displacements with variance $q/(2m)$ in the scaled coordinates. The $q_j$ subscript here counts odd departures on the indicated path.

Here are the modifications to the proof.

1. **One sign at a time.** The translated-interval estimate in §C1355 works also for a negative interval. For a count through $b$ steps translate by a sufficiently large multiple of $2^b$ before applying the positive version. This preserves every parity, and here no ternary progression restriction is needed. The same scalar estimate inside a precision cell follows by omitting the last $O(q^{9/10})$ steps as in §4 of paper 375. The width has logarithm $dq-m^{4/5}+O(1)$ and the omitted centered count is $o_P(\sqrt m)$ by the unconditional binary estimate. For two negative starts on common dates the current state relation within the family still has the form $H=3^h L+u$ after ordering by position. Same-count fusion is a binary residue test, unaffected by the real signs. This preserves the within-family meeting, order and fusion arguments.
2. **Common source.** As in §4 of paper 375, factor out the largest entry date and the smallest entry exponent over the finite list of levels and indices. After exposing the fractional part of this source, each entry is affine in the unused integer quotient with coefficient $\pm3^a$ at activation, $a\ge0$. Negation is applied after taking the positive floor. Through $2q+O(\sqrt m)+m/16$ bits the binary comparison has exponentially small error by full periods, since the log width is at least $dm+O(1)$. We may use shorter fixed extra allowances as needed.
3. **Cross terms between signs.** At a common date let $H,L$ be the signed states at higher and lower positions with integer gap $h\ge0$. Then $u=H+3^h L$ is an integer determined by the prefix. The leading real terms cancel, so $|u|\le m^C3^h$ with high probability, simultaneously at the dates used. This follows from the propagated rounding error and the real additive offset as in paper 375. The two absolute errors are bounded by the gain and the word addition, with means 1 and $O(m)$, respectively. Choose a sufficiently high polynomial cutoff. Negative initial values do not change the positive numerator of the signed plus iteration.

   Discard the first $\lceil m^{3/4}\rceil$ steps of each overlap for estimating cross terms. For overlaps shorter than this, the discarded terms alone are negligible after division by $m$. At subsequent dates the gap is at most $m^{2/3}$ and the higher path's own count $p_H$ is at least $h$, outside an event of probability tending to zero, by marginal binomial concentration and initial position differences $O(\sqrt m)$. If its elapsed length is $j_H$, its numerator $C_H$ satisfies
$$
                   C_H\equiv 2^{j_H}u\pmod{3^h}.
$$
   This follows directly by expanding $2^{j_H}H$ and using $p_H\ge h$. The two elapsed lengths need not agree. The high word alone costs $2^{-j_H}$ and $3^h\le2^{j_H}$ for large $m$. Hence the numerator count of [Note 082 §3](082-paired.md) bounds the mass for given $h,u$ and ordering by $m^{C'}3^{-h}$. For a prescribed next pair of words of length $b\le h$, $u$ is specified modulo $2^b$ and the low word costs $2^{-b}$ on fresh bits. The total subprobability is therefore at most $m^{C''}4^{-b}$.

   Take blocks of $b=\lfloor m^{1/3}\rfloor$ steps. On blocks starting at gaps at least $b$, sums of products of the two parity signs have magnitude $O(\sqrt{b\log m})$ with high probability simultaneously, by the preceding bound and fair-word concentration. Blocks starting closer lie wholly at gaps at most $2b$. The expected time there is $O((b+1)\sqrt m)$ by [Note 082 §2](082-paired.md) applied to the signed position difference. In this case the waiting estimate is uniform by $v_2(3^h+1)\le2$, as in [Note 081 §3](081-signs.md). Thus the cumulative cross terms divided by $m$ vanish in probability, also for partial sums. These are the cross-variation estimates used in the martingale argument for the independent families in paper 375.
4. **Conditioning.** Keep the simultaneous reversal in §4 of paper 375. The scalar cell estimate applies against bounded coarser observations and flow maps from lower levels, whose starting floors are measurable up to vanishing boundary errors. Thus the reversed paths have the stated Gaussian increments in the enlarged filtration. The zero cross-variation between signs is a path property of the unconditioned independent families. Within signs the coalescing property is unchanged. The same reversed martingale characterization and inversion therefore remove an arbitrary bounded $\mathcal D_m$ weight from the limiting maps. This is the step importing the reversal proof, including its continuity and order-duality inputs.
5. **Small fixed time fractions.** For $q/m<1/100$ the displayed Theorem 3 in paper 375 does not apply directly. Use the intermediate activations and cuts in its proof on the larger window $[m,m+\lfloor m/50\rfloor]$, adding the desired starting level as a deterministic activation. All cuts a fixed positive fraction apart use the same scalar estimate and have the required reserve of bits. No limit with a shrinking time fraction inside this argument is required.

## 5. Transporting the observation through a finite number of levels

Fix $\alpha<\beta<1$. Choose a fixed number $s$ of transitions with successive level ratio tending to $\beta^{1/s}$, from $N$ to $l=\lfloor\beta N\rfloor$. Choose $s$ large enough that for every transition from $n$ to $m$ the ratio $q/m$ is less than $1/40$ and sufficiently small that
$$
             2q/m+2\delta< d(1-\alpha/\beta)
$$
with a fixed $\delta>0$ smaller than $1/32$. Use at most $\delta m$ total extra steps after allowing $O(\sqrt m)$ for date shifts. The fixed small-gap fusion estimate then costs $O(\Delta/\sqrt\delta)+o(1)$ for grid mesh $\Delta$ in scaled coordinates, by splitting the allowance into two fixed positive parts. Fix $\delta$ before sending the mesh to zero.

All paths used on fixed bounded grids start at magnitude $\gg2^{dm}$. Since $|T_+(z)|\ge |z|/2$ for signed integers, through $2q+\delta m+O(\sqrt m)$ steps every magnitude is at least $2^{\alpha M+cM}$ for some $c>0$ and all sufficiently large $M$. Thus they are above the defects of $f$ and above $R_M$, and they need more than $w_M$ further steps to enter $[1,R_M]$ in magnitude.

For a minus start at $(n,k)$ use a label consisting of the first site, the requested suffix and the **adjusted** time and count
$$
                  \tau-D_n(k),\qquad q_\tau+e_n(k).
$$
Use one symbol for no entrance. If two paths meet at date $D'$ and position $K$, with remaining time $v$ and remaining odd count $b$ to entrance, these two adjusted values are $v-D'$ and $K-D'/2+b$. Hence the labels agree exactly, including the suffix. To read the label in the original units add $2N$ and $N$, respectively, **at every level**. An arbitrary bounded extension of a test to invalid decoded tuples is harmless. At the top this is exactly $J$.

Let $W$ be any function of $\mathcal D_l$ and this label bounded in absolute value by one, retaining the original cell for all evaluations. For a level $m$ and index $k$ write $B_m^+(k)=f(X_m^+(k))$ and $B_m^-(k)$ for this test on the adjusted minus label. The grid argument in [paper 375 §5](https://rstation.ai/problems/collatz/papers/375) now gives
$$
 \mathbb E[B_n^+(i)B_n^-(j)]
   =\mathbb E[B_m^+(i+\lfloor Z_+\rfloor)
              B_m^-(j+\lfloor Z_-\rfloor)]+o(1),                     \tag{4}
$$
with independent Gaussian variables of mean zero and variance $q/2$, independent of $V$. This also holds with either factor replaced by a bounded $\mathcal D_l$ variable.

For clarity, restrict to a fixed bounded scaled window and use a fixed finite grid there. The incoming positions can be rounded to their left grid nodes except for the tails, boundary strips and failures of fusion of adjacent nodes. The latter event for a given interval is determined by its lower starting integers, hence by $\mathcal D_m$ up to negligible floor errors. Weight it by the scalar conditional interval mass before summing, as in §C1357 of paper 355. This keeps the selected error $O(\Delta/\sqrt\delta)+o(1)$. Within each family the order and extra fusion allowance identify the actual incoming label with the endpoint label on the good event. The conditional comparison in §4 applies to all fixed rectangles against the lower grid products. Gaussian rounding back from the mesh costs the same type of same-family fusion error. Refine the grid and remove tails. All these errors are uniform over the tests because they charge **failure to match labels** and each test is bounded. There is no union bound over possible entrance records.

Iterate (4) for the fixed $s$ transitions. The random indices in the final product are independent sums of the respective rounded Gaussian increments, denoted $I_+,I_-$. One can truncate the intermediate indices to bounded scaled windows, use uniformity there by compactness, and then remove the truncation. Denote the two separate averages over indices by
$$
              A_\pm(V)=\mathbb E_{I_\pm} B_l^\pm(I_\pm).
$$
They are $\mathcal D_l$-measurable up to $o(1)$ in mean. Indeed for each fixed index the floor changes on cells of total measure $O(2^{-l^{4/5}})$ with an absolute constant, since the extra real multiplier is in $[1,4/3)$. Average this bound over indices. Write $W_0=W(\mathcal D_l,J)$ for the original test. The product and single-arm comparisons give
$$
 \mathbb E[fW_0]=\mathbb E[A_+A_-]+o(1),\quad
 \mathbb E[f\mid\mathcal D_l]=A_++o_{L^1}(1),\quad
 \mathbb E[W_0\mid\mathcal D_l]=A_-+o_{L^1}(1).
$$
For the last two identities test against arbitrary bounded $\mathcal D_l$ functions and use the approximate measurability. Consequently, uniformly in $W$,
$$
        \mathbb E[(f-\mathbb E[f\mid\mathcal D_l])W_0]=o(1).          \tag{5}
$$

## 6. Removing the extra digits

Set $g=\mathbb E[f\mid P,J]$, $h=\mathbb E[f\mid P]$ and $a=\mathbb E[f\mid\mathcal D_l]$. For large $M$ the cell $\mathcal D_l$ specifies $P$. Hence $g-h$ is an allowed test in (5), giving
$$
      \|g-h\|_2^2=\mathbb E[(f-h)(g-h)]
           =\mathbb E[(a-h)(g-h)]+o(1).
$$
Cauchy–Schwarz bounds the upper limit of the left side by that of $\|a-h\|_2^2$. By nesting, this last quantity is the difference of the two explained variances. Their precision ratios tend to $\beta$ and $\alpha$. The leading-digits law in §2 gives
$$
       \limsup\|g-h\|_2^2
         \le p(1-p)\,\frac2\pi
              (\arcsin\sqrt\beta-\arcsin\sqrt\alpha).
$$
Let $\beta$ decrease to $\alpha$. This proves (1) under the stated inputs. No rate follows from this order of limits.

## 7. A nonconstant control

Run **node collatz/checks/prediction.js**. Use the outcome “the plus path visits 5”. The program follows the plus arm to 1 and the minus arm to a checked cycle, aborting on a guard failure. It checks one full turn of a minus cycle for entrance before assigning the no-entrance symbol. For each grouping it computes the size-weighted variance of the group means. The table divides by the empirical variance of the outcome. The two extra columns show the increase over leading digits alone, using the minus site alone or the site together with both counts. No suffix is used.

| $M$ | Leading bits | $R_M$ | Leading fraction | Extra with site | Extra with timed site | Timed groups |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 0 | 17 | 0 | 0.056399 | 0.604444 | 104 |
| 12 | 0 | 17 | 0 | 0.034469 | 0.194020 | 312 |
| 16 | 0 | 17 | 0 | 0.007938 | 0.046485 | 648 |
| 8 | 4 | 16 | 0.108333 | 0.412302 | 0.501190 | 97 |
| 12 | 6 | 64 | 0.100175 | 0.178014 | 0.231580 | 810 |
| 16 | 8 | 256 | 0.106352 | 0.130371 | 0.138451 | 6,286 |

These are exact group counts with rounded variance fractions. With $M=16$ and 12 observed digits the timed test has 28,963 occupied groups for 65,536 starts and still adds 0.315885. The limiting leading fraction in the half-digit experiment is $1/2$, far above the values in the table. The small samples do not verify the limit.

As a check, substituting the **plus** entrance site explains the whole outcome whenever $R_M\ge5$, since the rest of the plus trajectory then determines whether it visits 5.

**Remaining issue.** Applied to reaching 1, (3) would force failures into the minus basin of 5 at positive frequency if that basin and the plus failures have positive densities. It does not show that a plus failure there is impossible.
