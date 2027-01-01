# A conditional lower bound of 263 runs

1 January 2027 · [Search](../checks/seven-runs.cpp) · [Independent counts and inequalities](../checks/seven-runs.js) · [Log](../LOG.md)

**Update.** [Note 154](154-terminal.md) establishes the same bound without using the two maximum step counts. It also clarifies the reduction to fewer bits in §3.

Under the inputs below, any nontrivial positive Collatz cycle needs at least **263 runs**. For each odd value record the number of halvings between tripling and adding one and the next odd value. Consecutive equal counts form one run, joining the ends of the period.

This is a computer-assisted working deduction. It uses the assumptions of [Note 149 §1](149-longer-cuts.md) and the opening-search maxima in [Note 150 §1](150-six-runs.md). In particular it relies on P. Levchenko’s [length and height calculations](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/lift.txt) and [ordered opening transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix), together with the convergence range and separation estimate in Note 149. We have not rerun those external calculations. The alternative proof in Note 150 §6 still gives 262 without the two maximum step counts. We make no claim of priority or formal verification.

The change here lets an internal rise occur on **either side** of the split in the search. It covers seven intervening runs while keeping each of the two lists short. The largest row needed about 240 million right entries. For comparison the last row in Note 150 §6 needed nearly nine billion, for different parameters and six intervening runs.

## 1. Moving the height bounds

Assume there are at most $G=262$ runs. Use the notation and arc induction of [Notes 148 §§2–3](148-shifted-cuts.md) and [149 §§1–4](149-longer-cuts.md). An odd label $x$ gives a shifted integer $X=(x+1)/2$ of height $\log_2 X$. A rise $U$ is a run of exponent one. A falling run $D$ has a fixed exponent at least two. A stage begins at a rise and includes all following falls up to the next rise. A height entry $h_j=N$ excludes a sufficiently long arc of index at most $j$ starting at height at most $N$, as defined in the cited induction.

Retain the rows of Note 149 through index 235 and **use $h_{236}=154$ from Note 150 §6**. The next rows are as follows. Let $d$ be the minimum run count spent before the new cut, $f$ the first opening rise length to test, $N+w$ the total rise allowance, and $B$ a lower bound on $h_{j-d}$.

| $j$ | $N$ | $d$ | $f$ | $w$ | $B$ | $\Delta_2,\ldots,\Delta_{d-1}$ |
|---:|---:|---:|---:|---:|---:|---|
|237|132|9|39|36|280|22, 22, 29, 29, 39, 46, 51|
|238|103|8|88|28|178|51, 51, 51, 58, 58, 68|
|239|98|8|59|29|171|34, 56, 56, 56, 63, 63|
|240|93|8|18|26|161|10, 39, 61, 61, 61, 68|
|241|87|8|20|41|161|11, 16, 45, 67, 67, 67|

As before, a rise gains less than $0.585$ per step and a fall with exponent $a$ loses more than $(200a-317)/200$ on the hypothetical cycle. Verify row by row
$$
 \begin{aligned}
 N+0.585(f-1)-0.415&\le h_{j-2},\\
 1.585N-4.075&\le B,\\
 N+0.585(N+w)-0.415\lceil d/2\rceil&\le B,\qquad
 N+\Delta_p\le h_{j-p}.
 \end{aligned}                                                       \tag{1}
$$
Remove the first stage if the opening rise is shorter than $f$, or if there are at least $d-1$ falling runs in that stage. The first two inequalities apply respectively, using the loss in the first five falling runs in the second case. Otherwise stop at the first stage boundary after at least $d$ runs. At least $\lceil d/2\rceil$ falling steps have occurred since every rise is followed by a falling run. There are at most $d-2$ complete runs between the opening and last rises. It remains to exclude a violation of the total rise allowance.

For every intermediate fall in run $p$ and any subset of the falls through that step we require
$$
              \sum_{\text{subset}}(200a-317)<117m-200\Delta_p,       \tag{2}
$$
where $m$ is the number of rising steps so far. Otherwise, by (1), the next rise starts low enough for the earlier cut at $j-p$. The four eight-run cuts now use exactly the method in Note 150 §3. The nine-run cut uses the following extension.

## 2. A split with internal rising steps on the left

Let $h$ be the opening length, $H=N+1+w$, $M=H-h$. Then $X=2^hD_*$ for an odd $D_*\le 2^{M-w-1}$. The value just after the opening is $3^hD_*$. A violation requires at least $M$ further rising steps.

