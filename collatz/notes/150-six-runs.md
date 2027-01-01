# A conditional lower bound of 262 runs

1 January 2027 · [Six-run search](../checks/six-runs.cpp) · [Independent list counts](../checks/six-runs.js) · [Log](../LOG.md)

**Result under the stated inputs.** A nontrivial positive Collatz cycle must have at least **262 maximal cyclic runs of equal halving counts**. For each odd number, count the halvings after tripling and adding one until the next odd number. Consecutive equal counts form one run, joining both ends of the period.

We retain the external inputs in [Note 149 §1](149-longer-cuts.md). The shorter calculation in §§1–5 uses the reported maximum step counts. **Section 6 removes that extra dependency** by checking two exceptional inputs directly. We have not independently rerun those earlier searches. No claim of formal verification or priority is intended. This result limits one kind of possible counterexample. It leaves larger cycles and escape to infinity open.

There are two routes to the same comparison. In the first, the opening search only needs a last height threshold of 132. In both, cutting after at least eight runs instead of seven recovers enough height at the other end of the calculation. We can test all the new words by recursively listing at most four runs on the right.

## 1. Reading one more bound out of the earlier computation

Keep the notation of Note 149. The shifted odd label is $X=(x+1)/2$, its height is $z=\log_2 X$, and $U,D$ denote complete rising and falling runs. On a cycle above the verified range a rising step gains less than $0.585$ and a falling step loses more than $0.415$.

For initial height at most $B$, consider the two opening tests in P. Levchenko's [December manuscript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/runs.tex), with all cuts unchanged except the last. We use the [recorded counts](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix) together with [the search code](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/prefix.cpp). In particular we assume the transcript correctly records the maxima, including terminal falls in exact continuations.

| $B$ | Last listed run | Maximum departures in exact continuations | Minimum falls by terminal test | Upper height at that fall |
|---:|---:|---:|---:|---:|
| 74 | 12 | 105 | 6 | 129.425 |
| 77 | 10 | 102 | 5 | 131.670 |

Here is why the last threshold can be replaced by **132**.

* With $R$ free binary places at departure $k$, the earlier algorithm maintains $R+k\le B$. A fall consuming $a\le R$ places produces height at most $R-a+1.585(k+1)\le1.585B$. If the terminal threshold is used to require a minimum number of rising steps before a fall, even exhausting all $R$ places only gives the bound $1.585B$ before that fall. Since $1.585B<132$, the forced rise length still caps at $R$. Thus the tests with free places do not branch differently at the new threshold.
* Once the value is exact, the code records the step count before testing a fall. Any terminal fall occurs in or after the last listed run. A word beginning with a rise has no consecutive rising runs, hence at least the displayed number $n$ of individual falls by then. With $k$ total departures the height is at most $B+0.585k-n$. The two maxima give the table. This also covers the first fall after a terminal rising run. The bound is used only on a hypothetical cycle, so the fall estimate is valid along the whole prefix.

Consequently any candidate on such a cycle clearing the earlier cuts must still fail the new terminal test. This transfer uses the earlier reported maxima and zero survivors. It makes no assertion about heights of paths after they drop below the verification floor.

## 2. Four new heights

Let $h_j$ have the meaning in [Note 149 §1](149-longer-cuts.md) and use all its previously established entries. A bound at a larger index covers a smaller one. We need
$$
    h_{236}=132,\qquad h_{237}=103,\qquad h_{238}=98,\qquad h_{239}=93 .
$$
Prove these in order. Use $x_0$ for the starting **height limit** of this row, not the odd label. Set $f$ as in the table. The common search covers input heights through $N$, even when $x_0<N$. The rise budget is $N+w$.

| $j$ | $x_0$ | $N$ | $f$ | $w$ | $A=h_{j-2}$ used | $B=h_{j-8}$ used |
|---:|---:|---:|---:|---:|---:|---:|
| 236 | 132 | 132 | 39 | 36 | 154 | 280 |
| 237 | 103 | 103 | 18 | 33 | 154 | 183 |
| 238 | 98 | 103 | 18 | 33 | 132 | 178 |
| 239 | 93 | 103 | 18 | 33 | 103 | 171 |

If the opening rise has length $r<f$, remove that stage using $x_0+0.585(f-1)-0.415\le A$. If it has at least seven following falling runs before the next rise, remove the stage using $1.585x_0-4.075\le B$, as in Note 149.

Otherwise take the first stage boundary using at least eight runs. The rise of the last stage starts after at most seven runs. The intervening word between the opening and last rises has at most six runs. At most four stages can occur, so the departure allowances of Note 149 remain sufficient. At least four falling steps have occurred, since each rise requires at least one fall and there are at least eight runs. With total rising length at most $N+w$ the resulting height is at most
$$
              x_0+0.585(N+w)-1.660\le B.                          \tag{1}
$$
The tightest case has $93+0.585(136)-1.660=170.900<171$. In row 236, (1) also holds with $w=42$.

## 3. The six-run test

