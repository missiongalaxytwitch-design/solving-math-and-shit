# Research log

[Project overview](../README.md) · [Source notes and verification status](SOURCES.md)

## 2026-12-31 · Starting point

**Question.** Could the smallest positive integer that never reaches 1 be ruled out by finding an early merger with a smaller orbit?

Use the shortcut $T(n)=n/2$ for an even input and $T(n)=(3n+1)/2$ for an odd input. The omitted intermediate value is even and at least 4, so reachability of 1 is unchanged.

**Worked example.** The first six shortcut steps from 79 are

$$79\to119\to179\to269\to404\to202\to101.$$

The smaller start 39 takes five steps to the same site

$$39\to59\to89\to134\to67\to101.$$

At this meeting the orbit from 79 has not yet gone below its start. If 79 were the least counterexample, 39 would reach 1, and the common tail would contradict the choice of 79. This illustrates the reason to search for meetings as well as direct descents.

**Prior work check.** The opening run of odd inputs is a particularly difficult part of a path to intercept. We independently obtained a count bound and found the corresponding earlier argument in [Lemma 2 of this manuscript](https://rstation.ai/problems/collatz/papers/177/v1). We make no priority claim for that bound.

**Next question.** How many additional odd steps are unavoidable after the two backward paths in that argument cease to match? Test the inequality with exact integer arithmetic and search for equality examples. A bound during the opening run alone cannot establish universal convergence.

## 2026-12-31 · Even entry into an odd run

[Working proof](notes/001-ascent.md) · [Enumeration](checks/all_depths.py) · [Witness data](data/all-depths.csv)

**Argument.** Fix step $k$ of an initial run of odd shortcut inputs. Require a smaller visitor to arrive at that step's output via an even input. With $b=\nu_3(n)$, the visitor needs at least $k+b+4$ odd departures, improved to $k+b+5$ when $b>0$. Both bounds are attained. The proof adapts prior work on competing paths, particularly [paper 230](https://rstation.ai/problems/collatz/papers/230).

**Computation.** Through excess 20 we get 207 feasible pairs $(b,k)$ with no cap on either parameter. Two search orders agreed on their overlapping box. All 207 explicit visitors were checked by direct iteration.

**Failed extrapolation.** For excess at most 9 the largest possible $b$ is 7. At 10 it jumps to 38. The 66-step segment from 27 to 5 explains the jump. A trend in small cases is unreliable here.

**Next.** Retain the actual residue classes of starting values. Determine how often a minimum-cost visitor exists, and what happens when a visitor has even steps before its final string of odd steps.

## 2026-12-31 · Which starts actually qualify?

[Exact residue classes](notes/002-residues.md) · [Reproduction](checks/residues.py) · [273 class records](data/residues.csv)

**Result.** For a fixed valuation and entry position, all visitors at the minimum excess begin with an uninterrupted run of odd inputs. Their starting classes can be recovered exactly. A shifted-value inequality removes the need to discard any small representatives. For example, the family $n=121+162t$ has the visitor $m=95+128t$ for every integer $t\ge0$.

**Verification.** Checked every class in the 207 cells from the first note by constructing and replaying an example. The proof supplies the extension to whole classes. No peer review or Lean build is claimed.

**Next.** Include prefixes with even inputs at higher costs. Count the union of qualifying ternary residues without double counting. Test whether the resulting exclusions survive the transition from the initial rise to the first return below the peak. In parallel, examine which quantitative bounds on the density of exceptional starts would exclude individual exceptions.

## 2026-12-31 · Two early meetings can exclude the same starts

[Argument](notes/003-union.md) · [Union counts](data/union-12.csv) · [Cut search](checks/union.py) · [Inverse audit](checks/inverse_audit.py)

**Result.** Allowing intervening halvings and lifting the successful residue classes to a common modulus gives exact coverage through excess 12. The two searches agree on 16 comparisons. At valuation 2 a class is counted twice if we add the counts at the first three positions. The corrected total is 5,854 out of 354,294. The note also gives a specific later visitor showing why an affine slope test can miss small exceptions.

**Next.** Remove the visitor deadline for a specified position. Distinguish entrances from a different branch from genuinely first meetings, and quantify the probability lost at the third position.

## 2026-12-31 · A bound with no limit on the visitor's time

[Derivation](notes/004-third.md) · [Arithmetic checks](checks/third.py)

**Question.** How often does a positive start first meet a smaller orbit at exactly the third shortcut step, allowing the smaller orbit unlimited time?

**Working result.** We obtain $1.051\cdot10^{-6}<\delta_3<6.837\cdot10^{-6}$ among all starts. The upper bound uses first crossings after filtering out some earlier arrivals. The lower bound tests 1,022 disjoint progressions, of which 855 receive positive lower bounds. Separate calculations reproduced the numerical endpoints to the stated precision. The note gives an analytic bound on the later contributions during an all-odd run.

**Limits.** This narrows the interval in [paper 178, Proposition 1](https://rstation.ai/problems/collatz/papers/178/v1) if the argument is correct. The estimate has not been peer reviewed or formalized. It cannot rule out an individual counterexample.

**Next.** Investigate a change of branch after the first even input. Compare the loss of potential least counterexamples there with the gain from simply extending the initial odd run. Keep the density question for actually reaching 1 separate from this first-meeting statistic.

## 2026-12-31 · Patterns after the first even step

[Working proof](notes/005-patterns.md) · [Offset checks](checks/offsets.py) · [Ternary calculation](checks/shift_bounds.py)

**Question.** Can a finite parity pattern force every start with that pattern to meet a smaller orbit, allowing the smaller start unlimited time?

**Working result.** After $t$ opening odd inputs fix any word beginning with an even input and containing $r$ even inputs in total. For $t\ge3r$, an equal offset with more odd letters forces a meeting. In its absence the conditional density of avoiding smaller visitors through the word is at least $11/216$ by hand and above $0.367$ with the calculation. The proof groups competing paths by their actual affine starting value after a cut. This avoids a penalty exponential in the word length.

**Checks.** The two-step cases differ sharply. EE forces a meeting. After E alone over 51% survive, and after EO fewer than 49.44% survive. The calculation replays simultaneous tests from paper 484 with independent integer checks of the table recursions. The estimates concern a finite horizon on the original path.

**Failed relaxation.** Replacing $3r$ by $2r$ fails. The starts 125007036415 and 125007036411 meet at clock 40 despite the first pattern having maximal odd count at its offset. The example extends to an infinite progression.

**Next.** Isolate the contribution of the negative cycle through $-5$ and test whether the gap below $3r$ can grow with $r$.

## 2026-12-31 · The growing cost of a visit through the negative cycle

[Proof and constants](notes/006-cycle.md) · [Integer test](checks/threshold.py)

**Finding.** The failure at $t=24,r=12$ in Note 005 relies on the signed cycle through $-5$. A competing suffix using that cycle must have enough even inputs $e$ to satisfy $r<2(\log_{3/2}3)^e$. The reason is that the offset remains odd over an odd denominator through all nonempty partial sums. Bounding the size of the next significant term gives an explicit restriction.

**Consequence.** For large $r$ the classification still works with an opening run shorter than $3r$ by a logarithmically growing amount. For $r=1000$ the integer test reduces the sufficient length from 3000 to 2991. These are guarantees about finite windows, and the density bound is still conditional on the chosen binary pattern.

**Next.** Seek stronger arithmetic restrictions on the three-cycle case. Separately, test how much of the density argument can be converted into deterministic statements about individual starts.

## 2026-12-31 · The first possible visit through an unmatched suffix

[Sharp bound](notes/007-surplus.md) · [Replay](checks/surplus.py)

**Finding.** Let $\Delta=t-3r\ge0$ after an opening run of $t$ odd inputs and a prescribed continuation with $r$ even inputs. If the visitor's final word has a different offset, the minimum possible number of extra odd steps is the first $h$ with $(3/2)^h>2^{6+\lfloor\Delta/2\rfloor}$. Two families attain it for every $\Delta$. This improves the conditional lower bound in Note 005 to over 45.17% using its numerical calculation.

**Checks and correction.** Replayed 130 pairs. A proposed shortcut using divisibility of the offset failed on EE. The proof instead tests 43 signed starts across seven possible offset forms. The minimum concerns this kind of arrival. Other arrivals may be cheaper.

## 2026-12-31 · From conditional density to individual starts

[Criterion and examples](notes/008-individual.md) · [Decision procedure](checks/visitors.py)

**Finding.** Below the sharp bound the existence of a smaller visitor is decided exactly by the binary pattern and the starting number modulo a power of three. Within the stated range this works for every representative. A comparison using the last site below the starting number handles a problem with small representatives encountered in Note 003.

**Verification.** The decision procedure agreed with 868 physical searches. We also independently searched every position of six example paths. Each had its first meeting at the predicted endpoint under its specified allowance. Larger allowances can change which meeting comes first.

**Gap.** The start 7 avoids the entire family of shifted targets yet meets the orbit of 3 at step seven. Detecting all small visitors to one family of sites is insufficient. Investigate what would force a single hypothetical escaping orbit to return to the sites accessible to this method, or what constraints would obstruct that return. Account separately for nontrivial cycles.

## 2026-12-31 · 23:00 Toronto · Testing patterns on a single trajectory

[Finite identity checks](checks/marks.py) · [Live commit history](https://github.com/missiongalaxytwitch-design/solving-math-and-shit/commits/main/)

**Question under investigation.** On a hypothetical escaping trajectory, how often can a small change to a term produce a number made mostly of powers of a few fixed primes? This includes the shifted powers of two and three that occur in the earlier tests.

**Experiment.** The script tries small affine expressions $ax+b$ using two orders of witness selection, then groups exact matches along the trajectory. On 1,000 finite prefixes it checked 27,472 selected sites with multiplicity and 12,923 exact links. It also checked 18 cases on the known cycle and five single runs up to 256 odd steps. All integer identities passed.

**Status.** The proof in progress separates exact matches from gaps where the orbit must visit a relatively small value. No escaping trajectory was observed or assumed to exist in the experiment. The checks test finite identities only.

## 2026-12-31 · 23:02 Toronto · A restriction on one hypothetical escape

[Working proof](notes/009-affine.md) · [Finite identities](checks/marks.py) · [Constants](checks/mark_constants.py)

**Claim under review.** Choose finitely many primes including 2 and 3. Allow a small multiplier, a signed adjustment and a leftover cofactor, each growing more slowly than every positive power of the current value. On an escaping trajectory, the upper frequency of positions admitting any such representation is at most $\log_3(3/2)$, about 36.91%. The proof also gives a finite inequality and a version for hypothetical cycles of increasing minimum.

**Method.** Exact multiplicative matches group into chains. Divisibility forces a large value at each chain entrance. Matveev's bound on linear forms in logarithms constrains the gaps between them. Only growth outside the chains is available to pay for their lengths.

**Limits.** This is a restriction on one trajectory, separate from the earlier densities over many starts. The known path from 27 has 51 marked positions out of 70 under one small finite test. Short prefixes need the error terms in the finite inequality. The argument has not had external peer review. It leaves both kinds of counterexample open.

## 2026-12-31 · 23:12 Toronto · Regular visits and a sparse subset

[Working proof](notes/010-targets.md) · [Integer checks](checks/targets.py) · [Sources](SOURCES.md)

**Finding.** For each fixed binary prefix, any escaping path must visit every open part of its interval with positive frequency on the odd steps. The extra condition on the minus-map label from Note 008 selects at most $O_\varepsilon(N^{97/197+\varepsilon})$ visits in any window of $N$ odd sites. The argument uses the recently checked curve-period approximation theorem. A classical alternative gives $O(N^{4/5})$.

**Why it matters.** Unrestricted inverse gains in the middle of the interval would have to recur at bounded gaps in scale on an escape for every sufficiently large prefix value. The restricted tests admit only finitely many such targets per prefix regardless of whether an escape exists. The note also bounds early visits by the minus orbit to a growing interval without any assumption that it reaches 1.

**Verification.** Exact checks passed for 65,535 odd labels, 139,114 projections in 1,000 finite paths, two boundary cases and 417,342 first-entry tests. These counts include repeated values across paths. The proof is a working argument, separate from the external formal verification of one input.

**Next.** Identify exactly which near-boundary visits lift to actual meetings after the signed paths agree. Investigate whether a return to one fixed cofactor is forced, and where that approach loses control. No counterexample or complete proof has been obtained.

## 2026-12-31 · 23:22 Toronto · Which visits give meetings?

[Proof and converse](notes/011-alignment.md) · [Exact replay](checks/align.py)

**Result under review.** A later even value and the location of one earlier odd input determine each aligned visit exactly. The normalized gains decrease strictly for a fixed prefix and source. If the limiting coefficient equals the threshold, every finite aligned visit still passes the strict test.

**Consequence.** Infinitely many winning targets for one prefix would mean that some escaping path returns infinitely often to the same factor of $x+1$ left after removing 2 and 3, with a bound on its limiting coefficient. The converse holds too. No argument yet forces such recurrence. The test in Note 008 has a further bound on the shift and does not cover this infinite family.

**Checks.** Forward selection and backwards reconstruction agreed on 57,259 rows in 1,024 finite prefixes. There were 6,609 boundary cases, which would be missed by a strict inequality on the exponent. The finite checks do not establish existence of an escaping path.

**Next.** At a new record high, all preceding values are smaller. This places a further restriction on the signed inverse words. Check how sharp it is and what happens at the maximum of a cycle.

## 2026-12-31 · 23:26 Toronto · What can be a record?

[Proof](notes/012-records.md) · [Search code](checks/records.py) · [Exact table](data/records.csv)

**Result under review.** At a strict new high, the number of final consecutive odd inputs bounds the exponent of 3 in the record plus one, capped at the total number of odd inputs available. The cap is unnecessary at sufficiently late records of any fixed escape and at every cycle maximum. The search produces a sharp finite-path bound for any given run length.

**Verification.** The full traversal examined 44,197,434 states. A repeat matched all 48 rows. A separate search by run length checked 36 rows, a direct positive test checked 24 with a cap, and every maximizing example and all intermediate odd truncations were replayed with four multipliers. The last maximum is 234 at a final run of 48 odd steps. Two optional asymptotic comparisons relying on research manuscripts are isolated in §5.

**Open.** Records can have few factors of 3. The bound alone excludes neither an escaping orbit nor another cycle. Next, examine whether repeated small cofactors can occur away from records if a limiting growth rate exists.

## 2026-12-31 · 23:31 Toronto · When a fixed factor cannot recur

[Working argument](notes/013-growth.md) · [First returns and signed replays](checks/growth.py)

**Finding.** Suppose an escape has a limiting logarithmic growth rate strictly between zero and $\ln(3/2)$. Then after removing every 2 and 3 from $x+1$, the leftover retains asymptotically the entire logarithm. No fixed leftover can recur infinitely often. When the upper and lower rates differ we give a necessary amount of fluctuation for such recurrence.

**Failed extension.** Replacing the final consecutive odd steps with a general segment loses an equality. A growth upper bound gives the wrong direction for the needed estimate. The note instead proves a separate ternary remainder bound with an exception for cycles of matching rate. The path following repeated OOE blocks from $2^{3d}-5$ illustrates the distinction.

**Checks.** The code excludes every odd candidate minimum through one million for the minus rule except 1, 5 and 17. It checks 371,285 signed replays and seven repeated-block examples. This is separate from the open positive-cycle problem.

**Next.** The recurrence condition is not forced. Examine what restrictions are shared by all possible record highs as their histories grow, and which restrictions can be realized on arbitrarily long finite paths by changing the starting integer. The missing link is keeping the same start.

## 2026-12-31 · 23:48 Toronto · Different starts versus one path

[Record patterns](notes/014-peaks.md) · [Counting distinct endings](notes/014-count.md) · [Python check](checks/peaks.py) · [Table](data/peaks.csv)

**Working argument.** We characterize all last $k$ ternary digits realizable at arbitrarily late strict highs with varying starts. Every such class has an example below $3^k$. Their count has order $3^{hk}k^{-3/2}$ for $h=H_2(\log_3 2)$. The companion proof adapts recent merger estimates to the backwards record constraint. A shorter proof at exponential scale suffices for the comparison.

**Same path.** Up to height $X$ a single path can set at most $O_\epsilon(X^{h/2+\epsilon})$ records, using the recent irrationality exponent input from Note 010. We give a weaker classical variant and compare dimensions of the corresponding sets of ternary limits. No result requires a path to visit every class.

**Finite checks.** Below 59,049 the best single path collects 10 of the 254 eligible ten-digit patterns. The smallest maximizing start is 27. The multiplier-only test understates the longest possible odd history at 395 and 3644. The note bounds all exceptions at fixed depth. The word search reaches depth 18.

**Next question.** What restrictions do consecutive highs impose on one another when we keep the same start? In particular, which small sets of ternary residues could contain every sufficiently late high of an escaping orbit?

## 2026-12-31 · 23:56 Toronto · What one path has to visit

[Working proof](notes/015-forks.md) · [Exact checks](checks/forks.py)

**Finite bound.** On a segment of distinct shortcut states starting at $x$ coprime to 3, at least $k+1$ residues modulo $3^k$ occur within $\max(k,\lceil\log_2(x+1)\rceil)$ steps if the segment lasts that long. A graph with too few vertices permits at most one directed cycle. A path following that cycle for too long would have two distinct states whose difference is divisible by an impossibly large product of powers of 2 and 3.

**Infinite consequences.** On an escape at least $k+1$ endings recur infinitely often. There is a linear lower bound for record highs if their gaps are bounded. With arbitrary gaps, each class has at most one sufficiently short first-return word among late records. When the recurrent set grows sublinearly along a subsequence of depths, gaps longer than any fixed bound must occur at least logarithmically often in the number of records. These restrictions do not imply coverage of the full list from Note 014.

**Verification and limit.** Checked 532,682 finite windows, 638,664 triples of words in the two-cycle calculation, and 65,534 offset ranges at the individual word level. A formal sequence with increasingly long odd runs attains the infinite lower bound at every depth. It need not come from an integer.

**Next.** How often must a record deviate from its unique short return? Test whether a sparse collection of record endings forces long excursions often enough to limit growth on a positive orbit.

## 2027-01-01 · 00:03 Toronto · Counting even records on one path

[Working proof](notes/016-interruptions.md) · [Exact arithmetic](checks/interruptions.py)

**Finding.** If the logarithm of the running maximum divided by time tends to a positive number on an escape, the number of even records must grow faster than logarithmically. The same conclusion follows if the proportion of steps setting new records tends to a positive number. We give quantitative restrictions for irregular growth too. No hypothesis on the number of recurring residues is needed to count even records.

**Mechanism.** The finite-place Subspace Theorem bounds how long an escaping path can follow a bounded number of periodic stretches with a bounded number of arbitrary interruptions. The proof counts the part of each interruption's affine offset left after removing factors of 2 and 3. Applying the short-gap graph from Note 015 extends the result to longer gaps when few record residues recur.

**Checks.** Tested 3,150 mixed partitions, 7,435 paths with records, and 298 examples showing why a long gap treated as one word can be costly. Those examples also split into just four simple runs, so the loss can disappear after repartitioning.

**Next.** Can each long gap be partitioned into a bounded number of pieces with a lower total cost, even if its parity word has no obviously long repetitions? The present proof needs a fixed bound on the number of pieces.

## 2027-01-01 · 00:10 Toronto · A limit on improving the record-gap estimate by cutting

[Proof and examples](notes/017-cuts.md) · [Optimizer and replay](checks/cuts.py) · [Table](data/cuts.csv)

**Answer to the previous question.** A better split helps but cannot improve the worst-case leading coefficient of Note 016 by itself. Compared with the bound $qd$ there, the best guaranteed saving on a length-$d$ gap with $2\le b=o(d)$ pieces is of order $\sqrt{bd}$ along the hard lengths. Even allowing free periodic pieces with sublinear total of their periods leaves that coefficient unchanged.

**How the construction works.** A descent made mostly of halvings is followed by a climb made mostly of odd steps. We vary the run lengths with the Thue–Morse sequence so a long section with both letters cannot be covered by a short period. Both record endpoints can have the same increasing number of final ternary digits.

**Checks.** The program compares the optimizer with exhaustive splitting on 1,022 short words. It replays one and three copies of 14 constructed gaps on positive integers, through 12,984 steps per copy. It minimizes the product of the remaining factors exactly for the six shorter examples.

**Remaining question.** The starts in these examples grow with the prescribed length. Can a fixed starting integer sustain expensive gaps when the logarithm of the current record is substantially smaller than the duration of the next gap? Quantify what the lowest point of such an excursion would have to be.

## 2027-01-01 · 00:23 Toronto · The size of the starts is forced

[Proof](notes/018-dictionary.md) · [Code](checks/dictionary.py) · [Computed minima](data/dictionary.csv)

**Answer for the constructed family.** A gap of $d$ steps from Note 017 requires a high of at least $2^{d-o(d)}$. The matching upper bound holds even with the prescribed ternary digits. For $s$ consecutive copies the minimum has $sd+o(sd)$ binary digits. The lowest point in one copy from a minimum-size record has $(\log_3 2)d+o(d)$ digits.

**Method and checks.** Adapting the monomial argument of paper 402 lets us count a repeated block once when the intermediate states are sufficiently large. A suffix argument then lets us work from an exponential lower bound on the endpoint alone. We give a counterexample to one version of the estimate with unrestricted initial size. The program calculates 56 exact minima on positive paths, and checks 3,072 decompositions of short words.

**Remaining question.** Long intervals with almost no even steps can have irregularly placed interruptions. Does near-maximal arithmetic cost alone force a substantial source size when those interruptions defeat every small dictionary? The proof so far depends on the structure of the run lengths.

## 2027-01-01 · 00:28 Toronto · Rare breaks force deep individual drops

[Working proof](notes/019-drops.md) · [Exact checks and rate table](checks/drops.py)

**Finding.** Suppose an escape's running maximum has a positive lower exponential rate and we count gaps longer than one step among the first $J$ record gaps. If this count divided by $\ln J$ has finite liminf $C$, we force individual excursions whose drop after discounting the end runs is at least a limiting fraction $(\exp(1/C)-1)/\log_2(3/2)$ of the log height. This also limits the lower growth rates of the actual states and the running maximum separately.

**Checks.** Of 14,927 distinct multi-step record gaps obtained from seeds through 50,000 in windows of at most 256 steps, 30 pass the positive adjusted-drop test. The path from 49,209 gives a concrete witness. No limiting frequency is inferred from the sample.

**Open.** There is no argument forcing the sparseness or growth hypotheses. The repeated-block estimate in Note 018 and the excursion estimate here suggest checking whether the interior of a forced drop can have low complexity when its end runs are short.

## 2027-01-01 · 00:38 Toronto · Counting deep gaps with large dictionaries

[Working proof](notes/020-hybrid.md) · [Code](checks/hybrid.py) · [Exact minimum lengths](data/hybrid.csv)

**Finding.** For an escape with a running maximum growing at least exponentially, we obtain a weighted lower bound on breaks between runs of record highs. If the number of breaks divided by $\ln R$ tends to 3 along a sequence of record counts $R$, more than $1.12\ln R$ gaps eventually have both an adjusted loss exceeding half the log height and a dictionary requiring more than $H_j/(2\log_2(3/2))$ letters. This applies for every fixed cap on the number of pieces. The 3 is a hypothetical parameter.

**Method and checks.** The coefficient-one argument in Plasma L15351(b) improves the estimate in Note 018 on high intervals. We retain the endpoint valuation, and use two ways of restarting across a low trough. Of 14,927 sampled record pairs, we computed the exact dictionary lengths at caps one through four for all 30 with positive adjusted loss.

**Open.** Can we charge each distinct piece just once across the entire low excursion? We have a bound for its recovery and still lack one accounting for the whole interval in the same way.

## 2027-01-01 · 00:50 Toronto · Four-window cancellations

[Working proof](notes/021-four.md) · [Code](checks/four.py)

**Finding.** A two-window subtraction already appears in rStation 276 and Plasma L16099. We developed a signed version for several windows, retaining the endpoint divisibility terms and tracking the loss at exact intermediate zeros. The four-window version allows all four parity words to differ. For equal odd counts per block and boundedly many exceptions, cancellation with unequal pair sums at every boundary can occupy at most a limiting share $1-\log_3 2$ of elapsed time through the latest window end on one path, under the starting-date condition in §3.

**Checks.** Four disjoint windows on the trajectory from 27 give the shortest example with unequal odd counts in some columns. A census through length ten finds 347,510 equalities at length ten alone. We also checked 4,096 six-block strings and repeated the four-letter example through 4,096 steps.

**Open.** The comparison requires aligned odd counts and does not force enough cancelling intervals on a general escape. Exact equalities of pair sums remove part of the estimate. Determine when they can persist on a single orbit.

## 2027-01-01 · 00:59 Toronto · Equal sums require a low visit

[Working proof](notes/022-sidon.md) · [Enumeration](checks/sidon.py) · [Exact totals](data/sidon.csv)

**Finding.** On any simple shortcut segment, a nontrivial equality between two pair sums of span $L$ forces a visit to a state with $o(L)$ binary digits. The largest participating log height is at most $(1-\log_3 2)L+o(L)$. This bounds both the number of short-span equalities on one path and the duration of consecutive zeros in Note 021. A separate argument treats sums of four odd states using the affine obstruction in paper 346.

**Check.** We solved 41,680,884 linear equations or constant tests covering every possible positive start at spans 2 through 16. There were 254 three-date progressions and 1,926 four-date equalities. We also checked consecutive translations directly on the trajectory from 27.

**Limit.** The growth corollary requires a positive lower exponential rate for actual values. The proof gives no effective onset. Sparse simultaneous equalities at distant dates and escapes with eventually unique sums are still possible under these bounds.

## 2027-01-01 · 01:09 Toronto · A sharp count across two windows

[Working proof](notes/023-multiplicity.md) · [Integer certificate](checks/multiplicity.py)

**Finding.** In two simple shortcut windows of lengths $m,n$ with $p,q$ odd inputs, a prescribed sum above $4\cdot2^{m+n}(3/2)^{p+q}$ occurs in at most three pairs, or at most two for a fixed date gap. The windows can be arbitrarily far apart. One path from 373,075 attains both bounds for the sum 479,670.

**Checks.** A determinant bound puts the multipliers on a line. Valuations restrict the order of the matches. An explicit application of Matveev's theorem and a calculation over 17,412 triples of integers leave one candidate for three matches at a fixed gap. The actual parity words of that candidate give incompatible offsets.

**Open.** The bound limits very large sums on long trajectories. Can the number of representations of a smaller sum be controlled across many windows without paying separately for every pair of windows? No resolution of the conjecture follows.

## 2027-01-01 · 01:21 Toronto · Counting matches across many stretches

[Working proof](notes/024-blocks.md) · [Exact checks](checks/blocks.py)

**Finding.** On $N$ consecutive distinct shortcut states let $B=2+N/\log_2 S$ for an integer sum $S\ge2$. The proposed bound on ordered pairs that sum to $S$ is $O(B\log^2 B)$. The previous estimate was quadratic in $B$. If a fixed fraction of a long path has partners then $\log S=O(\log^2 N)$, with the constant depending on that fraction.

**Method.** Turn matches into edges between blocks. On a dense part of small radius, the affine formulas give an exact rational system. Binary residue classes count the edges when powers of three cancel around cycles. A separate argument with Matveev's theorem controls the other cycles. An elementary version has an extra iterated logarithm factor.

**Checks.** The script verifies two rational fits, a pair of parallel edges where cancellation fails, both valuation formulas through exponent 2,048, binary cubes through dimension 10 and all three outcomes of inserting edges in a 101-vertex test graph.

**Open.** No step forces a hypothetical counterexample to have many equal sums. The bound alone may be trivial for sums polynomial in $N$. Can the two parity sequences help in that range?

## 2027-01-01 · 01:26 Toronto · Two parity sequences with a fixed sum

[Working proofs](notes/025-parity.md) · [Integer certificate](checks/parity.cs)

**Finding.** Take $D$ consecutive integers and a prescribed total $S$. At most $9D^{0.9038}$ positive pairs $(x,S-x)$ with $x$ in that interval can both stay at or above their own starting values throughout the first $\lceil\log_2 D\rceil$ shortcut steps.

**Orbit pairs.** For two specified simple trajectories the count of pairs in the same interval is $O(D^{0.9261})$ without a survival condition. Assuming the visit estimate of Plasma L15440 gives $O(D^{0.90487})$. The latter dependency is a research manuscript whose full proof has not been audited here.

**Checks.** The integer program constructs a positive vector and independently evaluates both possible lifts for each of 8,388,608 states. The largest weighted ratio is at most 3.452463. The program checks the exponent inequalities without floating point.

**Open.** Even one start that never drops could matter. Can we use the relation between both outputs after several steps to limit the remaining pairs?

## 2027-01-01 · 01:37 Toronto · Measuring lasting growth on a single path

[Working proof](notes/026-retained.md) · [Exact checks](checks/retained.py)

**Finding.** Measure a step by how much it raises the minimum logarithmic height of the remaining path. On a hypothetical escape with positive lower exponential growth, at most $1-\log_3 2$ of permanent growth in the upper limit can come from the union of long stretches of repeating parity. Length must be at least a fixed positive fraction of starting log height, and the period cap must be sublinear in the starting date. A finite version has a sharp coefficient relative to final height.

**Method.** Trim overlapping intervals at future minima. A bound for rational comparison paths, based on the finite-place Subspace Theorem, controls all retained stretches together. A terminal congruence also suffices in place of periodicity.

**Checks.** All 16,384 parity words of length 14, 255 equality examples and 954 terminal congruences with positive retained rise on the path from 27 through step 45.

**Open.** Slow growth can make the asymptotic error dominate. Can the bound survive many scattered errors in a long repeating word?

## 2027-01-01 · 01:41 Toronto · Following both outputs instead of one

[Working proof](notes/027-projection.md) · [Exact comparisons](checks/projection.py) · [Parity certificate](checks/parity.cs)

**Finding.** For an interval of $D$ consecutive integers the bound on pairs from Note 025 improves from $O(D^{0.9261})$ to $O(D^{0.91584})$. Assuming the visit estimate from Plasma L15440 improves the exponent to $0.90437$. If the totals can vary over $\lceil D^{1/50}\rceil$ integers, a matching in two intervals of length $D$ has size $O(D^{0.92609})$ without that external assumption.

**Method and checks.** Preserve the relation between the two outputs as an interval of possible sums. A lower bound at every prefix keeps this interval narrow through repeated steps. Exact comparisons give contradictions in nine, five and eight rounds respectively for hypothetical sufficiently large matchings. The programs verify the parity vector and 18,507 small examples of the projection formulas.

**Open.** No argument yet forces an escaping path to contain large matchings. Can the distribution of the sums inside the interval improve the count?

## 2027-01-01 · 01:48 Toronto · A finite threshold at each rank

[Working proof](notes/028-ladders.md) · [Threshold table](data/thresholds.csv) · [Exact checks](checks/ladders.py)

**Finding.** Split parity words at successive future minima of the multiplier $3^p/2^n$. For rank $R$, the least normalized endpoint $K_R$ over words made from $R$ blocks exists, is computable and increases strictly. An unbounded positive orbit exists exactly when these thresholds stay bounded. The proof also gives an equivalent test on intervals of integers inside a family of 3-adic residue covers.

**Checks.** Two methods agree on all 25 thresholds at or below 100,000. Direct enumeration through word length 14 tests the factorization and the correspondence between residue hits and positive paths. Artificially limiting word length misses some hits, even at cutoff 32.

**Limit.** The covers shrink exponentially in measure but have a limsup of positive Hausdorff dimension even when every ordinary integer is eventually absent. Neither consideration decides membership at zero. A proof must force unbounded threshold growth or produce a genuine escape. Positive cycles remain a separate issue.

## 2027-01-01 · 01:58 Toronto · The boundary of the integer test

[Working proof](notes/029-ceiling.md) · [Finite checks](checks/ceiling.py)

**Result.** If $K_R$ has a finite ceiling, that ceiling is the minimum escaping potential. At equality the ordinary integers in the limsup have a finite upper endpoint exactly when every minimizing path grows uniformly exponentially. Otherwise every integer occurs infinitely often. In the former case the ceiling error decays exponentially but beats every polynomial multiple of $(2/3)^R$ in size.

**Checks.** The script compares 6,182 shifted congruence tests with direct stepping. A scan of 122,290 first hits gave no repeated scores. A separate construction gives two distinct starts meeting at step 34 and first reaching rank 13 together at step 50. Neither wins that rank globally.

**Open.** The classification assumes a finite ceiling. We need restrictions that apply even to finite prefixes whose later behavior is unknown.

## 2027-01-01 · 02:04 Toronto · How small can later increments stay?

[Working proof](notes/030-increments.md) · [Checks](checks/increments.py)

**Result.** The sequence $(3/2)^i(K_{i+1}-K_i)$ is unbounded. If the thresholds have a finite ceiling, the maximum over $\lceil\sqrt R\rceil\le i<R$ grows without bound. An elementary argument gives explicit orders of growth. Applying the December curve-period theorem strengthens the bound to a constant times $(\ln R)^{2-\epsilon}$ for any fixed $\epsilon>0$. The external Lean declaration was inspected, with no local rebuild.

**Checks.** Recomputed all 25 thresholds at or below 100,000 and tested 325 choices of rank interval. Exact rational checks cover 2,925 blocks and 5,250 positions with multiplicity.

**Gap.** Even an unbounded polynomial factor in front of $(2/3)^i$ is compatible with convergence. The next question is which patterns of nearly maximal blocks a positive start can realize.

## 2027-01-01 · 02:10 Toronto · Ties against competitors of every length

[Working proof](notes/031-ties.md) · [Uniform certificate](checks/extensions.py) · [Fixed-depth certificates](checks/ties.py)

**Result.** The least possible odd depth of two equal maximum-gain paths to an odd target is 22. A separate construction produces ties at consecutive first hits from rank 13 through rank $L+1$ for arbitrary $L\ge12$. For the indicated progression, more than 67% of parameters through $N$ work for each $L\le(\log_2 N)/50$ once $N$ is sufficiently large.

**Checks.** The uniform certificate visits 324,900 negative reference nodes and 7,024,517 positive nodes. An independent rerun agreed on the two starts and the two contributions bounding later competitors. The proof uses a weighted tail bound to include unsearched branches. The separate fixed-depth checks verify all 12 boundary candidates at depth 21 and two explicit progressions of targets.

**Limit.** These are ties at a fixed target. The starts can grow with the desired length. They do not furnish bounded-cost ties across all ranks or establish escape. We next examine which odd frequencies are forced by a finite endpoint in Note 029.

## 2027-01-01 · 02:14 Toronto · Odd frequency at a finite endpoint

[Working proof and table](notes/032-staircase.md) · [Rational checks](checks/staircase.py)

**Result.** For any finite integer endpoint $H$ of Note 029, a rational slope determines the sharp odd frequency forced by the real correction inequality. At $H=2$ the fraction is $15/19$. For this and other specified endpoints an integer path would also need a surplus of at least order $(\ln n)^2$. A polynomial argument handles interruptions of any fixed expanding word.

**Checks.** Exact comparisons for endpoints 2 through 40 agree with direct periodic sums. A first mediant search could miss a jump when it used an unreduced fraction. Correcting the starting pair fixes this. The translated trajectory identity passed 1,944 tests.

**Gap.** Other endpoints allow independently chosen changes of phase with bounded discrepancy in the abstract parity sequence. Positive integer realization imposes further restrictions. Can those restrictions force rising surplus even in the flexible cases?

## 2027-01-01 · 02:24 Toronto · A two-block restriction at eight cutoffs

[Working proof](notes/033-windows.md) · [Exact checks](checks/windows.js)

**Result.** At $H=3,7,10,16,30,41,53,81$, any positive escape under the indicated cutoff either has a surplus of odd departures tending to infinity, or eventually uses just two specified blocks. In the second case a fractional-part condition on a geometric sequence is necessary and sufficient for existence. Six rows use a single interval. Two rows use two intervals to restrict the possible integer digits.

**Checks.** The JavaScript certificate compared 2,640 finite integer paths with their affine descriptions and independently tested 2,588 periodic patterns against the real cutoff. The positive starts used for the finite tests may depend on length.

**Gap.** The interval condition still has to hold forever for one real seed. We next look for restrictions on how much repetition or linear dependence the two possible block choices can exhibit.

## 2027-01-01 · 02:35 Toronto · Lower bounds on the start of a long run

[Working proof](notes/034-heights.md) · [Integer certificate](checks/heights.js)

**Result.** For six pairs of blocks in Note 033 the number of consecutive blocks forces a lower bound on the starting state. A separate centered-window argument for $9/8$ gives $x>2^{3750000}$ at half-width $1/16$. A key improvement comes from ruling out constant triples among the twice-paired signs. A row operation then reduces the determinant estimate.

**Checks.** Exact integer tests verified all six parameter rows and the centered case. A second derivation checked the sign restriction, determinant constants and the four changes of starting phase. This is a working mathematical argument, with no claim of formal verification.

**Gap.** Finite bounds leave the possibility of larger starts. The actual $H=3,10$ windows need separate treatment. How many possible block sequences survive their order constraints?

## 2027-01-01 · 02:40 Toronto · Linear predictions on integer paths

[Working proof](notes/035-filters.md) · [Checks](checks/filters.js)

**Result.** Over an expanding rational recurrence with controlled digit size, the positions where a nonzero integer filter fails need at least order $\log^2(n/K)$ short intervals to cover them. The scale $K$ accounts for the starting height, digit size, filter length, coefficient size and interval length. A separate estimate gives near-full column rank for sufficiently tall matrices of successive windows. Both apply to the eight two-block families.

**Checks.** Tested the scaled recurrence on 1,024 paths, the root-removal step on 5,536 zero runs and cancellation with divisibility on eight examples. The proof handles coefficients of either sign.

**Gap.** The sequence could be complicated enough to satisfy both lower bounds. Next, combine these arithmetic constraints with the order restrictions at $H=3,10$.

## 2027-01-01 · 02:44 Toronto · Two density limits and the first failing block

[Working proof and finite search](notes/036-tiles.md) · [Checks](checks/tiles.js)

**Result.** At $H=3$ a bounded deficit from half ones forces eventual concatenations of two tiles. At $H=10$ the deficit uses both the number of ones and the number of adjacent pairs of ones. A bounded deficit there forces a three-tile list. Arbitrary mixtures meet the respective real inequalities, but integer paths would have to vary the tiles frequently by Note 035.

**Checks.** A finite search covering the full order constraints for 50 and 80 choices gives minimum positive integer coordinates above $2^{158}$ and $2^{198}$. The two minimizers require digits 2 and 4 at the next block, both forbidden. Direct enumeration agreed on all 16 shorter instances. At $H=10$ omitting suffix tests across the split would have given an incorrect minimum.

**Gap.** Can the integer condition ever hold through an infinite mixture? In the two-tile case a further alignment gives the two choices $01,10$ with consecutive $10$ forbidden. This suggests applying the determinant estimate of Note 034 to a new recurrence.

## 2027-01-01 · 02:47 Toronto · A finite exclusion at the half-density boundary

[Working proof](notes/037-pairing.md) · [Integer checks](checks/pairing.js)

**Result.** A prefix of 121,601 labels made from the two pieces at the $H=3$ boundary must begin at a shortcut state above $2^{9486}$. After shifting one position, a second pairing forbids adjacent ones in a new binary sequence. The resulting determinant estimate uses both the forbidden pair and the divisibility of the minors.

**Checks.** All 8,190 tile lists through twelve pieces passed the alignment check. Integer comparisons and a separate calculation verified the growth and determinant constants.

**Gap.** The argument bounds the state at which the structure begins. It gives no upper bound on the delay before alignment. Can the real interval test or arithmetic recurrence force further structure on the paired sequence? The three pieces at $H=10$ have different lengths, so a direct fixed-length pairing there is also unresolved.

## 2027-01-01 · 02:56 Toronto · A finite minimum for three unequal tiles

[Computation](notes/038-unequal.md) · [Script](checks/unequal.js)

**Result.** A 352-label prefix at the $H=10$ density boundary has a least positive coordinate between $2^{1010}$ and $2^{1011}$. Its next required digit is 3, which is forbidden. The calculation covers the 173,219,534,102,866 distinct prefixes by splitting only at legal boundaries.

**Checks.** Two cuts, two bucket sizes and two thresholds yielded the same minimum and word. On shorter words 96 tests matched direct enumeration. Replaying 1,056 shortcut steps recovered the reported labels.

**Gap.** The finite minimum gives no uniform obstruction to larger integer starts. Is there a transformation taking every such tile sequence into the narrow window of Note 034?

## 2027-01-01 · 03:01 Toronto · Simultaneous meetings across scales

[Working deductions](notes/039-meetings.md) · [Finite checks](checks/meetings.js)

**Result.** Using the pair estimate of rStation 374, we compare whole families of translated and rescaled starts. The comparison transfers landing probabilities to shrinking relative intervals and growing moduli. It also limits how reliably the first crossing time can be predicted from the landing state. Together with the predecessor-density result, this gives a necessary local density condition for any exception to Collatz, including a nontrivial cycle.

**Checks.** Checked 753,192 exact initial identities and ordinary times on 4,005 synchronized pairs. A separate review checked the clock offsets, rotation estimate, residue transfer and time count. We have not formally verified the argument or independently built the external Lean project.

**Gap.** Synchronization allows several different common futures. Can a direct estimate on actual landings show convergence to 1 on even one of these sequences of short progressions?

## 2027-01-01 · 03:05 Toronto · An obstruction to a uniform change of variables

[Working proof](notes/040-centered.md) · [Exact classification](checks/centered.js)

**Result.** Across every shift of every concatenation at the $H=10$ density boundary, the optimal centered distance for a nondegenerate integer combination of shifts is $7746281084457/92443836008305$. This prevents a uniform reduction to the $1/16$ window. A periodic input gives a shorter proof of the obstruction without computing the optimum.

**Checks.** The reduction from arbitrary degree was reviewed separately. The integer search found 17 normalized binary codes in 851 search nodes. The final comparison uses rational endpoints over 735 finite segments.

**Gap.** Symbolic admissibility does not imply infinite positive integer realization. The other direction to pursue is the local criterion in Note 039. In particular, any attempt to force a unique common outcome should be tested against labels that can genuinely differ.

## 2027-01-01 · 03:14 Toronto · First odd landings with excluded times

[Conditional deductions](notes/041-landings.md) · [Finite examples](checks/landings.js)

**Result.** Using the retained inverse paths of paper 12, we spread first odd landings over many times for each eligible target in short intervals. With the synchronization input of Note 039 one collection of disjoint blocks works across all specified intervals and three independent lists of excluded counts.

**Checks.** Two stepping conventions agree across 262,144 starts at each of two thresholds. Replayed 426 integral inverse paths. A separate review checked the counting, the bridge to the chosen target and the interval transfer. The analytic dependencies remain conditional here.

**Gap.** How many distinct ordinary times are actually possible near the center of the time window? The multiplicative part of the trajectory suggests a limitation, but the accumulated contributions of the added ones might allow many more times.

## 2027-01-01 · 03:18 Toronto · Distinct times of first arrival at 1

[Conditional estimates](notes/042-times.md) · [Exact path checks](checks/times.js)

**Result.** For a fixed threshold, the number of different arrival times in the central window is of order $\sqrt{U/\log(2+1/\delta)}$ where $U=\log_2 X$ and $\delta$ is relative interval length in the stated range. For $M\ge\delta^{-20}$ it is of order $\delta\sqrt U$. The lower argument uses the retained inverse paths in paper 12. The logarithmic upper argument uses Plasma's estimate on neighborhoods of first-visit marks.

**Checks.** Replayed 32,768 paths with an exact product check and found the first 12 balanced chains by exhaustive search. Separate review checked the separation of times and multiplicity argument. These checks do not certify the outside inputs.

**Gap.** Support size does not determine total mass. Can a sum over arrival times recover all but a vanishing fraction of starts on a sequence of intervals as in Note 039?

## 2027-01-01 · 03:27 Toronto · A local arrival profile and the missing normalization

[Conditional argument](notes/043-profile.md) · [Finite test](checks/profile.js)

**Result.** We sum actual arrival probabilities over short windows and over all dates, assuming Plasma's strict-arrival estimates and limiting measure. With the additional L15452 law the number of occupied dates has an exact asymptotic constant proportional to the density of the target basin. Typical occupied dates have Rayleigh-distributed normalized sizes. The calculation extends to one residue class after a correction for fixed binary digits.

**Checks.** Separate review considered the strict-row error, late final segments, phase discrepancy and change of center. The finite script compared 24,576 paths and 245,760 image cases, and counted occupied dates in five windows. The analytic dependencies have not been independently certified here.

**Gap.** Summation recovers the unnormalized mass $d(1)$. It gives no independent reason for this to equal one. How strong would an effective upper error estimate for the missing mass be?

## 2027-01-01 · 03:33 Toronto · What density precision buys

[Argument and assumptions](notes/044-heads.md) · [Finite sieve](checks/heads.js)

**Result.** For an enumerable invariant set, membership and its total weight on tilted minima compute each other. The reciprocal-weight proof is elementary. The natural-density version uses Plasma's landing law. A component entropy similarly encodes the meeting relation, at a precision cost of $\log_2 N+O(1)$ bits to decide every pair through $N$.

**Checks.** Enumerated 86 heads and 47 additional fixed labels divisible by three below $2^{26}$. All reach 1. Direct enumeration through $2^{20}-1$ agreed with the filtered head list. The precision bound for membership was separately reviewed. No numerical value of the analytic constants is asserted.

**Gap.** We can enumerate positive visits. We cannot yet bound the remaining certifiable weight sharply enough. What does the directed graph on consecutive heads look like?

## 2027-01-01 · 03:37 Toronto · The two increasing moves

[Elementary argument](notes/045-rises.md) · [Exact checks](checks/rises.js)

**Result.** On consecutive unit heads, only $O$ and $OOE$ can increase the value. Each head has at most one smaller incoming neighbor. Every path missing 1 must complete rising moves at a lower rate of at least one per 64 shortcuts, including when we stop mid-move.

**Checks.** The two-pattern classification and converse were independently reviewed. They agree with all 86 unit heads below $2^{26}$. The code also checks the growth inequalities, small-start verification through 4096 and six complete periods of the inverse congruence tests.

**Gap.** Consecutive rises form chains. Decreasing moves can join them. Can a short downward step restore all the residue choices lost along a preceding chain?

## 2027-01-01 · 03:45 Toronto · Allowing arbitrarily long falls

[Working proof](notes/046-falls.md) · [Integer certificate](checks/falls.js)

**Result.** After $k$ moves with every head at least $2^{26}$ and last head at least the first, at most $0.757^k$ of eligible endpoint classes modulo $4\cdot3^{11k+1}$ pass a necessary test. The argument weights histories by their change in size.

**Checks.** The direct count passes 1 at length 150. Verified all words through 16, integer margins and weighted counts through 5000, a geometric bound beyond, and two predecessors of 39895679. The script ran in a JavaScript V8 runtime.

**Gap.** Nothing forces a single path to sample residues uniformly. Next quantify the effects of overlaps and of the small additive corrections.

## 2027-01-01 · 03:50 Toronto · Matching bounds after removing overlaps

[Working proof](notes/047-strips.md) · [Certificate and enumeration](checks/strips.js)

**Result.** For $k$ finite moves with all boundaries at least the first and arbitrarily large starts available for any prescribed observation time, the fraction of distinct eligible endpoint classes is $\asymp \rho^k k^{-3/2}$ with $0.7560<\rho<0.7561$. Conditioning on the already fixed ternary digits gives a summable bound on overlaps across odd counts.

**Checks.** Used integer arithmetic through length 6048 to enclose the exponential factor, plus exact inverse enumeration and forward replay through three unrestricted moves. The 36,400 lists for three moves give 10,889,302 distinct classes out of 86,093,442 at the common precision. Ran the JavaScript in V8.

**Gap.** A fresh start for each finite horizon makes realization possible. The argument does not produce any fixed integer with the corresponding infinite behavior. Next control moves where additive terms change the comparison for an actual start.

## 2027-01-01 · 03:55 Toronto · Observation time growing with the endpoint

[Working proof](notes/048-windows.md) · [Integer checks](checks/observation.js)

**Result.** With every boundary at least the start and the start at least $2^{26}$, allowing all starts adds at most $O(k^{15.3})$ endpoint classes to the test from Note 047, out of $2\cdot3^{11k}$ eligible classes. The argument uses a cited bound on linear forms in logarithms. The lower construction keeps every earlier class available for windows up to $(\log_2 y+\delta\log_2\log_2 y)/q$ at fixed $\delta<1$, with $1/q=16\log_2(3)/15$.

**Checks.** Separate elementary margins through 22,618 shortcuts show equality of the two sets for those windows through 2,183 moves. Tested 120 modular constructions and replayed three examples, including 4,916 future comparisons at a 2,902-bit endpoint. Ran the script in V8.

**Gap.** This window still falls short of the $16\log_2 y$ sufficient to check forever. The construction changes the integer as the requested observation time grows.

## 2027-01-01 · 04:04 Toronto · Testing the entire future

[Conditional proof](notes/049-reach.md) · [Independent finite witnesses](checks/reach.js)

**Result under two stated inputs.** The uniform inverse cost estimate and a stationary-law proposition from Skryl's research repository imply that arbitrarily large genuine heads in every ternary unit class can reach any prescribed head. Under these assumptions every class of Note 047 survives an infinite observation window with witnesses reaching 1. This answers the question at the end of Note 048 conditionally.

**Checks.** Independently of the manuscript inputs, exact integer replay of 54 heads covers every unit modulo 81. Also verified the 24 eligible preceding rises. Ran the JavaScript in V8. Inspected the Lean source for the cost statement without rebuilding it.

**Gap.** This test allows the starting integer to change. The same construction would work in any other component. Next quantify the cost in starting height.

## 2027-01-01 · 04:06 Toronto · Counting heads reaching one specified value

[Conditional proof](notes/050-abundance.md) · [Checks](checks/abundance.js)

**Conditional result.** Given the inputs in Notes 049–050, for any fixed unit class and any head $z$ there are at least a constant times $(X/z)^\beta$ heads up to $X$ in that class reaching $z$, once the ratio is large. Every fixed $\beta<0.6113265982$ works. The bound persists under any fixed parity prefix with strictly positive tilted log gain on all its nonempty prefixes.

**Checks.** Enclosed the limiting exponent by integer arithmetic. Inverse replay from 1 gives a strict score record for 44 of the 54 actual heads. The other ten show that the record condition is only sufficient. Script run in V8.

**Gap.** The constants can depend on the prescribed digits. The result supplies no exclusion of a single exceptional component or estimate uniform in growing precision.

## 2027-01-01 · 04:11 Toronto · Long odd runs and growing precision

[Working proof](notes/051-delay.md) · [Experiments](checks/delay.js)

**Result.** The finite-place Subspace Theorem gives a parity discrepancy estimate after an initial run of $h$ odd steps for an exponentially growing interval of odd cofactors. The typical first drops occur near $3.81884h$ shortcuts, $6.22826h$ ordinary steps and $5.46468h$ shortcuts for the tilted comparison. A corollary gives simultaneous finite witnesses for every passing class of Note 047 with the move count up to a small positive multiple of the bit length. This argument uses neither of the conditional inverse-path deductions in Notes 049–050.

**Checks.** The V8 experiment followed 2,560 starts with a fixed set of 512 odd cofactors. At $h=512$ the upper median tilted drop was 2,792 steps. The fixed samples illustrate individual times and differ from the growing family in the theorem. The note links the closely related stride estimate.

**Gap.** The proof gives no explicit onset and no way to rule out a particular exceptional orbit. The coefficient for growing precision is still below the sufficient full-future test.

## 2027-01-01 · 04:17 Toronto · Finite search bound for ternary classes

[Conditional proof](notes/052-holes.md) · [Checks](checks/holes.js)

**Result under input A alone.** A strict record enters every fixed class modulo $3^m$ of ternary units within $\exp(O(9^m))$ inverse cost. Missing a class would force a gap in every sufficiently wide digit window. Independent choices then force a cumulative change in a bounded quantity. The proof gives a positive power lower bound for actual heads in each class for a slowly growing range of precisions.

**Checks.** Decoded all 12,288 inverse words from three test roots and verified 115,020 translation inequalities and sample diagonal bounds in V8.

**Gap.** The proof removes the stationary-law input of Note 049 but retains a hypothesis about the cost of legal words. The experiments do not establish that hypothesis.

## 2027-01-01 · 04:20 Toronto · Conditional digit distributions

[Working proof](notes/053-carry.md) · [Checks](checks/carry.js)

**Result.** A stationary digit argument proves input B of Note 049. The proof combines Skryl's stationary carry and finite stopping methods. A martingale in the number of revealed digits allows the noise entropy lower bound to be used conditionally.

**Checks.** Verified finite transition matrices for the uniform rule through five trits and exact stopping calculations on 511 supports under 54 affine permutations each. Ran the script in V8.

**Gap.** This does not establish typicality along any given forward orbit. The construction of low-cost inverse words remains separate.

## 2027-01-01 · 04:23 Toronto · A short-word construction for inverse paths

[Working proof](notes/054-reserve.md) · [Checks](checks/reserve.js)

**Result.** Adapting Skryl's inverse entropy argument, a single distribution of compositions and a large occasional displacement produce a uniform root while retaining the composition choices in the physical word. Note 053 supplies the stationary digit argument. Together the notes derive the inputs A, B and C used in Notes 049, 050 and 052.

**Checks.** Verified the strict combinatorial margin at length 240 and tested 19,872 short histories with exact modular arithmetic in V8. Each of 27 full correction tables gave all 243 allowed source residues with multiplicity three. The small experiment tests the identities only.

**Gap.** No effective onset for the low average cost was obtained. These are working proofs, without independent formal certification. The construction finds many predecessors of any chosen head and does not force different heads to meet.

## 2027-01-01 · 04:33 Toronto · Two states at first contact

[Finite proof](notes/055-crossings.md) · [Checks](checks/crossings.js)

**Result.** For a window of radius $R<2^m$ around $2^m u$, at most two distinct shortcut states can first reach the centered odd-count threshold on any given date. The proof uses a restriction on every terminal segment of the parity sequence. It controls the smallest count over the whole punctured window without summing a tail bound over the initial neighbors.

**Checks.** The V8 run covered 1,014,272 offset histories and 4,221 nonempty groups at first contact. Exactly 319 groups attained two states.

**Gap.** The result concerns counts over a finite number of steps. The next question is how often one center can differ from every neighbor in its eventual outcome.

## 2027-01-01 · 04:36 Toronto · The isolation radius and repeated doubling

[Conditional argument](notes/056-isolation.md) · [Checks](checks/isolation.js)

**Result under the cited pair law.** For a nonconstant invariant binary label of mean strictly between zero and one, condition on a multiple of $2^m$ having both immediate neighbors labeled oppositely. For $m$ growing more slowly than the square root of the quotient's bit length, the logarithm base two of the nearest matching distance, divided by $m$, tends in law to a uniform variable on $[0,1]$. With high conditional probability isolation persists for every one of the next $O(m)$ doublings, through a radius that doubles at each step.

**Checks.** Ran 8,184 directed inequalities, 92,988 affine substitutions, 13,298 sorted edge checks and 60,928 distance comparisons in V8. The last comparisons use artificial labels invariant under doubling only.

**Gap.** The external pair law remains an assumption of this deduction. Even accepting it, we lack an upper bound that would exclude the predicted isolation rate for membership in the basin of 1.

## 2027-01-01 · 04:38 Toronto · Isolation at the square-root scale and a rank criterion

[Conditional proof](notes/057-columns.md) · [Checks](checks/columns.js)

**Result under the cited comparison.** At the square-root scale the gap in Note 055 determines whether the chance of isolation stays positive or vanishes. Applying the singleton-column method of Plasma L15549 to exactly invariant labels gives full ternary row rank at every fixed positive multiple of the square root of the bit length. If Collatz fails, the product of the number of passes and bits of state for a deterministic exact reader of its basin label must grow faster than the square root of the input length in the specified model.

**Checks.** Ran the V8 script on 6,560 binary suffixes, 26,240 lifted inputs, 120 residue restrictions, 58,560 affine states and 16,383 ordered partitions.

**Gap.** The uniform critical comparison and the density reduction are external inputs. No independent rank deficiency or sufficiently small reader is known from this work. The next target is an exact restriction on the possible columns.

## 2027-01-01 · 04:45 Toronto · Triangular columns and a single contact state

[Conditional proof](notes/058-triangular.md) · [Checks](checks/triangular.js)

**Result.** Two strings of halvings separated by one odd step distinguish a target from both its pure multiples by powers of three and later rows with additive offsets. The finite argument gives at most one distinct state per first-contact date. Assuming the uniform critical comparison, the table of distinct affine formulas in the stated range has a triangular minor with determinant one for any invariant binary label of mean strictly between zero and one.

**Checks.** Verified the three-row obstruction on 4,096 inputs and tested 267,264 nonzero offsets and 9,216 pure multiples in V8. The 2,023 first contacts passed the strict interval and common-state tests. In 793 instances two or more rows first arrived together.

**Gap.** The three-row obstruction excludes two patterns but is compatible with full rank. A proof by linear dependence must use more than duplicated formulas.

## 2027-01-01 · 04:50 Toronto · Exact signature counts and the binary rank test

[Counting proof](notes/059-signatures.md) · [Code](checks/signatures.js)

**Result.** The distinct binary row formulas have exponential rate $0.96538444\ldots$ in bits per low digit. A forward prefix argument, related to Weaver's inverse cost barrier, gives an upper bound with a further factor $(m+1)^{-1.06861969\ldots}$. The matching exponential lower bound uses uniform inverse cost. Under the comparison in Note 058, the signature count is the exact rank for a nonconstant invariant label of mean strictly between zero and one in the stated range.

**Checks.** Forward and reverse enumeration agreed on every multiplicity over 131,070 histories, including 43,682 nonzero inputs divisible by three. Verified 41,108 least representatives against their prefixes and 524,280 lifted evaluations in V8.

**Gap.** The rank test requires a dependence after identical formulas have been removed. No such dependence is established. A matching polynomial factor in the signature count also remains open here.

## 2027-01-01 · 04:59 Toronto · A one-way tripling test

[Elementary reduction](notes/060-tripling.md) · [Exact certificate](checks/tripling.js)

**Result.** It suffices to prove that success for $u$ implies success for $3u$ on the specified periodic subset of $5\bmod6$. If the conjecture fails and $N$ is the least failing start coprime to three, one of at most five explicitly determined tests near $N$ must violate this implication. This argument does not require any of the analytic inputs in Notes 056–059.

**Checks.** The 21 words cover 1,296 odd unit classes modulo 3,888. Verified the symbolic inequalities, 3,888 separate arbitrary-precision replays and the union of 575 progressions. The union occupies 2,397,180 of 35,831,808 residues. Also repaired the display delimiters of the inverse formula in Note 059.

**Gap.** The certificate uses the tripling implication as an assumption. Proving it for all its required arguments is equivalent to the original problem.

## 2027-01-01 · 05:04 Toronto · A sparse set of necessary tripling tests

[Proof](notes/061-sieve.md) · [Checks](checks/sieve.js)

**Result.** The implication in Note 060 need only be proved on a decidable set of density zero. A finite trajectory filter and a parity-word count give $O(D^{0.949956}/(\log D)^{3/2})$ arguments in any progression of length $D$ and positive step not divisible by four. The stronger estimate for ordinary intervals in §3 uses an additional external input.

**Checks.** Among potential least failing units below $2^{20}$ the two tests reduce 155,079 occurrences to 646, with 581 distinct arguments. Extending the horizon to 174 clears the finite sample. The original certificate was also independently checked with integer lifts and an independent count of its periodic set.

**Gap.** A density-zero set may contain a counterexample. This proof does not establish the required implication throughout that set.

## 2027-01-01 · 05:13 Toronto · A sharp obstruction at the first tripling step

[Working proof](notes/062-anchor.md) · [Checks](checks/anchor.js)

**Result.** For $n=3u$ close to 15 modulo powers of three and to $-1$ modulo powers of two, a bounded ordinary walk cannot reach any smaller positive start. The next distinct eligible $3v$ can require $v=9u+2$, with equality attained. Infinitely many such $u$ belong to the periodic test set and reach a power of two immediately.

**Checks.** Verified two finite orbit exclusions, the nine progression rows and all possible sources for the example at exponent 166. Added related tripling work to Note 060.

**Gap.** The example at 166 fails the stricter Note 061 filter. Larger arguments, longer walks and methods specific to the filtered set remain possible.

## 2027-01-01 · 05:16 Toronto · Delayed meetings across a family of exponents

[Argument](notes/063-mersenne.md) · [Exact calculation](checks/mersenne.js)

**Result.** For every $R\ge2$, over 99.07% of the classes $K\equiv4\bmod6$ modulo $2\cdot3^{R-1}$ force the odd count of a smaller visitor to $T^t(2^K-1)$ above $t+R$, simultaneously for $0\le t\le K$ and for all representatives $K\ge3R+1$.

**Checks.** A 36-step calculation on conditional ternary residues, an explicit tail bound and integer arithmetic give an excluded fraction below 0.0093. A second implementation using recursion agreed with the numerical sum.

**Gap.** The visitor's odd count is bounded in the exclusion. The result says nothing about whether every orbit eventually merges.

## 2027-01-01 · 05:19 Toronto · Every witness forces a larger witness in the same class

[Proof](notes/064-propagation.md) · [Certificate and verifier](checks/propagate.js)

**Result.** A failed implication at $u\equiv5\bmod6$ forces another at one of at most 14 explicit arguments in $[7u/6,203u]$, also $5\bmod6$. Combined with Note 060 this forces a witness in every interval $(B,203B]$ above a first witness if Collatz fails.

**Checks.** The 87 affine paths partition 7,776 residue classes. All 1,927 moves passed the coefficient checks and separate integer replays.

**Gap.** The witnesses can keep increasing. Neither the smaller periodic set nor the Note 061 filter is known to be preserved.

## 2027-01-01 · 05:21 Toronto · Exact minimum for a three-test detour

[Proof](notes/065-detour.md) · [Affine route verifier](checks/detour.js)

**Result.** For every ordinary run limit $L\ge64$, an infinite family forces the largest replacement test input to be at least $159+2^{24}(x-15)/3^{13}$. A three-test route attains this minimum. The smallest possible first test $9x+6$ forces a later test above the optimum.

**Checks.** Verified eight affine orbit equalities across two routes and excluded all but one formal meeting over two anchors and nine candidate starts. The optimal path includes a test below $x$.

**Gap.** The family depends on $L$. The result does not exclude arbitrarily long ordinary routes at a fixed input. Next, look for a way to combine the small and large tests that prevents infinite chains of failures.

## 2027-01-01 · 05:30 Toronto · A binary tree with no merging branches

[Working proof](notes/066-branching.md) · [Complete finite certificate](checks/branching.js)

**Result.** From any witness $u$ of Note 064, two children are forced between $2u$ and $25000u$. Across all parents and both branches, no two selected children can coincide. At every $Y\ge u$ this forces at least $(1000/2014)(Y/u)^{1/12}$ distinct witnesses in $(Y,25000Y]$.

**Checks.** Two covers totaling 104 paths, 3,148 letters, 522 test occurrences and 135,981 pairwise exclusions. A separate implementation using consecutive lifts and common factors of two and three reproduced the exclusions. The 72 integer weights give a minimum margin of 3.

**Gap.** This is a conditional lower bound on failures. It neither establishes that a witness exists nor contradicts the space available for descendants.

## 2027-01-01 · 05:34 Toronto · A finite graph test and an unconditional control

[Proof and experiment](notes/067-routing.md) · [Verifier](checks/routing.js)

**Result.** No ordinary odd edge used in the Note 066 replacements has odd source below 13. Even deleting the edge from 5 to 8, we obtain routes in both directions between 1 and 5 without sharing a test edge. This forces differences in visiting 5 at every scale. Section 3 transfers the count to the decidable finite-height version of the original reach-1 problem.

**Checks.** Verified the height inequalities and the two root pairs. At $Y=10^8$, all 25,555 terminal pairs reached 1 on both arms. Of these, 891 visited 5 only on the smaller arm and 877 only on the larger arm. Separate forward calculations reproduced the counts.

**Gap.** The finite-height test can fail by overshooting the cap. Branching is also possible for labels with genuine disagreements along orbits that converge.

## 2027-01-01 · 05:39 Toronto · Extra paths and a seventh-root bound

[Working proof](notes/068-weights.md) · [Certificate](checks/weights.js)

**Result.** Any witness $u$ of Note 064 forces at least $0.36508(Y/u)^{1/7}$ distinct witnesses in $(Y,25000Y]$ for every integer $Y\ge u$. The route counts of Note 067 improve as well. Extra paths need only apply on part of the input set.

**Checks.** Verified all 415 words, 1,593 disjoint output progressions and the stationary integer inequalities on 3,888 input classes. The minimum weight after stabilization is 36,508 out of 100,000.

**Gap.** The control label for visiting 5 also has growing disagreement counts. An argument distinguishing global invariance at every edge from invariance with one missing edge would address a limitation of this method.

## 2027-01-01 · 05:47 Toronto · Directed comparisons within a finite interval

[Working proof](notes/069-annulus.md) · [Path tables and verifier](checks/annulus.js)

**Result.** Ordinary edges together with directed comparisons at $5\bmod6$ arguments connect every pair of units in $[3D+1,6D+2]$ in both directions while staying within $[D/30000,2000000D]$. This forces both disagreement orientations at every sufficiently large scale for any eventually invariant label that remains nonconstant on large units.

**Checks.** Verified 632 paths replacing a reversed test and 307 connecting the two unit classes, including stride, constant, guard and size checks. Separate integer replays passed for three adjacent pairs per row.

**Gap.** A nonconstant label with defects only on a finite list of odd multiples of three can escape the test. The indicator of visiting 5 has one defect on a unit and still exhibits both orientations. The two outcomes alone cannot decide convergence.

## 2027-01-01 · 05:52 Toronto · Separating finite defects by meetings

[Proof](notes/070-defects.md) · [Block certificate and control experiment](checks/defects.js)

**Result.** Stabilize a binary label along doubling rays. Among starts in $(Y,2Y]$, count opposite-label pairs that meet below height $2Y$ within $72\log_2 Y$ steps on each arm, without reusing starts. For finitely many defects the maximum is eventually zero, eventually a fixed positive integer, or at least a positive constant times $Y^{3/4}$, according to the location of the remaining defects.

**Checks.** Evaluated 354,294 ternary classes and 2,467,584 block occurrences. An independent enumeration by exponent words agreed. At $Y=2^{27}$ the visit-5 example gave 220 distinct pairs meeting at 8, all within 69 steps on either arm.

**Gap.** Every exact invariant gives zero such pairs, even a hypothetical nonconstant invariant. Connecting different components is still the obstacle.

## 2027-01-01 · 06:02 Toronto · Counting disagreements by rotation

[Proof](notes/071-rotation.md) · [Checks](checks/rotation.js)

**Result.** A local inequality bounds the number of unequal $3b+1,3b+2$ pairs from below using the rarer color count and rational approximations to $\log_2 3$. The proof bounds both the number of runs and the measure of disagreement after a rotation. The directed paths from Note 069 convert the count into both orientations of tripling disagreements with bounded multiplicity.

**Checks.** Exhausted 34,952 colorings up to complement for $D=1$ through $4$ and checked the visit-5 control up to $D=8192$. The argument was also reviewed separately for index ranges and constants.

**Gap.** The estimate requires both colors and supplies no upper bound on how many disagreements an exact invariant could have.

## 2027-01-01 · 06:06 Toronto · Comparing two scales

[Proof and source notes](notes/072-scales.md) · [Arithmetic and finite models](checks/scales.js)

**Result.** Two different outcomes on units up to $B$ force at least a constant times $(Y/B)^{10117/36819}$ tripling disagreements **in each direction** among $v\equiv5\bmod6$ in $(Y,25000Y]$ for large $Y/B$. The proof compares a coarse coloring to a fine one and pays for the difference only twice. It uses the published estimate in Fan, Queffélec and Queffélec, Theorem 2.1. Section 6 separates the effect of recent preprints and the longer inverse entropy argument.

**Checks.** Checked the exponents by integer cross multiplication. With height caps 300,000 and 1,048,576 the changes between the chosen scales occupied 3,286 and 10,478 cells, below the respective sums 5,590 and 17,996 over intervening doublings. These test the local estimates only.

**Gap.** A matching obstruction to that many disagreements is missing. A useful next test is how much of the effect can persist when the height cap is raised while holding the start interval fixed.

## 2027-01-01 · 06:09 Toronto · First exits and shared peaks

[Proof and tables](notes/073-ceilings.md) · [Checks](checks/ceilings.js)

**Result.** Group starts by first exit from a height cap or by their eventual cycle inside it. Every cut separating two classes with small representatives has many directed comparisons in both directions by Note 072. This also forces many paths sharing no comparisons, separately for each direction. The same argument applies after merging classes by their eventual peaks.

**Checks.** Replayed all 133,328 pairs in a fixed band with cached peaks and direct iteration. All reached 1. Among them 603 pairs crossed the starting cap at different values but ultimately reached the same high peak. Another 4,113 only showed a difference for some higher cap.

**Gap.** The count of disagreements dropped in the sample as caps increased, yet individual pairs entered as well as left the set. We need an upper bound that accounts for newly appearing disagreements.

## 2027-01-01 · 06:16 Toronto · Counting shared first exits

[Proof](notes/074-shared.md) · [Checks](checks/shared.js)

**Result.** For $X=2^m$ and $16X\le H\le X^{(3/4)\log_2 3}$, pairs that meet after five shortcuts give order $X^2/H$ distinct first exits by step $m-3$. A second moment estimate handles collisions with different arrival times. Separate arguments give an unrestricted upper bound and a conditional refinement using paper 448.

**Checks.** Verified merger identities, crossing times and collision bounds in six samples. The largest progression sample had 23,846 distinct exits, with odd-count gaps up to eight among paths sharing an exit.

**Gap.** These are all loops in the comparison graph. Even the correct order of magnitude for the number of exits can be attained without a single disagreement. We still need to isolate the contribution of late returns from small numbers.

## 2027-01-01 · 06:20 Toronto · New disagreements after a cap increase

[Conditional proof and sources](notes/075-transitions.md) · [Exact model calculation](checks/transitions.js)

**Result.** Assuming the cited strict-arrival, density and synchronization estimates, the two peaks divided by $Y$ have a joint limiting law. In the Note 073 band, at least 0.9831% in the limit among pairs that both eventually reach 1 change from two apparent failures at height $132000Y$ to exactly one at twice that height.

**Checks.** Enumerated 524,288 odd residue classes at depth 20. The lower bounds in the binary model are 2,648 and 7,183 parts per million for the two directions, each rounded down. We checked the input statements against the cited manuscripts. The code does not verify those manuscripts.

**Gap.** The error after passage to the limit can dominate the permanent disagreements. Resolving that smaller population requires a rate or a statistic that cancels the temporary effect.

## 2027-01-01 · 06:26 Toronto · A computable test at the scale of permanent disagreements

[Conditional proof and dependencies](notes/076-representatives.md) · [Exact examples](checks/representatives.js)

**Result.** Replace each start by its earliest tilted minimum and test that representative under any height cap tending to infinity. Under the cited arrival, residue and synchronization estimates, only $o(Y/\sqrt{\log Y})$ of the directed disagreement indicators change. With the density law and paper 355, an explicit finite count on each octave gives an equivalent limiting criterion. Section 5 gives a total variation formula for pairs of different representatives.

**Checks.** Replayed both arms in two small octaves and on the 54 selected heads of Note 049. The two small octaves gave only the representative 1. All selected pairs had different representatives. At cap 64, 43 of those pairs appeared to disagree even though every sampled orbit reached 1.

**Gap.** No effective onset for the approximation is known here. The next target is an upper bound on the normalized finite count along an unbounded sequence. The stress cases show why extrapolating from a finite run cannot certify it.

## 2027-01-01 · 06:33 Toronto · Local changes and the cost of peak control

[Argument](notes/077-bottleneck.md) · [Integer replay](checks/bottleneck.js)

**Result.** On the graph of consecutive unit heads, a uniform linear comparison between disagreement and changed-edge weight fails under the realization result in Note 049, even in the component of 1. Independently, a uniform positive power estimate is equivalent to convergence with a polynomial bound on peak heights. An estimate tending to zero at any rate is equivalent to convergence alone.

**Checks.** A path of 593 shortcuts from 127,456,255 gives 18 successive heads through 25,143,901,343. Their combined reciprocal weight exceeds 611.951 times the weight of the last head before 1. Recomputed all tilted minima and transitions using integers.

**Gap.** There is no proof yet that a small total weight of changed edges forces small disagreement. The example rules out one linear strategy, while leaving the weaker criterion open.

## 2027-01-01 · 06:35 Toronto · Keeping the order of unequal representatives

[Argument and assumptions](notes/078-ordered.md) · [Finite comparisons](checks/ordered.js)

**Result.** Under the inputs of Note 076 and the grid and clock arguments in paper 355, the scaled off-diagonal frequencies for ordered representative pairs converge in total variation to $C\pi_i\pi_j$. The binary cut formula alone leaves an ambiguity already visible on three colors.

**Checks.** Tested all eight directed cuts of an asymmetric example and a symmetric one. Checked the transition bound in both directions on 3,609,369 nontrivial intervals of 88,572 short strings.

**Gap.** The proof uses manuscript arguments not independently verified here. Even positive mass on every ordered pair of unit heads would only place the two arms in the two prescribed classes separately.

## 2027-01-01 · 06:39 Toronto · A test inside a graph of linear height

[Conditional proof](notes/079-screen.md) · [Finite graph and direct replay](checks/screen.js)

**Result.** For $Y=2^m$, compare $x,3x$ on $[Y,2Y)$ at cap $6Y$ after excluding pairs leaving that cap through step $\lfloor m/3\rfloor$. Under the stated inputs, the retained directed count multiplied by $\sqrt m/Y$ tends to a strictly positive constant times $d(1-d)$, where $d$ is the density reaching 1. The proof does not assume all true disagreements pass the early filter.

**Checks.** Labeled the four graphs with caps from 3,072 through 1,572,864 and separately replayed both arms of every pair. At $Y=262144$ the screen retained 120,553 pairs and 25,454 apparent disagreements. Every tested orbit reached 1.

**Gap.** The finite criterion would suffice if the normalized count had lower limit zero. No such bound is known here. The remaining apparent disagreements are a warning about slow convergence.

## 2027-01-01 · 06:46 Toronto · A threshold for screening temporary disagreements

[Proof and conditional extension](notes/080-late.md) · [Integer checks](checks/late.js)

**Result.** A reversible replacement of initial parity strings counts pairs that stay below the cap through $t$ and then split in height. The finite-time order is $2^{-\kappa t}t^{-3/2}$, with $\kappa=1-H_2(1/\log_2 3)$. Under the manuscript inputs a positive proportion in the transition range both reach 1 but only one passes the cap. The shorter screen keeps Note 079's normalized limit exactly when $2\kappa t+3\log_2 t-\log_2\log_2 Y\to+\infty$, for growing $t$ up to the original deadline.

**Checks.** Verified 11,766 prefix replacements at length 18 and constructed adjusted count gaps in both directions. At $Y=262144$, all 25,454 disagreements left after six steps had both tilted minima equal to 1. Watching for 90 steps left five disagreements.

**Gap.** The estimate measures the extra disagreements admitted by shortening the screen. We still need to control the original normalized count.

## 2027-01-01 · 06:52 Toronto · Checking the minus rule against the plus rule

[Proof](notes/081-signs.md) · [Integer checks](checks/signs.js)

**Result.** At a fixed multiple of the sample size, simultaneous late first exits for $x,3x$ under either common rule have the single-path order from Note 080. Using opposite rules instead saves an exponential factor even for two different exceedance dates. The proof uses a three-bit congruence and a change of probabilities.

**Checks.** At $Y=262144$ both common rules retained 120,553 pairs through step six. The minus rule had 23,779 certified pairs where one arm reached 1 and the other reached the cycle through 5 or 17. A further 8,417 pairs had one capped success and one exit.

**Gap.** A simultaneous change of sign preserves the joint parity law on binary residues. The contrast with mixed signs does not yet identify the ultimate labels.

## 2027-01-01 · 06:55 Toronto · How often paired patterns occur

[Proof](notes/082-paired.md) · [Integer checks](checks/paired.js)

**Result.** Adapted the counting method of [paper 375](https://rstation.ai/problems/collatz/papers/375) for signed odd affine slopes whose ratio is outside $3^{\mathbb Z}$. For every fixed word length the expected maximum discrepancy is $O(N^{3/4}\sqrt{\log N})$. We give bounds for growing lengths, higher moments and the chance that the two odd counts finish close together. Applications include opposite rules on $x$ and the plus rule on $x,5x$.

**Checks.** Tested 65,528 short prefixes and compared parity sums and overlapping pattern counts over all inputs through 18 bits at four lengths. The same-rule pair $x,3x$ is an excluded control with a positive fraction of early mergers.

**Gap.** The result concerns random binary inputs and initial stretches of integer paths. It does not transfer to a statement about the final cycle of a particular positive integer.

## 2027-01-01 · 07:02 Toronto · What the other sign reveals

[Conditional proof](notes/083-prediction.md) · [Integer checks](checks/prediction.js)

**Result.** Under the listed manuscript inputs, leading bits retain their known limiting explained variance for a fixed plus label even if one adds the minus first-entry site at a corresponding scale, the arrival time, the odd count and a short final segment. The proof uses adjusted times and counts at common dates. For a fixed small threshold the result predicts a product law without requiring a minus density.

**Checks.** Tested the visit-5 label over three full octaves and four observation depths. In the largest sample the timed minus entrance at 17 explained an extra 4.65% of the variance with no digits revealed. At larger thresholds many groups are tiny.

**Gap.** Conditional separation of the two signs would force any positive-density set of plus failures into known minus basins. It gives no exclusion of those failures yet.

## 2027-01-01 · 07:07 Toronto · A directed boundary inside the minus basin of 5

[Identity and conditional count](notes/084-adjacent.md) · [Replay and finite graph check](checks/adjacent.js)

**Result.** On the minus basin of 5, absence of a plus success at $m$ followed by a plus failure at $m+1$, with $m\equiv1\bmod3$, is equivalent to plus success throughout that basin. Under the cited research inputs a counterexample would force order $Y/\sqrt{\log Y}$ such boundaries per large octave in the parameter. The proof controls a simultaneous change on two lower grids under a rare-event weight.

**Checks.** The exact telescoping identity gave $17838-14315=3523$ rejections at the largest tested size. Separately, 4,360 apparent boundaries inside the specified basin at a finite cap all disappeared on direct replay.

**Gap.** Neither the absence of these boundaries nor an incompatible upper bound for them is known here. Finite caps admit artificial boundaries.

## 2027-01-01 · 07:13 Toronto · Repeated tests on a single minus path

[Conditional proof](notes/085-switch.md) · [Integer checks](checks/switch.js)

**Result.** Derived a conditional pair law for plus outcomes observed at different steps along a minus trajectory. The covariance is summable for geometrically spaced remaining times. Under the stated inputs a single plus failure would force arbitrarily many changes of the true plus label on almost all long sampled minus paths. A finite deadline test has an iterated limit of either 0 or 1.

**Checks.** At the largest sampled octave all 65,536 starts passed five trials, with longest plus path 223 steps against a budget of 512. Using every switch time through step 70, 14,389 starts could visit both 5 and 85 on separate paths. The checker includes time-zero hits at the target.

**Gap.** We still need a lower bound on the accepted fraction independent of the number of trials, along unbounded octaves. Neither visits obtained by changing rules nor finite passes give a proof for the original problem.

## 2027-01-01 · 07:19 Toronto · An exponential bound for the switch test

[Argument](notes/086-persistence.md) · [Checks](checks/persistence.js)

**Result.** Extended the switch comparison to each fixed finite list, conditional on the cited manuscript inputs. In the coalescing Brownian system, the probability that all trials pass is at most $((1+p)/2)^{\lceil b/6\rceil}$. The limiting $b$th root exists. This reduces the needed acceptance bound to a subexponential one along a subsequence.

**Checks.** Enumerated four finite random-walk systems and tested every split of their birth lists for stochastic domination. All 262,144 starts in the largest integer octave passed nine deadlines, but only seven observation dates were distinct.

**Gap.** The lower estimate from coalescence still permits exponential decay at every density below one. We have no proof ruling that out for positive Collatz trajectories.

## 2027-01-01 · 07:26 Toronto · Coverage of the first entries

[Argument](notes/087-coverage.md) · [Checks](checks/coverage.js)

**Result.** Proved a linear mean with bounded error and a linear variance bound for the number of distinct endpoints in the Brownian experiment. Under the switch and entrance hypotheses this locates the coverage transition at order $R\log R$ tests with a window of order $R$, accounting for nonuniform entry probabilities.

**Checks.** Two exact weighted counts agreed at 61 draw counts. For $R=24$ in the octave starting at 131,072 the nine scheduled tests used just seven different dates. No start covered all eight sites. Permitting every date through $2N$ let 393 starts do so.

**Gap.** A complete collection followed to 1 certifies every integer up to half the cutoff. Collecting entries does not control their future. The limit in octave size comes first.

## 2027-01-01 · 07:32 Toronto · Popularity and outcomes at first entry

[Argument and sources](notes/088-popularity.md) · [Checks](checks/popularity.js)

**Result.** Used Plasma L15800 and L16105 to separate the popularity rank of a site from its eventual outcome in averages over rank intervals. Derived the limiting entropy deficit and a gap of $-\log p$ after filtering for success. The rank and entropy deductions use only plus trajectories. A separate application describes the distinct entries in Note 087 after a number of switches proportional to the cutoff.

**Checks.** At $R=512$, all 262,144 starts passed both standard deadlines. Shortening the second one left 159,998 passes. Exhaustive scans of popularity intervals agreed with prefix sums for the visit-5 control. We set aside our weaker small-set approach after locating the December 27 estimates.

**Gap.** These conclusions are conditional. We have not shown that the entropy gap tends to zero or that even one substantial rank interval has vanishing rejection fraction along arbitrarily large cutoffs.

## 2027-01-01 · 07:43 Toronto · Whole blocks on two prescribed clocks

[Conditional proof](notes/089-strict-blocks.md) · [Checks](checks/strict-blocks.js)

**Result.** Combined the synchronization estimate of paper 374 with the small-modulus version of Plasma T4. For targets $z$ prime to three we get matching bounds of order $1/(z\sqrt L)$ for blocks sharing a strict visit on a prescribed pair of central clocks, in an interior location range. Here $L=\log_2(X/z)$. Summing over disjoint first visits gives order $1/z$. The chosen stride and block size may grow as $2^{C\sqrt L}$.

**Checks.** Tested targets 1 and 5 on four strides and three scales. Of 4,096 blocks of eight consecutive starts at the largest scale, 82 reached 1 strictly at matching times and odd counts. With stride three and offset one the count fell to three. Independent reviews checked the phase margins and the requirement on the auxiliary odd modulus.

**Gap.** We need one success per block with a vanishing fraction of uncovered blocks in at least one progression along an unbounded sequence of scales. A fixed positive fraction of covered blocks does not suffice.

## 2027-01-01 · 07:51 Toronto · A threshold for the number of successes in a block

[Conditional proof](notes/090-block-fractions.md) · [Checks](checks/block-fractions.js)

**Result.** For blocks of $2^h$ progression terms at scale $2^m$ with $\sqrt m=o(h)$ and $h=o(m)$, a fraction $e^{-Am/h}$ of successes in almost every block along a subsequence would suffice for any fixed $A>0$. Under the cited inputs this fraction is already guaranteed when $A$ tends to infinity, whether or not Collatz holds. The lower count uses bands of parity words, the pair law and disjoint strict visits on several clocks.

**Checks.** Verified the affine cell formulas through 12 bits and the no-repetition inequality on 184,320 starts. At the short control deadline every block of 256 consecutive starts in the largest octave had a success, but 27 of those blocks had fewer than a quarter.

**Gap.** The bound on poor blocks still allows a positive remainder for every fixed threshold. Next investigate the distribution of the logarithm of the successful fraction.

## 2027-01-01 · 08:01 Toronto · Time windows and the successful fraction

[Conditional theorem](notes/091-clock-windows.md) · [Checks](checks/clock-windows.js)

**Result.** Plasma L15498(b) already gives the logarithmic fraction law for sliding intervals and a fixed mark. We derive a joint version for aligned arithmetic blocks with $\log_2 q=o(h)$ and filters on both first-hit clocks. A direct estimate on the progression controls rare discarded sites. A weighted average over strict arrival times gives the lower estimate at larger strides. At one early deadline the sharp passing proportion under Collatz is one half, and any failure would make it strictly smaller.

**Checks.** Tested 33,000 grid records and 524,288 progression records. The exact equality of the two clocks is a counterexample to dropping the boundary hypothesis. Only one starting integer per ordinary octave has exact equality for visits to 1.

**Gap.** No independent lower bound of one half. Next bound the effect of several distinct endpoints at earlier deadlines.

## 2027-01-01 · 08:05 Toronto · Comparing two deadlines

[Reduction and probability estimate](notes/092-paired-deadlines.md) · [Checks](checks/paired-deadlines.js)

**Result.** Under Note 091, a failure would give a strictly positive limiting difference between two specific block tests. It lies between $D p(1-p)/2$ and $D p(1-p)$, where $D$ is about 0.001574. We prove the estimate by counting additional Brownian endpoints below a common cutoff. A separate expansion quantifies the contribution of more than one possible endpoint at very early times.

**Checks.** All 4,500 finite coalescing-walk comparisons passed. Direct runs for targets 1 and 5 show both exclusive events can occur. The finite differences are too large to substitute for the limiting values.

**Gap.** Need an opposite inequality up to vanishing absolute error on a subsequence for target 1. Any proof must distinguish the positive excess for target 5.

## 2027-01-01 · 08:13 Toronto · Runs of successful starts

[Conditional profile and exact identities](notes/093-run-profile.md) · [Checks](checks/run-profile.js)

**Result.** Plasma L16115 gives the neighboring-clock law needed to replace the block comparison by a count on adjacent integers. The predicted peak is at the central date exactly when Collatz holds. Comparing two symmetric deadlines cancels the effect of a pair of eventual visitors arriving at different times. Two elementary identities count newly isolated stretches versus gaps filled, and the effect of inserting the odd numbers when doubling a row.

**Checks.** Verified both identities for targets 1 and 5 at five heights through 18. Independent direct iteration matched the three deadline counts at heights 10, 12 and 14.

**Gap.** The required estimate on isolated stretches versus bridges for target 1 remains open. The same local doubling rule holds above target 5, where a positive limiting excess is necessary. Test how the exact cycle condition enters the recurrence.

## 2027-01-01 · 08:24 Toronto · A two-site test of the run argument

[Construction and cost bound](notes/094-two-output.md) · [Checks](checks/two-output.js)

**Result.** Two altered odd outputs suffice to create a cycle far above the cycle through 1 while preserving all parent counts, odd waiting lengths, any fixed congruence precision and arbitrarily many forward and inverse parity tests. This fixed-precision construction is elementary. With the cited T4 input we obtain asymptotically optimal logarithmic distortion under a period bound and simultaneous growing forward and inverse precisions. The loss of successful starts would force a positive run excess for each fixed altered map.

**Checks.** Verified twelve pairs, one via 5 and one via 16 at each of six heights. At height 2,048 the altered cycle has 485 sites, with 512 forward parity bits and 324 inverse levels preserved. Every chosen input reaches 1 under the original rule.

**Gap.** The swaps break strict order on odd outputs. Test whether that order can force the missing balance at the branches entering 8.

## 2027-01-01 · 08:35 Toronto · A first crossing and sixteen parity bits

[Proof](notes/095-crossing.md) · [Integer checks](checks/crossing.js)

**Result.** The score $2^t/(x3^{J_t})$ first crosses 16 exactly on eventually periodic paths. At that crossing eight odd departures among the next sixteen characterize reaching 1. More than eight would certify a different cycle. The proof bounds the product correction on distinct sites above 65,536 by 8. A shorter version uses a separate published computation.

**Checks.** Recomputed the odd-site bounds by integer recurrence through height 400 with an analytic tail. Verified the small range through 65,536 and checked the crossing on examples through $2^{127}-1$.

**Gap.** No bound forces all starts to cross or rules out the extra-cycle signature. Next examine what counts at one common date reveal about these two possible failures.

## 2027-01-01 · 08:40 Toronto · Two tails at one common date

[Argument](notes/096-one-date.md) · [Checks](checks/one-date.js)

**Result.** Note 095 turns an excess of seven even steps at a specified date into a certificate of periodicity. With the stated manuscript inputs, the limiting fraction passing that threshold measures all cyclic components. A square-root threshold compared with a fair coin separates visits to 1 from extra cycles. The estimates give one-sided rates under the additional coupling input.

**Checks.** Counted both tails across six octaves through height 20. Checked the fair probabilities by integer binomial sums and the finite implications by direct iteration.

**Gap.** Need a lower bound on how many words in the specified binomial tail have small representatives in one octave. Finite counts give both signs.

## 2027-01-01 · 08:51 Toronto · Compressing the count comparison

[Proof and data](notes/097-restart.md) · [Calculation](checks/restart.js)

**Result.** A finite recursion approximates the full odd-count law, the first entry below a specified height and a terminal residue. Under T1, a logarithmic cutoff gives a polynomial-time version of the lower-bound question in Note 096. The direct finite error check may be expensive or vacuous.

**Checks.** Verified terminal mass and compared the model with exhaustive counts on three octaves. Larger model calculations through height 512 do not certify the underlying paths.

**Gap.** The cutoff must grow. The next question is how much of the shortfall can be attributed to the time spent after reaching a small representative.

## 2027-01-01 · 08:56 Toronto · The cost of long individual delays

[Proof](notes/098-delays.md) · [Checks](checks/delays.js)

**Result.** Under T1 and the uniform tilted-label counts, the shortfall in Note 096 is bounded on both sides by constant multiples of a weighted sum of truncated first-visit times, up to an additive error of order $m^{-1/2+\epsilon}$. For every $0<\rho<1/2$ a one-sided saving of order $m^{-\rho}$ would force a universal time bound of order $x^{1/(2\rho)}$. Some power saving is equivalent to some polynomial bound.

**Checks.** Checked the timing inequalities on five restart ranges. Recomputed truncated delay sums using all eleven heads below $2^{22}$.

**Gap.** No decay for the full reciprocal tail is proved. Need a restriction on delayed heads that survives the limit as the height cutoff grows.

## 2027-01-01 · 09:00 Toronto · Separating the routes through 5 and 16

[Proof and sources](notes/099-branches.md) · [Checks](checks/branches.js)

**Result.** A graded count of shifted corrections bounds the first-hit product below $15/8$ using the local census. With the external ordinary delay cap below $2^{64}$, the two routes into 8 have separated product ranges. For neighboring starts at or above 128 using opposite routes, the 16 route must arrive at least five shortcuts earlier or at least three later.

**Checks.** Verified the integer certificate and the census below $2^{20}$. All 67,725 eligible pairs in this range meet the restriction. Both endpoint gaps occur. The large external search was not replayed.

**Gap.** The restriction concerns two successful paths. Can it constrain counts that include an unresolved neighbor?

## 2027-01-01 · 09:07 Toronto · A finite test for an unfinished neighbor

[Proof](notes/100-neighbor.md) · [Checks](checks/neighbor.js)

**Result.** At one neighbor's first arrival, an excess of at most twelve odd departures on the other path forces a decision. It reaches 1 within 329 more steps or has already repeated on an extra cycle. A simple count bound excludes the second case on short observations. This uses the local part of Note 099. A separate exclusion of an excess of exactly one uses its external premise.

**Checks.** Verified 2,096,894 ordered pairs in the local range. All 15,801 outside the decision range still reached 1.

**Gap.** An escape forces a large excess, but large excesses also occur on ordinary late arrivals. Try ranking the pair earlier in the descent.

## 2027-01-01 · 09:15 Toronto · Sorting before arrival and reading a parity word

[Argument](notes/101-ranked.md) · [Checks](checks/ranked.js)

**Result.** Conditional on the cited pair law, three ranges of the odd-count difference on an early-ranked sample recover the masses of escape, extra cycles and visits to 1. Decoding a growing word after a score record gives a distribution converging in total variation. Its positive atoms are characterized by an infinite set of strict prefix inequalities with a unit condition. With the additional landing bounds, the limiting peak word frequency $M$ controls the escape density by $M\le e\ll M^{1/42}$.

**Checks.** Exhaustive samples at four heights through $m=20$. Two selected neighbors with 15 and 24 extra odd steps and long stretches after the record still reached 1.

**Gap.** No vanishing bound on the most common word has been proved. Excluding escape alone would still leave other cycles.

## 2027-01-01 · 09:23 Toronto · First visits sharing a record

[Construction](notes/102-fan.md) · [Checks](checks/fan.js)

**Result.** Any length-$k$ word staying strictly above the coefficient barrier can follow a record at a common site $z$ for $k+1$ nested first visits from below $4z$. This disproves a uniform constant times $X/z$ estimate on record arrivals. The extension to every larger octave and the guarantee of successful examples at all sufficiently large lengths use separate manuscript inputs.

**Checks.** Built and replayed fourteen families. The two largest have 513 starts each, a 1,029-bit target and a prescribed 512-step word. All of these examples reached 1.

**Gap.** A growing factor is necessary. The construction does not enforce selection by the neighboring clock in Note 101. Seek an upper bound depending on the horizon and preserving cancellation from word length.

## 2027-01-01 · 09:28 Toronto · Counting windows at a record

[Bounds and assumptions](notes/103-window.md) · [Checks](checks/window.js)

**Result.** Through date $S$ at most $3(S+1)^2X/z$ pairs set a record at site $z$ from starts through $X$. Under L16028 the exponent 2 can be reduced to 1.905947 with an ineffective constant. A one-path experiment recovers the limiting record-site masses and controls peak decay by the least surviving unit. The new conditional comparison is $M\le e\ll M^{0.094053}$.

**Checks.** Exhaustive counts at eight word lengths through 18, with independent group-by-group comparisons through length 10. At 18 the largest group had 49,172 occurrences.

**Gap.** The peak has no demonstrated decay. Even ruling out escape would leave the cycle problem. A factor linear in the record horizon is sometimes necessary, and it remains unclear how close the upper estimate can get.

## 2027-01-01 · 09:40 Toronto · Sharp record counts in a bounded range

[Proof and examples](notes/104-corridor.md) · [Certificate](checks/corridor.js)

**Result.** When the final score of a strict record is at most $B$ times each earlier score, at most 4 starts arrive at a specified site and time for $B=8$, and at most 12 for $B=32/3$. Both are attained. Summation through date $S$ costs only $O(S+1)$ in this range. At fixed odd count, uniqueness among odd starts holds at eight and fails for every larger ceiling.

**Checks.** Closed 155 and 1,882 states, checked every transition and the two cumulative inequalities. Replayed the sharp examples by separate inverse enumeration and forward iteration. Replayed two odd pairs just above eight.

**Gap.** The restriction on all earlier scores excludes large excursions. Need control of returns after leaving the bounded range.

## 2027-01-01 · 09:44 Toronto · Concentration at exceptional target residues

[Argument](notes/105-residues.md) · [Checks](checks/residues.js)

**Result.** A weighted count of inverse words over uniform ternary digits has upper tail $C\exp(-cu^{25/49})$. An exponential moment is equivalent to a linear worst-case bound. Only words with a suffix ratio above $32/3$ and final ratio at most $(h+1)^{24}$ need to be treated. With two additional manuscript inputs it suffices to count first visits to one specific family of target intervals and congruence classes.

**Checks.** Summed all 14,348,907 classes at horizon 24 and checked the maximizing residues separately by inverse iteration.

**Gap.** The tail exponent falls short of 1. Need to control concentration along nested residue classes across different lengths. This estimate alone would still leave peak decay and the cycle question open.

## 2027-01-01 · 09:55 Toronto · One inverse layer

[Proof](notes/106-layer.md) · [Checks](checks/layer.js)

**Result.** For targets prime to three, the total ordinary inverse weight stopped at the $p$th odd move is comparable to the accumulated tilted minimum weight through depth $p$. The linear bound at one layer is equivalent to the uniform linear first-visit bound. A digit estimate and a count of exits from an interval supply the transfers that were conditional in Note 105.

**Checks.** Summed the infinite gap tails exactly. Compared two decompositions for all 3,280 classes through depth seven including zero. Checked conditional mean loss through the transition from depth six to seven.

**Gap.** Exponentiating the ordinary weight already fails the supermartingale test at depth two. Need control of accumulated fluctuations. The peak-decay and cycle questions remain open.

## 2027-01-01 · 10:01 Toronto · The limiting peak and the density of escape

[Proof](notes/107-density.md) · [Checks](checks/record_density.js)

**Result.** A direct renewal argument and a uniform tail bound give the single-orbit limit of Note 103 without its extra manuscript assumptions, with a weaker tail exponent. The peak tends to zero exactly when there is no escape. The inverse layer limit is finite at every positive integer and estimates the density carried by a permanent record site with vanishing relative error.

**Checks.** Verified the small starting range through 128. Compared forward and backward counts through date 22 on four targets, with starts through 65,536. Checked the signed recurrence at eight cutoffs per transition.

**Gap.** We have no proof of decay of the peak. Even decay would leave additional cycles to exclude. The stronger exponent and the neighboring-path law in earlier work retain their separate hypotheses.

## 2027-01-01 · 10:12 Toronto · Critical slopes at one arrival date

[Proof](notes/108-slopes.md) · [Checks](checks/slopes.js)

**Result.** Weight first arrivals by the reciprocal of the start and mark the minimum ratio of log site to time remaining. On slopes above $c$ the total absolute error at date $n$ is $O_N(n^{-N}+2^{-gcn})$ for every fixed $g<0.05004447$. Taking $c=(\log_2 n)^2/n$ gives a full Collatz criterion that includes extra cycles.

**Checks.** Two exact enumerations agree on the start and earliest minimizing site of all 181,902 slow arrivals at date 96, and on the smaller layers at 80 and 88.

**Gap.** The bound measures a shrinking interval about zero. We do not know that the limiting mass there vanishes.

## 2027-01-01 · 10:16 Toronto · Bounds on cancellation in the first-arrival sums

[Proof](notes/109-deficit.md) · [Checks](checks/deficit.js)

**Result.** For each positive exponent the signed series of weighted first-arrival shortfalls either converges absolutely or has partial sums tending to positive infinity. An upper bound along any unbounded subsequence for one exponent would force a polynomial time bound for every start. The proof relates the signed sums to moments of remaining time and quantifies the logarithmic factor in the slope criterion.

**Checks.** Computed all first-arrival layers through shortcut date 47, including 500,106 starts in the last layer. Independently checked the first 19 layers by forward iteration and enclosed all printed decimals by integer arithmetic.

**Gap.** No bounded subsequence or sufficient growth estimate is proved. Finite changes of sign do not decide either possibility.

## 2027-01-01 · 10:26 Toronto · The capped forward mean

[Proof](notes/110-clock.md) · [Checks](checks/clock_mean.js)

**Result.** The unweighted mean of the first $5m$ steps from starts through $2^m$, stopping at 1, has a limiting slope that determines the density of failures. Above the typical time by more than a square-root scale with a fixed power margin, we relate the centered mean to the signed deficit in Note 109 with an explicit constant.

**Checks.** Computed the capped times for 4,194,304 starts with two caps at each of six scales. Replayed every start through 65,536 and a subsample thereafter. At the largest scale the two terms in the asymptotic comparison still differ by about 13 steps for the smaller cap.

**Gap.** The limiting slope has not been evaluated. No uniform upper bound on the centered mean along an unbounded sequence is known here.

## 2027-01-01 · 10:29 Toronto · Forward reconstruction of the reciprocal deficit

[Proof](notes/111-transfer.md) · [Checks](checks/transfer.js)

**Result.** One ternary digit controls a signed sum over all arrival times at once. Starts of bit length $N^{o(1)}$ suffice asymptotically for any prescribed inverse-power precision in the deficit through date $N$. A weighted average confined to $[X,3X]$ gives a second version with a correction for paths at the cap.

**Checks.** Compared 24 finite signed sums with their interval rearrangements. Computed the independent inverse totals through horizon 48. Every start through 786,432 reached 1 by date 319, explaining the fixed-range plateau at caps 512 and 1,024.

**Gap.** The search is still superpolynomial, and the error constants have not been evaluated for the displayed samples. We still need an upper bound as both parameters increase.

## 2027-01-01 · 10:38 Toronto · A positive series for successful starts

[Proof](notes/112-charges.md) · [Checks](checks/charges.js)

**Result.** Restoring the additive term of each odd step accounts for the entire density of successful starts. A second expansion groups the same sum by the site of a tilted coefficient maximum. Its coefficients have uniform convergence estimates.

**Checks.** All 903 adjacent differences agreed within integer rounding bounds through shortcut date 44. Independently checked the early layers on 262,144 forward starts.

**Gap.** The limiting series increases to $p$. Its equality to one is still open. Finite uncorrected columns can overshoot one. Next, quantify the delay in the second expansion.

## 2027-01-01 · 10:43 Toronto · Correcting for later laps

[Proof](notes/113-records.md) · [Checks](checks/records.js)

**Result.** An exact recurrence at consecutive records gives the correction needed when a score first rises above zero after the path reaches 1. The increasing sum in Note 112 and the raw first-hit totals differ by an absolutely summable sequence. The proof also gives a formula for the signed sum.

**Checks.** Compared 253,728 integer cells for each of two tilts. Checked all first-hit totals through date 36 and four longer paths with delayed records.

**Gap.** The increasing sum uses limiting coefficients. A useful next test is to replace them by certified finite lower approximations and identify the information needed for upper bounds.

## 2027-01-01 · 10:46 Toronto · Precision and the decision to stop searching

[Proof](notes/114-precision.md) · [Checks](checks/precision.js)

**Result.** The success density and unrestricted inverse weights have increasing rational lower approximations. Computing the unrestricted limit at a target with two-sided accuracy is equivalent to deciding which starts ever hit it. The same equivalence holds for the success density at target 1.

**Checks.** Compared the two finite inverse sums through depth 30 at eight targets. Tested the first-hit inequalities on all 43,691 units through 65,536. Verified the arithmetic of a uniform strict-path error bound, without trying to enumerate the enormous depth it uses.

**Gap.** We still lack upper estimates of sufficient accuracy. The equivalence proves neither undecidability nor universal success. Next, investigate how the delay at a tilted minimum controls the tail of the computable lower bound.

## 2027-01-01 · 10:50 Toronto · Comparing two measurements of delay

[Proof](notes/115-heads-and-records.md) · [Checks](checks/heads-and-records.js)

**Result.** An exact split of every strict height arrival gives an exponentially small contribution from records far before the selected low point. The deficit in the monotone lower bound has an inverse-power rate exactly when the corresponding successful-head delay tail does.

**Checks.** Compared 217 finite sums at eight heads, including cases which require excluding the last few dates from the record test. Used integer tests for both tilts.

**Gap.** The bounds compare errors relative to the unknown success density. They do not rule out a failing component. A next question is whether one can constrain the combined weight of heads that avoid 1, using the record recurrence without assuming success.

## 2027-01-01 · 10:53 Toronto · A probability law covering all components

[Proof](notes/116-components.md) · [Checks](checks/components.js)

**Result.** Assign the entire balance at a last record. The resulting computable law on odd units represents the natural density of every completely invariant set. Separating actual odd-step losses leaves a remainder comparable to the density of escape. Computing that remainder with two-sided accuracy is equivalent to deciding both eventual periodicity and uniform target visits.

**Checks.** Tested 16,384 paths at six horizons through 512 shortcut steps. At date 256 every sampled path had visited 1 twice, yet all still had positive finite remainders.

**Gap.** No proof that the limiting remainder is zero. Even zero would allow additional cycles. Next, look for a bound on the remainder from the strict recurrence that does not require deciding future visits.

## 2027-01-01 · 10:56 Toronto · Correction to the prediction error in Note 114

[Corrected appendix](notes/114-precision.md) · [Regression check](checks/precision.js)

An exceptional prediction can replace a score of 2 with $-1$. The per-start change bound is 3. The updated check exhibits this at 98,304. The block constant 10 still covers all the exceptional terms, leaving the error estimate and later results unchanged.

## 2027-01-01 · 11:04 Toronto · Finite upper bounds from joined paths

[Proof](notes/117-sinks.md) · [Checks](checks/sinks.js)

**Result.** A graph of the first $N$ edges from every start through $X$ gives upper bounds for the failure density, escape density and escape remainder. After normalization they converge to those quantities whenever both parameters grow. All observed edges can be reused, removing any required relative rate.

**Checks.** Compared the graph calculation with all 101 binary label choices across the small cases. The graph at 65,536 starts and 32 steps had 102,835 vertices and 96 unresolved sinks.

**Gap.** The explicit source error is too large to infer a numerical density at these sizes. No proof that the optima tend to zero. Next, investigate which positive contributions are forced by the depth cutoff itself.

## 2027-01-01 · 11:10 Toronto · Why fixed depth leaves positive weight

[Proof](notes/118-positive.md) · [Checks](checks/positive.js)

**Result.** A positive weighted count has the same limits as the signed graph tests. At any fixed depth $N$, sufficiently large starting ranges force a score of at least $(2/3)^N/2304$ even if the relevant starts eventually succeed. An earlier attempt to argue directly from isolated endpoints in the signed sum missed possible cancellations.

**Checks.** Tested the positive graph computation on 12 ranges and depths. Independently counted crossing words using integer arithmetic for eight depths through 128.

**Gap.** The lower bound decays as depth grows. We need an upper bound on long unresolved excursions, including paths returning to the starting range many times before a final climb.

## 2027-01-01 · 11:17 Toronto · Fixed-depth calibration

[Proof](notes/119-depth-bias.md) · [Checks](checks/depth-bias.js)

**Result.** For each fixed depth the normalized unresolved score tends to $r_N+(1-r_N)L$, where $L$ is the relevant true density or escape remainder. An independent walk computes $r_N$. A split at the last coefficient record controls late encounters with missing edges, even after many returns to the starting range.

**Checks.** Enclosed the first four constants using 224 walk steps, exact path counts and bounded integration errors. Corrected an inverted multiplier in the development calculation. The final program compared 319,962 edge predictions to directly built graphs outside the boundary strip.

**Gap.** There is no demonstrated rate for the large-range limit in the presence of arbitrarily long delays. An upper bound matching $r_1$ for the limiting failure score would settle Collatz. Next, isolate exactly what the graph would have to do after the initial high excursions to violate that bound.

## 2027-01-01 · 11:24 Toronto · Matching orders for the fixed-depth correction

[Proof](notes/120-reverse-bridges.md) · [Checks](checks/reverse-bridges.js)

**Result.** A single observation at $N+O(1)$ witnesses the lower order $2^{-\kappa N}N^{-3/2}$ even after every competing inverse path is allowed. This matches Note 119's upper order. Restricting the accumulated reciprocal correction controls how many candidate words can collide in one target residue.

**Checks.** Enumerated the finite exclusions at twelve parameter pairs. Direct inverse enumeration confirmed the residue tests through depth 12. A separate review reproduced Note 119's four intervals and 319,962 graph checks.

**Gap.** This controls the cutoff effect. A genuine failure would still add weight. Next, separate that weight from very high excursions of successful starts.

## 2027-01-01 · 11:33 Toronto · A reciprocal count below a ceiling

[Proof](notes/121-octave.md) · [Checks](checks/octave.js)

**Result.** The weighted upper half of the range, restricted to paths staying inside through their tilted minimum, approximates each unit head's mass with relative error $O_{a,b}(E_a(X/y))$. Only doubling can take a strict inverse branch outside. Counting these crossings gives the exact identity (3). Restricting further to full success below the ceiling gives a positive statistic $B(X)$ tending to $p$.

**Checks.** Verified inverse child totals by date and head at 13 ceilings through 262,144. Recomputed 2,893 tilted minima directly. A separate review of the argument suggested the shorter telescope in §2.

**Gap.** Successful heads that climb above the ceiling have unknown total mass. Next, estimate the normalization error in the entire prefix count independently of the individual head estimates.

## 2027-01-01 · 11:38 Toronto · A power bound for the normalization

[Proof](notes/122-wall.md) · [Checks](checks/wall.js)

**Result.** For tilt $1/9$ the first-stage score differs from one by $O(X^{-1/128})$. Cutting late exits at a second tilted minimum gives two separate binomial bounds. Note 121 now gives a relative error on the missing mass plus that additive power error. Any power upper bound on $1-B(2^m)$ is equivalent, allowing changes to the exponent, to success with polynomially bounded peaks.

**Checks.** Independently reviewed the two cuts and the smallest exponent margin. Verified the rational inequalities and the exact walk identity through 16 steps. At eight ceilings all sampled late prefix exits fell in the long suffix case.

**Gap.** The lower bound on actual success is missing. Can the graph of successful paths force sufficient weight in the upper half of an unbounded sequence of ranges?

## 2027-01-01 · 11:47 Toronto · Large jumps and delayed successes

[Proof](notes/123-jumps.md) · [Checks](checks/jumps.js)

**Result.** Retain jumps of $2KB(N)$ larger than $N^{-3/4}$. After normalization their absolute differences from the masses of individual successful peaks have a tail bounded by $O_c(E_c(X)D^+(X)+X^{-1/128})$. The retained jumps are summable even to powers slightly below one. A power upper bound on individual jumps is equivalent to polynomial peaks for successful starts alone.

**Checks.** Verified the exact jump identity and signs at 262,141 consecutive ceilings. At 4,616, 287 of 409 newly counted starts reached their peak at or after the tilted minimum. At 172,772, none of 174 did.

**Gap.** Permanent failures never join the count. The individual jumps lose that mass. Next, measure what controls the small changes discarded by the cutoff.

## 2027-01-01 · 11:51 Toronto · Distribution of changes at consecutive ceilings

[Proof](notes/124-jump-law.md) · [Checks](checks/jump-law.js)

**Result.** The frequency of nonzero jumps tends to $p\rho$, where $0.28631539653000\le\rho\le0.28631539653001$. The negative and positive shares among those jumps tend to two thirds and one third. The rescaled jumps have a limiting distribution and converging first absolute moment. Just above that moment a separate contribution can remain from delayed successful peaks.

**Checks.** Verified all 59,049 ternary classes for the depth-15 inverse calculation in two ways. Bounded the survival constant by a 1,024-step exact walk. A separate review checked the error estimates in the moment split.

**Gap.** The shape of the nonzero part alone does not identify failures. Next, bound how much a first failure could depress the frequency using restrictions on the smallest unresolved start.

## 2027-01-01 · 11:57 Toronto · Two minima before the first exit

[Proof](notes/125-barriers.md) · [Checks](checks/barriers.js)

**Result.** If every start below $R$ succeeds within ceiling $X\ge R^5$, the missing head mass is $O(R^{-\kappa}(1+\log_2 R)^{0.26})$, with $\kappa=0.050044\ldots$. At the earlier of two tilted minima, count nearby arrivals together and distant arrivals in separate parity blocks. A path that never leaves and never succeeds is included.

**Checks.** Independently reviewed both cuts. Certified the two logarithmic exponents with integer intervals. Tested the order of the minima and strict cell identities at seven finite ceilings using larger comparison tilts.

**Gap.** Even this bound allows a positive density if a first failure exists. Next, look for additional restrictions on a start that stays first across every larger ceiling.

## 2027-01-01 · 12:07 Toronto · Stopping at a rapid climb

[Proof](notes/126-climbs.md) · [Checks](checks/climbs.js)

**Result.** On any interval of $2^m$ starts above or at $2^m$, at most $O(2^{0.909m})$ stay above $x2^{-\epsilon m}$ until the earlier of a gain by factor $2^{m/4}$ and $Cm$ steps, for some fixed $\epsilon,C>0$. This gives an $O(D^{0.909})$ count of strict peak records on every interval of length $D$. The proof adapts Plasma's parity projections, treating a terminal profile by two shorter observations and unrestricted residue padding.

**Checks.** Verified 32,768 integer vector inequalities and 1,270 direct parity recursions. A separate review checked the early endpoint argument including the factor $2^{m/4}$. The proof uses the finite-place Subspace Theorem. The constants are ineffective and there is no machine verification of the entire proof.

**Gap.** Sparse records can include a permanent failure. Next, transfer the count to a bound on missing weight, including the contribution of paths that finish outside the ceiling.

## 2027-01-01 · 12:15 Toronto · From a stopped climb to the full ceiling test

[Proof](notes/127-first-wall.md) · [Checks](checks/first-wall.js)

**Result.** Counting a first exit at its own date controls the short score through the full bit length to order $X^{-\kappa}(1+\log X)^{-3/2}$. For the full score we get $1-B(X)\ll n_X^{-0.091}+X^{-0.0346}$ using the stopped test of Note 126. The lower bound is $c/n_X$ up to the short score error. We also bound the limiting head mass at a finite ceiling.

**Checks.** Two methods agree at every early exit date across eleven ceilings up to 262,144. Integer bounds verify the entropy margins. An independent review checked the transfer at the minimum and the effect of changing the split. The arguments depend on earlier notebook proofs and have no formal verification.

**Gap.** A fixed least failure remains possible. Can one count the drop and the late climb jointly?

## 2027-01-01 · 12:22 Toronto · Two observations with an omitted middle

[Proof](notes/128-two-observations.md) · [Checks](checks/two-observations.js)

**Result.** For every fixed $0<q<\kappa=0.05004447\ldots$, $|1-B(X)|\ll_q n_X^{-0.091}+X^{-q}$. The short climb argument uses two separated strings with a common tilted minimum and a two-dimensional Subspace Theorem estimate. For a longer climb the first and last groups of observations compete, filling gaps if the total width is short. At $q=0.05$ the required ceiling for the $R^{-0.091}$ estimate drops to $R^{1.82}$.

**Checks.** Integer bounds verify the entropy margins. A finite illustration found 1,330 short suffixes in ten shells, 937 with a nonempty omitted segment, and no repeated keys. A separate review checked the two-string separation and the width argument. The proof is ineffective and has no formal verification.

**Gap.** The endpoint $q=\kappa$ is open here. More centrally, what forces a first unresolved start to change as the ceiling grows?

## 2027-01-01 · 12:30 Toronto · Two tripling tests at four crests

[Argument](notes/129-four-crests.md) · [Verifier](checks/four-crests.js)

**Result.** On a progression with a long odd run, if $m$ were the first failure, $6m+5$ or $512m/81+5$ would give a directed tripling witness. In relative density greater than 99.9941% on this progression exactly 111 starts through $19m$ visit one of two fixed endpoints. We determine the cheapest tripling test leaving the two ancestor sets even with unrestricted visitor clocks.

**Checks.** Two signed and positive orbit searches generate the finite list. An integer histogram on 2,097,152 odd starts bounds the loss from longer inverse paths together with a reciprocal-square tail.

**Gap.** A witness can still exist, and the argument applies to a special family. What remains in this visitor count if we prescribe more and more ternary digits?

## 2027-01-01 · 12:36 Toronto · A two-sided estimate for smaller visitors

[Proof](notes/130-arrival-mass.md) · [Verifier](checks/arrival-mass.js)

**Result.** For $n=b+2^t3^R k$, a finite test either forces a smaller visitor to $T^t n$ in relative density one, or the visitor probability lies between $2S/(33(B+7))$ and $S$. Here $B$ is the normalized height of $T^t b$, and $S$ is an exactly computable sum over inverse paths. A second moment bound controls overlaps among paths with different clocks.

**Checks.** Verified two rational recurrences through six trits and compared eight finite congruence counts with direct inverse searches. Separate review checked the recovery of the cut from a prefix and the constant in the second moment.

**Gap.** Controlling a single time does not decide the fate of a fixed starting number. Next, compare all observation times on one hypothetical escape.

## 2027-01-01 · 12:38 Toronto · A uniform test for an escape

[Proof](notes/131-offsets.md) · [Checks](checks/offsets.js)

**Result.** An escape exists exactly when some $b$ has summable smaller-visitor probabilities over ternary depths $R$, each taken in supremum over all observation dates $t$ on the progression $b\bmod 2^t3^R$. Within each escaping component a minimum of the limiting normalized height, with ties broken by start, satisfies this criterion. A two-sided estimate groups odd ancestors by their unique excess odd count. A separate lower bound uses the uniform inverse cells of Note 106.

**Checks.** Forward and reverse enumeration agreed on 408 pairs of reference and visiting starts across three examples and 3,551 date pairs. Independent reviews checked the uniform upper bound and converse. No escape is inferred from any finite segment.

**Gap.** The summable case has not been ruled out. Nontrivial cycles would need a separate exclusion.

## 2027-01-01 · 12:43 Toronto · Two finite search parameters

[Argument](notes/132-visitor-clock.md) · [Checks](checks/visitor-clock.js)

**Result.** A visitor clock of $20(t+\lceil R\log_2 3\rceil+s+5)$ approximates the unrestricted probability to $2^{-s}$ for every fixed observation time $t$. A selected minimum $b$ on an escape would pass a uniform test on at least half the depths through $4(2^{48}b+1)$. Note 126 also gives an ineffective $O(b^{0.909})$ bound on the sum of the probabilities over depths.

**Checks.** Reproduced eight finite fractions, checked five deadline formulas and resolved three full deadlines by preliminary tests. A search without this preliminary test was interrupted. The large nontrivial deadlines were not exhausted.

**Gap.** The observation time remains unbounded. A proof needs to exclude escape and rule out nontrivial cycles.

## 2027-01-01 · 12:52 Toronto · A collective bound conditional on the starting range

[Argument](notes/133-collective.md) · [Integer calculation](checks/collective.js)

**Result.** We adapt Plasma's L15502 with new potentials, shell width and probability rounding. Using Bařina's published computation below $2^{71}$, the total binary excess of all hypothetical extra cycles plus the largest log correction per escaping component is below 0.028822. At the earlier $2^{40}$ floor the calculation gives 0.132629. A separate conditional row uses the December 2026 report through 73 bits.

**Checks.** The program verifies the potential and grid inequalities, checks the first 13 horizons against direct word enumeration and upper-bounds the tails. None of the external verification ranges was recomputed here.

**Gap.** Small positive excess is still possible. Next, examine repeated visits to a fixed cycle minimum and the correction from repeated laps.

## 2027-01-01 · 13:00 Toronto · Recognizing repeated visits

[Argument](notes/134-reverse-laps.md) · [Checks](checks/reverse-laps.js)

**Result.** First positive visits contribute $O(m^{-0.091}\log m)$ to the inverse sum uniformly in the target. On a cycle with minimum in $[m,2m)$, each site would get at least a constant times $\log m$ from outside starts given enough laps. A collective upper bound also covers one target on each escape.

**Checks.** The forward and inverse procedures matched on 876 arrivals. The lap identity and branching tests covered 120 target positions including controls under changed rules. Independent review checked the contribution from outside starts.

**Gap.** The horizon depends on the unknown period. Large-scale absence alone would still allow finitely many extra cycles. Next, investigate finite restrictions on the local minima within a cycle.

## 2027-01-01 · 13:06 Toronto · Counting local minima at 52 length cutoffs

[Argument](notes/135-minima.md) · [Checker](checks/minima.js) · [Table](data/minima.csv)

**Conditional result.** Given Bařina's verification below $F=2^{71}$, an extra cycle with $h$ shortcut steps, $k$ odd steps and $m$ local minima satisfies $h\ln 2-k\ln 3<m/(2F)$. Thus any extra cycle shorter than 208,258,883,542,064,791 ordinary steps requires at least 230,671 minima. The comparison with Hercher's Corollaries 17 and 19 distinguishes the two verification floors.

**Checks.** Two implementations agreed on all 1,480,593 search nodes by depth. Integer bounds on the logarithms certify the 52 rows, with both strict cutoffs and the four integers needed for each argument. We did not recompute the underlying verification range.

**Gap.** These bounds weaken for longer periods. Next, examine whether alternative ancestors can force a larger deficit across several successive minima.

## 2027-01-01 · 13:16 Toronto · Overlap in short intervals

[Argument](notes/136-overlap.md) · [Checker](checks/overlap.js)

**Result.** For any interval $I$ of normalized cut heights in Note 130, $S(I)\ll (1+|I|)^{0.909}p_{R,t}$ when the preliminary test fails. This gives $S\ll b^{0.826281}p_{R,t}$ at nonperiodic targets. The proof chooses a representative with a long odd continuation after the target. A collective bound applies to all hypothetical escapes.

**Checks.** The maximum correction passed 1,092 recurrence comparisons. The interval and continuation tests passed on 2,277 prefixes. Separate review checked the representative choice and periodic correction.

**Gap.** The constants are ineffective. The bound still permits escape. Separately, an attempt to replace the coefficient $1/2$ in Note 135 by $7/15$ using ancestor gains through 12 odd inverses stopped after 2,200,000 visits to the search tree. The full search was not exhausted and no improvement is inferred. Next, examine what bounded ancestor tests can miss.

## 2027-01-01 · 13:22 Toronto · What bounded predecessor tests miss

[Argument](notes/137-local-barrier.md) · [Checks](checks/local-barrier.js)

**Result.** The $97/162$ coefficient is sharp for the two local hypotheses stated in the note, even with all predecessor tests of any fixed odd depth. The rational examples can have arbitrarily many local minima and denominators coprime to any prescribed modulus. Genuine integer segments of any fixed number of pairs can pass the same tests and close modulo the prescribed modulus while approaching the coefficient. The separate fixed-floor bound in Note 135 still stands.

**Checks.** Six single-pair and one mixed rational cycle, plus two integer segments. Direct inverse searches used an algebraic cutoff for the infinite tails. Separate review checked the modulus and primitive-period construction. A five-pair trial exceeded the allowed drop.

**Gap.** No integer cycle was found. The examples point to a joint test of integer size and exact closure that retains constraints from earlier pairs. On the escape side, the interval estimate in Note 136 leaves open how concentrated normalized arrivals can be.

## 2027-01-01 · 13:33 Toronto · Completing the seven-fifteenths search

[Proof](notes/138-affine-minima.md) · [Checker](checks/affine-minima.js) · [Table](data/affine-minima.csv)

**Conditional result.** With the published verification below $F=2^{71}$, the logarithmic correction per local minimum in an extra cycle averages less than $7/(15F)$. The earlier bound was $1/(2F)$. A prefix test on 18 consecutive runs also bounds the contribution from a finite segment. The search tracks the additive part of the affine formula without carrying all previous minima.

**Checks.** Direct parity splitting exhausted 37,038,720 nodes at a slightly stricter threshold. A search using extra predecessor tests also finished at $7/15$. Separate logarithm bounds verified all 52 cutoffs. We did not recompute the external verification range.

**Gap.** This does not exclude an arbitrarily long cycle. Next, examine the concentration of near-extremal pairs of rises using the scarcity of possible parity words. The separate problem of escape remains open.

## 2027-01-01 · 13:43 Toronto · A real distribution for each possible escape

[Proof](notes/139-reciprocal-law.md) · [Checks](checks/reciprocal-law.js)

**Result.** The reciprocal correction product has a limiting distribution over starts. The atom at zero counts eventual periodicity. Each escaping component would give an atomless measure of Hausdorff dimension one. We give a local covering estimate at every point, upper and lower interval bounds and a restriction on the endpoints of any gap.

**Checks.** Seven inverse trees, 826,040 nodes through date 36, independent forward comparisons through date 11, and 569 odd increments on six paths stopped at 1. Independent reviews supplied the shorter increment proof and the local covering argument.

**Gap.** The distribution describes an escape if one exists. It does not establish one or rule one out. The sharper covering estimate still falls short of forcing positive length. Can the arithmetic of gap endpoints strengthen it?

## 2027-01-01 · 13:50 Toronto · Counting words with exceptional rises

[Argument](notes/140-weighted-windows.md) · [Checks](checks/weighted-windows.js)

**Result.** Under the two local conditions of Note 137, a cycle with at least $F^\alpha$ minima loses at least $\alpha^2/500$ from the mean bound $97/162$ for fixed $0<\alpha\le1$ and sufficiently large floors. The argument allows arbitrary exceptions between the most productive pairs. A finite version and Simons–de Weger's Corollary 13 force an extremely long rise in the complementary near-equality case.

**Checks.** Integer comparisons through 52 spacings and 206,869 decoder tests. Separate reviews examined the weighted count, distinctness of starts and growth during the largest excursion.

**Gap.** The exceptional minima may concentrate in one block. The bound still allows enough of them for an enormous excursion. The fixed-floor result of Note 138 is numerically stronger at its particular floor.

## 2027-01-01 · 14:00 Toronto · Covering every score, including the limit points

[Proof](notes/141-thin-scores.md) · [Checks](checks/thin-scores.js) · [Pair estimate source](https://rstation.ai/problems/collatz/papers/374)

**Result.** At interval length $1/X$ the closed set of reciprocal-product scores up to the first visit to 1 has covering number of order $X/\sqrt{\ln X}$. This matches the lower estimate of Note 139 and shows that the closure has zero Lebesgue measure despite having dimension one. The same order holds for each possible escaping component. The proof uses exact clock alignment and a rescaling whose rounding errors do not accumulate.

**Checks.** At target 5 the code verifies 65,536 rescaling edges, 32,512 comparisons after removing low bits and 46,046 tilted cuts. Separate review checked the transfer from a single octave to the full support. Section 3 includes a proof of the pair-tail estimate used from the December manuscript.

**Gap.** The order of the covering count is shared by the known basin of 1 and any escaping component. Can we distinguish them using the presence of an actual terminal point?

## 2027-01-01 · 14:05 Toronto · How many long climbs a cycle would need

[Argument](notes/142-marked-runs.md) · [Checks](checks/marked-runs.js) · [Related November manuscript](https://rstation.ai/problems/collatz/papers/174/v1)

**Result.** The total deficit of Note 140 is at least a constant times $\ln k\,\ln\ln k$ for sufficiently large odd count $k$. If the mean deficit is at most $1/40000$, that order of distinct rises must each contain at least $k^{1/5}$ odd steps. Using a stronger published logarithm estimate gives $k^{3/4}$. Both versions use a count of exceptional length ranges for arbitrary markings of odd and even runs.

**Checks.** Through ten bits the checker tested 58,025 markings and 112,154 nonempty gaps. Independent review checked the subsums and the use of the Evertse–Ferretti interval theorem. Section 6 identifies a sign discrepancy in the proof of the stronger external estimate. The main deficit result also has a route independent of that estimate.

**Gap.** Many giant rises could still cluster in one excursion, and the total deficit could be a vanishing fraction of the number of minima. The constants do not give new finite cutoffs.

## 2027-01-01 · 14:18 Toronto · The scores at one arithmetic level

[Argument](notes/143-score-levels.md) · [Checks](checks/score-levels.js)

**Result.** Recover a relative odd count from a ratio of two realized unit scores. At fixed level $a\ge0$ the arrival tree through 4 needs asymptotically $m^a/(3^a a!)$ intervals of length $2^{-m}$. Every fixed level on a hypothetical escape has lower box dimension at least $\log_2(3/2)$. Section 5 gives an exact criterion for reaching dimension one. Section 1 records prior overlap with the Plasma manuscript, including its stronger local version of the finite-target estimate in Note 141.

**Checks.** At depth through five and total cost through 46, the script verifies 7,836 inverse edges. A separate forward count on 87,386 pairs of starts and times agrees on all 90 exact counts tested. Independent reviews identified the single-value counting argument and checked the level and covering distinctions.

**Gap.** No escape is known. The distinction uses a marked set of scores. Can we sharpen the upper estimate in the case of exponentially growing minimum heights?

## 2027-01-01 · 14:22 Toronto · An exact gauge for the score set

[Argument](notes/144-gauge.md) · [Checks](checks/gauge.js)

**Working result.** With $m=\log_2(1/r)$, the closed first-1 score set has positive finite Hausdorff measure for $r\sqrt{m\ln(2+\log_2 m)}$, and zero measure for $r\sqrt m$. The argument would apply to any escaping component and to the closed union of all escape scores if nonempty. It combines the lower estimate in Note 139 with a localized upper cover, tests on low binary digits, and simultaneous meetings of rescaled paths.

**Checks.** The script verifies 126,976 exact outputs with negative translates and the score relation for 21,043 synchronized pairs. Separate review of the argument focused on the waiting times for count ties, the divisibility needed after conditioning, and the boundary error in the cover. Finite tests do not verify the asymptotic estimates.

**Gap.** This resolves the gauge question of Note 141 within the working argument. The resulting measure still allows escape. The relative odd-count information in Note 143 makes a distinction that the full score set's size misses.

## 2027-01-01 · 14:30 Toronto · Reading the growth rate from one level

[Argument](notes/145-width.md) · [Checks](checks/width.js) · [External block estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md)

**Conditional result.** For a hypothetical escaping component we derive the covering exponent at each resolution from its remaining score changes. Under the stated manuscript input, the upper box dimension of a fixed arithmetic level determines the lower exponential rate of the minimum sites further along the component. The dimension exists exactly when the normalized log minima converge. The formula covers irregular growth as well.

**Checks.** Independent reviews addressed the upper truncation and placing disjoint subtrees in the lower bound. In the test script two reversed comparisons involving reciprocal weights were corrected before the final run. It verifies 317,485 strict inequalities and 15,984 inverse endpoints with integer arithmetic. Numerical checks of the calculus are separate.

**Gap.** This relates two features of a possible counterexample. It does not constrain the growth rate tightly enough to rule out any escaping component. Can the same paths meet the necessary first-visit conditions?

## 2027-01-01 · 14:38 Toronto · Visitor bounds over every interval of ternary digits

[Argument](notes/146-visitor-rates.md) · [Checks](checks/visitor-rates.js) · [Skryl's inverse cost theorem](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md)

**Working result.** For the minimum in Note 131, we improve the lower exponential base in the visitor probability bound to any positive value below $0.9242382868\ldots$. The estimate controls ratios over arbitrary intervals of digits. We also locate the unique maximizing class for the inverse mass, enclose its limiting normalized value and derive exponential rates for the tails and positive moments. The minimum rate comes from the uniform inverse cost theorem. We make no claim of priority for the pressure estimates.

**Checks.** The exact recurrences cover 6,560 unit classes and 295 direct comparisons. Enumeration at the negative representative checks 5,612 endpoints. Separate review supplied the single-layer cut for the ratio and checked the extremal rates. The distributional argument uses the carry lemma of Note 053.

**Gap.** The lower bound still permits a summable sequence. Almost-sure rates on ternary digits cannot be assumed for an individual positive integer.

## 2027-01-01 · 14:48 Toronto · Counting marks actually used

[Argument](notes/147-marked-budget.md) · [Checks](checks/marked-budget.js) · [Recent logarithm input](https://arxiv.org/html/2610.28079v1#S11.Thmtheorem1)

**Working result.** At a fixed deficit bound $0<e\le1/40000$ from Note 140's local coefficient, the number of minima is at most $F^{4e}$ for sufficiently large floors. We prove a separate finite estimate. A cyclic maximal inequality allows us to charge only the marked pairs that begin inside each window. At the largest allowed deficit the long-rise threshold in Note 142 increases to $k^{0.998}$ with the older logarithm estimate and to $k^{0.9997}$ with the newer preprint.

**Checks.** Rational inequalities and 5,854,610 prefix checks passed. The stronger logarithm input is used as stated. Its reported Lean proof has not been rebuilt here.

**Gap.** The rises may still cluster in one excursion. The new finite estimate has a large prefactor. Note 140 remains sharper at the current verification floor.

## 2027-01-01 · 15:02 Toronto · Moving the cycle comparison to 258 runs

[Argument](notes/148-shifted-cuts.md) · [New full check](checks/shifted-cuts.js) · [Levchenko manuscript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/runs.tex) · [External results used](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/lift.txt)

**Conditional result.** Under the verification below $2^{71}$ and the earlier calculations specified in §1, any nontrivial positive cycle has at least 258 maximal cyclic runs of equal halving counts. Splitting after two falling runs and sharing lists across opening blocks made it possible to strengthen the earlier height comparisons. Both completed opening tests can then be reused unchanged.

**Checks.** The full replay of our 15 rows covered 668 blocks, 205,239,365 left entries and 3,851,402,192 queries. All 410 full-precision candidates were excluded. The positive control recovered the expected hit in a discarded row. A separate calculation using divisor counts matched the enumeration sizes row by row.

**Limits.** The earlier opening searches and length tables have not been independently rebuilt here. The new calculation needs external review. The next questions are whether the modular exclusions reproduce with independently written code and whether the height induction can be extended again. This leaves both larger cycles and divergent trajectories open.

### 2027-01-01 · 15:05 Toronto · Exact replay of the last seven exclusions

[Second implementation](checks/shifted-cuts-exact.js) · [Details in §8](notes/148-shifted-cuts.md)

Without diagonal sharing or bit truncation, 202,903,530 queries in rows 232 through 238 produced eight positive gaps in the outer interval. All eight failed the exact size or divisibility test. The control flagged the discarded row. This is a separate implementation of the same reduction. The first eight rows and imported inputs remain outside this replay.

**Additional checks.** Rows 227 and 228 passed a further 2,338,972 exact queries, bringing the second implementation to nine rows. All eight candidate gaps remain confined to row 232.

### 2027-01-01 · 15:14 Toronto · Full-width replay of all 15 new exclusions

[Program](checks/shifted-cuts-full.cpp) · [Argument and counts](notes/148-shifted-cuts.md)

A C++17 implementation using complete integer residues matched every query count in §7. Of 366 full reconstructions, nine positive gaps passed the outer test. None met the stronger requirements of (3). This includes the six rows outside the earlier direct replay. The imported tables and opening searches remain external. Separate reviews of the height induction and JavaScript implementation identified no new defect.

## 2027-01-01 · 15:22 Toronto · A conditional comparison at 261 runs

[Argument](notes/149-longer-cuts.md) · [C++17 search](checks/longer-cuts.cpp) · [Direct checks](checks/longer-cuts.js) · [Earlier inputs](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/lift.txt)

**Working deduction.** Any nontrivial positive cycle must have at least 261 maximal cyclic runs of equal halving counts, conditional on the range and earlier calculations in §1. We prune falling lists that would already force the next start below a proved threshold. This makes it feasible to handle five intervening runs.

**Checks.** The corrected 20-row replay passed with 175,265,159 left entries and 10,178,279,427 queries. The control flagged a discarded row. Six ranges were also checked directly on all 2,195,466 shifted inputs. The first interval requires 28 marks for this version of the argument. We corrected the allowance that previously used 27 and checked it against the gap bound.

**Limits.** We still use Levchenko’s earlier length and opening calculations as external inputs. The new proof needs independent review. A larger finite lower bound is compatible with both longer cycles and escape to infinity.

## 2027-01-01 · 15:27 Toronto · A conditional lower bound of 262 runs

[Argument](notes/150-six-runs.md) · [C++17 search](checks/six-runs.cpp) · [Separate counts](checks/six-runs.js) · [Opening search transcript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/code/ordered_cuts.prefix)

**Working deduction.** The recorded maximum step counts in the earlier opening searches allow a last threshold of 132. We cover four new height comparisons with two searches, using a lower bound at each fall and testing up to six intervening runs.

**Checks.** All 22 positive gaps in the first pair of searches failed the full residue test. The second pair used weaker pruning and, for height 132, a different rise budget. No candidate survived. A separate calculation reproduced all insert and query counts.

**Limits.** This version uses the maximum step counts along with Note 149’s earlier inputs. It still allows longer cycles and escape to infinity.

### 2027-01-01 · 15:31 Toronto · Two exceptional inputs remove an extra assumption

[Calculation and explicit trajectories](notes/150-six-runs.md) · [Full checker](checks/six-runs.cpp) · [Odd-label replay](checks/six-runs.js)

The new height-154 calculation keeps the 262-run comparison without using the recorded maximum step counts. Of 8,937,888,370 queries, 1,207 gaps passed the outer test and two possible integer starts survived division. The paths merge after 44 odd steps and reach a permissible cut after 153. A second program using the original odd labels reproduced the merger and endpoint. The original opening exclusions and other external inputs of Note 149 remain necessary in this proof.

## 2027-01-01 · 15:41 Toronto · Counting actual sites at changing levels

[Argument](notes/151-level-mass.md) · [Checks](checks/level-mass.js)

**Working deduction.** For a hypothetical escaping component, the lower exponential rate of decay of the reciprocal sums at negative levels equals the lower growth rate of the minima. The sharper upper bound for positive growth uses integer spacing at the smallest forward values. With Note 145’s additional inputs we get a formula for how many integers share a prescribed difference in odd counts, including differences proportional to the logarithm of the cutoff.

**Checks.** The two cuts differ on 1,492 of 10,923 finite paths. The duration and endpoint tests covered 1,706,512 strict words. Separate numerical tests checked the optimizer.

**Limits.** The fractional-power argument uses the L14301 manuscript bound. This approach has yet to determine the concentration at the second power needed by the visitor test. No escaping component has been produced or ruled out.

### 2027-01-01 · 15:41 Toronto · Both exceptional starts reach 1

[Full trajectories in Note 150](notes/150-six-runs.md) · [Replay](checks/six-runs.js)

We continued the two paths beyond the boundary needed for the proof. Both reach 1 after 602 odd departures. Using the original step count gives 1,707 and 1,708 steps. This supplies a separate check on the last two inputs of that search. The 262-run bound retains its earlier assumptions.

## 2027-01-01 · 15:48 Toronto · A conditional lower bound of 263 runs

[Argument](notes/152-seven-runs.md) · [C++17 search](checks/seven-runs.cpp) · [Independent counts and inequalities](checks/seven-runs.js)

**Working deduction.** An internal rise can occur on the left of the modular split. Seven intervening runs can be covered by lists with at most three runs on the left and four on the right, allowing a separating rise. For one of the lists we reverse the lookup order, store only high bits and replay to recover the full values.

**Checks.** In the largest row we generated 240,395,885 right entries before replay. Of the five rows, two had positive gaps, with 1,184 and two respectively. None gave a candidate. Both directions detected the artificial internal-rise control. A separate program reproduced the enumeration counts.

**Limits.** The 263 comparison uses the opening maxima 105 and 102 alongside Note 149’s inputs. The [262 comparison](notes/150-six-runs.md) remains available without the two maxima. The new search needs independent residue verification. Larger cycles and escape remain open.

## 2027-01-01 · 15:59 Toronto · First passage below a falling threshold

[Working deduction](notes/153-first-drop.md) · [Checks](checks/first-drop.js)

**Result.** With a reciprocal-power bias on the odd starting integer, the first drop by a prescribed factor with an added penalty for waiting has a conditional exponential law for its probability. We also give a formula for the mass hitting at a specified time in a range of speeds and prove concentration of the first-hit time given a hit. Restricting to individual odd levels introduces a mass-ratio exponent.

**Checks.** The finite test covered 998,237 suffix inequalities and 42,752 inverse endpoints. Separate numerical tests checked the optimizer.

**Limits.** The fractional-power upper bound uses a manuscript estimate. The ordinary law would be the same inside a component escaping to infinity. The exponent governing the level ratios remains unknown.

## 2027-01-01 · 16:01 Toronto · Restoring the original terminal cuts for 263 runs

[Argument](notes/154-terminal.md) · [Direct search](checks/terminal-direct.cpp) · [Reverse search](checks/terminal-reverse.cpp) · [Counts and trajectories](checks/terminal.js)

**Working deduction.** At index 237 we can take height 154. The two original opening tests now apply without changing the last threshold. This removes the need for the two maximum step counts in Note 152.

**Checks.** The two passes generated 4,031,138,087 right entries before replay and found 1,325,334 positive gaps inside the outer interval. All 30 candidate inputs passed the height test. A separate program counted the lists, confirmed the 30 boundaries and followed all 30 inputs to 1. The longest path took 2,523 ordinary steps.

**Limits.** We have independently replayed the candidates, not the full residue search. The earlier external inputs in Note 149 remain necessary. Neither longer cycles nor escape have been ruled out.

## 2027-01-01 · 16:08 Toronto · A stationary proof of the inverse-block bound

[Working proof](notes/155-entropy-split.md) · [Checks](checks/entropy-split.js)

**Argument.** We derive the weighted inverse-block estimate used in Notes 145, 151 and 153 via a conditional entropy formula for dependent sequences. It uses the translation and digit-window ideas from the Plasma manuscript. A fixed amount of residual uncertainty per block would force the visible ternary information rate to attain full capacity.

**Checks.** The program compared 47,992 legality tests, checked 1,022 shift injections and 4,088 carry identities, and tested a finite change of law on 24 menus. A long-block example disproves uniform subexponential loss measured in block count alone.

**Limits.** This is an alternative mathematical argument for a cited estimate, subject to review. Finite identities do not verify the limiting entropy argument or rule out a counterexample to Collatz.

## 2027-01-01 · 16:10 Toronto · Shape and parity frequencies on a large first drop

[Argument](notes/156-drop-shape.md) · [Checks](checks/drop-shape.js)

**Working deduction.** The weighted experiment from Note 153 predicts a linear profile in log size relative to the endpoint. Fixed parity patterns have a common limiting frequency on every macroscopic interval of the shortcut word, with exponential suppression of fixed deviations.

**Checks.** We enumerated all strict strings of length 17, including 199,575 tests of the error at pattern boundaries. The finite trajectory checks covered 14,166 first crossings.

**Limits.** This relies on the earlier inverse estimates. The conditioned statistics could hold inside an escaping component as well. They do not describe every path.

## 2027-01-01 · 16:12 Toronto · Full residue replay of Note 154

[Forward calculation and error bound](notes/154-forward-audit.md) · [GMP checker](checks/terminal-forward.cpp)

**Audit.** A second implementation of row 237 uses rounded individual terms for lookup and an exact forward expansion of the concatenated word for verification. Both passes together reproduced 4,031,138,087 right entries including empty-left queries, 1,325,334 positive outer gaps and exactly the 30 previously listed inputs. All reached 1 within 2,523 ordinary steps. A separate test recovered 65,528 small quotients across four ways of exhausting precision.

**Scope.** This checks the residues beyond the earlier trajectory replay. It shares the split and pruning argument. Earlier rows and the two imported opening searches remain dependencies. The conditional 263-run bound is unchanged.

### 2027-01-01 · 16:13 Toronto · Counting actual rises after the replay

[Note 154](notes/154-terminal.md) · [Updated replay](checks/terminal.js) · [Forward audit](notes/154-forward-audit.md)

The 30 candidates have 120 to 165 exponent-one steps through the first eligible boundary. A violation would need at least 187. The modular screen can therefore be closed directly by counting those steps. This conclusion concerns only the surviving inputs under the stated pruning assumptions.

## 2027-01-01 · 16:28 Toronto · Separating infinite mixtures of affine starting rules

[Proof and limitations](notes/157-mixtures.md) · [Exact checks](checks/mixtures.js)

An auxiliary path between two odd counts bounds the loss from each competing path by a constant. The random-bit argument isolates a coefficient even for an infinite absolutely summable list, giving strict separation in the limiting distance between formulas. Using the fixed-pair law of paper 355 and the density reduction, any counterexample would force observable disagreement between any two distinct fixed mixtures of success tests. The finite checks covered 1,476 forced pairs, 32,768 continuations and 1,024 merger gaps. The required identity for the success label is missing.

## 2027-01-01 · 16:41 Toronto · A common endpoint on an arithmetic progression

[Argument](notes/158-shifted-blocks.md) · [Counts](checks/shifted-blocks.js) · [Passing certificate](checks/shifted-certificate.js)

The one-sided test converts agreement after a fixed number of steps high above the original interval into a guarantee that its starts reach 1. The proof of the sharp miss scale uses the local times of the odd-count difference from Note 157 and a chain of neighboring exponents. In a separate exact replay 262,144 shifted starts merged by step 21,168. This recovers a known range. The missing result is existence for arbitrarily wide blocks with the required low bits.

## 2027-01-01 · 16:45 Toronto · Reconstructing successes from a change at 5

[Conditional argument](notes/159-visit-five.md) · [Finite controls](checks/visit-five.js)

With 5 made absorbing, compare visits before a common deadline at three nearby points of a translated block. Subject to the varying-parameter pair law and the delayed residue estimates, a ratio of disagreements recovers the original reach-one label of every fixed offset as the scale tends to infinity. An exhaustive scale-four test incorrectly flags 2 if the threshold is applied early. No effective onset or proof of convergence for all starts follows.

## 2027-01-01 · 16:58 Toronto · Steering a whole family of paths together

[Proof](notes/160-steering.md) · [Construction and replay](checks/steer.js)

The working linear-length construction merges all formulas $3^j u+b$ with $0\le j\le R$ and $|b|\le2^R$ by choosing $O(R)$ low bits. It gives exponential growth in the fixed odd-step block capacity and turns the quadratic typical scale in Note 158 into a linear scale for the first passing shift. The finite implementation uses greedy choices. A replay for the same 262,144 starts passed with 416 free bits. No bound on the longest stopping time for arbitrary widths follows.

## 2027-01-01 · 17:12 Toronto · Setting both the destination and the clock

[Working proof](notes/161-land-blocks.md) · [Replay](checks/land-blocks.js)

Extending the digit estimate in Note 106 to progressions and balancing the counts after Note 160 gives exponentially long first-arrival blocks at every sufficiently late ordinary time, uniformly over targets prime to three. The note bounds the number of disjoint blocks, gives matching exponential rates for individual starts with about one odd departure per three ordinary steps, and treats a prescribed starting interval separately. Direct replay checked all 24,576 starts in six examples. The same reasoning would direct blocks to a hypothetical counterexample, so this cannot establish universal convergence by itself.

### 2027-01-01 · 17:20 Toronto · All first mergers at a fixed odd budget

[Deadline and late-clock count](notes/161a-merger-census.md) · [Two searches and ordinary inverse checks](checks/merger-census.py)

For adjacent starts, a nonzero integer difference after scaling by the two odd counts bounds every run of simultaneous halvings before counted merger. This gives a quadratic deadline in the odd budget, independent of width. Combining the resulting finite list with the fixed-merger method of paper 307 gives eventual polynomial counts on clock residue classes, including a disjoint packing version. At budgets 9, 10 and 11 the maximum widths are 25, 25 and 26. Two searches agreed through budget 11 and 16 ordinary inverse-tree tests matched the predicted second difference. The clock threshold depends on the budget. No prescribed start is forced to reach 1.

## 2027-01-01 · 17:20 Toronto · Exact digit matrices

[Working proof](notes/162-digit-matrices.md) · [Finite-field checks](checks/digit-matrices.js)

An invariant scalar digit-matrix product over any field is constant. Carry calculations and a finite span test give a linear dimension lower bound for any cutoff with both reach-1 labels. The binary bound is $4d+2>L$. The checker tested 3,278 representations across five bases, including five delayed changes. Other uses of finite matrices remain possible.

### 2027-01-01 · 17:22 Toronto · Scores with a fixed separation

[Note 162 §5](notes/162-digit-matrices.md) now treats bounded real scores separated from the threshold by a fixed positive gap. A finite table of prefixes and continuations, with a volume bound in its row space, forces unbounded dimension if both labels occur. The matrices may vary by cutoff. No growth rate for this version is claimed.

## 2027-01-01 · 17:31 Toronto · Rank, approximate scores and zero tests

[Working proof](notes/163-digit-tables.md) · [Finite tests](checks/digit-tables.js)

Compressing a table at a point where deleting either boundary preserves its rank would extend the labels far enough to use Note 162. This gives quantitative rank bounds in the event of a counterexample. A minimum-rank product and an exact-length span argument exclude zero versus nonzero tests in any base with bounded dimension. For signs alone the note gives two sufficient recurrence conditions. Reconstruction and span checks passed over the field of two elements.

## 2027-01-01 · 17:33 Toronto · Superlinear time to meet with equal counts

[Construction](notes/164-slow-mergers.md) · [Integer certificate](checks/slow-mergers.py)

A delay in the relative positions of two adjacent paths repeats for as many rounds as desired. At each sufficiently large exact odd count $J$ the first counted meeting can take order $J\log J$ steps or more. The certificate covers 19,683 differences. Three ordinary and shortcut replays agreed with the predicted dates.

## 2027-01-01 · 17:38 Toronto · Strict signs in two dimensions

[Working proof](notes/165-two-coordinates.md) · [Checks](checks/two-coordinates.js)

The two-dimensional argument uses an invariant cone when there is no common invariant line and affine maps when there is one. It does not require uniform separation from zero. The proof concerns a single representation across all lengths.

## 2027-01-01 · 17:44 Toronto · Separating many columns at a fixed digit length

[Conditional argument](notes/166-separated-columns.md) · [Checks](checks/separated-columns.js)

For a binary orbit label with intermediate density, the separated-scales input leads to a linear lower bound on the real rank needed to classify by sign, even with errors. The argument works in any fixed base and allows varying digit matrices. Finite checks use visits to 5. The implication for visits to 1 assumes a counterexample and the cited density result.

### 2027-01-01 · 17:49 Toronto · Exact adjacent-pair deadlines and the count gap

[Sharper bound and exact recurrence](notes/164a-pair-deadlines.md) · [Integer checks](checks/pair-delay.py)

Telescoping the signed difference gives a new deterministic upper bound for first counted mergers, with a quadratic coefficient of half the base-two logarithm of three. A genuinely quadratic delay requires a count gap of order the odd budget. The complete recurrence on signed differences obtains exact maxima up to budget 18, reaching 112 shortcuts there. The uncompressed low-bit search independently agreed through 11, and all 18 maximizing positive pairs were replayed on both clocks. The upper and lower asymptotic bounds remain separated. No result about universal convergence follows.

## 2027-01-01 · 17:50 Toronto · Removing the external two-path estimate for exact signs

[Working proof](notes/167-scale-ladder.md) · [Checks](checks/scale-ladder.js)

For nonconstant invariant labels, a compression of all sufficiently large digit tables would force column agreement precise enough to compare labels across scales. Summable errors give a binary limiting profile. Rotation by the logarithm of three forces that profile to be constant, contradicting the lower supply of both labels in Note 106. The proof uses Notes 106, 157 and 158. Compared with Note 166 it loses a logarithmic factor, a guarantee at each individual length and the fixed error allowance. The same obstruction applies to visits to 5 regardless of universal convergence.

## 2027-01-01 · 18:04 Toronto · A weighted tripling test for one exceptional orbit

[Working proof](notes/168-tripling-series.md) · [Checks](checks/tripling-series.js)

For every nonconstant invariant binary label, sum over positive $v\equiv5\pmod6$ where $v$ and $3v$ differ in a specified direction. Weight $1/(v(\log_2 v)^p)$ gives divergence for $p\le1/2$ and convergence above it. The argument combines one-path averaging on small intervals with the directed paths of Notes 069–071. It avoids a two-path asymptotic assumption. A quantitative version gives a uniform lower bound on cuts of a finite graph over very large windows. The visit-5 control through 6,291,456 shows why this alone cannot detect escape. The reach-1 series at the threshold remains undecided.

### 2027-01-01 · 18:04 Toronto · A spectral compactness obstruction

[Octave rotation and spectrum](notes/167a-octave-spectrum.md) · [Reproduction](checks/scale-spectrum.py)

Without any matrix hypothesis, the working pair-merger estimate gives uniform coarse equidistribution of a binary orbit label in logarithmic octaves. Using the positive lower predecessor density result, a nonconstant label must retain variance while its low Fourier energy vanishes through a growing frequency cutoff. A single strongly convergent subsequence of the reach-1 profiles would therefore settle the conjecture. Synthetic resonant profiles show why rotation estimates by themselves cannot prove compactness. Exact integer partitions and numerical integrals passed on five octaves of the visit-5 control. No Lean verification or universal convergence is claimed.

## 2027-01-01 · 18:10 Toronto · The lower bound survives arbitrary colors on heads

[Working proof](notes/169-head-network.md) · [Checks](checks/head-network.js)

The large window of Note 168 can be represented on at most $k^{43}$ vertices by stopping at the first tilted minimum and discarding pairs with a large endpoint. The capacities still require a much larger enumeration. The proof combines the progression estimate in Note 161 and the meeting estimate of Note 167 to remove those endpoints uniformly for every cut. A 2,621,440-pair experiment gave 47 retained nonloop edges even though all sample paths reached 1. The next target is an upper bound on capacity leaving the class of 1 after adding ordinary connections between heads.

### 2027-01-01 · 18:16 Toronto · A disjoint budget for odd departures

[Branch-density argument](notes/168a-branch-budget.md) · [Exact checks](checks/branch-budget.py)

Unused inverse branches of an escaping ray have disjoint basins. The uniform unit lower-density estimate bounds the cumulative odd reciprocal loss by the density of its component, sharpened by subtracting the starting basin's lower density. Combined with the weighted law of Note 116 this gives a quadratic bound on the discrepancy between the total escape density and its reciprocal-product remainder, improving the prior exponent of about 1.05. A finite one-sided success certificate and a cycle-defect bound use the same allocation. The exact checks passed through 262,144 starts on five paths, including the single periodic-entry exception. The density inputs are explicitly retained as dependencies; no Lean build, zero-density proof or counterexample is claimed.

## 2027-01-01 · 18:22 Toronto · Repeating a parity count at its endpoints

[Argument](notes/170-tilt-count.md) · [Exact checks](checks/tilt-count.py)

Using Note 155's weighted inverse-word estimate in six successive inequalities bounds the original head count through $X$ by $O(X^{0.97181})$. The vertex cutoff in Note 169 drops from $k^{43}$ to $k^{36}$. A different tilt permits $k^{23}$ for its own heads. The bound on tilted minima, combined with inverse cost, gives a finite sum of visitor probabilities weighted by the minimum size at each level raised to 1.0375. This uses no exponential growth assumption. The integer checks reproduce 32,766 path counts and the numerical margins. The analytical inputs remain working proofs. We have no contradictory lower bound.

### 2027-01-01 · 18:26 Toronto · Exact odd-budget merger mass

[Independent audit and argument](notes/164b-budget-mass.md) · [Exact census](checks/pair-budget-mass.py)

A forward event-layer census independently recovers Note 164a's 18 maximum clocks and extends them to 129 and 132 shortcuts at budgets 19 and 20. It counts every minimal fusion cylinder at each common odd count and weights it by its binary length; at count at most 20 the exact natural density is approximately 0.455135451. A finite-cut reflection-principle argument gives an independent lower bound on the complementary mass, and a binomial concentration comparison transfers a sharp time-tail law to the odd budget conditional on the cited external law.

**Checks.** 4,050,613 compressed states, 7,945,755 non-rejected event edges, exact mass conservation, and 20,946,930 uncompressed nodes through budget 11. The original backwards routine agrees on the two new maxima and both positive witnesses replay. The 28-odd-event frontier passes exact mass conservation and its bound at budget 20 is below the calculated tail.

**Gap.** This does not show that any specified pair fuses or that either path reaches 1. Leen's original sharp-tail paper was not directly accessible; no Lean build or universal convergence is claimed.

### 2027-01-01 · 18:26 Toronto · A uniform gap for the distinct-visit product

[Explicit packing bound and moment test](notes/170a-distinct-score.md) · [Exact certificate](checks/distinct-score.py)

Counting only odd sites, minimizing the distinct-path packing recurrence over three height shifts and summing reciprocals by parts proves a uniform logarithmic-loss upper bound below 0.214 for sites above 2^71. Combined with the published verification through that height, the product taking every visited odd site exactly once is at most 3/4 on success and above 4/5 on either kind of failure. A finite first-hit graph and the individual basin-density input give a limiting moment test equivalent to Collatz, with a uniform truncation bound; a disjoint-branch budget also yields a quadratic loss estimate including hypothetical extra cycles. The rational inequality is checked through level 512 with an analytic tail, two independent binomial formulas and parity enumeration through length 12. Exact finite laws and ten distinct trajectories passed, with census cutoffs 65,536 and 262,144. The external large verification and density inputs were not independently rebuilt. The needed moment upper bound remains open.

### 2027-01-01 · 18:38 Toronto · Packing odd units on a finer grid

[Accelerated-map proof](notes/170b-odd-unit-packing.md) · [Exact certificate](checks/odd-unit-packing.py)

A fixed odd-index shift injects the low images of distinct odd-unit sites, while a residue count bounds the high ones using both the valuation budget and the modulus-three restriction. The empty verified range initializes a finer height grid. Three exact bootstrap passes tighten the uniform logarithmic-loss bound from 0.214 to below 1/12 and raise the distinct-visit failure-product threshold from 4/5 to 23/25; any hypothetical additional cycle has shortcut defect below 0.121, independent of period. The certificate passes 1,584 direct residue/interval checks and 1,811 packing comparisons on 35 ordinary high segments, plus exact rational tail and logarithm checks. The published verification threshold is an input, not a local replay. No density assumption is needed for the packing result; the moment test still lacks its decisive upper bound and no formal verification or solution is claimed.

## 2027-01-01 · 18:40 Toronto · Six missing dates and the width for full coverage

[Exact arrival windows](notes/171-arrival-window.md) · [Integer checks](checks/arrival-window.py)

For first arrivals from units with exactly j odd moves, an affine correction and a rotation modulo a power of three give an exact repeating count for every unit target. A cyclic shift argument proves the order of its mean. With the inverse entropy and signature estimates, the width needed to cover every late date has exponential rate κ − log₂ 3 per odd move. At the critical exponential scale the occupied fraction tends to zero and multiplicities on occupied dates grow on average. Above it there are many increasing right inverses defined simultaneously on all positive units.

**Checks.** 78 coefficient tables, 131,070 forward inputs, 6,960 date comparisons and direct replay of the six missing dates for the eight-odd-step example all passed.

**Gap.** The profile is the same up to rotation for every unit target. These tests cannot distinguish a hypothetical failing destination from 1. The optimal polynomial correction to the width remains open. The asymptotic entropy inputs were not formally verified.

## 2027-01-01 · 18:45 Toronto · The plus and minus rules under one time shift

[Proof and control](notes/172-shifted-times.md) · [Checks](checks/shifted-times.py)

For any finite family of the arrival counts, changing the sign of the added one translates the late-time sequence by a single shift, even with multiple targets and time lags. The minus rule has a known extra cycle. At width one and odd count j ≥ 2, the signs have disjoint supports of four dates per period. The smallest absolute matching shift through depth J is exactly 3^J, so no single integer shift works at every depth. Two odd targets admitting simultaneous width-one arrivals at arbitrarily large depths must coincide.

**Checks.** 177,120 comparisons of shifted counts, 7,200 direct candidate checks and 8,978 ordered target comparisons passed.

**Gap.** The obstruction applies to translation-invariant statistics of this family. The absolute phases distinguish the signs but do not force any target to reach 1.

### 2027-01-01 · 18:49 Toronto · One loss budget across all failing components

[Collective packing proof](notes/170c-collection-packing.md) · [Exact certificate](checks/collection-packing.py)

One escaping ray per component together with every extra cycle forms an injective collection; one arbitrary representative per component instead has controlled multiplicity only at the cyclic targets. The revised grid and analytic infinite tail bound the combined logarithmic losses of all extra cycles and selected unit escaping rays by 1/12, and the sum over components of their supremal distinct-visit losses (arbitrary starts) by 11/40. In particular the sum of every hypothetical cycle's shortcut defect is below 0.121, not merely each defect individually. A finite family whose observed reciprocal products multiply to at most 3/4 cannot consist of disjoint failing components. The checker verifies short odd cycle counts through 1024 at the verified minimum, 17,136 synthetic tail/cycle multiplicity cases and the exact rational grid. This uses the published verification and Note 170b, not density assumptions, and does not establish that there are no failures.

## 2027-01-01 · 18:48 Toronto · Counting distinct images at specified times

[Forward comparison and inverse lower bound](notes/173-image-times.md) · [Rational and trajectory checks](checks/image-times.py)

An elementary argument restarts groups of paths on shorter translated intervals. A walk estimate controls the paths that never restart. This gives explicit time coefficients for eight rounds and a uniform bound at all rounds, including a summable endpoint estimate over an infinite selection of distinct records. The inverse result of Note 171 gives an interval of unit targets in the image. At twice the input bit length the lower and upper exponential rates are at least 0.93076888 and at most 0.95504285 respectively.

**Checks.** Rational enclosures for all eight parameter pairs, 98,298 starts, 162 restart groups and three translated intervals covering 34 complete unit windows each passed.

**Gap.** The cited Plasma manuscript gives a better eventual exponent with an unspecified time multiplier. Our clock estimates do not force every path to meet the path from 1. Whether the lower rate at twice the bit length is sharp remains open.

## 2027-01-01 · 18:57 Toronto · A destination that follows its own path

[Proof and finite comparison](notes/174-moving-window.md) · [Exact checks](checks/moving-window.py)

The width-one arrival test at the current site of the path with the observed odd count added to the initial count loses the fixed-target symmetry. On the plus rule the number of simultaneous hits through M is at most logarithmic, uniformly in the choice of initial date. Any eventually periodic plus path has order iterated logarithm for the maximum. The minus fixed point has all M+1 hits simultaneously.

**Checks.** 17,424 direct trajectories, 5,442 separated hit pairs and exact optimization through level 512 passed after correcting a lifted-modulus error in a test and excluding a nonunit from the starting sample.

**Gap.** The two signs now behave differently. The cycle argument applies to every positive plus cycle, so it does not exclude another one. No lower or upper bound incompatible with eventual periodicity is established for an actual start.

### 2027-01-01 · 19:01 Toronto · Finite mean minimum and summable moments

[Strict-arrival branch argument](notes/174a-minimum-resolvent.md) · [Exact finite controls](checks/minimum-resolvent.py)

Disjoint strict arrivals at the unused predecessors of suffix minima give a uniform inverse-linear lower tail for the actual minimum if any escaping component exists. Each additional cycle also contributes a fixed positive amount to the mean minimum. Consequently a bounded mean orbit minimum, an o(1/Y) fixed-barrier density, and summability of the distinct-product moments are each equivalent (with the specified density inputs) to eventual periodicity of all starts with only finitely many cycles. The moment criterion follows from near-endpoint mass of escaping rays and a uniform contribution to the harmonic moment sum per cycle. Exact minimum-record, spare, product and prefix controls passed at 32,768 and 65,536 starts, with finite paths stopped at their recorded terminals. This is a finite-cycle reduction, not exclusion of every extra cycle; neither required upper bound is established, and the analytic density inputs were not formally rebuilt.

### 2027-01-01 · 19:11 Toronto · Fractional resolvents and a power-law component budget

[Working deductions](notes/174b-fractional-resolvent.md) · [Integer and rational controls](checks/fractional-resolvent.py)

The full-duration case of Note 126 and the uniform strict-arrival count of Note 108 give an $O(Y^{-0.091})$ actual-minimum tail uniformly in the starting range, and hence finite fractional minimum and inverse-product-deficit moments for every exponent below 0.091. The distinct-product moment upper bound is $O(k^{-0.091})$; a floored finite-target approximation has a uniform error tending to zero even for the singular fractional resolvent. The same small-tilt heads pack one entire distinct orbit per component by recording earliest arrival dates. Thus the number of components whose supremal logarithmic loss is at least h is $O(h^{-0.909})$, improving the power in the collective budget of Note 170c (not its numerical constant). Checks passed on 8,192 complete paths, 8,192 finite segments, 98,304 cutoff comparisons, 256 fractional binomial controls and synthetic first-hit graphs. The analytic inputs are working proofs, the constants are ineffective, and no Lean replay or proof of convergence follows. The gap between the fractional and first moments remains open.

### 2027-01-01 · 19:22 Toronto · The joint minimum clock and signed root flux

[Working proof](notes/174c-minimum-clock.md) · [Exact controls](checks/minimum-clock.py)

The uniform residue-event estimate cancels signed cell weights over all exact first-entry times, odd counts and destination labels simultaneously on high shells. Summable sources then give a binomial odd-count law at each late shortcut layer, jointly with the limiting actual-minimum labels (also in the fractional minimum-weighted norm below exponent 0.091). The proof recovers the total mass K by a direct harmonic identity. Summing the sources with bounded minimum weights gives an ordered signed correction equal to K times the weighted minimum mean plus a nonnegative root flux for increasing weights. At the capped first moment the flux alone grows at least logarithmically in the cap for each escaping component. A bounded signed correction would give the finite-cycle reduction, but no such upper bound is obtained. Compared the recent December antichain manuscript of Long, whose scalar first-entry law is prior work. Replayed 1,124 exact first-entry records, checked signed convolutions through depth 14 and finite forward-closed graph controls including modified additives. The analytic inputs remain working proofs, early sample count distributions are far from their asymptotic shape, and no Lean replay or solution is claimed.

### 2027-01-01 · 19:35 Toronto · A signed adjacent-odd comparison for high minima

[Working deductions](notes/174d-minimum-adjacency.md) · [Exact controls](checks/minimum-adjacency.py)

Using the strict-head estimates of Note 108 gives uniform relative empirical domination by the limiting mass for any set of unit minimum labels. The dyadic regrouping of Note 174c's signed source becomes the difference of minimum indicators at the neighboring odd starts 3v+2 and 3v, weighted by 1/(3v). The exact remainder is controlled at each unit label by its density divided by the label, hence has finite first absolute moment. At high thresholds the signed comparison is positive whenever the high-minimum tail is nonempty, and its product with the threshold bounds below the number of escaping components whose minima are below that threshold. An upper bound of the opposing sign along unbounded thresholds would imply the earlier finite-cycle reduction, but is not established. Compared relative basin-density estimates and related antichain results in recent manuscripts. Replayed classical and modified-additive finite paths (8,192 seeds each), 24,576 exact dyadic terms and 16,384 first-entry dyadic checks. The infinite analytic inputs are working proofs; no Lean replay, independent full verification or resolution follows.

### 2027-01-01 · 19:45 Toronto · Relative head transport and a fixed ternary bias

[Working deductions](notes/174e-head-flux.md) · [Exact controls](checks/minimum-head-flux.py)

Strict arrivals at successors of tilted heads overlap at most 22 times: a stronger tilt and the original head inequality bound the spread of their arrival dates. This controls the entire incoming root reciprocal measure by the actual-minimum law, including nonunit roots, and makes the signed adjacent-odd tail and its absolute label variation comparable to the minimum tail. The same transport controls reciprocal head weight, so the clipped digit estimate at exact strict-arrival dates gives a uniform relative approximation to the signed source on arbitrary high-minimum tails. For large heads the local coefficients converge uniformly to a continuous zero-Haar-mean function of ternary digits. Unbounded actual minima therefore require a uniform positive discrepancy from uniform residues at one fixed (not yet effective) power of three, at every high threshold. Relative equidistribution of these selected heads would yield a finite-cycle reduction; ordinary absolute-error mixing does not establish it. Compared Long's recent antichain theorem and the Plasma strict-arrival input. Exact checks passed on heads and arrivals from 16,384 seeds per rule (including 469 modified-rule overlap pairs), 573,054 coefficient residue vertices and 8,629 large lifted vertices. The density and mixing inputs remain working proofs, no formal replay or independent full verification was available, and no resolution is claimed.

### 2027-01-01 · 19:59 Toronto · The small inverse-ratio tail and its pointwise limitation

[Working proof and enclosure](notes/174f-reverse-gain-tail.md) · [Exact controls](checks/reverse-gain-tail.py)

For the reciprocal q of the maximum legal inverse gain, the known squared-gain tilt gives the quadratic Haar upper tail. A stopped potential has expected accumulated pre-crossing mass at most six; this bounds the mean affine intercept at the first crossing by 7/3. Concentrating its clock in a square-root-logarithmic window and counting distinct lifted integer endpoints bounds overlaps and gives the lower tail of order h²/sqrt(1+log(1/h)). The exact first-crossing residue union and an analytic remainder enclose the coefficient-shrinking probability at h=1 between 0.4674 and 0.474, leaving strictly between 28.9% and 29.89% of ternary units safe even at unlimited depth. Reproduced the orbit-union transfer of the November inverse-gain work with an explicit error uniform in h; the stronger working image bound further improves its exponent. A failing orbit from its component minimum n obeys n≤zq(z)<25n/23 along its forward path; no escape is equivalent to the pointwise limit G(z)/z→0, conditional on the distinct-path bound. The finite-integer transfer is much too weak at the required inverse-height scale. Reviewed rStation 177, 178, 185 and the December record-inverse manuscript; no priority claim. Exact controls passed 4,253,217 final-depth recursion states, 3,331 two-way witnesses, 2,187 independent residue checks, 27,219 tilted states, and 360 orbit-union comparisons. No Lean replay, independently verified complete proof, or resolution.

### 2027-01-01 · 20:12 Toronto · Uniform local gain tails and all-order witness control

[Working proof](notes/174g-reverse-gain-overlap.md) · [Exact controls](checks/reverse-gain-overlap.py)

A squared-gain tilted potential has a uniform exponential budget tail. Extend Note 130's cylinder-overlap argument by cutting each competing witness at the conditioned witness's odd grade: distinct lifted odd endpoints lie in a short interval, and the fresh conditional continuation expectation decreases geometrically with the prefix clock. This removes Note 174f's logarithmic loss and gives explicit relative two-sided quadratic Haar tail bounds on every ternary cylinder of precision p whenever D≥(3/2)^p. Ordered compatible tuples yield all-order retained-count moments and a stretched-exponential conditional tail for the number of all first crossings. The weighted crossing law agrees exactly with the biased ternary prefix law through precision p; the high-gain conditional mass is comparable on growing-precision classes, including small biased masses. The global quadratic lower and stronger global/fixed-class asymptotic are prior results (rStation 207, 219 and discussion 94); credited explicitly, with the latter attachment unavailable for full replay. Exact checks passed 118,978 crossing words, 1,145,798 prefix states, 2,484 conditional moment inequalities, 56,876 prefix/group endpoint records, 132,860 tilted digit convolution terms and 7,317 stopped-potential states. This is not pointwise control of G(z)/z or a cycle exclusion; no Lean replay, independent complete verification or resolution follows.

### 2027-01-01 · 20:25 Toronto · Positive-center gain trace and a pure ternary escape criterion

[Working proof and external axiom audit](notes/174h-integer-gain-transport.md) · [Exact controls](checks/integer-gain-transport.py)

At any actual positive integer center the cut's affine intercept budget is bounded by three times the center divided by the gain threshold, with no precision restriction. Thus whenever no early crossing is possible the relative local tail comparison holds for arbitrary p; at threshold D=z the lower constant is 4/297. Squared-gain digit densities divided by odd target squares form an exact substochastic forward transport, with finite initial mass Z₂ and explicit accumulated loss. Summed integer-centered densities weighted by inverse cubes are finite; conditional moment differentiation at every positive integer follows. The trace M_p decreases to zero exactly when no orbit escapes (the distinct-path reciprocal sum is finite by an elementary parity packing argument, requiring no finite verification). For the least positive odd representative a_p of a ternary residue modulo 3^p, the scaled probability 3^p π(G>a_p) lies between (4/297)M_p−1/(2·3^p) and M_p. Its tending to zero is equivalent to no escape, but the required correlated small-representative bound is not proved; additional cycles also remain. Credited the center-1 argument of rStation 177 and inverse operator in 200. Exact replay passed 14,762 backward recurrence terms, 16,410 forward/endpoint records, 93,312 periodic trace terms, 38,326 positive cut replays, 4,093 late upper inequalities, 1,968 finite-event comparisons and 264,192 bounded-source trace updates. Audited an external claimed Lean solution: its declared structural certificate is false at 2^101−1, as the first 200 classical steps alternate parity, verified exactly. This refutes that axiom, not Collatz. No local Lean replay or independently verified resolution.

### 2027-01-01 · 20:36 Toronto · Constant correction mark and a full-conjecture trace criterion

[Working proof](notes/174i-marked-gain-trace.md) · [Exact controls](checks/marked-gain-trace.py)

A locally reproduced certificate gives correction product below 39/10 on arbitrary distinct high segments above 2^20 (three exact odd-unit grids), and at most 63/50 before first arrival at 1 for every odd start below that barrier. Hence distinct consecutive odd departures above 1 have correction below five, without assuming the large published verification. A legal inverse word with real intercept above 4/5 of its odd target greater than 1 therefore certifies an extra cycle, and any extra cycle eventually supplies such a mark. Add the weighted dissipation at marked targets other than 1 back to Note 174h's decreasing trace. The combined decreasing nonnegative limit is between (9/50)^2 times the sum of inverse-square weights of failing odd starts and that sum itself, detecting both escape and extra cycles. Marked dissipation has an exact tilted affine-word expectation: at most the canonical odd representative can carry a mark. Finite-source omission is bounded uniformly in depth. Credited Wang's December 27 depth-dependent cycle mark and corrected Note 174h's attribution for Weaver Paper 9/v2 §8.1 fixed-integer trace and summability. Reviewed the scope of Wang's linked Lean verification (not replayed). All 27,555 grid points, 524,288 bounded odd seeds, 832,481 new finite edges, 111,972 inverse endpoint checks (55,986 extra lifts), 264,192 bounded-source trace updates and 903 synthetic graph updates passed. The synthetic cycle is not a Collatz cycle. The combined trace's zero limit is the missing theorem, not proved by these identities or finite checks; no independently verified resolution.

### 2027-01-01 · 20:47 Toronto · Odd-accelerated finite Hankel return criterion

[Working proof](notes/174j-odd-hankel-return.md) · [Exact controls](checks/odd-hankel-return.py)

Adapted Wang's December 30 consecutive shortcut-state recovery theorem to consecutive odd states. If an observed N-step odd prefix from x has central rational Hankel rank k≤d and m distinct halving valuations, then N≥max(2d, binom(d+m,m)) and 2^(N−d+1)>(x+1)3^(d−1) force actual eventual periodicity and a first repeat by m^k. The width-k kernel recovers the exact preperiod and period. The proof propagates the m-factor branch identity in a symmetric-product recurrence space, extends identical branches from m+1 affine copies, and removes rational dilation modes via monic reciprocal factors over the 2-local integers; this accommodates arbitrary observed valuation sizes and characteristic roots. A supplied 2-integral monic recurrence needs no magnitude test. A hypothetical nonperiodic orbit with at most M≥2 distinct valuations consequently has liminf k_N/N^(1/M)≥(M!)^(1/M). Compared with Weaver Paper 106/v1 and inspected Wang's pinned proof and linked Lean verification index (not locally replayed). Exact diagnostics passed 145 qualifying longer prefixes, 3,072 short central-rank tests (30 qualifying), 16,739 branch assignments, 419 rational factors, 2,933 backward congruences, 1,280 wrong-valuation tests and 7,680 later denominator updates, plus 36 product-space controls. The rank/length hypothesis is not established for arbitrary starts, and this is not a cycle exclusion. No independent proof or Lean verification of the extension yet; Collatz unresolved.

### 2027-01-01 · 20:56 Toronto · Unrestricted logarithmic odd-state Hankel rank growth

[Working proof](notes/174k-odd-rank-growth.md) · [Exact controls](checks/odd-rank-growth.py)

Remove the bounded-alphabet and characteristic-root restrictions from a weaker, but universal, rank obstruction. For a fitted recurrence of degree l≤d on a central-rank-≤d prefix, the primitive integral coefficients are bounded by signed initial Hankel minors, at most d!(x+1)^d(3/2)^(d²). Solving the nonzero-constant core backwards bounds every interior valuation by B_d=floor(log₂(8d·d!·(x+1)^d·(3/2)^(d²+d−1))), quadratic in d for fixed x. More than B_d distinct starts sharing d−1 branches must continue identically throughout the fitted common interval by affine interpolation; integral differences then force a repeat once the common valuation total exceeds the source-size bound. Counting inexpensive words using the exact division budget gives a finite observed-repeat criterion and, for *any* hypothetical nonperiodic orbit, liminf k_N/ln N≥1/f(log₂3)≈0.95819, where f(t)=t ln t−(t−1)ln(t−1). No restriction on roots or valuation alphabet. The rank-two family from 2^(N+1)−1 proves no rank-only finite return threshold can omit source magnitude. Compared Wang's pinned finite profile and Weaver Paper 106/v1, checked Schmidt's primary repeated-root zero bound (not used) and distinguished rStation 410's channel ranks. Exact controls passed 640 central ranks, 243 fitted continuations with separate Bareiss cofactor checks, 4,906 interior valuation bounds, 46 distinct lifted periodic-word prefixes failing the selected source test, 126 rank-two distinct prefixes, 5,389 affine assignments, 2,500 word counts, 5,345 division-budget identities and six qualifying finite repeat certificates. No Lean replay or independent complete verification. The result gives a lower rank bound, not the universal upper restriction that would be needed for a contradiction; nontrivial cycles also remain. Collatz unresolved.

### 2027-01-01 · 21:08 Toronto · Odd-state rank obstructions under irregular sampling

[Working proof](notes/174l-sampled-rank-obstruction.md) · [Exact controls](checks/sampled-rank-obstruction.py)

Extend Notes 174j–k to arbitrary increasing odd observation times t_i starting at zero. If all gaps belong to a fixed finite set B and λ=limsup t_N/N, a hypothetical nonperiodic orbit has liminf k_N/ln N≥1/Γ_B(α λ), with α=log₂3 and Γ_B(u)=inf_{0<z<1}[ln Σ_{b∈B}(z/(1−z))^b−u ln z]. For fixed stride ℓ the constant is 1/(ℓ f(α)), strengthening the constant from Wang's sampled-height bound. With unbounded gaps but finite λ, liminf k_N/ln ln N≥1/[f(α λ)+(α λ−1)ln2]. Even positive upper sampling density alone forces k_N→∞, ruling out eventual constant-coefficient recurrences for those samples. The proof uses finite recurrence interpolation: two identical block words fix a common formal affine map on all copies, without assuming other actual gap lengths agree. Bounded gaps admit a polynomial-in-rank word-alphabet cap via initial minors; otherwise q different words cost at least Σ_{j≤q}ceil(log₂(j+1)), prohibiting splitting of a sufficiently large group. Generating-function counts and an anchored fixed-word pair prove the quantitative and qualitative results. Distinguished Wang's shortcut-clock condition, Weaver Paper 106/v1 fixed-stride results and Wang's December 28 last-crossings manuscript (abstract/definitions inspected). Exact checks passed 256 sample ranks, 196 fitted prefixes, 4,184 interior block bounds, 2,166 common-tail outputs, 1,023 distinct-word costs, 50 alphabet counts, 660 generating-function and 500 window inequalities, 4,096 affine assignments, and five finite-repeat examples. No independent proof or Lean replay yet; no upper rank bound or cycle exclusion, and no Collatz resolution.

### 2027-01-01 · 21:17 Toronto · Holonomic rigidity with irregular sublogarithmic mean sample gaps

[Working proof](notes/174m-holonomic-sampling.md) · [Exact controls](checks/holonomic-sampling.py)

Extend Weaver's fixed odd-stride holonomic rigidity to arbitrary irregular odd sampling with t_N=o(N ln N), including density-zero schedules. In a polynomial recurrence of order d and top degree D, the leading coefficient residual is polynomially bounded outside a zero-upper-density set: high-cost d-gap tuples are sparse by the actual total division budget, and the number of marked tuples of cost ≤ε log₂ N is O_d(N^ε(log N)^(d−1)), so changing nonidentity common roots contribute o(N) for ε<1. Bell–Nguyen–Zannier 2023 Theorem 1.1(a,b), whose primary v3 statement was checked, then forces the integral residual generating function rational, hence the sample generating function rational. Separately use Schmidt 1999 uniform nondegenerate zero bound including repeated roots after root-of-unity decimation: a nonperiodic orbit with rationally recurrent samples must have a decimated residue class with no identity valuation word, and each distinct word occurs there at most a uniform Z times. Counting compositions forces H_(t_N)≥(N/L)log₂ N−O(N) and liminf t_N/(N ln N)≥1/(L ln3), where L is a common torsion-quotient order multiple. Therefore sublogarithmic mean gaps and P-recursiveness together force eventual periodicity. Positive upper sampling density alone is not enough to apply the residual proof: BNZ's height alternative uses positive upper density, not lower. Exact checks passed 960 local residual cases, 1,197 eventual-constant relations, 38 marked composition counts, 8,073 budget windows, 21,760 formal words (223 odd integer outputs), 420 decimation identities, 48 periodic sample transitions and 3,315 uniform-cap cost calculations. These diagnostics do not establish the two imported theorems; no Lean replay or independent mathematical review. The required P-recursive representation for arbitrary starts is not established, and extra cycles remain unexcluded. Classical Collatz unresolved.

### 2027-01-01 · 21:25 Toronto · Reciprocal affine tails and a binary-cylinder derivative test for escape

[Working proof](notes/174n-binary-tail-derivative.md) · [Exact controls](checks/binary-tail-derivative.py)

Read the squared-gain tilt in forward shortcut parity order: after the initial odd bit its iid bits have odd probability 3/4, and $Q_m=2^m/3^{J_m}$ is the exact likelihood of fair binary source bits relative to that tilt. The reciprocal affine real offset $W_m=1/3+(1/3)\sum_{i=1}^m Q_i b_i$ equals the source-scaled correction at odd departures. Goldie's nonarithmetic critical tail gives constant $1/(3\ln(4/3))$; prove sharp finite-clock exponential cutoff away from the critical drift $\mu=\ln(4/3)/2$ and truncated-mean limit, and adapt Weaver's Paper 9/v2 prefix transition to a fixed binary precision with Gaussian window. The tail-weighted mass of the binary cylinder centered at an actual odd integer $s$, divided by its Haar mass, tends to zero for any eventual cycle and to $C/(r-W(s))>0$ for escape whenever $r>4s$, by the prior distinct-path bound. Thus vanishing at all integer centers for $r=5s$ is exactly an escape exclusion; neither a global tail nor a total-variation estimate gives it. Reviewed Weaver's primary v2 proof, Kevei's renewal statement and general exceedance-time literature; no novelty claim for the general probability results. Exact controls passed 16,383 likelihood/mean rows and source residues, 98,304 integer affine updates, 114,688 word splits, 114,681 tail likelihood checks and 98 TV comparisons. No Lean or independent proof replay. The integer-center vanishing and extra-cycle exclusion remain open; classical Collatz unresolved.

### 2027-01-01 · 21:41 Toronto · Two-sided logarithmic parity barriers sharpen distinct-path packing

[Working proof](notes/174o-prefix-survival-packing.md) · [Exact controls](checks/prefix-survival-packing.py)

For any distinct positive shortcut segment, or forward-invariant set on which T is injective, prove the uniform occupation upper $O(X^a/(\ln X)^{3/2})$ with $a=H_2(\log_3 2)=0.949955527\ldots$, improving the terminal-count logarithmic factor. The negative lift $v-2^m$ bounds every prefix image. Charge violations of each time's threshold by its own fixed-time injection, and choose threshold shifts $R+2\lceil\log_2(1+\min(k,m-k))\rceil$ so their exponentially discounted sum is small. Prove a self-contained centered bounded-walk logarithmic-boundary survival estimate using bounded-exit martingales and induction; tilt to the critical Bernoulli law, split the word into three independent parts, and retain the terminal binomial local bound. This gives the full $m^{-3/2}$ word prefactor without a growing terminal likelihood penalty. The growth consequence is a maximum of the first N distinct sites at least order $N^{1/a}(\ln N)^{3/(2a)}$; the high-height reciprocal tail is $O(X^{a-1}/(\ln X)^{3/2})$. If escape is polynomially bounded with exponent d, its actual parity language must have exponentially many high-odd factors obeying logarithmic barriers and its shift closure supports an invariant measure of entropy at least $\ln 2/d$ and odd-bit mean at least $\log_3 2$. Compared Note 170a, Dubickas/Pham as credited in the October De Jesús preprint, and the November rotation-coding manuscript. Exact controls passed 32,766 exhaustive words, 425,986 prefix lift identities, 19,225 constant-barrier DP counts, 56,437 segment envelopes, 152,928 packing comparisons and 1,778,598 low-image records; also 24,570 moving-barrier words, 2,048 moving DP counts, 18,432 moving packing comparisons and 156,427 fixed-lag records. Existing terminal-only finite envelopes are still tighter at all tested levels (constant through 768; moving combined through 256); the gain is asymptotic. No finite verification assumption, no Lean or independent review; neither escape nor additional cycles are excluded, and classical Collatz remains open.

### 2027-01-01 · 21:53 Toronto · Explicit joint binary–ternary transfer for distinct high targets

[Working proof](notes/174p-joint-high-state-transfer.md) · [Exact controls](checks/joint-high-state-transfer.py)

For the distinct integers in [DM,2DM) reached from starts through M, compare the entire array of binary residues mod 2^b and ternary cylinders mod 3^p with a product of uniform binary bits and the integrated Haar maximum-gain law. Strict inverse gain records reverse to all-positive homogeneous prefixes: a centered three-block ballot estimate yields count $O((1+\ln D)D^{-\beta}2^{at}/(1+t)^{3/2})$ in gain range [D/2,3D], where $a=H_2(\log_3 2)$ and $\beta=0.488077\ldots$. Ancestor-first interval–cylinder subdivision gives joint CRT rounding cost 2^b times the record count, without expansion to the finest ternary modulus when $(3/2)^p\le D/2$. Compare early physical arrivals using an affine-offset strip; last exits from [1,M] filter the late-source pool by flat survival. A fixed-clock image iteration then gives explicit TV ranges: if $D\le M^\epsilon$, $b\le c\log_2 M$, $c<1$, require $\epsilon<(1-a)/(1+a)$ and $\epsilon<(1-a)(1-c)$. A coarse self-contained quadratic-log lower suffices at strict powers; the boundary extension uses Notes 173 and 174g. A true return-clock sandwich gives a Gaussian return limit independent of the retained ternary class whenever the tested forward precision exceeds the drift clock. Credited the prior high-state asymptotic, half-log binary law and Gaussian return results of Weaver Discussion 94 and Paper 219; the revision attachment was not accessible. Also correct Note 174o's scope: its occupation scale follows from Note 173's image estimate even for finite distinct segments; 174o supplies the direct barrier proof and language refinement, not first derivation of that scale. Exact controls passed 4,094 record identities, 562 inverse/forward replays, 43 finite shells, 14,844 point and 73,128 interval-piece comparisons, 10,212 CRT cells, 1,016 L1 comparisons, 82 late-source records, 2,349 late arrivals, 75 union injections and 213,840 return-clock sandwich tests. No Lean or independent mathematical verification. Finite-precision relative arithmetic counts cannot exclude a single exceptional integer center; escape and extra cycles remain open.

### 2027-01-01 · 22:08 Toronto · Every-scale component mixing and strict-sign spectral obstructions

[Working proof](notes/174q-two-sided-digit-mixing.md) · [Exact controls](checks/two-sided-digit-mixing.py)

Every weak component meets every fixed residue class within every sufficiently large relative interval $[X,(1+\delta)X)$, for each fixed $\delta>0$. An elementary residue-preserving inverse loop gives an irrational logarithmic phase mesh for powers of 3; for arbitrary odd moduli the loop uses Monks's progression sufficiency theorem to seed the class and a fixed inverse word to transfer to any target. The shortcut parity identity handles the even part. Simultaneous affine steering of Note 162 then forces any finite family of power-of-3-slope affine forms, including the prefix integer itself if desired, into a specified component within every such interval and fixed residue; this gives both constant sign patterns for every finite family of suffixes under any fixed prefix and trailing word in bases supported on 2 and 3. For strictly signed invariant digit matrices, the continuation column cone cannot be finitely generated; normalized descendants with prescribed trailing words approach both invariant-cone boundaries. An observable model with a primitive nonnegative word and nonnegative reachable rows is impossible for a nonconstant label, and a separate dominant-eigenvalue test on the zero digit forces tripling invariance under its stated nonvanishing hypotheses. Projective recurrence of the word 01 to identity also forces constancy. Reread Note 165 against Note 162; no gap located in the two-dimensional argument. Checked Paper 64 v3, Paper 66 v3 and Monks's primary theorem; no priority claim. Exact controls passed 243 unit lifts, seven phase covers (420 loop steps), 968 inverse-word transports, 600 lists with 8,103 forward replays, and 1,443 mixed-base suffix identities. No Lean available or independent mathematical certification. These are restrictions on hypothetical classifiers, not existence of a correct classifier or proof of Collatz; no escape or nontrivial cycle is excluded.

### 2027-01-01 · 22:17 Toronto · Aligned-block intercept spread and a finite source obstruction

[Working proof](notes/174r-aligned-block-obstruction.md) · [Exact controls](checks/aligned-block-obstruction.py)

For aligned blocks of shortcut length $L$, fix an integer mean odd count $J$ and bounded cumulative discrepancy $|D_m|\le C$; normalize their adjusted integer affine intercepts $U_m=3^{C-D_{m+1}}B_m$ by subtracting the minimum and dividing by the gcd of differences. Write $K$ for the resulting spread (at least 1). The original source yields the rational value of a bounded-integer-coefficient difference series at $z=2^L/3^J$, with height at most $(s+1)3^{L+2C}$. A degree-$d$ linear auxiliary vanishing through order $r-1$ retains uniform control of its first nonzero coefficient, and strict binary valuation beats ordinary integer height when the stated two inequalities hold. Rationality of the formal series forces periodic normalized coefficients, then the bounded discrepancy state recovers the actual parity words and eventual orbit periodicity. In particular degree two gives $2^L>480K^6$ and $(32/27)^L>720K^5(s+1)3^{2C}$ as explicit sufficient parameters. At arbitrarily large scales with $C=O(L)$, the pigeonhole auxiliary bound strengthens this to $\limsup\log_2 K/L <1-\tfrac12\limsup\max(1,J\log_2 3/L)$; every sufficiently large two-type equal-count decomposition is excluded for escape, with no hierarchy, fixed substitution or computability assumption. A finite word with exposed nonzero error and strict remaining precision gives a source lower bound without charging endpoint height. Compared Weaver Paper 103/v1, Discussion 28's four-rule extension, Paper 16/v3 and the recent Collatz Research Record's parity-factor reductions; prior factor-complexity pigeonhole results already cover the naive repeat argument. Exact controls passed 2,046 affine residues, 160 balanced periodic rational controls, 280 general and 240 two-type actual finite paths, 240 leading-valuation and 240 strict-precision certificates, and 105 auxiliary systems. No independent proof or Lean replay. The aligned-block hypothesis is not established for arbitrary starts, and extra cycles are not excluded; classical Collatz remains open.

### 2027-01-01 · 22:25 Toronto · Variable-length dictionary obstruction via shifted intercepts

[Working proof](notes/174s-variable-block-obstruction.md) · [Exact controls](checks/variable-block-obstruction.py)

Remove the bounded cumulative discrepancy of Note 174r: for an actual path partitioned into a finite dictionary with minimal length $L$, minimal odd count $J$ and spreads $R_2,R_3$, shift all inverse maps about one template's periodic anchor and divide the shifted intercepts by their common rational gcd, obtaining signed integer labels of spread $K$. The normalized original source is the binary evaluation of a scalar series whose $m$-th coefficient is the label times $2^{E_m}3^{-D_m}$ with nondecreasing cumulative excesses. A bounded-window factorization of the first nonzero auxiliary coefficient, together with a local gcd and odd-denominator height bound, works even if the cumulative excesses are unbounded and zero labels occur in long runs. Under the explicit two parameter inequalities the constructed degree-$d$ auxiliary vanishes formally; a rational coefficient recurrence has finitely many normalized states, and proportional tails give the exact actual-state quotient $(x_m-c)/(\Delta k_{i_m})$, yielding a repeated shortcut state with an explicit time bound. This proves the spread threshold $\limsup\log_2 K/L<1-\tfrac12\limsup\max(1,J\log_2 3/L)$ at near-equal-length/count scales $R_2,R_3=o(L)$, with no restriction on real gain. For two templates the shift gives $K=1$ unless their anchors agree, in which case the boundary states already repeat. Also a finite-prefix certificate retains the original source, strict precision and no endpoint height. Checked Papers 104/v1, 239/v1, 391, Discussion 28 and Weaver Paper 173/v1; correction of attribution: 173's prior superlinear factor-complexity theorem already implies the qualitative exclusion for bounded-size comparable-length dictionaries, including the two-type consequence of Note 174r. The new content is effective one-scale/finite source inequalities, explicit repeated-state horizon, and growing dictionaries with small normalized shifted spread. Exact controls passed 1,000 anchor identities, four common-anchor controls, 278 periodic rational controls and 2,026 quotient reconstructions, 160 small and 64 long actual finite paths, 64 exact valuation/source certificates, and 96 signed/zero-label recurrence controls. No independent mathematical or Lean verification. No arbitrary-orbit grammar or exclusion of extra cycles; classical Collatz unresolved.

### 2027-01-01 · 22:34 Toronto · Weighted adjacent cycle mass closes the reported q41 nine-clusters

[Working proof](notes/174t-cycle-mass-matching.md) · [Exact controls](checks/cycle-mass-matching.py)

A separate cycle-side audit of the recent Paper 247 shows a way around its proposed extra B_5(126) table row for the remaining q41 cluster configurations at m=169. Under the published convergence floor F=2^71, retain the exact rise weight W_i=F(1-(2/3)^{d_i})/x_i. The alternate predecessor from Note 135 when b_i>=2, and the two b_i=1 cases, yield W_i+W_{i+1}<3/2 for every adjacent pair, uniformly in both run lengths. For an exact small set S={i:x_i<2^80} of size s and M disjoint adjacent small pairs, F Lambda<s-M/2+(m-s)/512. Thus all contiguous nine-clusters cost at most 117/16=7.3125, against the independently enclosed q41 requirement 8.0384<F Lambda<8.0386; no improved floor on the long-arc start is needed. Contiguous clusters through size ten, any size-nine set with three disjoint pairs, size-eight with one, and size at most seven are also excluded. A floor-aware exact weighted cycle-matching recurrence strengthens the reciprocal-mass test in linear many rational operations. Exact controls passed 15,307 actual block pairs, 7,364 alternate joins, 270 matching/brute-force comparisons, all 169 rotations of the nine-cluster and the stated count criteria. Paper 247/v1 §§7,9 reports that C29/C30 leaves only these eight clusters; composition would exclude the whole q41 shape if that reduction is certified. We did not replay C29/C30 or its chain tables, and §8's published certified-input reruns do not explicitly include it; the full m=169 claim remains conditional. Discussion 125 also reports separate q45 progress; Paper 277 does not settle the unrestricted case. No independent Lean check or verification of the external tables/floor. Other cycle shapes and arbitrary escaping paths remain unresolved.

### 2027-01-01 · 22:49 Toronto · Finite-window mass surplus and a single scalar q41 reduction

[Working proof](notes/174u-cycle-window-and-arc.md) · [Prefix replay](checks/cycle-window-surplus.js) · [Exact arithmetic](checks/cycle-arc-reduction.py) · [Exploratory transfer](checks/cycle-floored-transfer.py)

Reread Notes 135,137,138,140 and Papers 206/247. The last-minimum partial-sum principle converts a bound on positively charged prefixes to a uniform bound on **any** finite segment. Replayed 1,480,593 direct-progression visits and refined the 20 largest surplus nodes by 149 exact terminal-rise congruences: half-slope rise-weight surplus <=0.735547. Independently represented by affine additive terms, the 1,237,216-visit half-slope search gives log-mass surplus <=0.720867, and the 37,038,720-visit slope (7/15-1/F) search gives <=0.946267 (improving Note 138's 11/4 finite-window constant). These bounds close every contiguous exact-small cluster through size 14 at m=169,q41, plus size 15 with one boundary floor 2^75. A separate purely analytic reduction using Note 174t shows that all surviving exact-small sets have at most 161 total high-gap sites and no gap >159. On Paper 206's certified finite-grid chain with max height 2^34, windows <=7, outward D in [1.58,1.59] and rounding <=1, crossing 2^40 forces pure geometric tail growth. Consequently the **single scalar** certificate sum_{t=0}^{159}Y_t(80)<=3K/2, plus Lemmas 4.2/4.7, implies every arc decomposition has odd-count upper/K<0.951, closing the entire q41 shape without C29/C30, high-branch/root-floor checks or B5(126). Paper 247 §7 reports a long-arc ratio near 1.0536, suggesting the scalar has ample slack; its verified extended table archive was not obtained, so (A) is **not independently certified** and full exclusion remains conditional. Run-type charge DP matched 180 exhaustive binary assignments; exact one/two-rise interval transfers matched four small brute checks and the 64-split relaxation did not close size 13, weaker than positive-prefix mass. All scalar/rational tests passed; no independent human/Lean or external table verification. Underlying convergence floor and 3-adic cap explicit. Other cycle shapes and unbounded escape remain open.

### 2027-01-01 · 22:58 Toronto · Independent q41 chain certificate and q43 root-floor bootstrap

[Note](notes/174v-cycle-chain-certificate.md) · [Independent checker](checks/cycle-chain-certificate.py)

Retrieved the public Paper 206/v1 supplement ZIP and verified the two rise-table file hashes against its manifest. A separately written 160-bit outward fixed-point chain, with exact rational log enclosures, gives S160(80)/K41=1.053586580680369 and integer upper 81855372275073529812 <3K41/2, discharging the scalar premise of Note 174u. Its all-mask argument now excludes the m=169,q41 shape **conditional on published table validity, convergence floor and incoming-climb theorem**, with complete arc-count bound/K<0.667210 and no B5(126), C29/C30 or prefix census. Universal-only chain ratio 6.64884 does not suffice. Independently replayed the score and descent to <=2^71 of all 439 listed hits (382 in seven cycle-only lists plus 57 extra); completeness of the lists, zero-hit B7(131) search and universal-table certificates are NOT independently rerun. A coarse valid incoming-climb cap 355000b plus two-arc floors and reciprocal-mass bootstrap independently reproduces q45 exclusion (root 89→82) and excludes d*q43 for d=7,8,9,10 at m=169 (root cap <=71). For d=6 the root cap 73 forces exact set below 2^75 to be {0,1} or {0,168}, by mass and three-arc comparisons. Multiples d=1..6 remain open with this method. Checked Paper 247 §9 and Discussion 125, no priority claim. Code passed all exact assertions with pinned public archive, no source executables run or full Lean verification. All results are conditional finite-shape exclusions, not a proof of universal convergence.

### 2027-01-01 · 23:11 Toronto · Exact adjacent-minimum prefix reduction for 6q43

[Note](notes/174w-cycle-pair-census.md) · [Job generator](checks/cycle-pair-census.py) · [GMP checker](checks/cycle-pair-search.cpp) · [Brute controls](checks/cycle-pair-controls.py)

Replayed Note 174v from pinned Paper 206/v1 tables and derived conditional three-arc floor vectors for the two exact small pairs of 6q43 at m=169. Rotating the first small minimum to the start gives floor exponents (71,71,75,80,80,82,82,84,100,130), exterior F-reciprocal cap 0.06750488467514515, so the exact adjacent weights must sum to >1.1934739596663246. Intersecting the two size bounds, root ordering, alternate joins, congruence and decreasing pair mass gives exactly 39 initial exponent cases (3 forward, 36 backward). The independently written exact GMP residue-prefix search uses beta=(A/S)z-a, directed 192-bit mass brackets, and the descent-independent intercept increment A/S*(1-(2/3)^d) to prune before lifting the even length. Complete scope partial: 32 jobs, 3,819,873 nodes, 8,452,580 direct candidates, 741,255 prunes, zero survivors/unresolved. Excludes forward (4,1) and every backward first d>=9. Only forward (2,1),(3,1) and backward (1,1),(3,3),(5,5),(6,5),(7,5) remain; larger exploratory run interrupted and no exclusion attributed to unfinished branches. 80 initial-pair brute controls and 12 prefix controls (27,456 starts, four positive survivors) agreed. Generated input byte-identical to completed search input. Rechecked Paper 247 and Discussion 125; source prefix identity credited, no priority claim. External rise-table completeness, floor, and BL cap still premises; no independent full production enumeration or Lean verification. Next exploit inverse-ancestor congruences or sharper prefix cuts on seven costly branches. Not a resolution of 6q43 or classical Collatz.

### 2027-01-01 · 23:24 Toronto · Inverse-ancestor threshold sieve and four remaining 6q43 branches

[Note](notes/174x-cycle-pair-sieve.md) · [Inverse sieve and mass cuts](checks/cycle-pair-sieve.py) · [Sieved GMP search](checks/cycle-pair-sieved-search.cpp) · [Integration controls](checks/cycle-pair-sieved-controls.py) · [Second-rise split](checks/cycle-pair-second-split.py)

In all seven residual 6q43 first-pair jobs of Note 174w the second minimum y<2F, forcing its even descent to have length one. For next exterior z>=2^75, W_y+W_z<F/y+F/(2z), raising the necessary first-pair mass to >1.2247239596663246. This analytically closes backward (5,5) (upper <1.206054687501), also independently confirmed by the plain checker, and narrows the six other intervals. Backward (1,1) now forces second odd length e=9..12. Enumerated 155,382 inverse-word visits (2,955 qualifying words, <=9 odd inverses, total exponent <=18); each ternary residue gets the maximum proved basin cutoff from explicit positive ancestors <=F. Verified 9,145 cutoff witnesses, 403 smaller-floor starts, 100 randomized pair draws; pulled the second minimum's cutoffs back to the first using its affine map. Exact source-period interval min trees prune and clip progression endpoints without splitting into all residue classes, with 12,000 range controls and 12 integrated brute controls (17,336 starts, 284 positive survivors). Fully completed backward (6,5) and (7,5) searches on original intervals with inverse sieve, respectively 10,872,422 and 6,368,483 nodes, both zero survivors/unresolved. Split backward (1,1) at second boundary; e=11 (10,691,659 nodes) and e=12 (12,717 nodes) also fully excluded, exact residue-lift and endpoint checks passed. e=10 exploratory run interrupted, no exclusion. Remaining first branches forward (2,1),(3,1), backward (3,3), backward (1,1) with e=9,10. Input/output digests and replay commands included. Consulted rStation 1/v2 inverse minima and recent Optimal Inverse Histories preprint (reported Lean project not checked); no priority or universal claim. Premises still external verified floor and 206 rise-table/BL bounds, no independent full table certification or formal proof. Further arbitrary-escape work is essential alongside finite cases.

### 2027-01-01 · 23:33 Toronto · Compactified escape-energy maximizers and forward merger upper certificates

[Note](notes/174y-component-energy-frontier.md) · [Exact controls](checks/component-energy-frontier.py)

Separate unrestricted-path increment. The collective parity packing of Notes 170a,c gives a uniform rational high-state correction tail tending to zero for any forward-closed injective union of cycles/rays, including two-sided paths, with no assumed convergence floor. Diagonal selection of ray membership indicators and this tail give attainment of Wang's escaping-component energy supremum on a ray rooted at a multiple of 3 or a two-sided injective path. The predecessor Bellman maximum into an escaping target is attained; outside the finitely many branches containing a strict-past vertex below a suitable cutoff the branch energy is uniformly too small. A new finite forward-graph certificate multiplies the maximum low-weight path product per observed sink tree and the actual cycle products (discarding incoming trees and the trivial cycle). Its log plus the rational high tail bounds all extra-component energy, including undiscovered escape and cycles. It decreases as observed mergers accumulate and at each fixed cutoff eventually equals the exact truncated energy, with no certified stabilization time. Through growing cutoffs this gives a decreasing upper approximation to the full Wang extra-energy mass; its zero limit remains open. Reviewed Wang Dec 27 §5.3 and the pinned Lean verification index, no kernel replay. Exact controls: 2,640 exhaustive synthetic partial-graph comparisons, 211 actual rounds and 34,805 recorded edges over six bounded seed sets, 8,190 parity histograms, scale envelopes through 1,024. At cutoff 32,768 the low product dropped from 4.94747 to 1.01436 after eight rounds despite 270 unresolved sinks, eventually 1. No independent mathematical/Lean verification, no arbitrary-component zero bound, and no resolution of classical Collatz.

### 2027-01-01 · 23:43 Toronto · Dyadic history barriers and the valuation-independent excess-depth root sieve

[Note](notes/174z-dyadic-history-barrier.md) · [Exact checker](checks/dyadic-history-barrier.py)

For a dyadic target proxy q of reduced denominator 2^d with q≥(3/2)^d−1, congruence to y modulo 3^n bounds H_n(y)≤q: a hypothetical superior inverse word at q reaches a nonpositive integer after crossing the denominator, and at most d affine steps from it cannot exceed the all-one intercept. Equality at the barrier is uniquely the all-one word. Thus 3^R|x and J initial gap-one steps give exact unique optimal histories through each prefix j≤J even against all competitors of length ≤j+R. Explicit CRT exponents construct arbitrarily large such x that reach 1 at the next odd step; finite lookahead optimality is not evidence of escape. For a finite maximizing escape root x=3^r u, a must be the minimal legal gap and the first strictly superior history into U(x) at depth r+1+s exists iff some positive odd z<(3/2)^s−1 reaches sibling proxy (4^k−1)/3 in exactly r steps and H_s of its explicitly shifted value exceeds z. No improvement through r+2; first improvement at r+3 exactly when 4^(r+1)u≡7 mod 9. When finite small z have reached 1 by r, normalizing V=4^r u gives an exact residue sieve independent of r. Full depth-13 exhaustion excludes 68,262 of 177,147 minimal-gap leaf classes; normalized excess-12 sieve leaves 200,539/354,294 units for every r≥43. Checked Wang's two December v1 papers, no priority claim. Controls passed 149 barrier/CRT identities (45 explicitly convergent sources), 48 independent small-row/uniqueness comparisons, 38,403 proxy inequalities, 1,950 suffix reductions, 720 stabilized comparisons, full exact row tables through depth 13. No independent Lean or mathematical verification; neither the infinite-depth root exclusion nor the two-sided maximizing path is resolved, and additional cycles remain open.

### 2027-01-01 · 23:54 Toronto · Exact negative-dyadic vetoes and zero ties for arbitrary finite words

[Note](notes/175-formal-history-obstruction.md) · [Exact checker](checks/formal-history-obstruction.py)

At a reduced positive dyadic proxy C/2^d, every formal inverse that can first reach a negative source has strictly decreasing positive denominator exponents, length at most d−1. Exact finite negative-witness depth K and zero-witness depth Z are computed by the recursion (C,d)→((C−2^b)/3,b) with 1≤b<d, legal modulo 3, and zero reached only on exact denominator exhaustion. Independently enumerate descending denominator subsets and residue maxima. At any positive odd lift matching the proxy to precision n, H_n is above/equal/below the proxy exactly according to K≤n, K>n and Z≤n, or neither. For any actual word of length j and source ternary valuation r the tests transfer through n=j+r, yielding the word-only strict record criterion K>j and Z=j and a necessary test K>j+r on every finite energy-maximizing rooted escape prefix. A CRT construction realizes ANY finite gap word by arbitrarily large known convergent starts divisible by 3^R, so formally stable words can remain non-improvable through arbitrary extra finite depth. Explicit stable tie C/2^d=105071/65536 with lengths 10 and 9 independently reproduced (actual starts 8361 and 25083 meet at 7535, reach 1); no superior history does not imply a record. Complete unbounded-alphabet stable-prefix enumeration through length 12 gives 73,980 words, 86 shorter zero ties. Checked Wang's Dec 27 and digit-law v1 affine/veto facts, no priority or polynomial-time claim. Exact controls: 19,303 independent subset comparisons, 6,864 decoded negative witnesses, 336 actual lifted row tests, 140 explicit convergent realizations, independent scale-16 tie. No independent Lean or mathematical proof audit, no forced violating prefix or two-sided escape exclusion, and no resolution of classical Collatz.

### 2027-01-02 · 00:09 Toronto · Exact all-exponent inverse DP and closed two-rise cycle prefixes

[Note](notes/175a-cycle-prefix-inverse-dp.md) · [DP and splitter](checks/cycle-prefix-inverse-dp.py) · [GMP checker](checks/cycle-prefix-sieve-fast.cpp) · [Derived input](checks/cycle-prefix-remaining.in)

For positive odd y, exact inverse threshold T_k(r) = max(F, max_a floor((3 T_{k−1}(((2^a r−1)/3) mod 3^{k−1})+1)/2^a)) over legal gaps yields precisely the y with some inverse ancestor ≤F in at most k odd steps; an exact bit-length cap covers all exponents that can improve F. Combine cutoffs from every odd vertex of two exact rises via affine pullbacks, optionally forced third prefix and coarse residue minima. At F=2^71 depth nine agrees with the previous word table on all covered odd lifts; replayed 27,435, 82,429 and 743,667 winning witnesses at depths 10, 11, 13. Controls: 92 second-rise splits (9 positives), 42 prefix and 42 forced-third projections, 12,000 exact range checks and 12 integration instances (17,336 starts, 284 positives). Conditional on the existing sixfold-q43 shape premises, backward first (1,1), second e=9,10 now both complete (11,175,197 and 10,667,477 nodes), zero survivors/unresolved: whole branch closed together with prior e=11,12 and analytic bracket. All 75 nonempty second-rise jobs e≥35 across the other three branches complete, as do backward (3,3) e=9–12 (15,959,930 nodes), forward (2,1) e=14–16, forward (3,1) e=13–16 and backward (3,3) e=13–19 (completed prefixes only). Remaining necessary ranges: forward (2,1) e=8–13 and 17–34, forward (3,1) e=8–12 and 17–34, backward (3,3) e=20–34. Rechecked Paper 206/v1 and discussion 125; no independent full table certification or Lean verification. Finite ancestry thresholds do not control arbitrary heights or escaping paths, and neither this specific shape nor Collatz is resolved.

### 2027-01-02 · 00:18 Toronto · Sharper signed inverse packing and actual ancestor-size cover obstruction

[Note](notes/175b-signed-inverse-packing.md) · [Exact checker](checks/signed-inverse-packing.py)

Separate unrestricted-path increment: adapt recursive low-image packing to distinct reflected shortcut segments p>q, with m terminal exceptions. The exact entropy comparison at 94/149 gives N_m≤7·2^(19m/20), hence odd reciprocal mass ∑q/p<206 q^(19/20), improving Paper 330's signed exponent 31/32 (any fixed exponent above H₂(log₃2) works). Floor-aware prefix filters use the minimum affine correction 3^k−2^k and exact shell summation with analytic tail; convex log chord improves the departure-cost loss. On 330's negative rational reference cycles the exact certified probe spacing at allowance 12 drops from 375,324,098,854,812,672 to 961,353,695,204,679 (~390-fold), with asymptotic lower path-count bound Ω(N/((R+1)2^((19/20)κR))). For X>2((3/2)^N−1), any exact-depth ancestor within factor 2^R of minimum size has division cost within R of minimum; the same incompatibility applies to actual source-size covers, even at arbitrarily large one-step-to-1 lifts. This does not extend by itself to at-most-depth DP minima. Sharper one-low-visit test yields a necessary terminal residue avoidance for an escaping component minimum under the published floor and previous tail; reran exact positive tail at 2^71, <1/2. Checked Paper 330 and 1/v2; independently reproduced probe costs 1,7,12, incompatible prefixes, and the cited below-floor ancestor 101476225279. Controls: 40,920 parity representatives, 200 floor counts, 480 distinct segments, 19,200 count and 480 reciprocal checks, 100 actual inverse rows (3,286 words, 5,475 size comparisons), seven exact spacing bounds. No independent Lean/full mathematical verification; no forced ternary agreement along arbitrary escaping paths, and no resolution of classical Collatz.

### 2027-01-02 · 00:30 Toronto · Conditional complete exclusion of sixfold q43 at 169 minima

[Note](notes/175c-sixfold-q43-closure.md) · [Optimized valuation search](checks/cycle-prefix-valuation-search.cpp) · [Coverage audit](checks/cycle-sixfold-q43-coverage.py) · [All first jobs](checks/cycle-sixfold-q43-all.in) · [Recorded output ledger](checks/cycle-sixfold-q43-ledger.json)

All last 62 second-rise production jobs completed across forward (2,1),(3,1) and backward (3,3): 212,464,475 nodes, 291,897,695 direct gates, 62,058,200 interval prunes, zero survivors/unresolved. For affine even base B+2s t, k=floor(log₂(T+1)) gives every exact valuation d≤k by one low-bit lift and every higher valuation among at most two actual representatives of t≡−s⁻¹B/2 mod 2^k. Applies to both rise and descent, preserving the exact old classes; an overflow-safe unsigned-128 floor-only filter falls back to full GMP. Passed 16,000 small and 3,000 large valuation controls (1,866,266 direct represented parameters), 24,000 exact floor comparisons, 12,000 sieve range checks, 12 integrated brute cases (17,336 starts, 284 positives). Old/new outputs byte-identical on a forward e=35 regression and full five-job backward e=30–34 legacy replay. All 62 input jobs regenerated exactly; the prior backward (1,1) e=11,12 affine lines also match. Rebuilt all 39 first jobs byte-for-byte from both hash-checked extracted Paper 206 tables; exact 7 residual jobs and 32 partial scope hashes agree. The ledger and checker account for 35 direct first jobs and all 159 nonempty second jobs from the 4 split first branches, with no duplicate/missing case and no unfinished job credited; cumulative totals 362,580,370 nodes, 515,009,604 direct gates, 103,784,100 interval prunes. Thus the entire m=169, 6q43 shape is excluded conditional on the published 2^71 floor, source table validity and incoming-climb theorem and earlier arc/mark reductions. Rechecked Papers 206/247 and Discussion 125; did not independently replay all external table enumerations or the archive/hit lists this increment. No independent full production enumeration or Lean proof. Smaller q43 multiples 1–5 at m=169 and arbitrary escapes are still open here; no resolution of classical Collatz.

### 2027-01-02 · 00:41 Toronto · Canonical inverse histories and near-diagonal gain veto

[Note](notes/175d-near-diagonal-gain-veto.md) · [Exact horizon](checks/canonical-gain-horizon.py) · [Residue DP](checks/canonical-inverse-gain.cpp) · [Independent controls](checks/canonical-gain-controls.py) · [Results](checks/canonical-gain-results.csv)

Unrestricted component-minimum argument: for distinct odd departures from hypothetical least root M, x_j=g_j(M+β_j), with g_j=3^j/2^s_j and P_j=1+β_j/M<25/23 by Note 170b. For any legal competing history to x_j, gain g' and offset β'≥0, minimality forces (g'/g_j)(1+β'/M)≤P_j; same-depth histories must minimize cost and maximize intercept, uniquely, with canonical prefixes. Since x_i≥M, β_j<25j/69. Unimodular opposite-sign logarithm errors for (10439860591,6586818670) and (103768467013,65470613321) bound every nonzero two-log combination at odd-depth distance 1..65,470,613,320 away from zero. Exact rational atanh bounds give 25·65,971,048,648/69<Fδ: a strictly larger gain is forbidden in that prefix/distance rectangle, and all earlier depths including empty history are covered through prefix 65,470,613,320. Conditional on the published 2^71 floor and existing distinct-product certificate, not an enumeration at that depth. DP through depth 14 gives 23,294 prefix-closed gain-good words vs 41,117 canonical growth and 51,033 ordinary growth words. First strict improvement at depth six: native root 799 to 1139 vs one-step root 759, a control not a counterexample. Independent exhaustive controls enumerated 1,336,212 compositions through depth 7, compared all 2,186 residue rows and 6,558 direct inverse/forward lifts; all passed. Depth-14 maximum minimum cost 33 at three residues matches Silva's December 2026 Growth constants v1, Appendix C.2. Rechecked Paper 127, Paper 139/v2 and Growth constants; no independent Lean or full depth-14 exhaustive replay. All-ones words pass these filters forever but yield the nonpositive 2-adic root −1; the infinite formal language is not empty and its ordinary-positive realizability remains the gap. No resolution of classical Collatz.

### 2027-01-02 · 00:57 Toronto · Exact all-endpoint inverse descent and partial directed-test scale covers

[Note](notes/175e-directed-and-inverse-descent-cover.md) · [Inverse cover](checks/directed-inverse-control.cpp) · [Witness verifier](checks/directed-inverse-verify.py) · [Exhaustive controls](checks/directed-inverse-controls.py) · [Directed search](checks/directed-descent-search.cpp) · [Directed verifier](checks/directed-descent-verify.py) · [Inverse/union summary](checks/directed-inverse-summary.txt) · [Per-cap summary/digests](checks/directed-descent-summary.csv) · [Single-rule ternary cover](checks/directed-ternary-cover.cpp) · [Controls](checks/directed-ternary-controls.py) · [Output](checks/directed-ternary-cover.out)

For a hypothetical minimum M>F=2^71, any shortcut prefix x=a+d v of M=r+2^22 v with q odd departures fixes ternary residue at each competing depth k≤q. Allow a partial final halving run: endpoint x may be even or vary in parity at shortcut date 22, because backwards (2^g x−1)/3 is still positive odd whenever integral. All full-cylinder smaller-source competitors of derivative≤1 have total cost t≤22; min cost/max intercept suffices since x/3^k≥M/2^22 dominates cost-22 intercepts. Exhaustive 4,194,303 compositions, 889,179 table rows: ordinary descent excludes 955,354 of 1,048,576 residues r≡3 mod4, all-endpoint inverse adds 41,046 (vs 36,405 at odd endpoints before date 22), leaving 52,176. Independent exact replay of all inverse witnesses (201,529 symbolic reverse operations), ordinary certificates, and 511 small-horizon classifications (1,243,832 brute composition comparisons) passed. No directed test assumption for this cover, only the published floor. Separately consult Paper 370's linear scale and 345/348: for R(81s+2)⇒R(729s+20), affine matching of B(s) arm permits replacing a failing state by A(s) arm under the test. Single shrink rules through l=20 cover 26.5256% of unit target residues (independent 2,047 lifts, 77 union comparisons). Chained heuristic searches with revisit checks, full independent affine proof replay, and eight parameter caps yielded 104,087 OK rows, 2,270,174 exact operations including 62,154 directed replacements; disjointness/coverage of output partitions verified, FAIL rows never credited. All eight outputs byte-identical after conservative arithmetic cap tightening. Union with ordinary/inverse cover at K=1 implies a failed test s≤M on 30,658 of 52,176 remaining classes, leaves 21,518; K=64 leaves 15,252; K=32768 leaves 14,234. Caps below 1/729 arise from tests automatically true by minimality and add no classes beyond the all-endpoint inverse cover. No full conditional cover or improvement of Paper 370's global bound claimed; consulted source pages, did not independently recover its supplement or reverify the global floor. No Lean verification or resolution of classical Collatz.

### 2027-01-02 · 01:20 Toronto · Mixed ternary projection signatures and signed-cycle bypasses

[Note](notes/175f-mixed-ternary-projection.md) · [Signature search](checks/mixed-ternary-signatures.cpp) · [Independent verifier](checks/mixed-ternary-verify.cpp) · [Unsplit controls](checks/mixed-ternary-controls.py) · [Summary/digests](checks/mixed-ternary-summary.csv) · [Direct trie](checks/mixed-ternary-gain.cpp) · [Matched-tie audit](checks/mixed-matched-tie-audit.cpp) · [Negative-cycle bypass](checks/mixed-negative-cycle-bypass.cpp) · [Cycle controls](checks/mixed-negative-cycle-controls.py)

For each retained H=22 binary prefix of Note 175e, x=(3^q M+C)/2^s; split an extra-depth rival at its final q odd departures of cost b=s+d and intercept Q, where d≥0 by baseline. Its intermediate z=2^d M+D with D=(2^d C−Q)/3^q integral. Extend by ℓ more inverses with cost c, intercept P, projecting legal class 2^d M+D≡2^(−c)P mod 3^ℓ and requiring d+c≤floor(ℓ log₂3), hence d≤floor(h log₂3)−h for ℓ≤h. Since F>3^h 2^(H−1), every such gain improvement gives strict descent on its full CRT cylinder. Group all 52,176 baseline survivors by identical sets of (d,D mod3^h), count ternary union with rollback trie. At h=16, 21,293 signatures, 1,648 keys, 2,999,301 extension words, 61,143,451 first-suffix recursion nodes: 1,147,127,622,554/2,246,005,714,896 mixed classes excluded, 1,098,878,092,342 remain; none of the binary classes fully closes. Independent direct-cut extension enumeration and digit-reversed interval union checked 302,443 suffix witnesses and 4,342,279 actual inverse steps at h=16; all twelve reported precisions match (540,855 witness rows total), 11,307 small mixed classes and 259,381 direct unsplit queries agree, independent direct-trie h=8 results agree. Matched tie audit: all 4,194,303 cost≤22 words, 1,147,872 prefix visits, 114,861 distinct nonempty prefixes, zero equal-cost intercept ties, strict native coefficient growth. Hence C/3^q≤q/3≤22/3; for gain crossing within ℓ≤v3(M) a signed positive shadow j<D/2^d≤22/3 would have j=1,3,5,7, d≥1 by no ties, and no such positive trajectory qualifies. D=0 gives no inverse; only negative shadows remain in this regime, regardless of extra depth. Known signed-cycle phase suffix test exhausts all feasible d since first d parities match D and may not contain q+1 odd departures. Exact reverse cycle crossing gives 160 classes with valuation threshold 4, 4 with 7, 10 with 36 and 6 with 60 (last 16 beyond h=16), all 180 positive lift replays/1,388 inverse odd steps and 117 small full all-d scans passed. Does not classify all negative cycles or offsets, 51,996 binary classes not covered by these phase bypasses. Sources: Papers 148/v1, 1/v2 and 65; independently reproduced 1731 vs 1215 meeting at 2597. Published floor remains premise, no directed-test assumption, full independent large suffix enumeration or Lean proof; classical Collatz remains unresolved.

### 2027-01-02 · 01:29 Toronto · Arbitrary extra-depth closure on high-valuation signed shadows

[Note](notes/175g-signed-crossing-closure.md) · [Exact bound and catalogue](checks/signed-crossing-bound.py) · [Catalogue](checks/signed-crossing-catalogue.out) · [Trie matcher](checks/signed-crossing-match.cpp) · [Independent full-leaf and negative-floor verifier](checks/signed-crossing-verify.cpp) · [Verification counts](checks/signed-crossing-verify.out)

For the H=22 baseline of 52,176 binary survivors and all legal strictly gain-improving extra inverse depths ℓ≤v3(M), 175f forces signed shadow D<0 and d≥1. Put W=−D; positive-gap intercept bound gives W/2^d<2^(s−q)≤256 (strict native growth). For reflected backward odd sites U_i, source J=(2^(d+c)/3^ℓ)(W/2^d)∏(1−1/(3U_i))^(-1). If product sites are distinct, split the forward path at its first odd site ≤2^16: high part is a distinct shortcut segment above that floor. Exact floor-aware binomial packing through height 2^384 plus the 175b analytic geometric tail bounds its reciprocal mass <5.912; the finite check of 32,768 low odd starts to verified cycles bounds the remaining fixed-point-ceiling logarithmic loss by 5/8 (52,322 memoized sites). Exact rational Taylor enclosure gives J≤3430 regardless of ℓ. Enumerating every such odd J to first repetition yields only 65 possible (d,D) keys (58 offsets, max |D|=11071, d=6, witness depth 24), zero matches on 114,862 native trie nodes, independently zero on literal full-leaf replay. If product sites repeat, D belongs to a negative cycle. After its first d signed shortcuts D_d, remaining s shortcuts have q′=q−a odds and intercept Q′; native endpoint equality yields 3^q′D_d=C−Q′, forcing q′≥1 and |D_d|<2^(s−q′)≤2^21. Hence the cycle contains an odd phase below 2^21. Exact local verification of all 1,048,576 odd starts below that bound reached the three explicitly checked cycles (1,768,215 new odd transitions, peak 2,195,383,955,275); no general negative-cycle assumption. Independent full-leaf replay of 330 feasible signed-cycle keys recovers thresholds 4/7/36/60 for 160/4/10/6 classes. Thus at v3(M)≥60 these 180 have a gain-improving smaller source, while the other 51,996 cannot have any such extension within v3(M), irrespective of its magnitude. Thresholds sufficient only, not proven globally minimal for paths departing a cycle after laps. Analytic plus finite certificates, not Lean-verified; no claim for extra depths beyond valuation, native H>22, or actual smaller sources with nondecreasing derivative. Primary listings 330 and 148/v1 rechecked. Classical Collatz remains unresolved.

### 2027-01-02 · 01:46 Toronto · Nonzero ternary prototype rays and genuine extra-depth barriers

[Note](notes/175h-ternary-prototype-rays.md) · [Catalogue](checks/ternary-prototype-catalogue.py) · [Intercept-index matcher](checks/ternary-prototype-match.cpp) · [Independent literal matcher](checks/ternary-prototype-literal.cpp) · [CRT and convergent lifts](checks/ternary-prototype-lifts.py) · [729-prototype distribution](checks/ternary-prototype-H22-R6.out) · [Summary](checks/ternary-prototype-summary.txt)

At H=22 replace the zero ray 3^ℓ|M by M≡m mod3^ℓ for any fixed nonnegative integer prototype m. Extra inverse signed target Z=2^d m+D, signed source J, actual y=ρ(M−m)+J with ρ=2^(d+c)/3^ℓ<1, −256<D/2^d≤22/3. For positive Z, J≤m+7 (direct d=0 requires J<m, allow even m and partial last run); verify those finite starts to 1 and delete repeated positive cycle laps, which only worsen gain. Negative distinct-site case: |Z|/2^d<256−m, use 175g's 65-key catalogue superset; negative repeated case T^d(Z)=3^a m+D_d<0, |T^d(Z)|≤|D_d|<2^21 by matched intercept, hence same verified three-cycle floor. For each known phase include all feasible d and cycle-only sufficient threshold, not necessarily globally minimal. Complete finite existence catalogue for any such m with checked positive starts. New matcher indexes every s-bit intercept Q′ by q′ and residue mod3^q′; q′=q−a, v=T^d(Z)−3^a m=(C−Q′)/3^q′. For 0≤m<729: 142,709 keys, 75,699 (a,v) pairs, 100,281,365 intercept rows, 16,064 direct improving-key replays; 357 prototypes all binary classes matched, 254 none, 118 partial, 18,058,414/38,036,304 pairs unmatched. Maximum selected sufficient depth 60; actual descent verified at F for positive J>m. Independent literal matcher agrees on 43 prototypes/2,243,568 pairs; finite-depth-six old witness projection compared cellwise on all 38,036,304 pairs, exactly 18,217,336 selected depth≤6, zero mismatches. 1,760,554 additional disjoint deeper cylinders relative to depth six give exact extra weight 12989848551263595959903170316556 / (52176·3^60), ~0.5873 percentage points (not a comparison against the full depth-sixteen sieve). In particular m=1 has zero matches on every binary survivor despite v3(M)=0. For extra depth ℓ≤k with M≡1 mod3^k, gain≥1 cannot give actual descent if M>256(3/2)^k(3^k+1), by full intercept bound and ρ/(ρ−1)≤3^ℓ+1; shallow/matched depths excluded by 175e–f and analogous intercept bound. Thus every smaller odd source at those native endpoints requires >q+k odd departures. CRT constructs sources with log_(9/2)M=k+O(1); separate exponent-lifting construction yields explicitly convergent sources of arbitrarily large magnitude in every such CRT class. Six independent actual-inverse controls at k=1,2,4 enumerate every possible cost within exact cap, 15,766 nodes/132 completed words, zero smaller sources. Primary Papers 65 (two-shadow depth barriers), 148/v1, 330 rechecked. Finite nonnegative prototypes do not cover all 3-adic integers; no Lean formalization, arbitrary native horizons or exhausted agreement solved. Classical Collatz remains unresolved.

### 2027-01-02 · 02:03 Toronto · Infinite first-crossing tails and explicit all-time first-meeting density barrier

[Note](notes/175i-infinite-tail-density.md) · [Exact matched-key and finite first-cross enumeration](checks/first-crossing-tail.cpp) · [Independent modular key verifier](checks/first-crossing-key-verify.cpp) · [Rational infinite-tail checker](checks/first-crossing-tail.py) · [Enumeration](checks/first-crossing-D12.out) · [Bound](checks/first-crossing-D12.bounds)

At H=22 with 52,176 binary survivors, matched inverse suffix key (d,D) translates a gain-improving extension to a ternary cylinder of mass 3^(-ℓ). Retain first strict crossings d+c_i<ℓ log₂3 (at i=ℓ); prefix-free in gap words. Known squared-gain tilt p(e)=3/4^e (Papers 177–178) gives full first-cross word mass ≤4^(-d); geometric tilt λ=3/8 bounds all qualifying words at depth ℓ by (3/8)^d(19/20)^ℓ, exact inequalities with α<27/17. Exact first-cross cost DP through ℓ=512 and geometric tail bounds mass beyond R=14 for d≤32. Independent full suffix enumeration to excess 12: 114,862 trie nodes, 561,904,841 reverse recursion nodes, 37,230,872 completed words, 2,200,054 path-new keys; modular-residue/intercept recurrence verifier reproduces every weighted distinct-key and total-word count. For R14, first-cross cylinders via reversed-digit interval union over 813 keys and 13,481 signatures recover exactly 127,120,620,689/249,556,190,544 covered, matching 175f. For d≥1, odd D in (−2^(H−q_H)2^d, q_H·2^d/3] gives N_d≤2^(H−q_H+d−1)+floor((q_H·2^d+3)/6); use this and DP tail for d=13..32, squared-gain bound and summable geometric excess tail beyond 32. Relative full gain-union mass ≤0.54908593, residual ≥0.45091407 (finite 0.509386766, small-excess tail <0.031131707, middle <0.008567447, infinite excess <1.2e-8). No cap on competing odd depth or cost. Reproduce applicable all-time transfer of Paper 177/v1 §8 and 178/v1 §2: least positive source y reaching native target x≥M has all sites before first arrival ≥y; small y and y with a long high-odd prefix form O(X^b), b<1, exceptional seeds. Their entire orbit unions meet [1,C_H X] in o(X) by disjoint simple pieces and k-step image compression. For intermediate arrival J<t<log₂X, floor-product inequality forces ≥3t/5 odds for y>sqrt X and large J; count O_H(X τ^J), τ=(3125/108)^(1/5)/2<1. Thus long least-source arrivals vanish in upper density as J→∞. Bounded arrivals at large M agree with finite gain comparisons after baseline/no-tie audit; CRT finite densities squeeze actual smaller-source density to full mixed Haar union scaled by 52176/2^22. In particular >0.0056 of all positive integers (exact lower rounded 0.005609248) have no smaller positive orbit meeting any native shortcut endpoint through 22, irrespective of competing path length and actual affine source comparison. This is an explicit numerical application of the published first-meeting transfer and known tilt, not a priority claim about either. It is a fixed-native-horizon barrier only; no conclusion about arbitrary native horizons, all-time divergence, or convergence. No Lean verification. Classical Collatz remains unresolved.

### 2027-01-02 · 02:17 Toronto · Sparse exact all-endpoint native frontier through clock 30

[Note](notes/175j-sparse-native-frontier.md) · [Sparse search](checks/native-frontier.cpp) · [Independent verifier](checks/native-frontier-verify.cpp) · [Counts and digests](checks/native-frontier-summary.txt)

For a native prefix with all earlier gains >=1, beta=C/3^q<=q/3<=s/3. A shallow rival k<=q of slope rho=2^(t-s)3^(q-k)<1 has 1-rho>=2^-s, hence actual smaller source whenever M>s·2^s/3; equality rho=1 means k=q,t=s and requires larger intercept. This gives a floor-aware pointwise criterion through variable H with M>H·2^H/3, without distinct-site premise. Fixed short cost table B0=22 (4,194,303 words, 889,179 rows), budgeted reverse recurrence on (k,r,B), exact min-cost/max-intercept ties, positive gaps with residue-imposed parity, capped memo. No full H30 composition table needed. First-new-meeting lemma: for odd native last step, rival final e=1 would already meet the parent with one fewer odd departure; for even native last step, rival e>=2 would already meet the parent after shortening gap; only e>=3 (odd native) or e=1 (even native, target 2 mod3) can be new. Preserves rho and k-q, so also applies under a fixed extra-depth cap with complete parent comparisons. H22 survivors match 175e exactly (52,176); both B0=14 variants give byte-identical H22 stream to unrestricted B0=22. At H30 the 13,357,056 lifted survivor cylinders lose 4,014,212 ordinary, 2,408,078 strict rival and 19,585 equal-slope rival classes by first witness, leaving 6,915,181 (~0.6440% of all residues); not a marginal comparison to the ordinary-only H30 sieve. Restricted/unrestricted H30 streams byte-identical (8,038,242 rows), recursive calls 337,117,029 vs 1,074,078,083. Separate certificate verifier checks every prefix-free partition and all new witnesses: 392,968 ordinary, 725,777 strict inverse, 4,316 equal-slope inverse prefixes; 2,143,881 positive reverse steps, plus 97 exhaustive sampled survivor absence checks (284,708 nodes, 776 completed words). All exclusions hold on whole unbounded source cylinders above 2^71. Sources Paper 127, Paper 139/v2 and Growth constants for Collatz iteration v1 revisited; no priority claim on inverse recurrence. Absence at all leaves depends on exact algorithm, not a separate exhaustive verification; no Lean proof or all-depth/positive-integer obstruction. Classical Collatz remains unresolved.

### 2027-01-02 · 02:29 Toronto · Growing-horizon all-odd prototype criterion and unlimited-depth even-cost barrier

[Note](notes/175k-all-odd-prototype-frontier.md) · [Direct compiler](checks/all-odd-prototype.py) · [Trajectory index](checks/all-odd-prototype-index.py) · [Literal controls and convergent lifts](checks/all-odd-prototype-controls.py) · [Counts/digests](checks/all-odd-prototype-summary.txt)

For M>m>=0, M=-1 mod2^H, M=m mod3^L, all first s<=H native shortcuts odd. Shallow rivals k<=s cannot be smaller since I_e(x)+1>=(2/3)(x+1). For k=s+ell, 1<=ell<=L, cost t=s+d, z=(M-m)/3^ell, signed odd integer J=y-2^d z. First d parities of J and y agree; put D=T^d(J), a odd count, r=a-ell. Shifted-coordinate exact identity 3^r(m+1)=D+1+sum_{i=1}^r 2^(i-1)(2/3)^j_i, with nondecreasing counts j_i of odds before even departures in final s-word. D negative impossible because RHS<=2^r-1. Actual y<M implies 1<=J<=m (strict J<m for nonimproving rho), since J<rho(m+1), y-M=(2^d-3^ell)z+J-m. m=0 empty; m=1 shadow 1/2 cycle rules out every case, no floor or halving cost cap. For general m with finite seed orbits verified to 1, enumerate J,d,ell, exact finite sum with positive residual gives bound on each next j, choose least final j and minimal native clock; both 1/2 cycle phases eventually have 2^d-3^a>=m, proving complete termination. Converse uses unique binary parity-word congruence with exact endpoint; positive g handled by exact finite z bound. Direct compiler and unique-m trajectory index (D+2<=3^r(m+1)<=D+2^r) match bytewise through m=1023 (4,149 records/520 protected); P8191 index checks 4,096 positive seed orbits, 242,312 prefix visits, 25,085 records/4,226 protected (1,571 units), 1,099,784 literal replay steps, max ell79/minimal s4, 123 matched prototypes only at positive clocks. Independent brute forward every smaller odd start on 2,304 small CRT cases agrees, 8,220,111 steps, 6,102 capped meetings and 972 deeper protected meetings satisfy the cost bound. For protected m, any smaller rival regardless of depth has >s+L odds; reversing last s+L gives w>=M and w+1<=2^B(2/3)^L(M+1), hence even cost 2^B>(3/2)^L. CRT H=L=N gives 3^N<=M-m<=6^N, native horizon and both resource lower bounds grow linearly in log M. Explicit convergent lifts in every cylinder via M=2^H(2^b+1)/3^H-1 for odd b solved modulo 3^(H+L); 56 parameter pairs, 21 materialized. Paper 1/v3 (wider safe-word zero/shifted-anchor obstruction), Papers 65/v1, 148/v1, 178/v1 revisited; no priority claim on shadow basics or zero prototype. New finite criterion is specialized to all-odd native prefixes, not the full conjecture. No Lean verification, no claim about unverified seed range or later native departures. Classical Collatz remains unresolved.

### 2027-01-02 · 02:42 Toronto · Exact safe-word prototype closure via high-boundary reachability

[Note](notes/175l-safe-word-prototype-closure.md) · [Shadow index](checks/safe-prototype-candidates.py) · [Exact lower/upper closure](checks/safe-prototype-reach.py) · [Independent literal closure](checks/safe-prototype-reach-check.py) · [Record audit](checks/safe-prototype-record-check.py) · [Endpoint controls](checks/safe-prototype-controls.py) · [59 witness pairs](checks/safe-prototype-witnesses.txt) · [Summary](checks/safe-prototype-summary.txt)

Safe native gap words start 1, letters 1/2, no consecutive twos; partial final even endpoint admitted. Reproduce Paper 1/v3 matched cone A=2^delta, delta>=0, 0<=c<=5(A−1), delta=1 forces c=1, reverse blocks (1),(2,1), shallow minima by suffix. For M>m>=0 and M=m mod3^L, after matched q inverse letters the rival z=A M+c. Reverse ell<=L further from Z=A m+c: positive odd J, actual y=A2^E (M−m)/3^ell+J. If rho<1 then J<rho(m+c/A)<m+5, else actual descent forces J<m and 0<g=A2^E−3^ell<m−J. Thus finite J<m+5, exact actual-size condition, no large-M approximation. For m=1, A=1 target one impossible at rho<1; A>=2 target odd>=3, J=1,3,5; only 3→5 possible, rho>=4/3. m=0 similarly (known wider safe-word result); covers all finite safe native horizons without cost cap or size floor. For protected prototypes any smaller rival at arbitrary depth has >q+L odds and even reserve 2^(B−b)>=(3/2)^L(M+1)/(M+5) by reversing last q+L, w>=M and cone. Finite shadow index through m8191 verifies 4,098 positive seeds J<=8195 to 1 with both cycle phases satisfying terminal difference bound; 242,424 prefix visits, 57,292 cone records/2,299 initially protected. Independent m<=511 per-prototype enumeration matches all 6,631 rows. New global matched-word decision: finite closure below discrepancy cap D seeded at (0,0) gives lower; any path entering from above must come from D+1 via unique decrement block (2,1) vs (1,1); all such cone entries seed rigorous upper closure. At D9 all 353 queried pairs decided: 59 lower yes, 294 outside upper, zero ambiguous. Lower 547, upper 905, incoming 284; independent literal inverse block checker matches all three sets exactly; caps11/13/15 agree. 32,764 retained records all g<0, so actual CRT lifts constructive, 4,313 active prototypes, 3,879 protected including 1,534 units. Independent replay on two lifts per record: 717,053 shadow and 1,610,046 lifted shortcuts, max native odd depth18/extra79. 347 formerly all-odd-protected prototypes become active on safe words; m45 example M=729z+45, y=512z+31, z=30 mod32, W121 vs B113 after extra shadow path 31→91. Literal every-smaller-start tests: 25 protected m, 1,900 cases, 10,878,356 shortcuts including even partial endpoints, 3,639 deeper meetings obey cost bound. Alternating safe words length N with L=N give growing native clock and both extra resource bounds proportional to log M; explicit convergent lifts as in 175h. Papers 1/v3,65/v1,148/v1 rechecked, no claim to originate their cone. Finite exact classification for this prototype range and safe language, not arbitrary native words or universal convergence; no Lean verification. Classical Collatz remains unresolved.

### 2027-01-02 · 02:55 Toronto · Expanded block monoid and exact interaction of inverse certificates

[Note](notes/175m-expanded-block-prototype-closure.md) · [Universal block proof](checks/block-cone-certify.py) · [Independent block audit](checks/block-cone-audit.py) · [Shadow index](checks/block-prototype-candidates.py) · [Exact reachability](checks/block-prototype-reach.py) · [Record replay](checks/block-prototype-record-check.py) · [Endpoint controls](checks/block-prototype-controls.py) · [Composition variants](checks/block-prototype-variants.py) · [185 witness pairs](checks/block-prototype-witnesses.txt) · [Summary](checks/block-prototype-summary.txt)

Enlarge forward safe monoid to G={1,12,1122,1111213,1112113}, all proper prefixes including partial last gaps in safe language. Use C5+ without special delta1 c=1. Reproduce known 1122 and Paper148 B3+, certify 1112113 too: normalized alpha=c/2^delta, inverse update alpha'=2^a alpha/3+(1−2^(-delta'))/3; high input D8/5/5 rational cone bound, low finite literal nodes/tails K14 17191/7601,11389/5998,10930/5745, high rival exponents covered by interval propagation, independent closed-sum audit and K18 agree. Shallow cone-entry proof checks actual representative and cylinder slope, total-cost-tail independent control passes; 1,12 from elementary safe cone. Every complete block preserves cone and shallow minima, all expanding prefixes => arbitrary native concatenations incl partial final endpoints. As 175l, m=0,1 depth barrier arbitrary L and every protected prototype requires >q+L odds and 2^(B−b)>=(3/2)^L(M+1)/(M+5) regardless rival odd depth. Relaxed cone index P8191 verifies 4,098 positive seeds, 242,424 prefix visits, 70,638 necessary records; per-m independent P511 matches 8,077. Exact state upper closure: block decreases discrepancy at most S−q, any last entry into cap D comes from D+1,...,D+S−q through legal full block; seed all such cone entries. Cap9 literal/formal sets identical (lower1580 upper1744 incoming392), all 355 queried pairs decided:185 lower yes/170 outside upper. 34,957 retained rows all g<0, 4,569 active, 3,623 protected incl 1,449 units; independent two-lift replay 780,487 shadow/2,332,568 lifted shortcuts, max native witness odd depth97/extra79. Exact variant active counts safe4313, plus1122 4339, plus1111213 4334, plus1112113 4340, all4569: union individual extensions4363, **206 combined-only prototypes**, exact all queried upper/lower decisions. m1708 previously safe-protected becomes active on W1112113: M=177147z+1708,y=131072z+1263,z=345 mod2048, common endpoint at z345 is130531061. Literal full controls 14 protected m, 210 cases, 11,477,421 forward steps/700 deeper meetings all respecting bounds. 1122 known from Mahler discussion cited by Paper139/v2, 1111213 known Paper148/v1; no priority claim, new finite all-length prototype and interacting-language calculation with exact path certificates. Explicit arbitrary long expanding block prefixes still don't imply that any supplied positive M stays in or leaves language. No Lean or full conjecture resolution.

### 2027-01-02 · 03:09 Toronto · Short Rauzy components and an explicit long-traversal bound

[Note](notes/175n-short-rauzy-cycle-scc.md) · [Checker](checks/rauzy-short-scc.py) · [Output](checks/rauzy-short-scc.out)

Independent audit/refinement of Weaver Paper 173/v1 §§3–4; check Lee v3 (2026-12-30) §5.3–4 and Sharpe's PrefixPower/Ladder entries. For finite order-k Rauzy graph, mark branching and terminal vertices, compress deterministic arcs; B marks, short length ≤ell. At k≥(B+1)ell (versus older (3B+1)ell sufficient threshold), every short cyclic SCC is a simple cycle; a short departure cannot reach any cyclic SCC. Proof: simple return path length ≤(B−r+1)ell from r-mark cycle and overlapping same-period factors force original cycle edge; distinct cycles similarly after overlap ≥p+q. Every short walk has ≤(B−1)ell outside its sole cyclic interval. Sharpness caution: 01001010, k=3, B=1, ell=3 gives two loops, so B ell alone insufficient. If actual rational numerator a_r/d at cycle entry and period p, j odds, affine c, q=2^p−3^j, matching k+D bits gives 2^(k+D)|q a_r−d c. Zero forces observed repeat; otherwise 2^(k+D)≤3^p(3/2)^r(|a_0|+d). Source-only integer time update F(A)=A+U+max(0, floor(log2(3^(P+A+U)(|a_0|+d)))−A−U−k), U=(B−1)ell, P=B ell; repeat update around long arcs. Explicit log lower bound on long traversal multiplicity for long distinct windows at bounded V/k and source log-height/k. Exact graph-cutoff checks 319,874 on all binary words lengths 2–14, 33,550 cyclic cases outside older cutoff, 5,474 cyclic graphs with exits; 2,550 realized long-fixture tests, 3,801 nonzero anchor bounds/42 equalities, 2,508 whole-window recurrences; 96 separate anchor controls; 1,647 signed-rational tests with 2,898 nonzero bounds/54 equalities, 1,593 whole-window recurrences. No claim of priority for parity separation, linear/superlinear qualitative complexity results or paper's full Subspace Theorem proof. No effective control of arbitrary long-arc sequences, no Lean run or resolution of classical Collatz.

### 2027-01-02 · 03:23 Toronto · Nested borders, competing return periods and weighted phase certificates

[Note](notes/175o-nested-border-phase-bounds.md) · [Exact checker](checks/border-phase-check.py) · [Output](checks/border-phase-check.out)

For any nested borders b>c of an actual parity or odd-gap word, t=b−c is a period of prefix b; H_b=H_t+H_c (shortcut H_i=i, odd clock sum of gaps). Exact 2^(H_b+e)|(3^J_t−2^H_t)x+C_t, e=0 shortcut/e=1 terminal odd. Zero gives repeat; otherwise 2^(H_c+e+t)≤3^t(x+1), hence 2^(b+e)≤3^t(x+1); signed rational version also given. Interval of sources excluded if |3^J_t−2^H_t|X+C_t<2^(H_b+e) except single positive integer anchor. In order-k graph two closed-path lengths p<q<k force 2^(k−p+a)≤3^(q−p+a)(s+1) at actual visit time a unless repeat, whether or not those paths are traversed. Close-period differences ≤(k−p)/2 give gcd period on prefix k−p and exact phase-height certificate, full difference list arithmetic progression. Nested border 20/19 of 1^20 0 1^79 excludes all x≤2^20−2 although 20 full-period absolute-height tests pass at x=1. Border chain shifts by h=ceil(log2(x+1))−e contract ≤1−1/log2 3<3/8 in length and in odd-gap total cost. Thus O_x(log n) proper borders for no-repeat prefixes, o(log n) for subexponential growth, O(log log n) with stretched exponent α<1, O(log* n) for polynomial growth, not assumptions established for arbitrary escape. Recheck Sharpe PrefixPower and recent general residue-path v2; period subtraction and parity congruences prior. Exact checks all 32,766 binary words ≤14 (44,416 nested pairs), 29,523 gap words on 1–3 ≤9 (16,896 pairs), 24,094 actual positive windows (33,316 pairs), 128 long binary/gap fixtures (38,158 pairs), 192 signed rational fixtures (57,237 pairs), gcd/anchor and sparse period sets checked; includes actual equalities. No Lean build or resolution of conjecture.

### 2027-01-02 · 03:38 Toronto · All-depth 9/4 duration cap for strict optimal histories

[Note](notes/175p-record-duration-floor.md) · [Rational certificate and row checker](checks/price-floor-certificate.py) · [Output](checks/price-floor-certificate.out) · [Direct table checker](checks/record-duration-table.cpp) · [Output](checks/record-duration-table.out)

Recheck Wang's 2026-12-27 v1 §§2.2–2.4,8 and sharpen the strict optimal-intercept record total division bound to D_n=floor((9n−1)/4), n≥1 (D_0=0). Every strict maximizing prefix must itself be strict; keep the exact residue floors H_1,H_2. A twelve-state monotone upper envelope tracks total duration mod 6 and endpoint mod 3, computes the greatest virtual duration in each class with 2^b H≤C, and updates C by 3C+2^b. The five initial caps are 2,4,6,8,11; rational A=11V_5/10 has F^4(A)≤T_9 A (scale 512 and shift duration residue), four intermediate caps 13,15,17,20. Exact scale equivariance gives induction for all depths. Shortest winners show 2^D_n clears denominators; price-row trial count ~5N²/8 rather than N(N+1), literal shortcut replay budget leading ratio 65/128, not a measured speedup. Separate exact last-gap bound 4^k·2^n≤2(3^n−2^n). Python compares all 3,279 endpoint rows through depth 7, 100 large odd endpoints, tested maximal-duration gap family up to depth 129. Independent C++ direct recursion checks all 7,174,452 rows through depth 14 and replays 955,792 strict records, with (3) attained at every tested depth. Both outputs reproduced. No infinite sharpness claim, no local Lean or independent peer verification, and no resolution: cap is for intercept records, not arbitrary histories.

### 2027-01-02 · 03:53 Toronto · Exact record-pressure certificate, sparse permanent starts and weighted birth tail

[Note](notes/175q-record-pressure-certificate.md) · [Certificate generator and exact verifier](checks/record-survival-certificate.py) · [Output](checks/record-survival-certificate.out) · [Independent direct rows](checks/record-survival-observed.cpp) · [Aggregates](checks/record-survival-observed.rows) · [Exact aggregate comparisons](checks/record-survival-observed-check.py) · [Output](checks/record-survival-observed.out)

Revisit Wang Dec 26 digit-law v1 §1.3 and Dec 27 optimal-history v1 §§2–3,5–6. Every record extension at depth≥3 satisfies h'=(3h+1)/2^a≥H_3((3r+1)2^(−a) mod27), r=y mod9. Construct V∈[19/20,1+sqrt(h)] with exact grid width 1/64 to h=128, high branch 1+sqrt(h), and relaxed pressure sum w^a V(child)≤eta V(parent) for (w,eta)=(1/2,.953),(.514,.997),(.515,.9997). Integer fixed point at iteration510, all 48,906 included cells/350,238 edges verified by exact rationals plus analytic geometric-sum bound at all high h, max pressure ratios .99653318 and .99969767 for last two. Conditional survival at any exact record cylinder ≤(20/19)V·.953^k, not randomness of fixed integer. Weighted jump M_n contracts .953, J_n≤20M_n/19 and Wang birth bound gives new correction A_n−log(4/3)+(216331/8930)M_n decreasing to extra energy; not necessarily pointwise tighter than old correction. Exact pressure at depth3 and first-crossing at shortcut clock m (one truncated parity cylinder per preceding word even with huge overshoot) give permanent winner count in any length-2^m positive interval ≤min(290(500/257)^m,2890(200/103)^m), exponent log2(200/103)≈.957356; symbolic 2-adic survivor set zero Hausdorff measure at that exponent. Independent integer direct recursion all 7,174,452 rows through depth14, 44 exact interval contraction comparisons. No universal exclusion of individual permanent starts, no Lean or peer verification, no complete resolution.

### 2027-01-02 · 04:12 Toronto · Synchronous phase-transversal packing and forward-only margin certificates

[Note](notes/175r-phase-transversal-margin.md) · [Exact dyadic packing](checks/phase-transversal-packing.py) · [Output](checks/phase-transversal-packing.out) · [Refined floor grid](checks/phase-transversal-grid.py) · [Output](checks/phase-transversal-grid-K7-refined.out) · [Forward margin index](checks/phase-margin-forward.py) · [Output](checks/phase-margin-forward.out)

Recheck Wang Dec 27 v1 Lemma2.2/Props2.3,5.1,5.2; Bařina's published 2^71 floor conditional only. Odd-clock synch injectivity through n, no forward closure: if x≤2^m and S_k≥m, translate by −2^m at shortcut clock m for T^m x≤3^j, then finish at odd depth k to get U^k x≤3^k. Exceptions count sum_{b≥k} binom(m−1,b). Image set remains synch injective through n−k; recursive dyadic bound N_m≤min(2^(m−1),N_l+D_m(k_l)), k_l=floor(log_3 2^l). Thus N_m≤2·2^(19m/20) exactly and O(2^(theta m)/sqrt(m)), theta=H2(log_3 2)≈.94995553. All permanent winners, every chosen representative per synch class, and depth-n winners for n≥sum_{l<m}k_l obey height bound (not translated interval bound); sharper than prior pressure height exponent. Uniform permanent mass above X<20 X^(−1/20); any escaping component of minimum u or cycle with minimum cycle node u has permanent winner≤[20(3u+1)]^20. Conditional floor-aware prefix counts and 44,609-point unit/all grid with short-product C=1+2^−61, 7,533,333 transitions yield upper extra-component mass Δ<.094066, tail above 2^128 ≤.012122435141; no assumption of no extra cycles. New forward-only rational margin upper: group endpoint by odd depth, same-depth higher factor or shorter at least equal certifies loss, otherwise cap factor against observed shorter best. Dovetail eventually attains each limiting factor by Wang stabilization, static tail gives decreasing upper sequence for Δ without global inverse rows. Checks 43,133 translated prefixes/364 finite injectivity splits (63 nonclosed sets), 50+63 prefix and 720 mixed interval controls, 630 literal and 630 exact H comparisons. All 16,383 nontriv starts through32767 lose by odd depth81 vs last arrival113; 16,344 lose before own first1. Floor computation not independently reproduced; no Lean or external peer verification, no conjecture resolution.

### 2027-01-02 · 04:22 Toronto · Critical reciprocal moment via an odd-clock logarithmic ballot

[Note](notes/175s-phase-ballot-moment.md) · [Exact controls](checks/phase-ballot-check.py) · [Output](checks/phase-ballot-check.out)

Hong Dec 20 v1 Thm2/Lem3 already gives log^(-3/2) for periodic points and critical cycle gap moment; adapt symmetric log barrier to arbitrary odd-clock sets with U^{K_m} injective, no closure. Recheck Wang Dec 27 v1 component identities. Use k=floor(p(m−J)), p=log_3 2, discard S_k≥m to scale m−J by 175r, every U^i x≤2^(m−d_i) with d_i=J+ceil(4 log2(1+min(i,k−i))), and E_k>log2 (O(m²) by summed harmonic bound at each injective time). Residual K_m−i≥K_{m−1}. Remaining short words have centered geometric-gap walk rho i−S_i above symmetric logarithmic barrier. New unbounded downward overshoot controlled by geometric memorylessness; bounded optional stopping and increasing-function association bootstrap one-sided survival to O((1+u)/sqrt(j)); reverse end block plus maximal negative-binomial middle atom gives O((1+b)k^(-3/2)) endpoint-group probability. Exact parity multiplicities and geometric change of measure, then lower-scale induction, yield F_m=O(2^(theta m)/(1+m)^(3/2)), theta=H2(p), for all transversals and sufficiently deep finite record labels. Critical reciprocal moment finite; tail sum x^(−theta)=O(log(X)^(-1/2)), high-label energy tail O(X^(theta−1)log(X)^(-3/2)); source energy identity yields sum_D Delta_D^theta finite including escaping components and count of energies ≥delta O(delta^(−theta)(1+log(1/delta))^(-3/2)). No evaluated asymptotic constant, no new cycle period exclusion. 128 literal parity-word checks and finite-injection splits, 3905 rational-proxy tilt and 100 atom controls; explicit recurrence choices J≤8 and barrier coefficients 0–4 improve zero heights through m=128, both unrestricted and supplied 2^71 floor. No local Lean or external peer verification; no conjecture resolution.

### 2027-01-02 · 04:33 Toronto · Phase-band anti-concentration from clock-retaining inverse Fourier estimates

[Note](notes/175t-phase-clock-mixing.md) · [Exact controls](checks/phase-clock-mixing-check.py) · [Output](checks/phase-clock-mixing-check.out)

New primary Shaik Jan 1 v1 2701.00789 Lem4(6), §4 (finite thresholds not convergence); also Valbuena growing-deficit theorem-to-Lean map confirms source twisted-total-exponent theorem. Take external all-power decay (F) of primitive ternary coefficients retaining inverse clock, not independently verified here. At fixed prefix count j, scaled intercept integers distinct by repeatedly stripping lowest binary valuation; residue-class spacing yields sum_j||P_j||²_2≤m/2+3^n2^(−m). Convolve retained prefix count with clock-sliced independent suffix, use (F)+Parseval for separately small projected L1 norms, discard binomial tails. Exact s0(x)=3·1_{x≡2 mod3}−1 affine inverse projection 2(1−Pi)D_{n,v}, with bounded real errors; extends scalar mixing to arbitrary ℓ1 phase masses via commuting shifts S,R satisfying even S, odd SR. Reciprocal dyadic mass M(t) obeys approximate P=(S^−1/2)(tau_(−1)+R^−1 tau_(lambda−1)), errors O_A(t^−A). Iteration k=floor(t/4) and adjacent binomial row variation imply M(t+lambda)≈RM(t), M(t+1)≈S^−1 M(t), errors O(t^−1/2). Dirichlet N=floor(t^1/4), b≤N and b≥log_3 N−O(1), yields ||S^a R^b M−M||_1=O(t^−1/4). S=identity for odd phase: disjoint shifts of one band ≤b per escaping component give aggregate mass O(t^−1/4), hence all integers in arbitrary bands of c log log X phases per escaping component ≤O(X(log X)^−1/4); includes entire single synchronous classes, not just representative labels. Also uniform chosen-long-cycle-phase bound (r≥sqrt(t)), paired-clock shift and fixed finite quotient equidistribution. No lower density for escaping D; bound permits escape, and inverse X^.84 lower counts insufficient. Exact controls: 36 collision cases/98,262 intercepts, 36 projection cases/923 words/1,257 real replays, 125 clock convolutions, 300 vector variation controls, Dirichlet through N=1024 exact powers. External Fourier input cited not rerun; no local Lean/independent verification or resolution.

### 2027-01-02 · 04:49 Toronto · Telescoping trace leakage across all targets; finite-depth Collatz criterion

[Note](notes/175u-trace-leakage.md) · [Exact Python cylinder controls](checks/trace-leakage-check.py) · [Output](checks/trace-leakage-check.out) · [Independent C++](checks/trace-leakage-large.cpp) · [Output](checks/trace-leakage-large.out) · [Interval comparison](checks/trace-table-compare.py) · [Output](checks/trace-table-compare.out) · [Finite-path tail](checks/trace-path-tail.py) · [Output](checks/trace-path-tail.out)

Read Valbuena basin-density source rev a7275d5 and Lean map, incl inverse-linear floor d_N≥3/(128 K_seed N) for all units, thus every component including any escaping one has positive density (external theorem; no local replay). Sharp 175s count extends to arbitrary finite distinct odd paths by discarding last K_m origins to guarantee residual finite injectivity: F_m+K_m. Uniform high-path reciprocal tail tau(R)=O(R^(theta−1)log(R)^(-3/2)), explicit rational unrestricted 2^71/2^128 tails ≤.184600129440/.020303285086; raw first-hit trace sum D_N/N^theta finite, not sharp logarithmic occupation upper. Define c(x)=3x/(3x+1), w_k product, H(N)=B_N D_N, g(N)=delta N H(N) source Cesaro limit, delta=log(4/3)/2; B_N cycle geometric repeat factor or 1. Exact loss w_k/(3U^k x+1)=w_k−w_(k+1). Sum stationary leakage g(N)/(N(3N+1)) equals delta(1−sum_escaping d_D) by finite-target first-hit means and distinct-path tail plus tightness of high-cycle components. Restricted basin-1 sum equals delta mu_1; positivity makes equality to delta equivalent to full Collatz. Finite depth L_k=sum rho_k(N)/(N(3N+1)), exact cumulative =sum_odd x (1−w_K(x))/x. Source-shell m≥16K, if S_K≥floor(m/2) binomial count ≤2^K(3/4)^floor(m/2), otherwise states ≥2^(m/2); infinite source tail exponentially small. Thus Cesaro high-target tail uniform outside large cycles; exchange justified, mean L_k→delta(1−d_*), equivalent eventual periodicity. Finite criterion J_K restrict targets ≤any R_K→∞ reaching 1 by odd depth K; J_K→delta mu_1, equality would settle full conjecture. Also independent coefficient check by first-hit clock with fixed chosen roots and low/mid/high source split. No convergence rate. Exact controls 12,288 source identities, 15,360 finite-path budget cases, fraction/direct dyadic cylinder bounds through depth12 and independent reverse-doubling through depth16 (43,046,721 ternary residues), 26 overlapping intervals. Single-depth L_k not monotone (increases 2,5), rigorously below delta at 13–16, all tested Cesaro above; no finite-data limit inference. No new conjecture resolution or independent kernel/peer verification.

### 2027-01-02 · 05:09 Toronto · Pointwise trace convergence and exact masked-energy coefficient

[Note](notes/175v-pointwise-trace-phase-energy.md) · [Exact controls](checks/trace-phase-front-check.py) · [Output](checks/trace-phase-front-check.out)

Rechecked Shaik v1 Lemma 4 eq(6) all-power clock-sliced decay and Valbuena a7275d5 basin/Lean map (no local kernel replay). Apply 175t's vector progression mixing to first-hit depth labels weighted by W_N, including even targets: retained binary prefix stays exponentially above fixed root N, so killed-at-root covariance is exact apart from exponentially small product correction. Signed shell vectors have summable norms; exact even/odd inverse ratios 1/2, 3/2 with only finite root-return corrections give sum_k |a_(k+1)(N)/N−a_k(N)/N|<∞. Source first-hit Cesaro identifies individual b_k→delta D_N; periodic geometric convolution gives rho_k(N)→g(N) for every fixed positive target (not previously assumed). First-hit bound plus 175u path tail and cycle envelope sum a_v/(1−beta)≤P0 give a single summable domination. Hence individual L_k→delta(1−d_*), restricted single-depth finite basin-1 leakage→delta mu_1 for any R_k→∞, not only Cesaro. Uniform same-phase reciprocal mass ≤32 mu_D/c_* by disjoint unit basins and fan selection; localized complement bound yields m_(D,i)→delta d_D as i→−∞, zero as i→+∞, l1 over components and summable phase variation. Exact transport plus residual cutoff proves uniform interior h_K(u_j)→delta d_D for A≤j≤K−A as A→∞. Elementary parity-clock mismatch harmonic mass O(sqrt k) between U^k x≤R and x≤R(4/3)^k uniformly R≥3^k; high-source loss above 4^k also O(sqrt k). Component head A_(k,D)(exp(sk))/k→s mu_D/2+delta d_D (s≥log3). Post-K spine sources nonnegative phase have log density zero; combine head cutoff, interior estimate and source small-ancestor mask bound to obtain exact E_K/(K+1)→delta² sum_escape d_D². All analytic deductions conditional on cited inputs, no uniform rate, independent peer/Lean replay, or proof of required zero deficit/basin-1 equality. Exact finite checks 98,292 first-hit edge identities, two root-return corrections, 655,360 affine comparisons, 81,017 short-clock loss controls, seven certified first-hit sequences through depth10.

### 2027-01-02 · 05:19 Toronto · Joint weighted depth variation and signed-shell leakage estimator

[Note](notes/175w-joint-trace-variation.md) · [Exact controls](checks/joint-trace-variation-check.py) · [Output](checks/joint-trace-variation-check.out)

Read current main, Valbuena a7275d5 positive stationary envelope cor:integer and Lean map (source asserts Cesaro absolute, not pointwise), Shaik v1 Lemma4 polynomial clock-slice bound and App B. New vector includes all future depth/target emissions w_k a(U^k x), norm bounded for any polynomial-decaying weight with uniformly bounded repeated occupation; first-visit variant deletes at most prefix weight of spurious repeated roots. Retained high prefix errors exponential, 175t signed shell projection in joint l1. Exact odd-to-T weight ratio yields V_(k+1)−V_k=1/2 sum_shell B_t(k,·) minus periodic root deletion in first-visit case (summable a(N) beta_N/N). Thus sum_(k,N) a(N)|h_(k+1)−h_k|<∞ for repeated occupation weights, similarly first-hit b for first occupation. Leakage a=1/(3N+1) gives global l1 convergence and finite total variation without relying on inverse-linear floor/depth bound to establish existence. Critical a=N^(-theta)(1+log N)^eta eta<1/2 uses 175s-u distinct-path bound; repeated trace with cycle modifier 1−beta_N also has joint convergence, no unjustified uniform cycle factor. Quantitative L2 clock Cauchy–Schwarz with Shaik c(i)=.066 min(1,(395/(i+130))^3), simple prefix collision bound and explicit real errors yields leakage signed shell norm≤10^12 t^(-3/2), t≥4096. Signed finite-source estimator of full stationary vector Vhat_J=V_0+1/2 sum_(x<2^J) s0(x)G_x/x (G_x entire loss distribution), l1 error≤10^12/sqrt(J−1); truncated unknown sources add residual w_K budget. Same bound controls remaining depth variation using low-source losses. Certificate very loose, asks J>10^24+1 even for error below one; not usable at known verification heights and not equality proof. Exact 8,192+8,192 prefix-vector tests, 2,048 deleted-root identities, outward rounded signed partial estimates of six targets at cutoffs 2^8,2^12,2^16. No tiny-tail inference, no local Lean or independent verification, no Collatz resolution.

### 2027-01-02 · 05:28 Toronto · Mixed binary/ternary source marking at individual inverse depths

[Note](notes/175x-marked-source-depth.md) · [Exact controls](checks/marked-source-trace-check.py) · [Output](checks/marked-source-trace-check.out)

Rechecked Shaik v1 Lemma4 eq(6) arbitrary fixed conductor excess and Valbuena a7275d5 envelope prop:marked (Cesaro periodic mask) and basin source (no local Lean). Extend 175t signed projection to mean-zero sigma modulo 3^b: reversed prefix r=n−1, q=3^(r+b), shift 3^r(2^(1−v)z−2^(−v)), exact density (2/3^b) sum_z sigma(z) D_(n,v)(y−shift). Kills projection onto mod3^r; retained conductors d=n,...,n+b−1, suffix excess d−n fixed, so prefix collision + clock-slice Fourier bounds give all-power signed shell vector decay. Apply 175w records to get summable joint all-source ternary marking deviations from 2*3^(−b) V_k. Fixed binary residue u odd mod2^p determines first p shortcut bits and r odd inputs; affine y=Gx+C, G=3^r2^(−p), source ternary mark maps exactly to y≡C+Gz mod3^(r+b), y>C. First-visit deletion total finite by polynomial weight and x≥prefix/constant; finite y cutoff bounded by record norm. Ternary result and 175w summable fixed depth lag yield sum_k ||V_k^(u,z)−2^(1−p)3^(−b)V_k||_1<∞, both first and repeated occupations with respective weights. At fixed unit odd target source-floor positivity then means every odd mixed residue has a depth-k first-hit predecessor for all sufficiently large k, not merely Cesaro; relative error summable. Slow growing modulus diagonal non-effective. Same argument for 175v escaping phases shifts i→i+r, gives summable joint component/phase marking error and backwards class mass→2^(1−p)3^(−b)delta d_D. Necessary conditions and finite classifier barrier, not exclusion; no extension claimed to modulus primes other than 2,3 or actual zero leakage deficit. Exact 75 projection rows, 753 words, 92,565 residue identities, 8,176 prefix CRT/weight controls, 1,533 inverse parity replays, certified marked fraction intervals at five targets through k=9. No independent kernel/peer verification or resolution.

### 2027-01-02 · 05:39 Toronto · Exact harmonic finite part and regularity-only obstruction

[Note](notes/175y-harmonic-finite-part.md) · [Exact controls](checks/harmonic-constant-check.py) · [Output](checks/harmonic-constant-check.out)

Read Valbuena a7275d5 raw-divergent-excess/inverse-clock/envelope and Shaik v1 Lemma4 eq(6), standard Erdős–Turán inequality for measures. Define gamma_k=lim_R(sum_odd N≤R rho_k(N)/N−.5 log R). Exact inverse transfer, fixed valuation a progression CRT mean 2^(-a−1), uniform boundary tail O_k((a+1)2^(-a)), loss L_k yield gamma_(k+1)−gamma_k=delta−L_k. Thus gamma_k/k→delta d_*; sublinear upper suffices for no escape, not cycle exclusion. Full odd-period A_k, normalized real representative law nu_k: gamma_k=A_k−.5log(2q)+Euler/2+.5 integral C(u) dnu_k, C=sum_j(1/(j+u)−1/j) in [−1,0]. Primitive Fourier decay at conductor k−v3(m) gives all-power real absolute discrepancy via polynomial Erdős–Turán cutoff; bounded variation gives gamma_k=A_k−.5log(2q)+O_A(k^(−A)), and same head H_k(R)=.5 log R+gamma_k+O_(A,B)(k^(−A)) uniformly R≥3^k/k^B for fixed B. Linear excess localized below every such polynomial fraction, not excluded. Synthetic, explicitly NONSTATIONARY consistent cylinder law: unit floor plus disjoint sparse clopen spikes of amplitude N at k_j=m_j² selected odd units N≈R_j=2^m_j (k_j spikes), total mass tiny. All finite Lp, exponentially small primitive Fourier coefficients, finite integer limits, bounded normalized entries and summable depth variation weighted N^(−1−alpha) for every alpha>0, yet gamma_(k_j)/k_j has positive lower bound. Thus generic regularity alone insufficient; actual inverse recurrence essential. No counterexample to Collatz. Exact rational finite-part interval overlap with independently computed delta−L for six increments, 1,000 synthetic projection mass controls, no extrapolation or independent Lean/peer verification, no resolution.

### 2027-01-02 · 05:49 Toronto · Canonical inverse-law tilt, entropy and moving-height occupation residual

[Note](notes/175z-inverse-law-tilt.md) · [Exact controls](checks/inverse-law-clock-check.py) · [Output](checks/inverse-law-clock-check.out)

Rechecked Valbuena a7275d5 actual inverse-clock theorem, arithmetic lower envelope E=e_j↑ with E(n)=g(n), periodic marked means and Lean map, Shaik v1 eq(6) input behind 175v-x. Fixed odd unit root n, P_(k,n)(x)=3^k 2^(−S)/rho_k(n) on U^k x=n; actual stationary inverse marginal Q_n=(rho_k(n)/g(n))*g(x)*P. Exact E_P g=g(n)/rho_k→1, 175x marks E_P e_j→beta_j=int e_j↑1, hence positive tilt residual E_P(g−e_j)→1−beta_j. UI of g under P; trace value tends E(Haar) in law and first moment, under Q size-biased E(mu) in law. Joint binary/ternary source law under Q→uniform odd binary × mu; terminal fixed inverse gap blocks→iid geom 1/2 independent of ternary stationary endpoint, finite quotient/block TV; bounded empirical local observations→stationary mean in L2 by fixed-block finite dependence in limiting forward chain, no full-word independence/a.s. empirical claim. Envelope unbounded in every backward basin/mixed residue. Extend source Q a.s. height clock to periodic roots by geometric cycle exit; on units P dominated by Q, nonunit child x maps injectively to unit sibling 4x+1 with P ratio 4; unweighted P log X/k→lambda in probability. Repeated prefix cycles have uniform geometric tail under P and finite a.s. under Q; affine product clock S/k→2, under P exponential negative-binomial tail gives all normalized moments, entropy H(P)/k→lambda=log(4/3), Q information rate in probability only. Full word relative entropy vs independent geometric = k log3−log rho_k (not locally iid extended globally). Sum over depth of P(Y≤R)/log R→1/lambda via first-hit weighted density, cycle factor and individual trace convergence; triangular late-depth tail o(log R). Actual Q truncated e_j/g occupation has coefficient beta_j/lambda, same late-depth tail, but residual R_(n,j)(R)=n B_n/g(n) sum_(odd y≤R in basin) w_n(y)(g(y)−e_j(y))/y remains. Exact limsup Q occupation/log R=1/lambda+lim_j limsup_R R_(n,j)(R)/log R; pointwise tilt UI not uniform moving-height occupation. 4,926 exact inverse words/affine clocks, 60 finite cylinder tilt interval comparisons, rigorous mean S/k intervals for five targets through depth11. No local Lean/independent verification, bound of missing residual or Collatz resolution.

### 2027-01-02 · 05:59 Toronto · Uniform inverse-prefix convergence and rare-delay barrier

[Note](notes/176-uniform-inverse-prefix.md) · [Exact controls](checks/inverse-prefix-law-check.py) · [Output](checks/inverse-prefix-law-check.out)

Read main, rechecked Valbuena a7275d5 source fixed-target clock and inverse-clock (no expectation bound), arithmetic envelope/Lean map, Shaik v1 eq(6) behind 175v/x. Exact finite prefix law P_(k+ell,n)^[k]=P_(k,n) rho_k(n) rho_ell(y)/rho_(k+ell)(n). For ell≥j both rho_ell and g dominate periodic envelope e_j (conditional expectation density); E_P|rho_ell−g|≤(rho_(k+ell)(n)+g(n))/rho_k(n)−2 E_P e_j. First choose j with beta_j→1, then large k uniformly in ell≥j using 175x and pointwise rho, remaining finite k by Scheffe from exact means. Hence sup_k E_P|rho_ell−g|→0, uniform prefix TV sup_k ||P_(k+ell)^[k]−Q^[k]||→0. Transfer actual a.s. clock to prefix K−ell, last fixed ell tight geometric block: full finite path max_j|log Y_j−lambda j|/K and max_j|S_j−2j|/K→0 in probability and all Lp by existing exponential P clock tail. Uniform height profile→min(s/lambda,1), bounded empirical local observations converge stationary, full empirical gap measure expected W1→geometric. No growing-prefix iid claim. Remaining actual infinite occupation requires rare-late tail; explicit abstract NON-COLLATZ monotone odd path with Bernoulli summable rare delays length sqrt(R_j), disjoint within exponentially growing base gaps, has a.s./functional log clock, uniform strong packing, P_K suppressed delays>sqrt K gives exact log occupation coefficient and uniform prefix TV to Q*, yet Q* expected occupation/log R unbounded. Shows abstract prefix convergence + finite occupation + packing/clock insufficient without arithmetic tilt/recurrence. Exact 60 finite-prefix TV and normalization interval comparisons across 4,926 literal words, 896 rare-delay finite deterministic/coupling controls. No local Lean/independent verification, actual residual bound or Collatz resolution.

### 2027-01-02 · 06:09 Toronto · Positive arithmetic envelope innovations and harmonic-head tightness

[Note](notes/176a-positive-envelope-innovations.md) · [Exact controls](checks/envelope-innovation-check.py) · [Output](checks/envelope-innovation-check.out)

Rechecked Valbuena a7275d5 arithmetic infimum/marked mean/actual kernel and Shaik v1 Lemma4. For true periodic infima e_j of integer trace g, inverse transfer S preserves mean, Sg=g, and Se_j≤e_(j+1) by exact residue compatibility. Positive innovations b_j=e_(j+1)−Se_j have masses m_j=beta_(j+1)−beta_j summing to one; exact tower e_J=sum_(j<J) S^(J−1−j)b_j. General periodic finite-part drift Gamma(Sf)−Gamma(f)=delta mean(f)−L(f), uniform head formula Gamma(f)=H_f(2·3^j)−mean(f) log(2·3^j)/2+O(mean(f)). Fixed positive seed dominated by g has marked transfer limit and Gamma(S^kf)/k→mean(f)delta d_*. Sandwich with S^(J−M)e_M: H_(rho_J−e_J)(2·3^J)=o(J), uniformly also up to any fixed exp(sJ); Gamma(e_J)/J→delta d_*. Propagated fixed seed approximates normalized period head with error (1−beta_M)(log3/2+delta d_*), similarly at larger exponential heights. New actual trace lower bound liminf H_g(R)/log R≥1/2+delta d_*/log3; upper criterion sufficient for no escape only. Fresh innovation own-scale heads sum o(J); normalized propagated harmonic head, leakage and fixed-root mass allocations converge in TV to (m_j). Exact residual r_(j+1)=Qr_j−b_j/g. Matching-conductor envelope gap not the actual g−e_j moving-height occupation residual; positive fixed seed itself generates its share of any escaping excess. Five exact finite synthetic stages, 363 main transfer rows, 10 rigorous finite-part interval comparisons and 20 head identities. No local Lean/independent verification or resolution.

### 2027-01-02 · 06:18 Toronto · Real parity flux and signed escape criterion

[Note](notes/176b-real-parity-flux.md) · [Exact controls](checks/real-parity-flux-check.py) · [Output](checks/real-parity-flux-check.out)

Rechecked Valbuena a7275d5 harmonic equation, periodic-basin mean/coalescence, component natural density/positivity and Lean claim map. For actual h(n)=g(n)/n, odd/even H heads A_D,B_D within any component union: exact B_D(2R)−B_D(R)=A_D(R)−A_D((2R−1)/3)+L_D((2R−1)/3); also exact fixed v2-section formula. Log-height integration (a=log2,b=log(3/2),t=log R) yields ∫_[t,t+a]B_D(e^u)−∫_[t−b,t]A_D(e^u)=delta(mu_D−d_D)t+o(t) jointly in l1. Affine cutoff shift cost ≤4L_D/3, leakage remainder Cesaro. Monotonicity bounds aB_D≤bA_D+delta(mu_D−d_D)t+o(t) without upper or local-increment assumptions. Fixed e_j periodic component masks give l1 even lower baseline. Thus component-vector positive deficits relative to mu_D/2+delta d_D/b for odd trace, and delta d_D/b for odd-minus-even, vanish after normalization. Improves 176a log3 coefficient, complements source single-spine raw excess: signed sublinear subsequence would exclude escape, not cycles. Finite signed linear slope equivalent to finite odd slope with exact conversion via second integration/monotone difference quotient. Exact positive real Mellin flux (2^s−1)B_s=(1−(2/3)^s)A_s+(2/3)^sL'_s; signed series can only converge absolutely for real s>0 by cutoff inequality. Convergent s→0 with s(A_s−B_s)→0 would suffice for no escape. Neither cancellation nor convergence range near zero proved. Exact 120 binary recurrence rows, 139 cutoff and 556 valuation comparisons, 512 finite injected paths/800 vertices, 798 source-defect flux and 4 Mellin identities. No local Lean/independent verification or resolution.

### 2027-01-02 · 06:26 Toronto · Spine-only microscopic profile, unmasked soft energy and finite parity aggregate

[Note](notes/176c-spine-only-profile.md) · [Exact controls](checks/spine-profile-check.py) · [Output](checks/spine-profile-check.out)

Rechecked Valbuena a7275d5 components/envelope and Shaik v1 (6); use 175v uniform interior spine and macroscopic component heads. For each escaping D fix odd spine u_(D,j); C_(D,K)(s)=K^(-1) count j<K with log u_j≤sK. Positive residual rho_K−e_M, finite component core and total head limit prove uniform compact-s l1 component profile A_(K,D)(exp(sK))/K=s mu_D/2+delta d_D C_(D,K)(s)+o_l1(1). Selected interior spine error o(K), baseline selected mass O_M(1) by distinct packing; leftover ≤S'(1−beta_M)/2+delta tail d_D. Saturates at s≥log(3/2), much below ternary period. All bounded continuous tests f similarly: harmonic-weighted profile baseline f(0)s mu_D/2 plus delta d_D f(delta d_D)C. Thus exact unmasked soft energy limit K^(-1) sum_(odd n≤3^K) h_K(n)^2/(1+h_K(n))=sum_D (delta d_D)^2/(1+delta d_D) (asymptotic equality), zero iff no escape; avoids unbounded test and return mask. Finite binary parity flux integrated across depths telescopes odd head difference; common R_K=4·3^K, t_K=log R_K. Xi_(K,D)=K^(-2)sum_(k=1..K)(A_(k,D)(R_K)−B_(k,D)(R_K)); exact asymptotic log2 Xi_(K,D)=delta d_D[lambda/2+K^(-2)sum_(j<K)min(t_K,log u_j)]+o_l1(1) using integrated profile. Global liminf Xi≥delta d_*lambda/(2log2), limsup≤delta d_*/2; zero subsequence suffices for no escape; no bound established. 10 certified finite-depth parity and soft energy tables, 12 rigorous log-integrated cutoff identities and 342 exact synthetic profile area checks pass; finite parity signs negative at depths 2–10, no extrapolation. Extra cycles still separate. No independent Lean/peer verification or resolution.

### 2027-01-02 · 06:37 Toronto · Signed two-clock Green representation and inverse clock limits

[Note](notes/176d-two-clock-green.md) · [Exact controls](checks/inverse-two-clock-check.py) · [Output](checks/inverse-two-clock-check.out)

Read Valbuena current a7275d5 and Shaik v1 (6). Retain both remaining shortcut/odd clock labels in 175v/x signed-shell proof: any fixed centered ternary mark has absolutely summable signed error over (p,q); likewise weighted global paired escaping phases. For actual weighted all-source first-hit array M, B=s0 signed mark, exact M=(S_p+S_p S_q)M/2+J with J=root injection+S_p S_q B/2−unique periodic root return; J in l1. Explicit binomial causal Green in p and geometric resolvent/NB in q; fixed shifts/lags of kernels TV-close, cut signed forcing to finite core. Charge=sum J=delta D_N by prior individual trace; all-source fixed p row→delta D_N Bin_p in l1, fixed q row→2delta D_N NB_q; odd-only half factors. Joint entire total clock with fixed mixed source residue via affine prefix and l1 higher-ternary mark, finite first-hit deletion. Geometric repeated-cycle convolution preserves clock law. Thus fixed unit odd root P_(k,N) valuation sum and actual stationary Q_N tilt both TV approach NB(k,1/2); Q by positive e_j approximation and missing mass→0, joint fixed residue/clock. Log-height CLT normalized sqrt(2k) log2 via distinct-path product and tight repeated cycles. Global paired phase M_{D,p,q} reverse recurrence, uniform fixed-shortcut-phase reciprocal bound charging nonunits through halving+odd step, positive phase row vanishes by basin exhaustion. Summable discrepancy total 2delta d_D; solve toward +infinity and finite-core kernel comparison yields joint l1 reflected binomial law in shortcut phase −m, reflected NB in odd phase −m (odd-only half mass). Rare late-depth occupation still not bounded; no first moment of signed forcing or tilt rate. Exact 6372 killed source records, 1470 Green checks, 525 marked-prefix rows, two root-return charges, five synthetic TV comparisons and 276 NB convolution coefficients. No local Lean/independent verification or resolution.

### 2027-01-02 · 06:46 Toronto · Height-moment forcing and bounded logarithmic discrepancy

[Note](notes/176e-height-renewal.md) · [Exact controls](checks/height-renewal-check.py) · [Output](checks/height-renewal-check.out)

Rechecked Valbuena current a7275d5 and Shaik v1 (6). For 176d first-hit two-clock forcing J, H=log2 N+p−kappa q=log2(x/W_N), kappa=log2 3; W_N≥1/P0 on distinct prefix. All-power signed shell estimates ⇒ all absolute height moments of J finite, no time moment. Unweighted variant adds summable affine reciprocal correction 3/(2y−1)−3/(2y), deletes root return at 1/N. Auxiliary positive-drift walk geom(1/2)−kappa, mean mu=2−kappa, has V(t)=sum_r Pr(Z_r≤t)=t_+/mu+O(1) by Chernoff, integrable first upcrossing, memoryless bounded overshoot and Wald. Apply to geometric Green forcing ⇒ weighted and ordinary fixed-basin log counts D_N log R+O_N(1), d_N log R+O_N(1), odd-only half coefficients, unweighted two-clock row limits with charge delta d_N. Direct truncated late-depth estimate O(e^(−cL)+(1+L)F_N(epsilon L/(2mu)))=o(log R) at q≥(1+epsilon)log R/lambda, L=log2 R, F_N total forcing odd-depth tail, no full time moment. Separate uniform real renewal of invariant component vector (and w_infty escaping vector): exact H(t)=.5H(t−1)+.5H(t+log2(3/2))+F(t), F→F_inf with all-power tail by signed partial shells and affine cutoff/summable correction. Positive drift bounded-step potential and interval occupancy bound convolve summable error: sum_D |unweighted component log head−mu_D log R|=O(1) and weighted escaping analog d_D log R jointly. These do not bound unbounded g tilt; missing stationary occupation and extra cycles remain. 6372 exact height identities, 1470 exact unweighted Green comparisons, 21 rigorously enclosed rational-proxy renewal potentials. No local Lean/independent verification or resolution.

### 2027-01-02 · 06:57 Toronto · Actual stationary inverse signed drift renewal

[Note](notes/176f-stationary-drift-renewal.md) · [Exact controls](checks/stationary-drift-check.py) · [Output](checks/stationary-drift-check.out)

Use actual g harmonic/Q inverse kernel Valbuena a7275d5, 175u path packing, 175z/176d clocks and 176e auxiliary potential; checked classical Blackwell renewal theorem. Fixed nonperiodic unit odd root: binary Q inverse transition even g(2x)/(2g(x)), odd complement; unique-path mass m(x)=N g(x)W_N(x)/(x g(N)), proxy H=log2(x/W_N), increments +1 or −b. Signed local drift d=1−g(2x)/g(x) in [−1,1]; cumulative M,O,C for binary/odd visits and d-weighted visits. Distinct-path count bounds M(t)≪2^(theta t)/(1+t)^(3/2), theta<1. Exact M(t)=root+.5M(t−1)+.5M(t+b)+.5[C(t+b)−C(t−1)]; O(t)=root+.5[M(t+b)+C(t+b)]. Iteration using Chernoff eta between theta log2 and log2 proves absolute Green formula M=V(t−h0)+K*dC with K=.5[V(v+b)−V(v−1)]≥0 bounded and negative exponential tail. Ladder height Blackwell yields K_inf=kappa/(2nu), nu=(2−kappa)/2. Integrated formula ∫M=∫V+K*C. Finite signed C/t→c iff finite odd O/t slope, equals (1+c)/(2nu); reverse direction bounds M=O(t) using C shifted odd measure minus M and positivity K. Even limsup C/t≤0 suffices for desired actual Q expected odd occupation/log R→1/lambda via integrated upper and a.s. clock/Fatou lower. Discounted identity where convergent; unbounded tilt signed drift cancellation not proved. Fixed-root control alone not full global escape exclusion. Exact finite synthetic rational reverse laws: 819 two-clock drift cells, 243 potential cutoff identities, 9 discounted finite-terminal identities; no actual g computed or local Lean/independent verification/resolution.

### 2027-01-02 · 07:08 Toronto · Conserved escaping-phase flow and collision flux

[Note](notes/176g-conserved-phase-flow.md) · [Exact controls](checks/phase-flow-check.py) · [Output](checks/phase-flow-check.out)

Rechecked Valbuena a7275d5 current revision and Shaik v1. Hypothetical escaping D: define a(x)=ordinary basin density, b(x)=w_infty(x)D_x=h(x)w_infty(x)/delta. Finite shortcut predecessor partition and actual odd harmonic identity give both conserved pushforwards; odd countable additivity justified by b>=a/P0 and residual weighted density. Fixed phase ancestry exhausts D, exact sums a=mu_D and b=d_D. Normalized two-sided flows concentrate on positive spine; weighted backward kernel is actual Q. At negative phases all first-hit prefix vertices exceed any fixed bound eventually, uniform D_x/a(x)->1 via 175u tail, so untwisted trace phase mass tends delta mu_D vs delta d_D at positive end. Full bi-infinite RN tilt equals (mu_D/d_D) product of all correction factors, expectation d_D/mu_D under ordinary law. Extend 176d marked fixed-p binomial to arbitrary fixed binary residue and e_j tilt, then actual Q binary odd-clock TV limit. Via fixed late spine core and complement exhaustion, trace flow negative phase paired clock reflected Bin/NB and height CLT; largest atom vanishes in both flows. Squared b phase energy increases 0 to d_D^2; exact global sibling merger sum 2 sum_{y in D, y=2 mod3} b(2y)b((2y-1)/3)=d_D^2, ordinary analogue mu_D^2, higher moment flux and two independent paths' first merger law. Not an escape exclusion; extra cycles untouched. Six finite synthetic rational trees depth 16: 606 leaves, 1795 conservation and 1795 kernel cells, 576 moment flux rows pass. No independent verification or local Lean replay; unresolved.

### 2027-01-02 · 07:16 Toronto · Global unmasked basin-merger moments and small-ancestor tail

[Note](notes/176h-global-merger-moments.md) · [Exact controls](checks/global-merger-check.py) · [Output](checks/global-merger-check.out)

Read current Valbuena a7275d5 specifically countable component laws, basin boundary and small-ancestor proof, inverse-linear positivity and component exhaustion; latest Shaik v1 checked, not needed for this deduction. For unweighted basin density a, local nonnegative projected moment Phi_r(y)=(A+B)^r−A^r−B^r with A=a(y)−a(2y), B=a(y)−a(other predecessor or zero), r>1. It equals predecessor power deficit at nonperiodic y and automatically zero on periodic y, unlike naive sibling product. Fixed nonperiodic tree levels conserve a; fixed-basin boundary directly kills deepest-level r-energy without clock limits, exact full flux a(N)^r. Independently recover 176g escape flux (including survival b) by cofinal exhaustion. Periodic components partition into finitely many off-cycle entry trees; countable label masses m_l (escape component or periodic entry tree) sum 1. Global C_r=sum Phi_r=sum m_l^r≤1, equality iff classical Collatz since real cycle 1↔2 has single entry root 4 and every nonempty other component positive. m=a(4) gives m^r≤C_r≤m^r+(1−m)^r. Small ancestor support S_M union of orbits of first M seeds: a≤epsilon(M)=O((log M)^−c) outside, disjoint maximal cut trees and untouched labels give total outside flux ≤epsilon(M)^(r−1). Finite orbit prefix F_(M,L) missing flux ≤this plus sum over seeds [mu_D^r−a(T^L u)^r], telescoping; quantities unknown, no effective spine rate. High-density superlevel sets finite off escape spines; positive subsequential limits a(n) exactly escape mu_D, D_n exactly escape d_D. Weighted first-hit merger Psi_r has correction loss sum on nonperiodic-to-nonperiodic edges; global sum equals escape d_D^r plus entry D_z^r plus edge losses. Off S_M weighted/ordinary difference ≤(1−exp(−r tau(M)))epsilon(M)^(r−1). Five finite synthetic rational trees depth14, 1400 nodes, 3138 local and 165 cutoff checks pass, actual cycle cancellation tested with entry root4. New criterion not equality proof; no independent Lean/peer verification or resolution.

### 2027-01-02 · 07:25 Toronto · Uniform basin-density approximation and finite-budget merger laws

[Note](notes/176i-uniform-basin-first-merger.md) · [Exact controls](checks/uniform-basin-merger-check.py) · [Output](checks/uniform-basin-merger-check.out)

Rechecked Valbuena a7275d5 fixed-basin boundary, countable labels, weights and fixed-target first-hit clock, 176h merger/high-density structure. Laminar backward basins; finite label core + disjoint root inverse levels with vanishing max mass gives finite cut of nonperiodic basins each a≤epsilon and total ≥1−epsilon. For empirical log-uniform a_R,D_R and cut discrepancies Delta_a,Delta_D, uniform sup errors ≤epsilon+2Delta_a and epsilon+Delta_a+Delta_D by laminar contained vs included cuts and exact first-hit weight factorization; thus sup over all integer targets→0. Odd first-hit time law extends dyadic lifts; affine relation gives shortcut p/log R≈(2/lambda)log x/log R on fixed basin, lambda=log(4/3). Log-uniform height gives fixed y finite-budget a_(R,K)→theta(c)a(y), D analogue, theta=min(1,c lambda/2), K/log R→c. Uniform missing mass sup(a_R−a_(R,K))→max(largest escaping mu,(1−theta)sup a), weighted analogue d, including finite superlog budgets. At c≥2/lambda zero iff eventual periodicity, not extra-cycle exclusion. For r independent sources and separate budgets, exact first nonperiodic merger array product of target a_(R,K_i) minus sum over predecessors product a_(R,K_i−1). All-time label mass moment and 176h equality give l1 tightness, truncated merger array→product(theta_i)Phi_r in l1; location/normalized first clocks product law. Include periodic entry tuples, hit at fixed cycle vertex after bounded extra time: finite-prefix common vertex probability→product(theta_i) sum_D mu_D^r, equality 1 at adequate budget iff classical Collatz. Limit value still unknown, no uniform target time theorem or finite extrapolation. Exact checks: 7989 affine first-hit records, 2765 uniform cut cells, 343 weighted factor cells, 72576 direct pair/triple tuples across 11 unequal budgets, 330 local merger cells. No independent verification, local Lean or resolution.

### 2027-01-02 · 07:34 Toronto · Excursion-count concentration and counted-pair disagreement clock

[Note](notes/176j-disagreement-clock-excursions.md) · [Exact controls](checks/excursion-clock-check.py) · [Output](checks/excursion-clock-check.out)

Revisited arithmetic pair route, Notes 157/158/167/168 and current Plasma 71b5307 pair law. Leen prior sharp physical-time tail explicitly credited; DOI inaccessible, Weaver attribution checked, no novelty claim for square-root/capacity. Fair-bit affine power-of-three slopes: signed adjusted count gap D, normalized offset R. R^alpha contraction via convexity and individual fair parity multipliers, weighted e^(−eta|D|) occupation and compact tie steering give E sum_(unmerged ties)(1+R^alpha)≤C_alpha(1+R0^alpha), a.s. absorption. Predictable launch recursion on binomial moments gives E(1+z)^J≤1+(1+R0^alpha)Cz/(1−Cz) for total launches J. Burn-in O(log(2+R0)), Tanaka martingale J_l≤|D_l−d|+|M_l| and Cauchy with R_l^(1/2) bound yield P(J≥u)≤C exp(−c min(u²/(1+log(2+R0)),u)), all moments at log-offset square-root scale. Embedded unit-move count N=initial H_|d| plus adaptive excursions L=1+H_1. Exact PGF 1−E z^N=1−r(z)^|d|+sqrt(1−z²)E sum_launch z^S, capacity Lcal=|d|+EJ. Reflection and predictable two-long-duration bound with O(log n) launch truncation give move-clock tail sqrt(2/pi)Lcal/sqrt n+O_(fixed pair)(n^(−3/4)log^(3/2)n). Finite launch-start core gives signed Rayleigh survivor magnitude, weights (Lcal±d)/(2Lcal); bounded stop at ±h gives h(P+−P−)=d, h(P++P−)=|d|+EJ^(h)→Lcal. Physical counted merger tail at least move-clock tail; light failed-tie count does not remove long-excursion barrier or imply label disagreement. 532480 exact affine replay steps, 19764 reflection/tail cells, 9 adaptive finite PGF comparisons pass. No independent proof verification, local Lean or resolution.

### 2027-01-02 · 07:44 Toronto · Odd-level exact clock and finite-conductor even-gap defect

[Note](notes/176k-even-gap-clock-defect.md) · [Exact controls](checks/pair-clock-residue-check.py) · [Output](checks/pair-clock-residue-check.out)

Rechecked Plasma 71b5307 and Weaver Paper13/v1 (stronger conditioned interior clock theorem), Leen prior physical leading constant credited. At nonzero oriented gap d, v=v2(3^d−1), same-parity holds H obey P(H≥l)=1_(2^min(l,v)|I)2^(−(l−v)_+); next move duration W=H+1 has mean 1+sum_l≤v 1_(2^l|I)+1_(2^v|I), centered increment zero or geom0−1. Repeat 176j factorial-moment induction on all zero-gap dates to get exponential tail of total physical zero occupation for fixed pair. Even→odd launch's two new offsets opposite parity, odd gap v=1; averaging entering sign gives exact geometric(1/2) odd-level wait, no independence from full signed bridge. Concrete (d,I)=(4,3) next even arrival has even intercept probability≥3/4, nonzero gap2/4/6; local uniformity false. At other even levels signed predictable clock defect D=sum_(l≤v)(1_(2^l|I)−2^(−l)) plus same term at v. Martingale exponential bounds give uniform prefix physical clock S_(k∧N)=2(k∧N)+sum defect+O_B(sqrt(n log n)) outside O_B(n^−B). Extend embedded signed walk after death; modulo q corrector u_q(r)=r²/q−r solves (I−P)u=1_(q|r)−1/q, neighbors diff≤1. Max Azuma over q dyadic≤n^(3/4), larger q excluded for nonzero gaps by displacement, controls high conductor defect on every interval ≤2^(3−K)(b−a)+O_B(n^(3/4)+sqrt(n)log^(3/2)n), valid conditionally on polynomially rare events. Remaining finite masks v≥l,v=l and intercept mod2^l; aggregate truncated cancellation equivalent to conditional move-clock slope2, suffices via uniform physical interval bound/finite mesh for known chronological coefficient 2 Lcal/sqrt(pi). No new proof of this cancellation, no label constancy. Exact 7008 holding congruence rows, 17000 odd-wait mixture cells, concrete nonuniformity and 32766 Poisson corrector cells pass. No independent verification or resolution.

### 2027-01-02 · 07:54 Toronto · Effective counted-pair capacity enclosure

[Note](notes/176l-effective-capacity-enclosure.md) · [Exact controls](checks/capacity-cert-check.py) · [Output](checks/capacity-cert-h9-M64.out)

Rechecked Plasma pair manuscript 71b5307, 176j–k; existing Leen and Weaver physical-rate work credited. Weighted live occupation s=49/50 gives K_n≤5195 A_n+1004794, weighted sqrt(R) budget B_n≤98G0+100 K_n; steering every tie with |I|≤2(1039000)^2<2^41 in ≤300 prescribed bits proves A,EJ≤2^310(1+sqrt(R)). Burn-in 24 ceil(log2(2+R)) refines EJ≤36C+sqrt(l); conditional Jensen envelope F(g)=36C+sqrt(24(1+2log2(2+g))). For adjacent pair, exact finite p_n=survival, L_n=EJ_n give residual 0≤Lcal−L_n≤p_n F(35/p_n), effective although huge constants. At gap barrier h, killed walk Green counts 2(h−k)p departures from absolute level k; using barrier-centered weight s^(h−|D|), conditional sqrt(R) at first exit ≤g_h=h s^h(1+3C)+5000(4+ceil(log2 h)). With L_h=h p, relative enclosure L_h≤Lcal≤L_h(1+F(g_h)/h). Exact integer frontier DP (h=9,R≤64,n=200) yields Lcal>3.457; no tight upper numerical estimate, no extrapolation. 100000 steering lengths, 12288 independent literal-coefficient replay words, 19019 rational Green recurrence cells and conservation/Tanaka assertions pass. No independent formal verification or classical resolution.

### 2027-01-02 · 08:04 Toronto · Directed dyadic birth criteria for exceptional components

[Note](notes/176m-directed-dyadic-births.md) · [Exact controls](checks/dyadic-birth-check.py) · [Output](checks/dyadic-birth-check.out)

Read 157/158/167/168/106, current Plasma pair manuscript and Paper374; external Mazur fixed-target lower-density theorem (public Lean statement) retained, no independent rebuild. For invariant binary f, dyadic normalized mixed cell count V_i and directed births B_i^e of pattern (1−e,e,1−e) at 2n,2n+1,2n+2 satisfy 2V_(i+1)=V_i+2(B_i^0+B_i^1), V_i=O(i^−1/2). A gain of either color along refined mantissa profiles requires an initial mixed cell or a birth of that direction; exact L1 gain ≤V_a+sum_(a≤i<b)B_i^e. On logarithmic mantissas F_i, bounded shifts and exact f(2n+1)=f(3n+2) yield ||F_i−F_i∘rotation(log2 3)||_1=O(i^−1/2). Nonzero Fourier coefficients ≤C i^−1/2 3^|k| by integer separation. Positive lower initial-segment density of both colors transfers to every octave by bounded doubling of a recent large subset; means in [eta,1−eta]. Apply weak mixing against F_a or 1−F_a; Fejer order 2^(3a) and b=2^(2^(4a)) give uniform gain ≥eta²/2 for all large a. Thus each directed tail window has sum B_i^e≥eta²/8. Either directed series finite iff classical Collatz under retained inputs; both converge when weighted by i^−p for p>1/2, no positive weighted divergence exponent established. 286 finite synthetic copy assignments, 561724 pointwise containment checks, 399 exact rational separations pass. No independent formal verification or solution.

### 2027-01-02 · 08:13 Toronto · Critical directed birth mass at exact parent valuation two

[Note](notes/176n-valuation-two-birth-transfer.md) · [Exact controls](checks/birth-valuation-two-check.py) · [Output](checks/birth-valuation-two-check.out)

Read 069,071,167,168,176m and rechecked current Plasma 71b5307 and Weaver Paper374/v1. Uniform local certificate: odd x has f(4x)=f(4x+1)=f(x), middle f(8x+1)=f(9x+2). For v≡5 mod6 set z=(16v+1)/3 odd; T(z)=8v+1 and T^4(8z+1)=72v+8=16T(3v). Thus exact signed two-birth telescope gives 1_(f(v)=1−e,f(3v)=e)≤b_e(4v)+b_e(4z); both parents v2=2, between 4v and22v, multiplicity≤2. Normalized octave transfer d_i^e≤4Q_(i+2)^e+16Q_(i+4)^e+32Q_(i+5)^e for Q restricted to valuation two. Conditional on 168 directed tripling proof, both Q series at i^−p diverge iff p≤1/2 for a nonconstant invariant; convergence p>1/2 from 176m; finite-window transfer below80v. Fixed-affine obstruction: terminal roots for v=6u+5 and3v are (9,8),(27,23); same-root adjacent parents have t=v2(a), j≤2. Exact numerator correction difference 3^j classifies all adjacent possibilities; none can yield midpoint with target root via one birth. Parent valuation≥3 never occurs in initial class; valuation-one birth always remains in initial class. Hence no proof restricted to these high/one layers, and two invocations optimal in fixed-affine class, not arbitrary conditional parity proofs. 101000 integer replays and symbolic terminal paths pass; 30871 inverse words through t100, 882 classified adjacent pairs pass. No independent formal verification of earlier directed tripling input or new deductions; classical problem unresolved.

### 2027-01-02 · 08:22 Toronto · Relative signed valuation-two birth budget

[Note](notes/176o-signed-birth-budget.md) · [Exact controls](checks/signed-birth-budget-check.py) · [Output](checks/signed-birth-budget-check.out)

Read 106/174d–e/175x/176m–n; rechecked Valbuena main a7275d5, Shaik Jan1 v1 Lem4(6). Generalize 106 fair physical-word entropy-spacer proof to fixed b ternary digits: expectation M_b of maximum squared nonzero conditional block character bounded by block entropy deficit; sum_(s≤2v+1)M_b(64v,s)≪_b log v; split v,v,64v,remainder, reveal counts and lower p_i+k_i ternary digits, unit-frequency factors and binomial spacer give M_b(d,1)≪_b v^−1/2 log(v) M_b(v,1). All-power decay extends source residue mask conditional on (T^d,J_d) to fixed 3^b. Retaining 174e clipped strict-arrival and relative head transport inputs, obtains signed centered harmonic mask sum uniformly O(rho_g) with existing limit for g invariant (mass rho) or min threshold (mass F(Y)); odd restriction by exact doubling. For odd x, signed valuation-two birth beta_f(4x)=f(9x+2)−f(x). Exact change y=9x+2 gives D_g(X)=G_odd,9·1_(2 mod9)−1(9X+2)+H_odd,g(9X+2)−H_odd,g(X)+sum_(y odd,2 mod9)18g(y)/(y(y−2)); natural density gives window limit rho_g log9/2. Threshold birth differs only x<Y, error bounded by g_Y(9x+2) on x≥(Y−2)/9, harmonic cost O(F(Y)). Signed birth sum converges with uniform bound O(rho_g), critical weighted tail O(rho_g/(log X)^p), high-min threshold signed mass O(F(Y)/(log(2+Y))^p). Under 176n divergence input both positive critical masses diverge but difference converges, truncated ratio→1; cannot settle by signed cancellation alone. 12000 fixed-width decompositions, 20000 recovery cells, 140 harmonic clipping checks, 13750 stopped-min threshold cells including 23 early corrections pass. No independent kernel rebuild, formal verification or classical resolution.

### 2027-01-02 · 08:30 Toronto · Growing-width residue TV and joint head/source marks

[Note](notes/176p-growing-digit-head-mixing.md) · [Exact controls](checks/growing-residue-tv-check.py) · [Output](checks/growing-residue-tv-check.out)

Read 106/107/108/174d–e/176o and rechecked Plasma 71b5307 T1 (wider linear extra-digit theorem at fixed power error) and landing marks, Valbuena a7275d5. No best-width/priority claim. Expected squared block TV D_b(d,s) bounded by entropy deficit independent of alphabet; sum_(s≤2v+1)D_b(64v,s)≪b log v for b≤v. Centered convolution TV≤2TV1·TV2, spacer v,v,64v,remainder gives D_b(d,1)≪b log(v)/sqrt(v) D_b(v,1). Iterate ≍epsilon log d times for b≤d^(1/2−epsilon), log-square exponential joint TV error retaining (T^d,J_d), arbitrary interval one 2^d remainder. Entropy deficit of low K digits O(log d) bounds typical state cell size by 2^((gamma+o(1))d); TV→1 above b≥(gamma/log2 3+xi)d (full joint state on fair block). Apply (108) clipped strict arrivals and early-test error to growing quotient at t≥b^(2+eta). Early reciprocal mass O(1/w) per date and relative head transport give residue-vector harmonic norm O_eta((1+b)^(2+eta)rho_g); continuous centered masks with summable weighted cylinder increments allowed. On comparable interval size X, early heads ≥sqrt X cost O(X^−delta_a/2); late strict cell bound gives full head/residue TV O(exp(−c log²log X)+X^−delta_a/2), b≤(log X)^(1/2−epsilon). Prefix r mod2^p maps ternary source residue s to CRT class c+3^j2^−p(s−r) mod3^(j+b) on image interval, loss≤3^p; p=o(log²log X) and qualitative empirical head-law convergence yield joint uniform binary × ternary × head law in TV. Not a two-track result or a convergence proof. 60 rational convolution tests, complete-block state/mark census d8,12,16 widths1–5, 3536 CRT/head transport cells pass. No independent verification of head prerequisites or new deductions.

### 2027-01-02 · 08:39 Toronto · Capacity-biased source prefixes and final gap excursion

[Note](notes/176q-capacity-biased-prefix.md) · [Exact controls](checks/capacity-prefix-check.py) · [Output](checks/capacity-prefix-check.out)

Rechecked Plasma 71b5307 uniform permanent pair law, last split, landing law and Valbuena a7275d5. Fair capacity h=|D|+EJ is harmonic, prefix transform 2^(-p)h(S_p)/h(s). Stopped second moment E D_p²=O_s(sqrt(p+1)); survived-weighted sqrt(R) contraction gives E sqrt(R_p)=O_s((p+1)^(-1/2)), capacity residual same, E h(S_p)²=O_s(sqrt(p+1)). Exact transform mixture selects initial excursion with weight |d|/h or each fair launch prefix with probability weight/h; conditional continuation is killed-walk distance transform, no later returns to zero. Last launch date tail O_s(p^(-1/2)), index mass P(J≥k)/h, final sign (h±d)/(2h), unit-clock transformed Green visits 2k min(a,k)/a and gap tends infinity; stopped gap-barrier approximation TV≤1−Hp_H/h, effective via 176l. Binary-prefix entropy deficit (1/2)log p+O_s(1). For arbitrary p,q=o(log₂X), CRT after binary prefix and external uniform pair law: bad gap >sqrt(B)((p+1)/B)^(1/8) has fair mass o(B^(-1/2)) and transformed mass o(1) by second moments. All retained states have h=o(sqrt B), class conductor o(B), relative errors summed by harmonicity. Conditional on actual permanent counted disagreement, joint TV to transformed p bits × uniform q ternary digits × independent two component laws; fixed mantissa subintervals also allowed. Conditional on nonconstant-label premise and actual unequal components, same digits, independent law restricted to unequal labels, gap diverges in probability at growing sublog date. Distinct counted charge is not distinct component; no proof of zero disagreement coefficient. 360448 affine replay steps, 57339 prefix cells, 4580 barrier prefix rows, 12528 exact killed Green cells, 370260 CRT replay cells pass. External Subspace-Theorem pair-law input and deductions not independently or formally verified; classical conjecture unresolved.

### 2027-01-02 · 08:50 Toronto · Two-sided stopped sibling ranks under the capacity law

[Note](notes/176r-two-sided-counted-siblings.md) · [Exact controls](checks/stopped-rank-check.py) · [Output](checks/stopped-rank-check.out)

Rechecked Weaver Paper124/v1 stopped-sibling lemma and Plasma 71b5307 pair/last-split/short-interval theorems. Extend the prior minimum-numerator stop to both rank tails modulo m·3^j. At inverse slope first cross L, regular all-subinterval gains beyond K=O(log M) give numerator-radius O(L log M), not M L; binomial prefix deviations restrict stop length to O(M^(1/2+delta)) choices. Set L comparable R/log M, M comparable log R. Fair rank error <=O(M^-10+M^(1/2+delta) k m/L); transfer via 176q Q(A)≤C M^(1/4)sqrt(P(A)). For k=floor(L/(m M^(1+epsilon/2))), both directions around both anchors have ≥floor(c_epsilon R/(m(log R)^(1+epsilon))) counted siblings inside radius R in their own residue classes, with Q probability→1 uniformly in prescribed m. Fixed m almost surely all large R with exponent 3+epsilon by dyadic summation. On actual unequal labels conditional on nonconstant component law, 176q transfers to every growing R with log R=o(log X). Fixed triple O(t^-3/2) times O(t) transformed density proves every third translate eventually merges with one anchor; normalized last-split cut law thus excludes finite-sided and half-line cuts, with both sides full logarithmic dimension. No contradiction, unknown distinct-label coefficient retained. 27639 stopped words, 221112 sibling certificates and 3493112 literal replay steps pass; controls do not verify regularity/pair-law asymptotics. No independent formal verification or resolution.

### 2027-01-02 · 09:02 Toronto · Simple top Lyapunov exponent obstruction for strict digit classifiers

[Note](notes/176s-lyapunov-gap-obstruction.md) · [Exact controls](checks/lyapunov-gap-check.py) · [Output](checks/lyapunov-gap-check.out)

Read 162/163/165/166/174q/176j/176m/176q–r, checked Aoun–Guivarc'h arXiv:1705.09593 Prop/Def 2.1, Thms 2.2, 2.4(a), 6.2 and related remarks. Fixed-affine fair counted-merger input makes every fixed suffix asymptotically color neutral on dyadic octaves. Restrict invertible digit pair to cyclic row span and quotient unobservable directions. Observable closed pointed continuation cone attracts projective laws; simple top Lyapunov exponent gives stationary law outside invariant slow subspace and a fixed cone vector with top growth. Exterior-square gap makes paired same-word directions exponentially close projectively; odd uniformly Lipschitz sphere maps force eventual orientation agreement. Finite spanning readouts give a positive maximal continuation test even on cone boundaries, hence original signs converge in L1 along coupled mantissa stream. Fixed affine mergers make logarithmic mantissa limit invariant under irrational log2(3) rotation, hence constant; Mazur lower predecessor density for each nonempty color transfers by doubling to every large octave and contradicts constancy. Thus any nonconstant strict sign classifier of reduced dimension >=2 with invertible digits must have tied top exponents; excludes simple-gap reducible as well as strongly irreducible proximal examples. No margin, separated-scale pair asymptotics or stationary readout hyperplane nonmass needed. 12282 affine identities, 65536 rotation-shift controls, 8191 tied-spectrum nonzero scores, 511 cone-boundary tests pass. Tied spectrum and singular digits remain open, underlying density/synchronization and random-matrix inputs retained; no independent verification or classical resolution.

### 2027-01-02 · 09:12 Toronto · Central padding obstruction for virtually abelian digit groups

[Note](notes/176t-central-padding-obstruction.md) · [Exact controls](checks/central-padding-check.py) · [Output](checks/central-padding-check.out)

Read 163/165/166/174q/176s, checked related Caucal–Rispal transducer paper. New deterministic sufficient obstruction: words s0 ending 000 and s1 ending 1 with a common matrix product B commuting with both digits. Strict modified readout g(n)=f([n]s0) satisfies g(2n)=g(n), g(4n+1)=g(n), g(4n+3)=g(2n+1) for every n>=1 via the padded-prefix arithmetic identities. Deleting last bits gives constant g below any odd prefix P>=3; fixed prefix/suffix component mixing contradicts nonconstant f. Reprove binary-only mixing via residue-preserving inverse loop/irrational phase mesh, no density or pair-law input. For invertible virtually abelian generated group, take finite-index normal abelian core N, quotient Q. Four copies of every directed labeled Cayley edge admit Euler word starting 000 and containing 1 of length 8|Q|. All cyclic rotations have same edge census; telescoping Schreier elements in abelian N gives exactly equal products B, which commute with both generators by cyclic conjugation at all prefixes. Rotations ending 000 and 1 yield obstruction. Excludes all simultaneous signed monomial models, even reducible/tied spectrum, and nonsemisimple finite extensions of abelian kernel; B need not be scalar. 28 quotient cases, 5648 cyclic matrix product checks, 6250 literal arithmetic identities, 87327 prefix-preserving deletions pass. Full elementary argument provided, no independent or Lean verification. No construction of a strict classifier or resolution of classical conjecture.

### 2027-01-02 · 09:21 Toronto · Class-two digit groups via an exact two-statistic bridge

[Note](notes/176u-class-two-digit-obstruction.md) · [Exact controls](checks/class-two-label-check.py) · [Output](checks/class-two-label-check.out) · [Diagnostic](checks/nilpotent-collision.cpp)

Read 163/165/174q/176s–t. If labels depend on binary triple (a zero count,b one count,d zero-before-one pairs), trailing zero invariance reduces dependence to (b,d). For b>=3,d>=3, odd words P=1^(b−1)0^d1 and Q=1^(b−2)0010^(d−3)1 have triples (d,b,d),(d−1,b,d+1). Append 01 to both and one trailing zero to Q; identical triples (d+1,b+1,2d+1), using only two exact color-preserving identities. Hence adjacent d labels agree, tails equal across b by P append 01, small d and b reduce into tail in one or two moves. Full elementary constancy, no density or component-mixing inputs. Central commutation A1 A0=A0 A1 C with C commuting gives A_w=A0^a A1^b C^(ab−d), even for singular data; covers every class-two invertible group and positive-projective class-two group, including non-virtually-abelian Heisenberg pair. Separate proposed suffix translation-collision search through length23 found none; inductive strict bound T^i(r)<3^J_i(r)2^(l−i) for r<2^l explains why equal j and endpoint residue modulo3^j already coincide. 4092 exact products, 1404 bridges, 2808 literal identities, 1135 linked statistic states, 196610 endpoint-bound path cells pass. No independent or Lean verification, arbitrary higher class and finite extensions unresolved; no actual classifier construction or Collatz resolution.

### 2027-01-02 · 09:31 Toronto · Finite-difference padding for higher-class abelian conjugate orbits

[Note](notes/176v-abelian-orbit-padding.md) · [Exact controls](checks/abelian-orbit-padding-check.py) · [Output](checks/abelian-orbit-padding-check.out)

Read 163/165/174q/176s–u. For group-product labels with abelian H generated by conjugates z_j=A1^(-j)A0 A1^j and (R^D-I)^c z0=0 (R conjugation), use odd gap deviation Delta=sum_(i>=2)(g_i−1)z_(1−i), unchanged by append 01; equal Delta gives equal label by equalizing number of ones. Binary finite-difference polynomial product_(r<c)(I−R^(D 2^r)) annihilates z0 and has all nonzero coefficients +/-1. For B>=b+D(2^c−1), append alternating padding to B ones; adjusting fresh gaps 1 to 0 or2 realizes Delta +/- z_(-B), causing raw product difference of one trailing zero, hence same label. Negative shifts −K2^r, K large multiple D, express arbitrary basis z_j as signed sum of z_(-B_s) at increasingly separated B_s, so successive legal moves transport any Delta to any other. Full constancy with only two arithmetic identities; excludes arbitrary nilpotency class with abelian normal closure of A0 and more general quasi-unipotent action, including projective-positive quotient. Separate precise barrier: E=sum_i(t_i−i+1)^2 where t_i=zeros before i-th one is N01+2N001−2(N011+N101)+2N111+N11 in scattered counts. Strict sign(1−2E) preserved by appended0 and odd01 but differs at 3 and T(3)=5. Realized by 15-dimensional truncated free algebra digit group of class<=3, so the two-identity-only approach cannot exclude general class-three groups. Not a Collatz counterexample. 60 linked sparse word pairs, 229 basis translations, 1517 unit steps, 12 literal matrix padding equalities, 4095 statistic controls pass. Elementary proofs, no independent or Lean verification; arbitrary nonabelian conjugate orbits and actual classifier existence unresolved.

### 2027-01-02 · 09:41 Toronto · Exact fixed-context counted-padding loop classification

[Note](notes/176w-counted-padding-loop-classification.md) · [Exact controls](checks/counted-padding-loop-check.py) · [Output](checks/counted-padding-loop-check.out) · [Diagnostic](checks/padding-loop-mixed-search.py)

Read 163/165/174q/176s–v. Attempt to build two independent color-preserving suffix generators in a fixed residue context fails exactly for counted-affine certificates. Fix s,r, j=J_s(r), D=2^s T^s(r)−3^j r, q=D/3^j. Edge W of length l,value w means T^(s+l)(2^l n+w)=T^s(n) on entire context (smaller certificate depths included). Edges compose, j nonincreasing. Equal-j edge iff w=2^l q_r−q_r'; loop iff w=(2^l−1)q_r. Nonzero loop contexts q<1, denominator exactly3^j, allowed lengths multiples 2·3^(j−1); every word repeats one primitive rational period, whose halves complement as 2^(3^(j−1))≡−1 mod3^j. Thus each loop monoid cyclic and nonzero loops balanced; no two independent abelianization vectors or noncommuting matrix products. Zero context all-zero loop. Exact classification of q<1: normalized residual G=(1−Q)/R starts1, even G/2, odd (3G−1)/2; initial odd run fixes1, first even gives1/2, next bit gives1/4, later odd destroys positivity. Chronological parity strings 1^j0^(s−j) or 1^(j−1)01 0^(s−j−1). Parity bijection gives exactly2s recurrent contexts out of2^s, q_A=1−2^j/3^j and q_B=1−2^(j−1)/3^j; each 1<=j<s pair forms SCC via one 1-bit and complementary period path. Other contexts acyclic singleton. Initial mixed-depth inverse searches through s8 found no independent loops; 32766 literal contexts, 3060 literal loop candidates (101 successes), 18 complement and 18 phase edge certificates pass. Supported negative for specified route only, no independent or Lean verification, class-three case and classical conjecture unresolved.

### 2027-01-02 · 09:50 Toronto · Degree-three scattered-count strict sign obstruction

[Note](notes/176x-degree-three-scattered-signs.md) · [Exact controls](checks/degree-three-sign-check.py) · [Output](checks/degree-three-sign-check.out)

Read 165/174q/176m/176u–w, rechecked Mazur public fixed-target theorem and source supplement record. New exact suffix pairs 0001 vs00011 (j,c)=(2,1), 010001 vs01001011 (3,8) have equal affine endpoints for arbitrary prefix and shift odd-part zero-minus-one imbalance h by 1 and2. Thus no affine or quadratic polynomial in h with opposite integer signs can determine invariant labels wherever nonzero. For a strict real linear combination of all scattered N_p, |p|<=3, trailing-zero polynomial leading coefficients combined with alternating padding force every coefficient ending0 vanish for nonconstant f. On odd word, D_i=zeros-before-i-th-one−i+1, h=D_b, U=sum(D_i−h), V=sum(D_i−h)^2, W=sum(i−1)(D_i−h). Alternating pads change b only. Remaining score exact P3 binom(b,3)+[P2+(2B+C)h]binom(b,2)+[P1+Ah+Dh²+BU]b+P0+(A−B+2Dh)U+CW+DV. Leading terms force P3=P2=0,C=−2B; prefixes 1001(01)^m1 followed by second suffix pair yield (h,U)=(2,−m−7),(0,m+3), force B=C=0. Quadratic L(h)=P1+Ah+Dh² either identically zero (constant score) or all nonzero integer signs equal, by two suffix bridges. Exceptional h at most two roots have zero natural density by odd-part conditional binomial maximum O(t^−1/2) on octave t. Thus one color has natural density one without density input; Mazur positive lower predecessor density for any nonempty color implies constancy. Covers class-three truncated free algebra and every mixed nilpotent factor product of length4 zero; arbitrary nonlinear scattered-count scores/general class-three groups unresolved. 4096 literal affine identities, 20460 zero-pad polynomial cells, 2048 alternating invariant checks, 2560 terminal-one checks, 101 separating prefixes pass. No independent proof/Lean verification or cold rebuild of lower-density input, no construction or resolution.

### 2027-01-02 · 09:59 Toronto · Arbitrary fixed-degree polynomial digit sign obstruction via carry chaos

[Note](notes/176y-polynomial-digit-chaos.md) · [Exact controls](checks/polynomial-digit-kernel-check.py) · [Output](checks/polynomial-digit-kernel-check.out)

Read 157/176j/176m/176v/176x, rechecked Mazur exact statement, standard martingale CLT and Gaussian noise operator. Fixed tail score sum over r and i1<...<ir of polynomial P_r(t,indices) times centered bit products. All fixed scattered-count polynomials fit: products linearize by compatible union embeddings, pattern indicators expand into binomial gap polynomial kernels. Take d_r actual total degree and lambda=max(d_r+r/2); L2 orthogonality of fair-bit subset products reduces normalized score to nonzero leading homogeneous ordered kernels in surviving degrees. Odd multiplier q carry chain has uniform stationary on 0..q−1, joint centered input/output bits martingale differences with conditional cross covariance (-1)^carry, limiting 1/q. Bounded martingale block CLT gives paired Gaussian increments. Approximate ordered kernels by distinct partition cell products with marginal L2 error via subset orthogonality, then refine: joint score limit same finite Wiener chaos F evaluated on correlated Brownian noises rho=1/q. Bounded extra leading bits change normalized polynomial score by o(1) L2 (shift lowers coefficient degree or reduces bit order). Nonzero finite chaos has no atom at0 by highest-order diagonal pairing, condition on independent complement of one Gaussian direction. Hermite noise inequality gives limiting sign disagreement >=(1−rho)(1−mu²)/2 with mu=E sign F. Fixed-affine fair merger n,3n from 176j makes actual disagreement→0; therefore one color has natural density one. Retained Mazur fixed-target lower-density input gives constancy. Covers arbitrary fixed polynomial scattered-count scores and all simultaneous scalar-normalized upper unitriangular pairs (any fixed dimension); no uniform length-varying degree result, general non-polynomial pairs unresolved. 88 carry transitions, 17472 literal word products, 126 exact kernel expansions, 54 boundary-degree reductions, 1023 nonlinear linearization controls; exact carry-conditioned DP through t1024 correlations 0.333767361,0.112555608,0.038348133 for constant kernels orders1–3. Finite controls not the limit proof. No independent or Lean verification of result/dependencies, no construction of actual classifier or classical resolution.

### 2027-01-02 · 10:08 Toronto · Character-weighted polynomial digit score obstruction

[Note](notes/176z-character-weighted-digit-chaos.md) · [Exact controls](checks/character-growth-carry-check.py) · [Output](checks/character-growth-carry-check.out)

Read 157/176j/176m/176y, rechecked published Mazur exact proposition. Broaden fixed polynomial-kernel sign to real part of finitely many fixed complex exponential digit-count weights times polynomial scores; arbitrary nonzero scalar factors, phases, competing growth rates, direct sums of simultaneous scalar-normalized unitriangular digit blocks. New exact 3-carry Fourier tilt: any unit-modulus eigenvalue forces equality on all six labeled edges; the two self-loops and two-edge cycle force both digit-count characters trivial. Fixed nontrivial twists therefore contract even with O(t^-1/2) block-CLT perturbations. Joint limit independent Haar phases of input/output counts and uniform terminal carry, independent of the rho=1/3 Gaussian pair; no uniform spectral gap assumed. Select generic length-phase subsequence on the connected torus of phase powers. On each count-phase component and each possible extra output length, remove identically zero combined coefficients exactly; nonidentically zero trig polynomials generically survive, giving a nonzero Gaussian chaos at the correct scaling. Among active groups maximal log-mean modulus dominates, ties decided by sign of normalized imbalance and log-ratio. Fixed output-prefix shift negligible at the phase-component-specific polynomial scale. Limiting signs may differ as functions of noise, phase and carry. Averaging independent phases/carry and Hermite contraction bounds their agreement by E(UV) <= sqrt(m²+rho²(1−m²)), m=input mean. Fixed-affine merger forces |m|=1; one monochromatic octave subsequence, not necessarily natural density one. Retained Mazur fixed-target positive lower density converted to all-octave supply by doubling excludes both colors, proving constancy under strict representation assumptions. 11439 rational phase-pair conditions, 70 DP/exhaustive comparisons, 8190 boundary checks, 2144 exact cancellation and 2112 tied-growth controls; exact joint modular DP through length256 (mod7 TV 2.49e−12). These are checks not asymptotic proof. No independent/Lean verification or general matrix classification; no actual classifier or classical resolution.

### 2027-01-02 · 10:18 Toronto · Triangular switching growth via Brownian path maxima

[Note](notes/177-triangular-switching-growth.md) · [Exact controls](checks/triangular-switching-check.py) · [Output](checks/triangular-switching-check.out)

Read 176s/176y–z and retained 157/176j, reviewed Brownian reflection principle and rechecked Mazur exact published proposition. New class: direct sums of nonnegative upper triangular pairs with positive diagonals and each adjacent switch permitted on at least one digit. Active readout span [p,q] (first nonzero row/last nonzero column); endpoints both attain maximal mean log-diagonal growth on span, each endpoint slope unique among maximal-mean coordinates; maximal-mean competing blocks have distinct ordered endpoint slope pairs. Product entry is log-sum over monotone index paths, polynomial number; relaxed diagonal switch functional approximates log entry with O(log t) error by rounded disjoint windows of length ceil(3 log2(t+1)), on fair streams both bits present in every window w.h.p. At sqrt(t) normalization smaller-mean stays vanish by compactness, retaining ordered maximal-mean slope list; limiting continuous Brownian functional F_a=max sum a_k(B(s_k)-B(s_(k-1))). Unique endpoint slopes strictly improve upon shorter lists by immediate both-sign endpoint Brownian oscillation, hence full-span entry dominates all other signed readout terms. Tie lemma for two differing endpoint pairs: condition on each rational Brownian interval increment (independent Gaussian coordinate from residual); convex Lipschitz functionals differentiable in this coordinate a.e., at equality their derivatives agree a.e. Any maximizing partition has derivative equal to active-slope integral there; countably many rational intervals imply both active slope functions agree a.e. on ties, contradicted by distinct endpoint pairs and positive-duration use of unique endpoints. Joint carry functional CLT from 176y and marginal Donsker give same winning sign function on correlated Brownian pair rho=1/3; extra canonical prefix preserves first nonzero row index/sign by positive triangle. Gaussian noise contraction plus retained fixed-affine merger forces monochromatic limiting octave law, then natural density one; retained Mazur input gives constancy. One active block needs no merger for density-one conclusion. 15300 exact product/path-count/upper controls, 13812 rounded-window lower, 15300 retained-mean lower, 10200 monotone-list formulas; strict synthetic opposite-block-sign example disagrees with tripling on finite octaves. No independent/Lean verification, no cold rebuild, no actual reach-one classifier. Signed internal cancellations, smaller-mean endpoints, repeated endpoint slopes and identical endpoint pairs unresolved; monotone same-endpoint lists can have identical limits. Classical Collatz unresolved.

### 2027-01-02 · 10:27 Toronto · Complete Brownian turning-list ties and sparse signed triangular obstruction

[Note](notes/177a-turning-list-growth.md) · [Exact controls](checks/turning-list-check.py) · [Output](checks/turning-list-check.out)

Read 176y–z/177, reviewed Denisov maximum-time decomposition and Imhof absolute continuity (Aïdékon et al. PTRF 2013 Facts 7.1–7.2 and original Imhof record), rechecked Mazur exact proposition. New path-functional theorem: for any fixed finite lists a,c, F_a(B)=F_c(B) a.s. iff collapse consecutive equal slopes and monotone runs to identical turning lists; otherwise tie probability zero. Deterministic monotone collapse by choosing consecutive cuts at a common extremum. Stronger Brownian path lemma: at every local min tau arbitrarily close tau<u<v with 0<B(v)−B(tau)<eps(B(u)−B(tau)) for any eps>0; reflected for max. BES(3) radial Brownian has positive two-time drawdown probability, scale invariance and Blumenthal germ law make arbitrarily-near-start occurrence a.s.; Imhof transfers to meander, Denisov post-extremum decomposition on rational intervals gives every local extremum. On this path event every reduced alternating slope in every maximizing partition has positive duration: endpoint oscillation excludes skipped initial/final slopes, equal active endpoints allow inserting a distinct slope using nonmonotonicity; unequal endpoints force extremum at collapsed cuts, an exterior skipped slope improves immediately, otherwise a genuine reversal inside range improves via relative drawdown. Rational interval Gaussian-coordinate derivative argument from 177 then identifies all active slopes on ties, hence identical reduced lists. No fixed-endpoint uniqueness requirement. New representation: arbitrary simultaneous real upper triangular pair with positive diagonals, off-diagonal nonzero entries of each edge sign-consistent across letters (mixed edge signs, missing edges allowed). Expand exactly over increasing allowed index chains, absolute chain weights positive, sign fixed per chain; 177 window/compactness limit applies to each chain's maximal-mean reduced list. For each of four prefix rows x,xA1,xA0²,xA0A1, keep maximal-mean nonzero chains; group by reduced list; edge from group G to distinct H if G reduced list subsequence of an unreduced top-mean H list, so strict Brownian domination. Require same readout/edge coefficient signs only in sink groups; smaller or dominated groups may cancel. Unique winning sink a.s., sign limit; joint carry limit and independent terminal carry from 176z, Gaussian cross-noise inequality plus fixed-affine merger force one color natural density one, retained Mazur gives constancy. 93720 exact reduction and 107205 subsequence checks, 255 reduced lists distinguished on 8 integer paths, 8176 literal signed sparse chain matrix cells, 4 prefix group tests with dominated mixed-sign ties. Finite controls not Brownian proof; no independent/Lean verification or cold rebuild. Mixed signs in potentially winning groups, letter-dependent edge signs and arbitrary nontriangular pairs remain unresolved. No classifier construction or classical resolution.