Split the intervening list as $P$, then $s$ separating rising steps (possibly none), then $Q$. Write $v$ for the number of individual falls in $P$, $F$ for their exponent sum and $u$ for the number of individual rises in $P$. Let $S(V)$ be obtained from zero by applying $y\mapsto(2^ay+1-2^{a-1})/3$ over the exponents of $V$ in reverse order. The full reverse map for $P$ has additive term $S(P)$ and multiplier $2^{F+u}3^{-v-u}$. Hence
$$
 3^vD_*\equiv 3^{v-h}S(P)+2^{F+u+s}3^{-h-u-s}S(Q)
                    \pmod{2^{M+F}} .                                \tag{3}
$$
Indeed the omitted term from beyond the last rise contains at least $F+M$ powers of two. All divisions by powers of three in this congruence are modular.

For $m=h+u+s<H$ the two fractions modulo one are therefore
$$
      \frac{3^{v-h}S(P)}{2^{M+F}},\qquad
      \frac{3^{-m}S(Q)}{2^{H-m}} .
$$
Use the ordinary least nonnegative representative for each numerator at its displayed precision. The sum modulo one must belong to $(0,2^{-w-1}]$ because $3^v\le2^F$. On the common denominator $2^{M+F}$ the resulting numerator must be divisible in the integers by $3^v$ with quotient at most $2^{M-w-1}$. The size bound rules out wrapping the left side of (3).

To evaluate the left fraction, read the exponents backwards starting with power $3^{-h-u}$ and denominator precision $M-u$. At each fall of exponent $a$ add $a$ to the precision, then add the current power divided by two to that precision, minus the same power at precision lower by $a-1$. Advance the power index by one. At an internal rise advance both precision and power index by one, adding nothing. This follows by expanding $S(P)$, since a fall contributes $1-2^{a-1}$ and a rise contributes zero. The final precision is $M+F$. The right fraction is unchanged from the old rule with the new value of $m$.

## 3. Coverage and ordering

Number the opening rise as run 1. The intervening word begins and ends with a fall. When it has at most three runs, take the left empty. Otherwise its first three runs are $DDU$, $DDD$ or $DUD$, since two consecutive rising runs merge. This gives the four cases.

| Left | Separator | Right starts at run | Last allowed right run |
|---|---|---:|---:|
| Empty | None | 2 | 4 |
| $DD$ | Positive | 5 | 8 |
| $DDD$ or $DUD$ | None | 5 | 8 |
| $DDD$ or $DUD$ | Positive | 6 | 8 |

As in Note 150, test every visible right prefix ending at a fall. At remaining precision $t$ the exponent $t+1$ represents every larger exponent. This relaxation only lowers the loss in (2). When $F+u\ge M$, first reduce (3) modulo $2^M$ and divide by $3^v$ in that modulus. The first three runs determine the residue needed by the empty-left test at this reduced precision. The same holds when $u+s\ge M$ since then the separating rise hides the rest. Thus only store $F+u<M$ and use $m<H$. Without a separator the first right exponent must differ from the last left exponent. Even if clipped, a first right exponent $H-m+1$ cannot equal the latter because $F<H-m$ in the direct case.

For run 5, build a table of the negatives of all compatible left fractions for each $m$ and test the right list against it. Include earlier $DD$ pairs with $h<m$, representing a separating rise. For run 6, reverse the lookup order. Sweep $m$ downwards. At $m=h+u$ query each three-run left against right entries already stored for larger indices. Their difference in indices is exactly the separating length $s>0$. Only after these queries add the right list for $m$ itself. A three-run left spends at least two falls, so $117(h+u)>200(29)+2(83)$ by (2). Hence $h+u\ge51$, and only right indices above 51 are needed for run 6.

The search uses the high 64 bits as in [Note 148 §9](148-shifted-cuts.md). For $w\ge26$ the radius is at most $2^{37}$ units on that scale. Each table has at most $2^{23}$ bins, with bin width at least $2^{41}$. Check the two endpoint bins of the modular interval, going from the right key **down** by the radius in direct lookup, or from the negative left key **up** in reverse lookup. The reverse table stores just the high bits and an index for each right entry. Replay the same list, confirming the high bits and recomputing full residues for all matches. This saves storing millions of full precision numbers.

## 4. Period comparison