Number runs from the opening rise, which is run 1. Every intermediate fall in run $p$ must leave height above $h_{j-p}$, since the next start is no higher and at least $p$ complete runs will then have been spent. Therefore we may use any lower bound $\Delta_p\le h_{j-p}-x_0$. The common values in the second row below satisfy the inequality in **all three** applications.

| $N$ | $\Delta_2$ | $\Delta_3$ | $\Delta_4$ | $\Delta_5$ | $\Delta_6$ | $\Delta_7$ |
|---:|---:|---:|---:|---:|---:|---:|
| 132 | 22 | 22 | 29 | 39 | 46 | 51 |
| 103 | 10 | 10 | 56 | 58 | 63 | 68 |

If a prefix has $m$ rising steps so far, every subset $V$ of the falling steps through its present fall in run $p$ must satisfy
$$
                    \sum_{a\in V}(200a-317)<117m-200\Delta_p.        \tag{2}
$$
The strict inequality follows directly from the height changes. We use the run-2 bound for both runs of a left pair. On the right use (2) at every visible fall, counting any internal rising steps already passed. We also ran a second test with every $\Delta_p$ lowered by one, so more prefixes were allowed.

Take one opening length $r$ per block, so $J=0$, $H=N+1+w$ and $M=H-r$. A violation requires at least $M$ more rising steps, as in [Note 149 §4](149-longer-cuts.md). The same congruence (3) of that note applies with $h=r$. Use its left-right split as follows.

| Left | Separating rise | First right fall | Last right run allowed |
|---|---|---:|---:|
| Empty | No | 2 | 3 |
| $DD$ | No | 4 | 7 |
| $D$ | Yes | 4 | 7 |
| $DD$ | Yes | 5 | 7 |

Every intervening list starts and ends with a fall. A single $D$ or $DD$ is tested directly. For a longer word starting $DU$, take the first $D$ on the left and the $U$ as separator. Otherwise take $DD$ on the left, followed by either $U$ and a right list or the right list directly. The right list begins with a fall. After any visible fall, end the list, extend the current run, begin another falling run, or insert a positive rising length before the next falling run. These exhaust the possibilities and stop by run 7.

Only left exponent sums below $M$ need to be stored. If the sum is larger or equal, or the separating rise consumes at least $M$ bits, the empty-left test covers the visible prefix. At remaining precision $t$, exponent $t+1$ represents all larger choices. Replacing a larger exponent by this one lowers the left side of (2). If a later rise hides the rest of the list the preceding fall has already been tested. A repeated exponent across the direct junction is excluded only without a separating rise. In that case a clipped first right exponent is $M+1$ and cannot equal a left exponent.

The checker shares right lists with a common $m=r+u$ for a separating rise of length $u$. It keeps separate tables for the one-run and two-run left prefixes, since their right run indices differ. The right precision is $H-m$. Each additional rise of length $v$ inside the right list advances both the step and exponent counts by $v$ and adds $v$ to $m$ for (2). All fraction tests use the full integer method of [Note 148 §9](148-shifted-cuts.md).

## 4. From the new heights to the run count

Move the last three five-run rows of Note 149 one index later. Their residue tests use only the parameters $(N,E,f,w,A)$ and the same pruned lists. The comparison $B$ need only suffice in Note 149 (1).

| New $j$ | $N$ | $E$ | $f$ | $w$ | $A$ | $B$ |
|---:|---:|---:|---:|---:|---:|---:|
| 240 | 87 | 41 | 20 | 41 | 98 | 161 |
| 241 | 82 | 43 | 20 | 43 | 93 | 154 |
| 242 | 78 | 52 | 15 | 46 | 87 | 154 |

The middle row gives $82+0.585(125)-1.245=153.880\le154$. The script checks all the inequalities.

Assume $G=261$ runs at most. There are still at most 130 starts and every arc other than a longest one has at most 130 runs, hence at most 65 stages. The gap, charge and short-arc bounds of Note 149 §5 apply unchanged. The maximum index for a longest arc between $m$ marks is now $248+s_i-2m+2$.

* In interval 93, 28 marks leave at most 207 runs on the longest arc. This is exactly within the earlier comparison.
* In interval 94, 12 marks give index at most 236, which covers the height limit of 81.
* In intervals 97 through 100, one mark gives index at most 238, with height bound 98. In interval 101 take a mark at height **183**, since $260\cdot2^{-113}<10^{-27}$. Index 229 has exactly that height bound.
* In intervals 95 and 96, eight and six marks at height at most 93 would give indices at most 239 and 238 respectively. Hence the two sorted charge inequalities in Note 149 still hold. Marking all starts of height at most 77 now leaves the two upper pairs $(74,248)$ and $(77,246)$.

At each opening fall in run $p$ the required height exceeds $\max(77,h_{j-p})$. The next start is internal by the length allowance in Note 149, including when the last run rises and the next fall is used. From $p=2$ the two sufficient lists are

