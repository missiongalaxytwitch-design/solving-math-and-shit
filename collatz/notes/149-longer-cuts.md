# A conditional lower bound of 261 runs

1 January 2027 · [Residue checker](../checks/longer-cuts.cpp) · [Period and direct checks](../checks/longer-cuts.js) · [Log](../LOG.md)

For each odd value on a cycle, record the number of halvings until the next odd value. Count maximal cyclic runs of the same number, joining the ends of the list. Under the external assumptions below, **every nontrivial positive Collatz cycle has at least 261 runs**. There is no restriction on the individual halving counts.

This is a working computer-assisted result. [Note 148](148-shifted-cuts.md) obtained 258. Here we use the amount that each fall lowers the height to shorten the lists of candidates. We can then work with five intervening runs instead of four. The new comparison has its own chain of inputs. It does not require the 15 modular checks of Note 148.

## 1. Inputs and notation

Use the [verified range below $F=2^{71}$](https://doi.org/10.1007/s11227-025-07337-0) and [Simons and de Weger, Lemma 12](https://doi.org/10.4064/aa117-1-3), as in Note 148. From P. Levchenko's [December 2026 manuscript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/runs.tex) we use the 207-run length comparison and [two ordered opening searches](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix) specified in Note 148 §1. Replace the six imported height entries there with these five from the [same transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/lift.txt).

| Index $j$ | 203 | 207 | 213 | 216 | 217 |
|---|---:|---:|---:|---:|---:|
| Height $h_j$ | 2150 | 1360 | 820 | 526 | 508 |

The earlier anchor calculations, searches and convergence verification remain external inputs. We have not independently reproduced them. No priority or formal verification claim is intended.

Suppose there are at most $G=260$ runs and thus at most 130 starts of rising runs. For odd $x$ put $X=(x+1)/2$, with height $z=\log_2 X$. A step of exponent $a$ takes $X$ to $(3X+2^{a-1}-1)/2^a$. A run $U$ of ones is a rise of length $\nu_2(X)\le z$ with gain below $117/200$ per step. A run $D$ of constant exponent $a\ge2$ consists of falls. Each fall loses strictly more than
$$
                 (200a-317)/200
$$
on the cycle, as in Note 148 §2. A stage begins at a rise and includes every following fall up to the next rise.

Use the same period intervals and offsets $s_i$ as in Note 148. In intervals 94 to 101 an arc of at most $q$ runs has index $j=q-13+s_i$. Both ends are starts, and the final height is at most 200. A height entry $h_j$ rules out beginning the arc at height at most $h_j$ when it contains almost all odd departures. A larger index also covers smaller indices.

Here the chosen arc omits fewer than $8\cdot10^{15}$ departures by §5. The opening tests use fewer than 3000 more. A removal of at most four stages from height at most 10000 uses fewer than
$$
        10000(2+1.585+1.585^2+1.585^3)/0.415<300000
$$
departures, also for a partial final stage. Even 260 removals plus the opening cost less than $10^9$ departures. These cuts cannot exhaust the arc and remain within the $5\cdot10^{16}$ margin of the imported anchors. In fact the new cuts still leave fewer than $10^{16}$ departures omitted on passing to the earlier induction.

## 2. Moving the cut by one run

In each row we prove $h_j=N$. Use earlier bounds $A\le h_{j-2}$ and $B\le h_{j-s-2}$, where $s$ is 4 or 5. The first rise has length $r$. The following inequalities are checked with integers.
$$
 \begin{aligned}
 N+0.585(f-1)-0.415&\le A,\\
 1.585N-4.075&\le B,\\
 N+0.585(N+E)-1.245&\le B .
 \end{aligned}                                                       \tag{1}
$$

If $r<f$, remove the first stage by the first inequality. If there are at least $s+1$ falling runs in that stage, remove it by the second. The first five falling runs include at least two with exponent above two and lose more than $5(0.415)+2$ in all.

Otherwise cut at the **first stage boundary after at least $s+2$ runs**. The last rise starts after at most $s+1$ runs. Thus there are at most $s$ complete runs between the first and last rises. At most four stages are used and at least three falling steps. The third inequality suffices if the sum of all the rise lengths through that cut is at most $N+E$.

For $s=4$ the words between the outer rises are
$$
                D,\ DD,\ DDD,\ DUD,\ DDDD,\ DUDD,\ DDUD.
$$
For $s=5$ add
$$
                DDDDD,\ DUDDD,\ DDUDD,\ DDDUD,\ DUDUD.
$$
These are all possibilities since the intervening list starts and ends with a falling run and two adjacent rising runs would merge. It suffices to test a violation over this superset.

## 3. Pruning by the loss of height

For a list $V$ of falling **steps** put $L(V)=\sum_{a\in V}(200a-317)$. Between the opening and final rises every falling step must leave height above $A$. Otherwise the next start is no higher and at least two runs have been spent, so the earlier cut at $j-2$ already excludes the arc.

Use the blocks from [Note 148 §4](148-shifted-cuts.md) with
$$
 J=\lfloor200(E-w)/317\rfloor,\quad
 H=N+1+w+\lceil117J/200\rceil,\quad M=H-h.
$$
The starting lengths $h=f,f+J+1,\ldots$ cover $h\le r\le\min(h+J,N)$. For any prefix of the intervening list ending at a fall, let $u$ count the internal rising steps passed so far. Even allowing the last block its full width, every subset $V$ of falling steps so far must satisfy
$$
                        L(V)<200(N-A)+117(h+u+J).                   \tag{2}
$$
Indeed all other falls have positive loss. Apply (2) separately to the left and right lists, including partial runs. Earlier failed prefixes stay excluded even if a later rise would restore the height. In the right list $DUD$ the first $D$ must already pass before adding any credit for the middle $U$.

This is a necessary condition on **arcs still in the induction**. The pruned tests do not assert a bound for arbitrary paths that can drop below the earlier cut.

## 4. Modular coverage

The algebra is independent of the number of internal rises. Write $X=2^r D_0$, $D_*=3^{r-h}D_0$. After the opening rise the shifted value is $3^h D_*$ with $0<D_*\le2^{M-w-1}$. A violation of the rise budget needs at least $M$ rising steps after the opening.

For a word $V$ of individual exponents let $S(V)$ be the value obtained from zero by applying $y\mapsto(2^ay+1-2^{a-1})/3$ in reverse order. Split the intervening list as $P\,U^u\,Q$, with $u$ individual rises in the separating run, possibly zero. Let $P$ contain $v$ falls with exponent sum $\ell$. Then
$$
  3^vD_*\equiv3^{v-h}S(P)+2^{\ell+u}3^{-h-u}S(Q)
                  \pmod{2^{M+\ell}} .                             \tag{3}
$$
The exponent sum from after $P$ through the final rise is at least $M$. This gives (3) even when $Q$ contains another rise. For $u<M$ the two fractions to add modulo one are
$$
 \frac{3^{v-h} S(P)}{2^{M+\ell}},\qquad
 \frac{3^{-m} S(Q)}{2^{H-m}},\qquad m=h+u.
$$
Here reduce each numerator modulo the denominator first, inverting odd factors. The fractional sum must be positive and at most $2^{-w-1}$, since $3^v\le2^\ell$. The residue must also be divisible by $3^v$ with quotient at most $2^{M-w-1}$.

The five additional words use the following splits. The seven shorter words keep the splits of Note 148.

| Word | $P$ | Separator | $Q$ |
|---|---|---|---|
| $DDDDD$ | $DD$ | empty | $DDD$ |
| $DUDDD$ | $D$ | $U$ | $DDD$ |
| $DDUDD$ | $DD$ | $U$ | $DD$ |
| $DDDUD$ | $DD$ | empty | $DUD$ |
| $DUDUD$ | $D$ | $U$ | $DUD$ |

As before, if $\ell\ge M$ or $u\ge M$, the empty-left test of the initial $D$ or $DD$ suffices modulo $2^M$. With $t$ bits left on the right, exponent $t+1$ represents all larger choices, lowering the loss charged in (2) if it changes the exponent. Query every visible partial falling run. If a rise hides the rest of $Q$, its preceding falls have already been queried. Otherwise in $DUD$ try every positive middle length leaving a visible final fall. Its translation is zero but both the step count and the exponent sum advance by that length.

For one-run left entries, the right list and its budget depend on $m$ and not on the specific earlier $h<m$. Hence the sharing rule in Note 148 remains valid. The left test has already used its own $h$. Two-run left entries are queried separately for each block. The [checker](../checks/longer-cuts.cpp) uses the full-width scaling and exact reconstruction of [Note 148 §9](148-shifted-cuts.md). Its 64-bit filter cannot discard a gap that meets (3). A discarded unpruned row from Note 148 is retained as a positive control, with an artificially low loss threshold to avoid pruning.

## 5. Why the older opening tests suffice

Use the gaps from Note 148 §2. Its tail proof allows 200 starts and the lower gap below interval 93 still exceeds the total charge bound $2(130)$. For a longest arc in runs between $m$ marked starts, the maximum index is $247+s_i-2m+2$. Every other arc uses at most 130 runs, hence at most 65 stages, with at most 130 stages across them. For marks of height at most 93, convexity as in Note 148 §6 bounds the other arcs together by
$$
      \frac{93}{0.415}\left(130+2\frac{1.585^{65}-1}{0.585}\right)
                      <8\cdot10^{15}.
$$

* In interval 93 take 28 marks at height at most 81. They are forced by $54+206/2048<63.677546$. The longest arc then has at most $260-54=206$ runs. This lies within the imported 207-run comparison, whose margin exceeds $4\cdot10^{18}$. An earlier draft with 27 marks would have allowed 208 runs.
* In interval 94 take 12 marks at height at most 81. The index is at most 235, with $h_{235}=154$.
* The charges in intervals 97 through 100 still force one mark of height at most 81, 82, 83 or 89 respectively. The index is at most 237, with $h_{237}=98$. In interval 101 the one mark has height at most 200. Index 228 is covered by $h_{228}=280$.

In interval 95, eight marks at height at most 93 would have index at most 238, with $h_{238}=93$. With at most seven such marks, at least four must have height at most 74 since
$$
                    6+8/16+246/2^{23}<8.038504.
$$
In interval 96 six marks at height at most 93 would have index at most 237. With at most five, either two starts have height at most 77 or the least height is at most 74 since
$$
                    2/16+8/128+250/2^{23}<0.210163.
$$
These are the sorted charge arguments of Note 148, now allowing 130 starts.

Mark all starts of height at most 77. In interval 95 exactly four marks give initial height at most 74 and index at most 246. Five or more give index at most 244. In interval 96 one gives initial height at most 74 and index at most 247, while two or more give index at most 245.

Thus the two upper pairs are $(74,247)$ and $(77,245)$. At a fall in run $p$ the height must exceed $\max(77,h_{j-p})$ since the next start is internal and no higher. Use the opening allowance of §1 and the endpoint argument in Note 148 §6, including a final rising run. From $p=2$ we can impose the old lists unchanged.

| Pair | Sufficient thresholds |
|---|---|
| $(74,247)$ | 77, 77, 77, 77, 78, 82, 87, 93, 98, 103, 154 |
| $(77,245)$ | 77, 77, 78, 82, 87, 93, 98, 103, 154 |

The earlier zero-survivor results exclude both. This proves the conditional bound once the rows below pass.

## 6. Rows and reproduction

Compile **collatz/checks/longer-cuts.cpp** with a 64-bit optimizing C++17 compiler. For example run **c++ -std=c++17 -O3 collatz/checks/longer-cuts.cpp -o longer** then **./longer**. We used MSVC with **/EHsc /O2 /std:c++17**. The program checks (1) and all the modular lists in order. It prints each index, left entry count, query count, full reconstruction count and number of positive gaps inside the outer interval. The last two numbers were zero throughout the listed rows. The control did trigger a hit.

| $j$ | $N$ | $E$ | $f$ | $w$ | $A$ | $s$ | Left entries | Queries |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 209 | 1330 | 73 | 52 | 54 | 1360 | 4 | 134,264,161 | 2,061,442,640 |
| 215 | 806 | 91 | 25 | 52 | 820 | 4 | 14,631,930 | 443,524,840 |
| 219 | 495 | 62 | 23 | 50 | 508 | 4 | 8,464,571 | 97,504,288 |
| 221 | 480 | 79 | 27 | 50 | 495 | 4 | 3,522,747 | 85,447,267 |
| 222 | 311 | 58 | 290 | 43 | 480 | 4 | 2,573 | 117,524 |
| 223 | 304 | 46 | 302 | 44 | 480 | 4 | 16 | 20,846 |
| 225 | 294 | 51 | 18 | 48 | 304 | 4 | 6,044,816 | 29,561,005 |
| 227 | 280 | 62 | 25 | 49 | 294 | 4 | 1,217,257 | 16,177,279 |
| 228 | 280 | 62 | 1 | 55 | 280 | 5 | 2,818,289 | 5,348,877,000 |
| 229 | 183 | 37 | 167 | 37 | 280 | 5 | 2,400 | 1,355,011 |
| 230 | 178 | 39 | 176 | 38 | 280 | 5 | 17 | 225,290 |
| 231 | 171 | 41 | 22 | 41 | 183 | 5 | 1,776,950 | 759,629,450 |
| 233 | 161 | 44 | 18 | 43 | 171 | 5 | 1,616,002 | 679,565,169 |
| 235 | 154 | 63 | 13 | 50 | 161 | 5 | 241,004 | 443,381,530 |
| 236 | 103 | 35 | 88 | 35 | 154 | 5 | 1,816 | 1,005,695 |
| 237 | 98 | 40 | 97 | 39 | 154 | 5 | 6 | 202,986 |
| 238 | 93 | 42 | 18 | 42 | 103 | 5 | 264,231 | 77,538,015 |
| 239 | 87 | 41 | 20 | 41 | 98 | 5 | 191,420 | 53,573,274 |
| 240 | 82 | 43 | 20 | 43 | 93 | 5 | 159,446 | 46,133,918 |
| 241 | 78 | 52 | 15 | 46 | 87 | 5 | 45,507 | 32,996,400 |
| Total | | | | | | | 175,265,159 | 10,178,279,427 |

Run **node collatz/checks/longer-cuts.js** for the period and charge comparisons and a separate direct integer check. For the six rows with $N-f\le21$, take every shifted input $X=c2^f$ up to $2^N$. Run actual rises and falls to the first stage boundary with at least $s+2$ runs, stopping early if the path falls below the required floor. This check does not use the modular split or the loss pruning.

| Index | Shifted inputs | Maximum bit length at stop | $B$ |
|---:|---:|---:|---:|
| 222 | 2,097,152 | 492 | 526 |
| 223 | 4 | 478 | 508 |
| 229 | 65,536 | 291 | 311 |
| 230 | 4 | 282 | 304 |
| 236 | 32,768 | 163 | 183 |
| 237 | 2 | 150 | 178 |

All 2,195,466 inputs passed. These finite checks support the height induction. They are not a verification of the imported searches or an independent full proof of the comparison.

**Next question.** How far can the same reasoning move the height thresholds before the number of intervening words becomes the controlling obstacle? A finite run bound still allows longer cycles. It does not address escape to infinity.