Move the final two five-intervening-run rows of Note 149 to $j=242,243$ with heights 82 and 78. Their parameters $(N,E,f,w,A)$ are unchanged, respectively $(82,43,20,43,93)$ and $(78,52,15,46,87)$. In each case $h_{j-7}\ge154$ suffices.

There are at most 131 starts. With $m$ marked starts the longest arc has at most $262-2m+2$ runs. Every other arc has at most 131 runs and thus at most 65 stages. When marks have height at most 93, the sum of the lengths of those other arcs is bounded by the convexity argument in Note 148 §6 by
$$
       \frac{93}{0.415}\left(131+\frac{131}{65}
               \frac{1.585^{65}-1}{0.585}\right)<8\cdot10^{15}.
$$
A single mark leaves no other arcs. The new cuts remove at most five stages each. Even from height 10000, a removal uses fewer than
$$
      10000(2+1.585+1.585^2+1.585^3+1.585^4)/0.415<400000
$$
odd departures. With at most 262 removals and the opening cost below 3000 this stays within the margin of Note 149.

Use the gaps and index offsets $s_i$ of Note 148 §2. Its large-period bound already allows 200 starts. Below interval 93 the gap exceeds 358, more than 262. For intervals 94 to 101 the longest arc index is at most $249+s_i-2m+2$.

* In interval 93 take 29 marks of height at most 81, forced by $56+206/2048<63.677546$. At most 206 runs remain on the longest arc, within the imported 207-run comparison.
* In interval 94 take 12 marks of height at most 81 since $22+240/2048<23.905350$. The index is at most 237.
* In intervals 97–100 one mark of height at most 81, 82, 83 or 89 respectively suffices at index 239. In interval 101 one mark of height at most 178 suffices since $262\cdot2^{-108}<10^{-27}$, giving index 230.
* In intervals 95 and 96, eight and six marks respectively at height at most 93 would give indices at most 240 and 239, which are excluded. Thus in interval 95 at least four starts have height at most 74 since $6+8/16+248/2^{23}<8.038504$. In interval 96 either two starts have height at most 77 or the least height is at most 74 since $2/16+8/128+252/2^{23}<0.210163$.

Mark all starts of height at most 77 in intervals 95 and 96. In interval 95 four marks allow initial height at most 74 and index at most 248. Five or more give index at most 246. In interval 96 one mark allows initial height at most 74 and index at most 249, while two or more give index at most 247. Thus the two upper pairs are $(74,249)$ and $(77,247)$.

At each opening fall in run $p$ we can impose the cut $\max(77,h_{j-p})$ as in Note 150 §4. The next start is internal by the preceding length allowance. Starting at $p=2$ the sufficient lists are

| Pair | Cuts |
|---|---|
| $(74,249)$ | 77, 77, 77, 77, 78, 82, 87, 93, 98, 103, 132 |
| $(77,247)$ | 77, 77, 78, 82, 87, 93, 98, 103, 132 |

The transfer using the reported maxima 105 and 102 in Note 150 §1 excludes these openings. This gives the claimed conditional lower bound.

## 5. Reproduction and limitations

Compile with **c++ -O3 -std=c++17 collatz/checks/seven-runs.cpp -o seven**, then run **./seven**. Our run used MSVC with **/O2 /EHsc /std:c++17**. The program stops with an exception if a candidate survives. Run **node collatz/checks/seven-runs.js** separately to check list sizes, height and period comparisons and the control values by rational arithmetic.

At index 237 the distinct left entries before reuse numbered 416,558 for $DD$, 6,290,760 for $DDD$ and 18,963,511 for $DUD$. There were 32,758,885 empty-left queries, 200,824,271 right entries starting at run 5 and 6,812,729 starting at run 6 before replay.

| Index | Right entries before replay | Positive gaps in outer interval | Surviving candidates |
|---:|---:|---:|---:|
|237|240,395,885|1,184|0|
|238|154,036|0|0|
|239|52,192|2|0|
|240|18,663|0|0|
|241|178,308|0|0|

Both an empty-left control and an artificial internal-rise control triggered the detector. For the latter, take $h=45$, $M=49$, $P=(2,2,1,1,1,1,1,1,4,4)$ and choose a right fraction giving numerator $7\cdot3^4$ in (3). Both lookup orders flag it. The control tests the arithmetic, without requiring that this manufactured fraction correspond to a legal right word.

The independent counts do not independently certify every modular value. A useful next step is to repeat the nine-run cut with the original terminal threshold 154, or check the original opening searches independently. A larger finite run bound cannot settle the possibility of longer cycles or escape.