| Pair | Lower cuts |
|---|---|
| $(74,248)$ | 77, 77, 77, 77, 78, 82, 87, 93, 98, 103, 132 |
| $(77,246)$ | 77, 77, 78, 82, 87, 93, 98, 103, 132 |

Section 1 excludes both. This proves the conditional comparison.

## 5. Reproduction and limits

Compile **collatz/checks/six-runs.cpp** with an optimizing 64-bit C++17 compiler. For example use **c++ -std=c++17 -O3 collatz/checks/six-runs.cpp -o six** and then **./six**. We used MSVC with **/EHsc /O2 /std:c++17**. The control injects a gap corresponding to the permitted integer 1 in an empty-left comparison. The checker must flag it. The first four searches then print $N$, inserts, queries, reconstructions and positive gaps in the outer interval.

| Test | $N$ | $w$ | Inserts | Queries | Reconstructions | Positive gaps | Survivors |
|---|---:|---:|---:|---:|---:|---:|---:|
| First | 103 | 33 | 599,883 | 522,286 | 0 | 0 | 0 |
| First | 132 | 36 | 842,936 | 399,700,116 | 22 | 22 | 0 |
| Lower offsets | 103 | 33 | 634,890 | 601,865 | 0 | 0 | 0 |
| Lower offsets | 132 | 42 | 1,007,690 | 654,018,361 | 0 | 0 | 0 |

The 22 positive gaps in the second row all fail the exact size or divisibility requirements. The final row uses both lower offsets and a larger rise allowance. It is a separate sufficient comparison for $h_{236}=132$.

Run **node collatz/checks/six-runs.js** to check the four height comparisons, the shifted rows, the terminal bounds and the lists. It also reproduces every insert and query count without any residue arithmetic. For each total shift it enumerates divisors to obtain the possible losses, and it counts possible final runs using sorted lists of losses. The programs agree on enumeration sizes. This does not give an independent check of the values of the residues.

## 6. Keeping the original terminal height of 154

We can avoid the maximum step counts in §1. Prove **$h_{236}=154$** directly, then keep the three shared height comparisons and the remaining rows. All earlier bounds used by the later rows are at least as strong. At both opening tests the last threshold now comes from $h_{236}$, so we can use the original two lists ending in 154 without modification.

Use another six-run search with
$$
        N=154,\quad f=1,\quad w=36,\quad
        (\Delta_2,\ldots,\Delta_7)=(0,0,7,17,24,29).
$$
The prior heights at indices 234 through 229 are at least 154, 161, 161, 171, 178 and 183. Each supplies the claimed offset. No short rise case is needed. For at least seven initial falling runs use $1.585(154)-4.075<280$. Otherwise a total of at most 190 rising steps gives
$$
                     154+0.585(190)-1.660=263.490<280=h_{228}.
$$

The modular calculation produced two candidates. In this run each block has a single opening length $r$, so we can recover the **only possible input per match**. With $T$ the full scaling precision from Note 148 §9, the scaled gap must equal
$$
                 2^{T-M-\ell}3^v D_*,\qquad X=2^r D_* .
$$
The size bound in (3) of Note 149 ensures that reduction has not wrapped the left side of that congruence. Divide out the powers exactly and retain only odd $D_*$. An actual violation must start at one of these inputs, even if the visible modular word omitted part of a run.

| Inserts | Queries | Positive gaps | Candidates after division |
|---:|---:|---:|---:|
| 3,466,323 | 8,937,888,370 | 1,207 | 2 |

The two possibilities share
$$
 D_*=247184558905118140391400279168077,\qquad r\in\{42,43\}.
$$
Their **original odd labels** are $2^{r+1}D_*-1$. Their trajectories first merge after 44 odd departures. In shifted coordinates after 42 rises the values are $Y$ and $2Y$ with $Y=3^{42}D_*$. Their next two halving counts are respectively $(2,1)$ and $(1,3)$, so both arrive at $(9Y+3)/8$.

In each case the first stage boundary with at least eight runs occurs after 153 odd departures. The shifted value there is
$$
       105597593500257905482593837721665896721907459195533097270.
$$
It has 187 binary digits and lies strictly below $2^{280}$. Thus both exceptional inputs also give a valid cut. The C++ checker reconstructs them from the residues and follows the shifted recurrence in binary. The JavaScript checker counts the lists separately and follows the original unshifted odd labels by direct tripling, adding one and halving. Both programs include this additional check in the commands above.

The resulting **262-run comparison requires only the external inputs of Note 149**. The imports still include the original opening exclusions, the length and height calculations, the convergence verification and the separation estimate. Neither route addresses divergence or excludes cycles with more runs.


### Additional full trajectories

Continuing both original odd labels until their first visit to 1 gives 602 odd departures each. Counting every tripling plus one as one step and every halving separately gives 1,707 steps for $r=42$ and 1,708 for $r=43$. The [JavaScript replay](../checks/six-runs.js) recomputes these paths without shortcutting even steps. Thus these individual inputs can also be excluded from nontrivial cycles by direct convergence.
