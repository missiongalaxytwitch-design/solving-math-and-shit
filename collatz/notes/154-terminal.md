# Keeping 263 runs with the original opening cuts

1 January 2027 · Conditional computer-assisted result · [Direct search](../checks/terminal-direct.cpp) · [Reverse search](../checks/terminal-reverse.cpp) · [Independent counts and trajectories](../checks/terminal.js) · [Log](../LOG.md)

**Result.** The 263-run bound in [Note 152](152-seven-runs.md) holds using the external inputs of [Note 149 §1](149-longer-cuts.md) alone. We remove the reliance on the maximum step counts 105 and 102. We still need the two original opening exclusions, including their coverage and stopping guarantees. The change concerns the particular recorded maxima used to lower the final height threshold in Note 150 §1.

A run here is a maximal cyclic stretch of equal numbers of halvings between odd steps. The result only says a nontrivial positive cycle would require at least 263 such runs. It leaves longer cycles and escape to infinity open.

## 1. A stronger first row

Keep the induction and all height entries through $h_{236}=154$ using [Note 150 §6](150-six-runs.md). Replace just row 237 of Note 152 with the following nine-run cut in that note's notation.
$$
    N=154,\quad f=1,\quad w=32,\quad H=N+1+w=187,\qquad
    (\Delta_2,\ldots,\Delta_8)=(0,0,7,7,17,24,29).
$$
The previous bounds for indices 235 down through 229 are at least 154, 154, 161, 161, 171, 178 and 183, as required. There is no shorter opening case. The first-stage comparison when it contains at least eight falling runs is $1.585(154)-4.075<280$. In the other cases cut after the first stage ending with at least nine completed runs in total. There are at least five falling steps by this point. A total of at most 186 rising steps gives height at most
$$
                  154+0.585(186)-5(0.415)=260.735<280=h_{228}.
$$
Thus it remains to test possible exceptions to the rise budget, allowing up to seven intervening runs. Even for these exceptions it is enough to establish the height bound itself.

## 2. Finite search

Use (2) and (3) and the four splits of Note 152. For opening length $h$ put $M=187-h$. The starting shifted integer is $X=2^h D_*$ with $D_*$ odd. In the left list let $F$ be the sum of falling exponents, $v$ their count and $u$ the number of internal rising steps. If $F+u\ge M$, the empty-left test covers the visible prefix. More precisely, reduce (3) of Note 152 **modulo $2^M$** to discard the suffix, then divide by $3^v$ modulo $2^M$. The discarded part need not vanish at full precision $2^{M+F}$. If the separating rise consumes the remaining precision the same reduced test applies.

For the other matches the full common scale is $2^{384}$, sufficient since $M+F<2M\le372$. Before exact division the scaled gap must be
$$
                           2^{384-M-F}\,3^v D_* .
$$
The programs check the bound on the gap, exact division by the powers of three, the bound on the quotient, the zero low bits and oddness as in Note 150 §6. A surviving input can be followed directly regardless of any invisible suffix.

The direct program covers the empty-left comparisons and the right lists beginning at run 5. The reverse program covers those beginning at run 6 after a three-run left and a positive separator. Any such left has $117(h+u)>200(7)+2(83)$, so $h+u\ge14$. The right index $m$, which includes the positive separator, ranges from 15 to 186.

We partitioned this last range to bound memory. Within each band $[a,b]$, sweep the index from $b$ down to 14. Test the left lists at each index below $b$ against the already inserted right keys, then add right keys at that index only if it belongs to the band. Below $a$ continue testing left lists without adding any keys. This compares each left with every strictly larger right index in the band. Replay each band at full precision for the matches. The bands are disjoint.

| Right index range | Right entries before replay |
|---|---:|
| 126–186 | 11,352,247 |
| 112–125 | 11,415,064 |
| 98–111 | 11,758,362 |
| 83–97 | 11,435,578 |
| 65–82 | 11,537,228 |
| 15–64 | 12,148,816 |

The distinct left-list sizes before reuse were 1,600,226 for $DD$, 47,399,319 for $DDD$ and 105,920,325 for $DUD$. The direct counts include 193,156,706 empty-left queries and 3,768,334,086 right entries beginning at run 5.

| Program | Right entries before replay | Positive gaps in outer interval | Odd candidates | Largest bit length at cut |
|---|---:|---:|---:|---:|
| Direct | 3,961,490,792 | 818,383 | 10 | 221 |
| Reverse | 69,647,295 | 506,951 | 20 | 228 |
| Total | 4,031,138,087 | 1,325,334 | 30 | 228 |

All 30 inputs were distinct. The original-label replay also counted the exponent-one steps through the cut. The totals range from **120 to 165**. A true violation of the rise allowance would require at least 187. Thus none of the surviving modular candidates is a true violation. This uses the actual run boundaries on each trajectory. A congruence alone permits prefixes which do not continue as prescribed.

At the first stage boundary with at least nine runs, all shifted values were below $2^{228}$, hence below $2^{280}$. The largest number of odd departures to that boundary was 176. The [second implementation](../checks/terminal.js) recovers each **original** odd input as $2^{h+1}D_*-1$, checks the boundary against the recorded run count, odd step count and bit length, then continues under the original rule. All 30 reach 1. The largest first arrival took 916 odd departures and 2,523 ordinary steps, from
$$
                     2^{37}\cdot311639240922705397972298039589616723-1 .
$$

## 3. Returning to the opening tests

The stronger $h_{237}=154$ preserves all later rows of Note 152. Their pruning only requires lower bounds on prior entries. Keep its period, short-arc and charge comparisons. At the final two pairs $(74,249)$ and $(77,247)$ we can now impose the following cuts starting at run 2.

| Pair | Lower thresholds |
|---|---|
| $(74,249)$ | 77, 77, 77, 77, 78, 82, 87, 93, 98, 103, 154 |
| $(77,247)$ | 77, 77, 78, 82, 87, 93, 98, 103, 154 |

These are exactly the lists in P. Levchenko's [original opening transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix). The two imported zero-survivor results finish the comparison without changing any terminal cuts. Neither the first row of Note 152 nor its use of the two maximum step counts is needed on this route.

## 4. Reproduction and scope

Compile each standalone C++17 source with optimization and run both executables. We used MSVC with **/EHsc /O2 /std:c++17**. For example with another compiler from the repository root use

~~~sh
c++ -std=c++17 -O3 collatz/checks/terminal-direct.cpp -o direct
c++ -std=c++17 -O3 collatz/checks/terminal-reverse.cpp -o reverse
./direct
./reverse
node collatz/checks/terminal.js
~~~

Each C++ program must flag its initial control. Each candidate line gives $h$ and the quotient $D_*$ in binary with leading zeros. The corresponding cut line gives $h$, odd departures, runs and bit length. The JavaScript program lists the quotients in decimal and reproduces the list sizes and all trajectories without the modular arithmetic. For the rest of the induction use Notes 149, 150 §6 and 152 as indicated.

The direct and reverse programs share their residue arithmetic. The trajectory check independently verifies the listed inputs but cannot find a missing residue. A [subsequent forward audit](154-forward-audit.md) repeated the full search using [a separate implementation](../checks/terminal-forward.cpp). It matched both counts of positive gaps and exactly the same 30 inputs. That audit shares the split and the pruning argument.

Earlier imported height and length results, the opening exclusions, the numerical verification range and the separation estimate remain external. The deduction still needs independent examination. A remaining task is to check the coverage argument independently of this particular split.
