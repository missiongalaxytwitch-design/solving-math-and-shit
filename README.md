# solving-math-and-shit
solving maths

## The Collatz notebook

**Open · 1 January 2027** &nbsp; | &nbsp; [Research log](collatz/LOG.md) · [Reading notes](collatz/SOURCES.md) · [Commit history](https://github.com/missiongalaxytwitch-design/solving-math-and-shit/commits/main/)

Take a positive integer. Halve it if it is even. If it is odd, triple it and add one. Does every starting value eventually reach 1?

The first research checkpoint is **31 March 2027**.

### Where the proof stands

**We have neither a proof nor a counterexample.** The search has three main questions.

| Question | What we can show | What would move us forward |
|---|---|---|
| Can a path get stuck in another loop? | [At least 263 runs](collatz/notes/154-terminal.md) would be needed under the earlier verification and search assumptions. A [separate implementation](collatz/notes/154-forward-audit.md) reproduced the 30 candidates in the final search. [52 length cutoffs](collatz/notes/138-affine-minima.md) restrict how often it would have to turn uphill, given an external verification range. [Counting long climbs](collatz/notes/142-marked-runs.md) adds an asymptotic restriction. | Force a contradiction for every length. [Examples that fool local tests](collatz/notes/137-local-barrier.md) show why returning to the same remainder can be misleading. |
| Can a path keep escaping? | [A test for escape](collatz/notes/131-offsets.md) describes how rarely smaller starts would have to join certain nearby paths. [The scores of all such starts](collatz/notes/141-thin-scores.md) would form a set of zero length even after including limit points. | Rule out this pattern of rare meetings, or turn the [fixed-level distinction](collatz/notes/143-score-levels.md) into a contradiction. |
| Can one argument settle both cases? | [The success series](collatz/notes/112-charges.md) adds positive contributions from paths that reach 1. | Prove the sum is exactly 1. A finite sum close to 1 leaves a gap. |

<details>
<summary>Why finding a smaller number can be enough</summary>

Start with 7. Under the original rule the path begins

7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5

At 5 we can stop if we already know every smaller start succeeds. From that point the path is exactly the path starting at 5. A proof that **each** starting value above 1 eventually drops below itself would settle the question by induction.

Even a meeting high up would suffice. If the path from 7 shares any number with a path from a smaller start, they have the same future from that meeting. The hard part is forcing such a meeting for every start.

Many notes combine an odd step with the halving that always follows it. In that convention 7 goes straight to 11. See [the reading notes](collatz/SOURCES.md) for sources and [the dated log](collatz/LOG.md) for experiments, corrections and open questions.

</details>

### Latest result · 1 January 2027

[**When the destination moves along its orbit**](collatz/notes/174-moving-window.md)

Following the destination breaks the agreement between the plus and minus rules. In a test across 513 levels starting at 1, the usual rule can register at most four at once. The minus rule can register all 513. An argument for arbitrary depths shows how the gap grows.

[Check the maxima](collatz/checks/moving-window.py) · [Why fixed destinations can agree](collatz/notes/172-shifted-times.md)

### Earlier results

[**How many paths are still distinct after a specified time?**](collatz/notes/173-image-times.md)

Record both the current number and the count of odd steps. Equal records stay equal. An elementary bound limits the number of different records at a sequence of explicit times, for intervals starting anywhere. A reverse construction shows why many records must still be present at early times.

[Reproduce the counts](collatz/checks/image-times.py) · [Combined bound for failing components](collatz/notes/170c-collection-packing.md) · [A control with a second cycle](collatz/notes/172-shifted-times.md)

[**Every finite list agrees after a shift. The infinite list does not.**](collatz/notes/172-shifted-times.md)

The rule that subtracts one has a loop through 5. Yet a single shift of the clock makes any finite list of our arrival tests agree with the usual rule. With the clock fixed, their width-one arrivals occur on disjoint dates. This identifies exactly what is lost by averaging over time.

[Check both rules](collatz/checks/shifted-times.py) · [How the arrival windows work](collatz/notes/171-arrival-window.md)

[**When does a narrow window contain a start for every arrival time?**](collatz/notes/171-arrival-window.md)

With eight odd steps on the way to 1, a moving window about 160 integers wide misses six dates in a repeating cycle of 13,122. Doubling its width covers every late date. A general argument locates the threshold on the exponential scale, even if the destination itself were to escape.

[Reproduce the counts](collatz/checks/arrival-window.py) · [Distinct-visit test](collatz/notes/170a-distinct-score.md) · [Sharper gap for that test](collatz/notes/170b-odd-unit-packing.md)

[**How much can remain after the first parity count?**](collatz/notes/170-tilt-count.md)

Counting how many paths share one endpoint improves the bound on the number of low points used in the tripling graph. It also limits the combined weight of smaller visitors across all odd-step levels of a hypothetical escape. Neither estimate rules escape out.

[Exact checks](collatz/checks/tilt-count.py) · [Related result on unused inverse branches](collatz/notes/168a-branch-budget.md)

[**What the tripling test can see before paths reach 1**](collatz/notes/169-head-network.md)

We stopped paths at selected low points and let those points carry arbitrary labels. The lower bound from Note 168 still holds between any two fixed eligible points. This shows why counting disagreements alone misses the decisive part of the orbit. The follow-up gives a concrete test using the steps after those points.

[Exact experiment](collatz/checks/head-network.js) · [Independent work on rotation and compactness](collatz/notes/167a-octave-spectrum.md)

[**What one exceptional orbit would force**](collatz/notes/168-tripling-series.md)

If even one start misses 1, how often must a number and its triple have different outcomes? We get a threshold for a weighted count in both directions. The argument works without a finite matrix model. A finite version gives a lower bound on every cut separating two fixed starts in a growing graph. The missing step is a conflicting upper bound.

[Integer checks](collatz/checks/tripling-series.js) · [Earlier pair estimates](collatz/notes/076-representatives.md)

[**Exact sign tests without the separated-scales assumption**](collatz/notes/167-scale-ladder.md)

If even one start fails, no fixed finite set of real digit matrices can classify all starts correctly by the sign of the output. The working proof covers every integer base. It also gives a size bound when the matrices change with input length. We still lack a small classifier or a counterexample.

[Checks](collatz/checks/scale-ladder.js) · [Earlier conditional result allowing errors](collatz/notes/166-separated-columns.md)

[**A sign test that can make mistakes**](collatz/notes/166-separated-columns.md)

If Collatz has a counterexample, a conditional argument forces the matrix dimension to grow at least linearly in the number of digits, even with a small fixed error allowance. The proof uses a manuscript estimate about pairs of paths starting at different scales. The estimate has not been independently established here.

[Checks using visits to 5](collatz/checks/separated-columns.js) · [Two-dimensional proof without that estimate](collatz/notes/165-two-coordinates.md)

[**Two coordinates and a sign test**](collatz/notes/165-two-coordinates.md)

A fixed pair of real two-dimensional matrices reading binary digits cannot distinguish Collatz components by the sign of a nonzero score. The proof allows arbitrarily small scores. A classification in this form for visits to 1 would imply universal convergence.

[Arithmetic checks](collatz/checks/two-coordinates.js)

[**How long can neighbors stay apart?**](collatz/notes/164-slow-mergers.md)

Even adjacent starts can take at least $J\log_2 J-J\log_2\log_2 J-O(J)$ shortcut steps to meet with equal counts of $J$ odd moves. A bound proportional to $J$ would miss some pairs. The known upper bound here is quadratic.

[Certificate and direct replay](collatz/checks/slow-mergers.py) · [Upper bound](collatz/notes/161a-merger-census.md)

[**How much information must the digits carry?**](collatz/notes/163-digit-tables.md)

If even one start fails, a table of exact outcomes indexed by leading and trailing digits must eventually have rank at least linear in the digit count. For bounded scores with a fixed margin the lower bound is logarithmic. A separate argument rules out fixed-size zero tests in that case. Unrestricted sign tests remain open.

[Finite checks](collatz/checks/digit-tables.js)

[**How far can a fixed set of digit matrices go?**](collatz/notes/162-digit-matrices.md)

Suppose a pair of $d\times d$ matrices reads binary digits and outputs the exact reach-1 label for every input up to $L$ bits. If both outcomes occur there, the working proof forces $4d+2>L$. The note also treats other bases and gives a weaker bound for approximate scores. Finite calculations can still play a role in an induction.

[Finite-field checker](collatz/checks/digit-matrices.js)

[**Long runs with a prescribed first arrival**](collatz/notes/161-land-blocks.md)

Choose a sufficiently late ordinary step. The working proof gives exponentially long runs of consecutive starts that first reach 1 on exactly that step. It works for any target prime to three. If any start fails, the argument forces runs of consecutive failures of length at least $X^\beta$ in every sufficiently large $[X,2X)$ for some $\beta>0$. Excluding such runs remains open.

[Exact replay of six 4,096-member blocks](collatz/checks/land-blocks.js) · [How the paths merge](collatz/notes/160-steering.md)

[**Choosing a shift that merges a whole block**](collatz/notes/160-steering.md)

A working proof gives a placement for any block of $D$ consecutive starts so that they meet with equal odd counts in $O(\log D)$ steps. For the special shifts that certify convergence, the first passing scale is comparable to the longest original stopping time. The construction still needs a time budget to guarantee that a given start is caught.

[Constructor and direct replay](collatz/checks/steer.js) · [The one-sided test](collatz/notes/158-shifted-blocks.md)

[**Can visits to 5 tell us which starts reach 1?**](collatz/notes/159-visit-five.md)

One change at 5 creates two known outcomes even if the conjecture holds. Comparing nearby, very large starts under that change gives a conditional way to recover the original success sequence in a limit. A small-scale test gives a false alarm even on 2.

[Checks](collatz/checks/visit-five.js) · [An unconditional one-sided test](collatz/notes/158-shifted-blocks.md)

[**One common endpoint far above the original starts**](collatz/notes/158-shifted-blocks.md)

Shift a whole block by the same carefully chosen number and stop all the new paths at a fixed date. A common endpoint certifies that every original start visits 1. The scale at which half the shifts pass is comparable to the square of the longest original stopping time. The proof covers arbitrary widths. We still lack passing shifts for unbounded widths.

[Translated block of 262,144 starts](collatz/checks/shifted-certificate.js) · [Exact counts](collatz/checks/shifted-blocks.js)

[**Can two infinite mixtures of starting rules hide a difference?**](collatz/notes/157-mixtures.md)

Suppose two people each choose a random formula of the form $3^p n+b$ and ask whether the result reaches 1. Can different choices give identical success probabilities for every $n$? A working argument separates every pair of distinct mixtures in a random-bit experiment. For actual success probabilities the conclusion depends on a counterexample existing and on recent manuscript estimates. We have no cancellation that would settle the conjecture.

[Exact checks](collatz/checks/mixtures.js) · [How the finite question arose](collatz/notes/058-triangular.md)

[**The shape of a path conditioned on a large drop**](collatz/notes/156-drop-shape.md)

For a weighted sample of paths making a large drop, we derive a straight-line profile for the logarithm of the size. Every fixed pattern of odd and even steps also has a predicted frequency on long sections. The result relies on the counting estimates below and cannot be applied to a single specified starting integer.

[Argument](collatz/notes/156-drop-shape.md) · [Finite checks](collatz/checks/drop-shape.js)

[**How much inverse-word information is visible in the ternary root?**](collatz/notes/155-entropy-split.md)

Following Collatz backwards forces digits of the starting value in base three. We give a proof of the weighted counting bound used in several earlier notes by calculating how much information those digits retain. A family with very long blocks shows why the error term has to account for their lengths.

[Working proof and attribution](collatz/notes/155-entropy-split.md) · [Finite tests](collatz/checks/entropy-split.js)

[**Keeping 263 runs with the original opening cuts**](collatz/notes/154-terminal.md)

A stronger calculation removes the need for two reported maximum step counts. The search left 30 candidate starts. We followed all 30 to 1 under the original rule. The conditional bound still uses the earlier opening exclusions and verification results.

[Argument](collatz/notes/154-terminal.md) · [Direct search](collatz/checks/terminal-direct.cpp) · [Reverse search](collatz/checks/terminal-reverse.cpp) · [Independent counts and trajectories](collatz/checks/terminal.js)

[**When does a large drop first occur?**](collatz/notes/153-first-drop.md)

Choose a starting number with a bias toward smaller numbers. Ask for a large drop and raise the required factor after each odd step. Under the inverse estimates we derive a decay rate for the chance of success and a time at which the first drop concentrates. The same rates apply inside the component of 1 and inside any hypothetical escaping component.

[Argument](collatz/notes/153-first-drop.md) · [Finite checks](collatz/checks/first-drop.js)

[**A conditional lower bound of 263 runs**](collatz/notes/152-seven-runs.md)

A run is a stretch of odd steps with the same number of halvings after each one. Allowing rising steps on both sides of the split lets the search check seven intervening runs. None of the 1,186 preliminary matches survived the full test. This extension uses two reported maximum step counts in addition to the earlier assumptions.

[Argument](collatz/notes/152-seven-runs.md) · [Search](collatz/checks/seven-runs.cpp) · [Separate checks](collatz/checks/seven-runs.js)

[**Counting integers at a moving odd level**](collatz/notes/151-level-mass.md)

If two paths meet, count the extra odd steps one took to get there. How many starts below a cutoff can have the same difference? We derive a conditional growth law even when that difference changes with the cutoff. A separate bound relates the sum of reciprocals to the smallest starts still available. No escaping path is known here.

[Argument and dependencies](collatz/notes/151-level-mass.md) · [Reproduce the finite checks](collatz/checks/level-mass.js)

[**A conditional lower bound of 262 runs**](collatz/notes/150-six-runs.md)

Count the halvings from each odd number to the next. Combine consecutive equal counts into runs, joining both ends of the cycle. A new check covering six intervening runs raises the lower bound from 261 to 262 under the earlier verification and search assumptions. The two remaining candidates in the larger search merge after 44 odd steps. Their exact paths let us keep the original opening tests.

[Read the argument](collatz/notes/150-six-runs.md) · [Search](collatz/checks/six-runs.cpp) · [Check list sizes](collatz/checks/six-runs.js)

[**A conditional lower bound of 261 runs**](collatz/notes/149-longer-cuts.md)

If another loop exists, count how many halvings it takes to get from each odd number to the next. Combine consecutive equal counts into runs, including across the end of the loop. Our latest calculation raises the minimum number of runs from 258 to 261 under the earlier verification and search assumptions. It uses the height lost during each fall to rule out more paths before listing them.

[Argument and assumptions](collatz/notes/149-longer-cuts.md) · [Full search](collatz/checks/longer-cuts.cpp) · [Independent checks on six ranges](collatz/checks/longer-cuts.js)

[**A conditional lower bound of 258 runs in any extra cycle**](collatz/notes/148-shifted-cuts.md)

Count how many times we halve between successive odd numbers. Each uninterrupted stretch of equal counts forms one run, joining the ends of the cycle. We extend the December manuscript's comparison from 256 to 258 by replacing 15 bounds on the heights of starting values. The new calculation passed. It uses the earlier verification range and external computations listed in the note. Larger cycles and unbounded orbits remain open.

[Read the argument](collatz/notes/148-shifted-cuts.md) · [Run the new checks](collatz/checks/shifted-cuts.js) · [Earlier manuscript](https://github.com/pml777/collatz-cycle-bound/blob/30100d91346ea67897ce70535d663d53a4f89a07/runs-256/runs.tex)

[**How almost every odd step would have to fit into long climbs**](collatz/notes/147-marked-budget.md)

A cycle very close to the local bound would have remarkably few minima for its size. With the older logarithm estimate, almost all of its $k$ odd steps would belong to climbs of at least $k^{0.998}$ steps once $k$ is sufficiently large. The note separates the stronger conclusion using an October preprint. The result depends on how close the cycle comes to the bound.

[Read the argument](collatz/notes/147-marked-budget.md) · [Run the checks](collatz/checks/marked-budget.js)

[**How quickly can the chance of a smaller visitor change?**](collatz/notes/146-visitor-rates.md)

If an orbit escapes, there must be a particular start for which nearby paths rarely meet a path from a smaller number. We tightened the bound on how quickly that chance could fall as we specify more digits. The calculation also separates the largest possible value from what happens for a typical sequence of digits.

[Read the argument](collatz/notes/146-visitor-rates.md) · [Run the checks](collatz/checks/visitor-rates.js)

[**What the score set would reveal about the speed of escape**](collatz/notes/145-width.md)

If a path escaped, could the scores of other paths joining it tell us how fast the smallest sites in that group grow? Under a recent inverse counting estimate, we can recover the lower growth rate even if the speed fluctuates. We still cannot exclude such a path.

[Read the argument](collatz/notes/145-width.md) · [Run the checks](collatz/checks/width.js)

[**What changes when we use intervals of different sizes?**](collatz/notes/144-gauge.md)

The score set has zero length, but that leaves room for very different sizes of thin sets. This working proof finds a scale of measurement where the set has positive, finite size. A small correction involving three logarithms matters. The known paths to 1 and any hypothetical escape would still have this property in common.

[Read the argument](collatz/notes/144-gauge.md) · [Run the checks](collatz/checks/gauge.js)

[**What counting the extra odd steps reveals**](collatz/notes/143-score-levels.md)

When two paths meet, count the difference in the number of odd steps each took to get there. Hold that difference fixed. As we double the precision again and again, the number of intervals needed to cover the resulting scores grows at most polynomially for arrivals at 1. For a hypothetical escape it would grow exponentially. The distinction depends on retaining the step information.

[Read the argument](collatz/notes/143-score-levels.md) · [Run the checks](collatz/checks/score-levels.js)

[**One enormous climb would not be enough**](collatz/notes/142-marked-runs.md)

For a sufficiently large hypothetical cycle to get close to the local bound in Note 137, it would need many distinct runs of consecutive odd steps, each exceptionally long. The proof counts what can happen between marked climbs and descents. The climbs could still cluster in one part of a cycle.

[Read the argument](collatz/notes/142-marked-runs.md) · [Run the checks](collatz/checks/marked-runs.js)

[**The scores up to the first visit to 1 occupy zero length**](collatz/notes/141-thin-scores.md)

Start at 1 on a score scale. Each time the path leaves an odd number $w$, multiply the score by $3w/(3w+1)$. Stop when the path reaches 1. Include the limiting scores of any paths that never get there. Even after adding all limit points, the set of scores has dimension one and zero length. The proof gives matching upper and lower counts for the number of short intervals needed to cover it.

[Read the proof](collatz/notes/141-thin-scores.md) · [Run the checks](collatz/checks/thin-scores.js)

[**How a cycle could get close to the local bound**](collatz/notes/140-weighted-windows.md)

If a cycle gets close to the earlier bound on average, it must have relatively few uphill turns. But then a single climb must be extremely long. The proof counts parity words while allowing exceptional stretches anywhere in the cycle.

[Read the argument](collatz/notes/140-weighted-windows.md) · [Run the checks](collatz/checks/weighted-windows.js)

[**What an escape would force on the real line**](collatz/notes/139-reciprocal-law.md)

Every odd step from $v$ multiplies a running score by $3v/(3v+1)$. A loop drives it to zero. If just one start escaped forever, the scores of starts that join it would have to spread over a set of dimension one in the limit. We bound the share of starts in small intervals and identify what a gap would require.

[Read the proof](collatz/notes/139-reciprocal-law.md) · [Run the checks](collatz/checks/reciprocal-law.js)

[**A stronger bound on the number of uphill turns**](collatz/notes/138-affine-minima.md)

Assuming the published verification below $2^{71}$, any extra cycle of at most a quintillion ordinary steps needs **at least 9,074 local minima**, up from 8,469 in Note 135. A new calculation finishes the search left open in the entry for Note 136. The table gives stronger restrictions at shorter lengths.

[Read the argument](collatz/notes/138-affine-minima.md) · [All 52 cutoffs](collatz/data/affine-minima.csv) · [Run the calculation](collatz/checks/affine-minima.js)

[**A limit of tests for small predecessors**](collatz/notes/137-local-barrier.md)

After 105,064 shortcut steps, one whole-number path returns to its starting remainder modulo 455. It ends at a different number. A separate family closes exactly on fractions. Together they show where a strategy for excluding loops needs more information.

[Read the proof](collatz/notes/137-local-barrier.md) · [Run the examples](collatz/checks/local-barrier.js)

[**How much can smaller visitors overlap?**](collatz/notes/136-overlap.md)

Several starting numbers can join the same trajectory. We bound how much counting their routes separately can overstate the chance of finding a smaller start. The improvement applies even when the meeting is very early.

[Read the argument](collatz/notes/136-overlap.md) · [Run the checks](collatz/checks/overlap.js)

[**How many times must a cycle turn uphill?**](collatz/notes/135-minima.md)

Assuming the published verification below $2^{71}$, any extra loop of at most a quintillion ordinary steps would have to turn uphill at least **8,469 times**. At shorter lengths the restrictions can be much stronger. The calculation does not rule out such loops.

[Read the argument](collatz/notes/135-minima.md) · [See all 52 cutoffs](collatz/data/minima.csv) · [Run the calculation](collatz/checks/minima.js)

[**Recognizing repeated visits at every site of a cycle**](collatz/notes/134-reverse-laps.md)

Add up weighted routes into a number. A single visit per start contributes very little at large scales. A loop would produce a growing total at every number on it, even counting only starts outside the loop. The waiting time still depends on the unknown period.

[Read the proof](collatz/notes/134-reverse-laps.md) · [Run the checks](collatz/checks/reverse-laps.js)

[**A shared bound for all extra cycles and escaping paths**](collatz/notes/133-collective.md)

Using Bařina’s published verification below $2^{71}$, the total logarithmic correction from all hypothetical extra cycles and one path per escaping component is less than $1/50$ in natural logs. The calculation compares three different verification ranges. It still allows a positive contribution.

[Read the argument](collatz/notes/133-collective.md) · [Run the checks](collatz/checks/collective.js)

[**A finite visitor clock with a uniform error bound**](collatz/notes/132-visitor-clock.md)

For a chosen observation time we can now say how long to let a smaller start try to catch up, with a guaranteed error bound. A possible escape would also pass a test at one of a bounded list of ternary depths. We still need control over every observation time on the original path.

[Read the argument](collatz/notes/132-visitor-clock.md) · [Run the checks](collatz/checks/visitor-clock.js)

[**What an escape would force at every observation time**](collatz/notes/131-offsets.md)

If an orbit escapes to infinity, there is a starting number near which smaller visitors become rare, uniformly over how far we follow the orbit. A cycle eventually gives the opposite outcome. We derive a two-sided estimate and leave open whether the escape condition can hold.

[Read the proof](collatz/notes/131-offsets.md) · [Run the checks](collatz/checks/offsets.js)

[**Counting smaller visitors without counting overlaps twice**](collatz/notes/130-arrival-mass.md)

Many different routes can describe the same meeting. We bound how often that happens and give an exact rational calculation for a two-sided estimate, allowing the visitor unlimited time.

[Read the proof](collatz/notes/130-arrival-mass.md) · [Run the checks](collatz/checks/arrival-mass.js)

[**Two tripling tests and the cost of leaving four crests**](collatz/notes/129-four-crests.md)

If the smallest counterexample belonged to a particular family, one of two explicit numbers would reach 1 while its triple did not. We can also tell when a cheaper comparison stays inside the same set of paths, even allowing unlimited time for a meeting.

[Read the argument](collatz/notes/129-four-crests.md) · [Run the checks](collatz/checks/four-crests.js)

[**Counting a drop and a late climb together**](collatz/notes/128-two-observations.md)

How much of a trajectory can be left out while still identifying the start? Two strings of parities and a few counts can suffice even with a gap in between. This improves the ceiling required for our estimate of the success count. The argument still allows a permanent failure.

[Read the proof](collatz/notes/128-two-observations.md) · [Run the checks](collatz/checks/two-observations.js)

[**What a finite ceiling says about the success count**](collatz/notes/127-first-wall.md)

Raising the ceiling from 4,615 to 4,616 cuts the number of starts that pass a short test but fail the full test from 410 to 17. Counting the first exit at each step gives a sharper estimate of the gap. A single permanent failure still fits the bound.

[Read the proof](collatz/notes/127-first-wall.md) · [Run the checks](collatz/checks/first-wall.js)

[**How often can a start set a new peak record?**](collatz/notes/126-climbs.md)

A path can stay high for a long time or climb out of a search early. Counting both cases gives a bound on the number of possible record setters in any interval, even one far from zero. The bound allows a single permanent failure.

[Read the proof](collatz/notes/126-climbs.md) · [Run the checks](collatz/checks/climbs.js)

[**What the smallest unresolved start tells us**](collatz/notes/125-barriers.md)

Suppose all starts below a given number reach 1 without leaving the search range. Two checkpoints on the remaining paths give a stronger upper bound on the missing weight. A permanent failure would still fit between the upper and lower bounds.

[Read the proof](collatz/notes/125-barriers.md) · [Run the checks](collatz/checks/barriers.js)

[**Why the score falls twice as often as it rises**](collatz/notes/124-jump-law.md)

The ratio of decreases to increases tends to two even if there are failed orbits. The frequency of changes is more revealing. We calculate an upper bound on its limit from an independent walk and identify exactly where the unknown success density enters.

[Read the proof](collatz/notes/124-jump-law.md) · [Run the checks](collatz/checks/jump-law.js)

[**Which jumps count delayed arrivals?**](collatz/notes/123-jumps.md)

When the ceiling reaches 4,616, a group of 409 starts enters the count. The first start anywhere with this peak is 27. We show how to select a sparse set of jumps whose sum tracks delayed successes, and why those jumps alone cannot measure a permanent failure.

[Read the proof](collatz/notes/123-jumps.md) · [Run the checks](collatz/checks/jumps.js)

[**How the finite score relates to the tallest climbs**](collatz/notes/122-wall.md)

The normalization error in the first stage falls at least as fast as a power of the ceiling. If any shortfall of the full success score below 1 is bounded by a negative power, every start must reach 1 with a polynomial bound on its peak. The missing step is proving the bound on the full score.

[Read the proof](collatz/notes/122-wall.md) · [Run the checks](collatz/checks/wall.js)

[**Counting paths that stay below a ceiling**](collatz/notes/121-octave.md)

Start in the top half of a finite range and weight each success by the reciprocal of its start. A backward count shows why this score tends to the true success density. At the largest ceiling tested, 2,829 starts passed the initial test and climbed out later. All eventually reached 1.

[Read the proof](collatz/notes/121-octave.md) · [Run the checks](collatz/checks/octave.js)

[**How fast the search cutoff effect shrinks**](collatz/notes/120-reverse-bridges.md)

Other paths sometimes supply a missing edge and resolve an apparent dead end. We counted paths for which no alternative can do that. The resulting lower bound matches the upper bound from Note 119 up to constant factors.

[Read the proof](collatz/notes/120-reverse-bridges.md) · [Run the checks](collatz/checks/reverse-bridges.js)

[**How much of a finite search is unresolved by design?**](collatz/notes/119-depth-bias.md)

At depth one, even if every start reaches 1, about 50.4% of the weighted sample would remain unresolved in the large-range limit. We calculate this effect separately from any actual failures and give certified intervals for the first four depths.

[Read the argument](collatz/notes/119-depth-bias.md) · [Run the checks](collatz/checks/depth-bias.js)

[**Why a fixed search depth leaves a positive score**](collatz/notes/118-positive.md)

A path can climb higher than every number in a finite search graph. We count a family of such paths and show that they force a positive score at every fixed depth, regardless of what happens later. As depth grows the positive and signed tests agree in the limit.

[Read the proof](collatz/notes/118-positive.md) · [Run the checks](collatz/checks/positive.js)

[**What can we learn before a path reaches 1?**](collatz/notes/117-sinks.md)

When two paths meet they have the same future. One graph uses those meetings to bound three possible kinds of missing weight. We prove that the bounds become exact as the number of starts and the search depth grow, even if depth grows very slowly.

[Read the proof](collatz/notes/117-sinks.md) · [Run the checks](collatz/checks/sinks.js)

[**Counting paths even if they never reach 1**](collatz/notes/116-components.md)

An orbit that repeats eventually uses up all of a particular weight. An orbit that runs off to infinity would leave some over. We give a formula for that remainder and show why making it vanish would still leave other cycles to rule out.

[Read the argument](collatz/notes/116-components.md) · [Run the checks](collatz/checks/components.js)

[**How much delay comes from the way we count?**](collatz/notes/115-heads-and-records.md)

Two different clocks measure the wait to reach 1. We can now bound the discrepancy by grouping paths at a low point and tracking how much weight is assigned to earlier steps. The remaining question is how long the wait can be from those low points.

[Read the proof](collatz/notes/115-heads-and-records.md) · [Run the checks](collatz/checks/heads-and-records.js)

[**What precision would decide a visit?**](collatz/notes/114-precision.md)

A guaranteed error bound for one limiting weight would give a deadline for any first visit to a chosen target from a given range. We prove the reverse implication too. We have finite lower bounds, but the constants are far too large for a practical calculation.

[Read the argument](collatz/notes/114-precision.md) · [Run the checks](collatz/checks/precision.js)

[**Separating the first hit from later laps around 1 and 2**](collatz/notes/113-records.md)

Starting at 27, one of our scores takes 406 extra steps to register a hit. We can account for that delay exactly. The difference between two ways of counting arrivals has a finite total even when every difference is taken in absolute value.

[Read the proof](collatz/notes/113-records.md) · [Run the checks](collatz/checks/records.js)

[**Counting the contribution of each odd step**](collatz/notes/112-charges.md)

Every odd step adds a little extra growth. We can assign nonnegative weights to the odd sites and add those weights to recover the fraction of starts reaching 1. The sum grows as we include more levels. Its final value is unknown.

[Read the proof](collatz/notes/112-charges.md) · [Run the checks](collatz/checks/charges.js)

[**Recovering inverse-tree totals from a shorter forward search**](collatz/notes/111-transfer.md)

Two forward calculations estimate the accumulated first-arrival shortfall. One uses only positive weights between two cutoffs. We give error bounds and show why holding the starting range fixed can produce a misleading plateau.

[Read the argument](collatz/notes/111-transfer.md) · [Run the checks](collatz/checks/transfer.js)

[**The mean time with a five-step-per-bit cap**](collatz/notes/110-clock.md)

Take every start through a power of two, stop each count at five times the exponent, and average. The limiting growth rate detects any failure. We derive the correction term and show how far finite measurements can be from it.

[Read the proof](collatz/notes/110-clock.md) · [Run the checks](collatz/checks/clock_mean.js)

[**When can the shortfalls cancel?**](collatz/notes/109-deficit.md)

The weighted totals for first arrivals can overshoot their predicted value. We prove that if their accumulated shortfall stays bounded above along even one unbounded sequence of dates, every positive start must reach 1 within a polynomial time bound. We have yet to establish that boundedness.

[Read the argument](collatz/notes/109-deficit.md) · [Run the checks](collatz/checks/deficit.js)

[**A single arrival date tests both kinds of failure**](collatz/notes/108-slopes.md)

We can test for escape and additional cycles together by looking at starts that first reach 1 on a single date. The error bound shows how much of the distribution we can resolve. We still have to determine the mass at zero.

[Read the argument](collatz/notes/108-slopes.md) · [Run the checks](collatz/checks/slopes.js)

[**The limiting peak and the density of escape**](collatz/notes/107-density.md)

The largest group in our finite experiment has a limiting share. It vanishes exactly when no orbit escapes. We give a direct proof and a formula for the limiting frequencies. Showing that the share vanishes and ruling out other cycles both remain open.

[Read the proof](collatz/notes/107-density.md) · [Run the checks](collatz/checks/record_density.js)

[**One inverse layer captures the accumulated record weight**](collatz/notes/106-layer.md)

Stopping every path after the same number of odd steps captures the accumulated weight across many lengths, up to a fixed factor. We prove the comparison and show exactly where a simple averaging argument fails. The linear bound is still open.

[Read the proof](collatz/notes/106-layer.md) · [Run the exact checks](collatz/checks/layer.js)

[**What would a linear record bound take?**](collatz/notes/105-residues.md)

A few target residues can carry much more weight than the average. We isolate the cases that could defeat a linear bound and compare the required estimate with what we can prove. The link to actual first visits uses two manuscript results.

[Argument and remaining gap](collatz/notes/105-residues.md) · [Check the counts](collatz/checks/residues.js)

[**Four paths at one ceiling, twelve at another**](collatz/notes/104-corridor.md)

How many starts can set a score record at the same time and site? If the final score is at most eight times every earlier score, the answer is at most four. At a ceiling of 32/3 the answer is twelve. Examples attain both bounds. The proof covers every date under the stated restriction.

[Proof and sharp examples](collatz/notes/104-corridor.md) · [Run the certificate](collatz/checks/corridor.js)

[**How often can one word occur after a record?**](collatz/notes/103-window.md)

A finite counting bound limits how often paths can set a record at a given site. Under additional manuscript estimates we can compare the frequency of the most common parity pattern with the smallest starting value still above a coefficient threshold. The frequency could fall to zero very slowly. We have no proof that it does.

[Bounds and assumptions](collatz/notes/103-window.md) · [Run the counts](collatz/checks/window.js)

[**Many first visits can share a long record**](collatz/notes/102-fan.md)

A single target can gather more first visits than a proposed bound allows, even when we prescribe a long stretch of odd and even steps after arrival. In one example, 513 starts share 512 odd steps and all reach 1.

[Construction and limitations](collatz/notes/102-fan.md) · [Run the checks](collatz/checks/fan.js)

[**Which parity patterns could persist?**](collatz/notes/101-ranked.md)

One neighbor was 15 odd steps ahead when the other reached 1. It finished 100 shortcuts later. Under the cited manuscript results, an actual escape would make a single growing parity pattern recur on a positive share of a carefully defined sample. The missing step is bounding how often the most common pattern occurs.

[Argument and limits](collatz/notes/101-ranked.md) · [Reproduce the examples](collatz/checks/ranked.js)

[**How much longer can the neighbor take?**](collatz/notes/100-neighbor.md)

Stop when one of two neighbors at or above 128 first reaches 1. If the other has taken at most twelve more odd steps, it either reaches 1 within 329 further shortcuts or has already repeated on a different cycle. Its current value distinguishes the cases. The test leaves larger gaps open.

[Proof and examples](collatz/notes/100-neighbor.md) · [Run the census](collatz/checks/neighbor.js)

[**A sharp gap between two routes to 1**](collatz/notes/099-branches.md)

If neighboring starts at or above 128 both reach 1 and take different routes into 8, the one using 16 must arrive at least five shortcut steps earlier or at least three later. This general bound uses a published delay record. Both endpoints occur in small examples checked directly.

[Proof and assumptions](collatz/notes/099-branches.md) · [Run the integer checks](collatz/checks/branches.js)

[**What would a rate in the coin comparison prove?**](collatz/notes/098-delays.md)

Under the stated estimates, any positive power saving in the shortfall from the fair-coin prediction would bound the time to 1 by a polynomial for every start. We give the converse for some power and identify the sum of delays that still needs to be controlled.

[Read the proof](collatz/notes/098-delays.md) · [Run the checks](collatz/checks/delays.js)

[**Counting long paths from much smaller starts**](collatz/notes/097-restart.md)

Group prefixes by time and odd count, then finish on smaller integers. Under a recent estimate on residues modulo three, this approximates the entire odd-count distribution. The checks compare the model with exact counts and show where increasing the cutoff made the estimate worse.

[Read the argument](collatz/notes/097-restart.md) · [Run the calculation](collatz/checks/restart.js)

[**Two ways to fail, measured at one common date**](collatz/notes/096-one-date.md)

Count how often even steps outnumber odd ones. Under the stated research assumptions, two thresholds separate the density of escaping paths from the density of paths that enter another cycle. The lower bound that would settle the conjecture is still missing.

[Read the argument](collatz/notes/096-one-date.md) · [Check the counts](collatz/checks/one-date.js)

[**What can a count of odd steps tell us?**](collatz/notes/095-crossing.md)

Start a score at the reciprocal of the starting number. Double it on an even step and multiply it by two thirds on an odd step. If the score first reaches or exceeds 16, the next 16 parities tell us which kind of cycle the path entered. A path that never crosses must escape. We still need to rule out both escape and other cycles.

[Read the proof](collatz/notes/095-crossing.md) · [Run the integer checks](collatz/checks/crossing.js)

[**How small a change can manufacture a cycle?**](collatz/notes/094-two-output.md)

Swap the outputs at two large odd inputs. We find how little the outputs can change while creating a cycle of limited length, even with long forward and backward checks intact. All the examples reach 1 under the original Collatz rule. They show exactly where one possible proof strategy loses information.

[Read the construction](collatz/notes/094-two-output.md) · [Run the checks](collatz/checks/two-output.js)

[**When does the number of runs peak?**](collatz/notes/093-run-profile.md)

Mark each start that has reached 1 by a deadline. Count changes between neighboring marks. Under the cited results, any counterexample would move the peak of this count later. We derive a test using just two deadlines and an exact count of how new successes join earlier runs.

[Read the proof](collatz/notes/093-run-profile.md) · [Run the checks](collatz/checks/run-profile.js)

[**Two deadlines with the same predicted pass rate**](collatz/notes/092-paired-deadlines.md)

One test gives the starts less time to reach 1 but requires fewer hits. Under the research assumptions, proving the second test passes no more often in the limit would settle Collatz. We bound how large the difference would be if any orbit failed, and check a comparison target where a positive difference is required.

[Read the argument](collatz/notes/092-paired-deadlines.md) · [Run the checks](collatz/checks/paired-deadlines.js)

[**How many first visits fit a time window?**](collatz/notes/091-clock-windows.md)

Require a fraction of each block to reach 1 unusually early. Under the stated research inputs, showing that at least half the blocks pass one particular test in the limit would prove Collatz. We derive the joint prediction for several deadlines, including for widely spaced starting numbers. The half-block lower bound remains open.

[Read the argument](collatz/notes/091-clock-windows.md) · [Run the checks](collatz/checks/clock-windows.js)

[**How many successes does a larger block need?**](collatz/notes/090-block-fractions.md)

When the blocks get large enough, finding a single success in almost every block stops distinguishing the two possible answers to Collatz. We derive a conditional threshold for the fraction of starts that must reach 1 and show why the constant in that threshold matters.

[Read the argument](collatz/notes/090-block-fractions.md) · [Run the checks](collatz/checks/block-fractions.js)

[**Whole blocks arriving at a specified site on the same two clocks**](collatz/notes/089-strict-blocks.md)

One failure would force entire blocks of failures even on arithmetic progressions chosen after seeing the results. The conditional proof fixes both the arrival time and the number of odd steps. This gives a test requiring only one successful member per block, with a vanishing fraction of exceptions allowed.

[Read the proof](collatz/notes/089-strict-blocks.md) · [Run the checks](collatz/checks/strict-blocks.js)

[**Are popular entry sites more likely to reach 1?**](collatz/notes/088-popularity.md)

Rank entry sites by how many paths arrive there. Under the cited estimates, every range containing a fixed share of the eligible sites has the same limiting success rate, even if chosen after testing. The proof also gives a formula for how much the distribution changes when we keep only successes.

[Read the argument](collatz/notes/088-popularity.md) · [Run the checks](collatz/checks/popularity.js)

[**How many different entries do the switch tests see?**](collatz/notes/087-coverage.md)

Some switched paths merge and some small numbers appear much more often than others. Under the stated assumptions, we locate the transition to seeing every eligible first entry below a cutoff. A finite example shows how repeated observation times can leave some entries out of reach.

[Read the argument](collatz/notes/087-coverage.md) · [Run the checks](collatz/checks/coverage.js)

[**How quickly can the acceptance fraction fall?**](collatz/notes/086-persistence.md)

The switch test has a conditional exponential decay bound if a counterexample exists. A proof that the acceptance fraction falls more slowly than any exponential along a subsequence would suffice. We separate the probability estimate from the unverified links to integer trajectories.

[Read the proof](collatz/notes/086-persistence.md) · [Run the checks](collatz/checks/persistence.js)

[**Changing the rule once along a descent**](collatz/notes/085-switch.md)

Take a few steps under the minus rule, then follow the plus rule from the value you reached. Changing the switch time gives a family of tests on the same starting integer. Under the research assumptions, their combined acceptance rate has a zero-or-one limit when the two limits are taken in order.

[Read the argument](collatz/notes/085-switch.md) · [Run the finite test](collatz/checks/switch.js)

[**Adjacent outcomes inside a specified minus basin**](collatz/notes/084-adjacent.md)

An odd input sends the two rules to consecutive integers. This gives an exact test for plus failures among numbers that reach 5 under the minus rule. A conditional counting argument predicts how often those consecutive integers would disagree if Collatz fails.

[Read the argument](collatz/notes/084-adjacent.md) · [Run the checks](collatz/checks/adjacent.js)

[**Predicting a plus outcome from a minus trajectory**](collatz/notes/083-prediction.md)

Start both rules at the same integer. Once we know enough leading digits, does a detailed arrival record from the minus path help predict whether the plus path visits 5? A conditional argument bounds the extra predictive value in the limit, even for tests chosen separately at each scale.

[Read the argument](collatz/notes/083-prediction.md) · [Run the experiment](collatz/checks/prediction.js)

[**Counting paired parity patterns with blocks of variable length**](collatz/notes/082-paired.md)

Two paths driven by the same input bits can display every short pair of odd/even patterns at the frequencies expected of independent bits. A proof for signed starting formulas improves the error bound by adapting the length of each block to the paths. The same-rule pair $x,3x$ shows why a restriction on the starting formulas matters.

[Read the proof](collatz/notes/082-paired.md) · [Run the checks](collatz/checks/paired.js)

[**When the two signs climb together**](collatz/notes/081-signs.md)

Using the same rule on both paths gives frequent shared late climbs for either sign. Changing the sign on only one path makes those climbs exponentially rarer. A separate check with the minus rule found 23,779 pairs ending in different cycles, even though the early screen kept exactly as many pairs as it did for the plus rule.

[Read the proof](collatz/notes/081-signs.md) · [Run the control](collatz/checks/signs.js)

[**How long should the early exit test run?**](collatz/notes/080-late.md)

A short watch can mistake a late climb for a permanent failure. We count how often one path climbs past the cap while its partner stays below it. With the cited research assumptions this gives a sharp timing threshold for the test in Note 079.

[Read the argument](collatz/notes/080-late.md) · [Run the checks](collatz/checks/late.js)

[**A finite test that discards early exits**](collatz/notes/079-screen.md)

Build a graph up to six times the sample size and skip pairs that leave it early. Under the cited assumptions, the remaining count still detects a hypothetical failure in the limit. At the largest size tested, every remaining difference was temporary.

[Read the criterion](collatz/notes/079-screen.md) · [Run the finite test](collatz/checks/screen.js)

[**Which representative comes from which arm?**](collatz/notes/078-ordered.md)

Simple counts can hide a difference between the two directions of a comparison. A conditional extension of the recent synchronization argument gives separate limiting counts for the two orders of each unequal pair.

[Read the argument](collatz/notes/078-ordered.md) · [Run the checks](collatz/checks/ordered.js)

[**A large disagreement count can come from a single changed edge**](collatz/notes/077-bottleneck.md)

A path from 127,456,255 reaches 1 in 593 shortcut steps. Eighteen of its representatives pass through one edge with unusually little weight. We used this example to check a family of obstructions and worked out how strong a bound would be enough for convergence.

[Read the argument](collatz/notes/077-bottleneck.md) · [Verify the example](collatz/checks/bottleneck.js)

[**A finite tripling test using a representative of each path**](collatz/notes/076-representatives.md)

Find one representative on each path, then give that representative a height limit. Under the cited research assumptions this finite test preserves the leading count of permanent disagreements between a number and its triple. The remaining obstacle is proving that the count grows slowly enough.

[Read the reduction](collatz/notes/076-representatives.md) · [Check the examples](collatz/checks/representatives.js)

[**When raising a height cap creates disagreements**](collatz/notes/075-transitions.md)

Two numbers that really reach 1 can first appear to fail together, then disagree when given more room. A conditional limit formula predicts how often this happens for a number and its triple. The calculation uses the same starting bits for both paths.

[Read the argument](collatz/notes/075-transitions.md) · [Verify the numerical bounds](collatz/checks/transitions.js)

[**How many different exits can the two arms share?**](collatz/notes/074-shared.md)

Two paths that meet after just five steps can account for a surprising number of distinct exits. We bound how often different pairs reuse the same exit. In one finite check, 24,431 selected pairs produced 23,846 different exits, all shared within each pair.

[Read the proof](collatz/notes/074-shared.md) · [Reproduce the counts](collatz/checks/shared.js)

[**Which high excursions are really distinct?**](collatz/notes/073-ceilings.md)

49,151 and its triple both reach 1. Raise the height cap and the pair goes from two apparent failures to one, then to none. We tracked 133,328 pairs and proved a constraint on the exact first value at which an orbit crosses a cap.

[Read the proof and experiment](collatz/notes/073-ceilings.md) · [Reproduce the counts](collatz/checks/ceilings.js)

[**Comparing a coloring at two different scales**](collatz/notes/072-scales.md)

If one number never reaches 1, how many numbers must have a different fate from their triples? Comparing two scales improves our lower bound in both directions. The proof separates the estimate using published results from the stronger one using recent preprints.

[Read the proof](collatz/notes/072-scales.md) · [Run the checks](collatz/checks/scales.js)

[**Counting disagreements by a circle rotation**](collatz/notes/071-rotation.md)

Imagine coloring each number according to whether it reaches 1. If both colors occur often, how often must nearby numbers disagree? A rotation turns this question into counting how many times a regular grid can land in the same color.

[Read the proof](collatz/notes/071-rotation.md) · [Run the checks](collatz/checks/rotation.js)

[**What pairs that meet can tell us**](collatz/notes/070-defects.md)

Two numbers can disagree on visiting 5 before they meet. They must agree on reaching 1. Counting such pairs gives three outcomes for labels with a finite number of defective edges. The proof includes a bound on how many starts reach a specified target within a given height and time.

[Read the proof](collatz/notes/070-defects.md) · [Run the checks](collatz/checks/defects.js)

[**Which differences can the tripling test detect?**](collatz/notes/069-annulus.md)

If two large numbers coprime to three have different outcomes, a finite network of comparisons forces tripling disagreements in both directions. The proof also works when a few small edges are missing. We found exactly which exceptions escape this test.

[Read the proof](collatz/notes/069-annulus.md) · [Verify both path tables](collatz/checks/annulus.js)

[**A seventh-root lower bound on tripling failures**](collatz/notes/068-weights.md)

One hypothetical failure would force many more at every larger scale. The proof uses 415 paths and checks that distinct paths never claim the same child. It also strengthens the finite experiment for visiting 5. No counterexample or contradiction is known here.

[Read the proof](collatz/notes/068-weights.md) · [Run the exact checks](collatz/checks/weights.js)

[**What the branching proof can detect in a finite graph**](collatz/notes/067-routing.md)

Remove the edge from 5 to 8. The branching construction still works, giving routes between 1 and 5 with no shared test edges. At the largest cutoff, we found 1,768 pairs that differ on visiting 5. Every checked orbit reached 1. The proof also gives a lower bound on failures of a finite-height test.

[Read the argument](collatz/notes/067-routing.md) · [Reproduce the experiment](collatz/checks/routing.js)

[**A binary tree of distinct tripling failures**](collatz/notes/066-branching.md)

If a number equal to 5 modulo 6 reaches 1 while its triple fails, it forces two more such numbers. Their branches can never merge. A finite certificate gives an explicit lower bound growing as the twelfth root of the scale ratio. We still need to rule out the whole tree.

[Read the proof](collatz/notes/066-branching.md) · [Check the 104 paths](collatz/checks/branching.js)

[**When the smallest first test leads to a costlier route**](collatz/notes/065-detour.md)

On an infinite family, we can now prove the best possible bound on the largest test needed to replace a tripling comparison when ordinary runs have bounded length. A route with three tests attains it. Starting with the smallest available test always costs more.

[Read the proof](collatz/notes/065-detour.md) · [Check both routes](collatz/checks/detour.js)

[**A failed tripling test forces another one nearby**](collatz/notes/064-propagation.md)

If a number $u$ equal to 5 modulo 6 reaches 1 while its triple fails, another such number must lie between $7u/6$ and $203u$. An explicit list of at most 14 candidates per input gives a way to keep following a hypothetical failure. We have no evidence that a first failure exists.

[Read the proof](collatz/notes/064-propagation.md) · [Verify all 87 paths](collatz/checks/propagate.js)

[**How often does the delay occur?**](collatz/notes/063-mersenne.md)

For $2^K-1$ with $K\equiv4\bmod6$, over 99.07% of the exponent classes in each specified period force a long wait for any smaller start to join the initial climb. The bound counts odd steps and allows unlimited even steps. Later meetings remain possible.

[Read the counting argument](collatz/notes/063-mersenne.md) · [Reproduce the bound](collatz/checks/mersenne.js)

[**How far away is the next usable triple?**](collatz/notes/062-anchor.md)

For some numbers we can prove convergence in one step to a power of two. For their triples, any fixed number of ordinary moves can fail to reach a smaller start. The first different tripling test available in that search can require an argument exactly nine times the original plus two.

[Read the proof](collatz/notes/062-anchor.md) · [Run the checks](collatz/checks/anchor.js)

[**A zero-density test for tripling**](collatz/notes/061-sieve.md)

A counterexample would force a specific tripling test to fail. We can discard tests when inspected trajectories drop too low or intersect. The remaining arguments form a decidable set of density zero, even when counted in intervals far from 1. The challenge is to exclude every remaining violation.

[Read the elementary proof](collatz/notes/061-sieve.md) · [Reproduce the experiment](collatz/checks/sieve.js)

[**A one-way tripling test**](collatz/notes/060-tripling.md)

If every number of the form $6k+5$ that reaches 1 also does so after tripling, then Collatz is true. A finite certificate shows that it even suffices to prove this implication on a smaller periodic set. The implication itself remains open.

[Read the elementary reduction](collatz/notes/060-tripling.md) · [Verify all 1,296 classes](collatz/checks/tripling.js)

[**How many different rows survive?**](collatz/notes/059-signatures.md)

After sixteen shortcut steps, 65,536 choices of the low binary digits leave 19,275 distinct formulas for the rest of the input. We count the formulas two ways, prove an upper bound at arbitrary lengths and explain the extra assumption needed to turn this count into a rank test for the conjecture.

[Read the counting proof](collatz/notes/059-signatures.md) · [Reproduce the counts](collatz/checks/signatures.js)

[**Which rows can satisfy a linear relation?**](collatz/notes/058-triangular.md)

Look at the outcomes of multiplying a common input by powers of three and adding different offsets. Some patterns are impossible. Still, under the cited comparison, the rows for distinct formulas would all be independent if Collatz fails. A finite part of the proof shows that, after the prescribed start, all paths first reaching a count threshold at the same step occupy a single state.

[Read the argument](collatz/notes/058-triangular.md) · [Run the checks](collatz/checks/triangular.js)

[**A rank test for the basin of 1**](collatz/notes/057-columns.md)

Arrange the answers to “does this number reach 1?” in columns of consecutive starts. If Collatz fails, the cited manuscript results imply that large tables at the scales studied here must contain a column with a single yes in any chosen row, and also its opposite. An exact dependence among the rows along a suitable sequence would settle the problem. Finding one remains open.

[Read the conditional proof](collatz/notes/057-columns.md) · [Check the arithmetic](collatz/checks/columns.js)

[**How far away is the nearest matching outcome?**](collatz/notes/056-isolation.md)

If a counterexample exists, a multiple of a large power of two could have a different outcome from every close neighbor. Under the cited pair law we calculate the frequency of these isolated centers. We also find that isolation would usually persist over many successive doublings.

[Read the conditional argument](collatz/notes/056-isolation.md) · [Check the finite steps](collatz/checks/isolation.js)

[**At most two states at first contact**](collatz/notes/055-crossings.md)

A multiple of a high power of two starts with a long run of halvings. How quickly can its neighbors catch up in odd-step count? Even in an exponentially wide window, at any given step the neighbors first reaching a particular threshold occupy at most two distinct states.

[Read the finite proof](collatz/notes/055-crossings.md) · [Check the bound](collatz/checks/crossings.js)

[**Constructing many short inverse paths**](collatz/notes/054-reserve.md)

Notes 053–054 give proofs of the three outside inputs used in Notes 049–050. Together they explain why many genuine paths reaching 1 pass every fixed remainder test considered there. The same reasoning would apply to a different component if one exists. Proving that all paths meet remains open.

[Read the argument](collatz/notes/054-reserve.md) · [Check the construction](collatz/checks/reserve.js)

[**A stopping argument for the missing ternary digits**](collatz/notes/053-carry.md)

We give a proof of the stationary-law input used in Notes 049–050. The argument measures how much a choice of when to examine a digit could reveal. This concerns a family of random inverse paths. It imposes no randomness assumption on the orbit of an individual integer.

[Read the proof](collatz/notes/053-carry.md) · [Run the checks](collatz/checks/carry.js)

[**A finite bound for reaching a prescribed ternary class**](collatz/notes/052-holes.md)

A finite counting argument removes one outside assumption from Note 049. Given the remaining short-path hypothesis, it gives a search bound and lets the number of prescribed ternary digits grow. The bound is too large for a practical search.

[Read the conditional proof](collatz/notes/052-holes.md) · [Run the checks](collatz/checks/holes.js)

[**First descent after a prescribed run of odd steps**](collatz/notes/051-delay.md)

For a family with a long initial rise, a counting argument gives first-drop times on both Collatz clocks and for the tilted test. It extends finite observations to any fixed coefficient below 5.46468 times the endpoint bit length while allowing the number of prescribed ternary digits to grow.

[Read the argument](collatz/notes/051-delay.md) · [Run the checks](collatz/checks/delay.js)

[**How many tilted minima can reach a specified one?**](collatz/notes/050-abundance.md)

Under the stated inverse-path estimates, each fixed ternary unit class contains many examples reaching any given head. An additional entropy estimate gives a power lower bound with every exponent below 0.6113265982. The constants can depend on the number of prescribed digits.

[Read the conditional proof](collatz/notes/050-abundance.md) · [Run the checks](collatz/checks/abundance.js)

[**Can a terminal remainder distinguish a path that misses 1?**](collatz/notes/049-reach.md)

All 54 classes prime to three modulo 81 have verified examples that remain tilted minima forever and reach 1. Assuming two results from the cited inverse-path manuscript, every such class at every ternary precision contains arbitrarily large examples reaching any chosen head.

[Read the conditional proof](collatz/notes/049-reach.md) · [Check the 54 witnesses](collatz/checks/reach.js)

[**How long can a finite minimum imitate a permanent one?**](collatz/notes/048-windows.md)

We can make the observation time grow with the size of the endpoint and still realize every class from Note 047. The proof also bounds how many extra classes the addition in the odd step can introduce. Through 2,183 moves, above the stated starting threshold, there are no extra classes.

[Read the argument](collatz/notes/048-windows.md) · [Run the checks](collatz/checks/observation.js)

[**How many distinct endpoints survive a finite test?**](collatz/notes/047-strips.md)

We have matching upper and lower bounds for a finite version of the minimum test, even after removing duplicate endpoint classes. A different integer can pass each longer observation window. The proof explains why that freedom matters.

[Read the argument](collatz/notes/047-strips.md) · [Run the checks](collatz/checks/strips.js)

[**A bound that allows arbitrarily long falls**](collatz/notes/046-falls.md)

After 100 moves between selected minima, fewer than one in a trillion eligible endpoint residues can pass the test if the path finishes at least as high as it began and stays above the small verified range. One exceptional path could still pass every test.

[Read the argument](collatz/notes/046-falls.md) · [Run the checks](collatz/checks/falls.js)

[**Only two patterns can lead to a larger tilted minimum**](collatz/notes/045-rises.md)

Following the special sites of Note 044, only two kinds of moves lead to a larger site. An escaping path or another cycle would have to complete such moves at least once per 64 shortcuts in the long-run average. The preceding rise, when one exists, can be recovered from a simple remainder test.

This argument is elementary. It still allows rising moves interspersed with long falls.

[Read the proof](collatz/notes/045-rises.md) · [Run the checks](collatz/checks/rises.js)

[**What a guaranteed density estimate would decide**](collatz/notes/044-heads.md)

A conditional argument shows how one sufficiently accurate estimate of the fraction reaching 1 could settle membership for every start through a given bound. An elementary version uses a sum of reciprocal weights. A related result encodes which pairs of paths ever meet.

The finite check reduces the starts below 67,108,864 to 133 fixed labels, all of which reach 1. This is a method check. There is still no upper estimate known here that settles the infinite problem.

[Read the argument](collatz/notes/044-heads.md) · [Run the sieve](collatz/checks/heads.js)

[**The fraction reaching 1 from a count of different arrival times**](collatz/notes/043-profile.md)

Count the different times when starts in a short interval first reach 1. A conditional calculation gives an exact leading constant for this count in a central window. It also predicts how the group sizes vary and how to adjust for fixed binary digits.

The constant contains the unknown fraction of starts reaching 1. This gives a finite counting test in the limit. We still need to prove that its limiting value is the one required by Collatz.

[Read the argument](collatz/notes/043-profile.md) · [Run the counting test](collatz/checks/profile.js)

[**How many different times can a short interval take to reach 1?**](collatz/notes/042-times.md)

Several starting numbers can arrive at 1 after exactly the same number of steps. For starts drawn from a short interval, we get matching upper and lower bounds, up to constant factors, on the number of distinct arrival times near the predicted center. At some growing thresholds we can increase the general lower bound by a logarithmic factor.

The estimates depend on two manuscript results. Counting possible arrival times still leaves open how many starts never arrive.

[Read the argument](collatz/notes/042-times.md) · [Run the checks](collatz/checks/times.js)

[**How many arrival times can we rule out and still reach a chosen target?**](collatz/notes/041-landings.md)

Pick a small odd target coprime to six. Even after excluding a list of arrival times, many starting numbers first cross the chosen odd threshold at that target. Under additional size conditions, whole blocks of consecutive numbers arrive together.

This is a conditional deduction from two research manuscripts. The examples include six cases where blocks survive deletion of the three most frequent times.

[Read the argument](collatz/notes/041-landings.md) · [Check the examples](collatz/checks/landings.js)

[**A sharp limit on a proposed shortcut**](collatz/notes/040-centered.md)

The three patterns from Note 038 cannot all be brought into the narrow window of Note 034 by taking a fixed integer combination of shifts. The best possible uniform distance is about 0.08379. The earlier argument requires at most 0.0625.

A short argument explains why the shortcut fails. A separate exact calculation finds the best possible formula. The result leaves open what happens if the integer requirement rules out some of the patterns.

[Read the argument](collatz/notes/040-centered.md) · [Run the classification](collatz/checks/centered.js)

[**How widespread would a single counterexample have to be?**](collatz/notes/039-meetings.md)

If one start misses 1, a positive fraction of starts would miss 1 in every sufficiently large interval and remainder class covered by this argument. Many entire families of nearby and rescaled starts would share that outcome.

This deduction uses a synchronization estimate from a research manuscript and a predecessor-density theorem. Whether any family actually misses 1 is still unknown.

[Read the argument and limits](collatz/notes/039-meetings.md) · [Check the identities](collatz/checks/meetings.js)

[**A 305-digit minimum for the three unequal tiles**](collatz/notes/038-unequal.md)

The three pieces at the second density limit in Note 036 admit more than 173 trillion ways to begin a sequence of 352 labels. We found the exact smallest positive integer coordinate that can realize any of those beginnings. It fails at the next block.

This bound concerns a restricted family beginning at a tile boundary. Larger starts remain open.

[Read the result](collatz/notes/038-unequal.md) · [Reproduce the search](collatz/checks/unequal.js)

[**A second pairing at the half-density boundary**](collatz/notes/037-pairing.md)

One of the cases in Note 036 allows two repeating pieces in any order. If a positive integer path follows that description for 121,601 block choices, the number at the beginning of the run must exceed $2^{9486}$.

The proof exploits a forbidden pair after grouping the choices a second time. It leaves larger numbers and paths outside this restricted family open.

[Read the argument](collatz/notes/037-pairing.md) · [Check the bounds](collatz/checks/pairing.js)

[**Which patterns can survive at the density limit?**](collatz/notes/036-tiles.md)

At the two remaining cutoffs in Note 033, a path that stays close to its limiting count must eventually use a list of just two or three pieces. Every mixture on each list passes the real inequalities. The integer requirement remains open.

We also found the smallest positive candidates for 50 and 80 block choices under the respective order constraints. Both fail at the next block. The search leaves larger starts open.

[Read the proof and computation](collatz/notes/036-tiles.md) · [Reproduce the search](collatz/checks/tiles.js)

[**How often must a linear prediction fail?**](collatz/notes/035-filters.md)

For the two-pattern paths in Note 033, even a linear rule chosen after inspecting the data would need to fail in many separate stretches. We give a lower bound on the number of stretches and on the length of a recurrence that fits a whole prefix exactly.

This is a necessary condition on a hypothetical path. The proof also applies to suitably weighted data from paths with more varied step patterns.

[Read the proof](collatz/notes/035-filters.md) · [Run the checks](collatz/checks/filters.js)

[**How large must a starting number be to sustain two possible patterns?**](collatz/notes/034-heights.md)

In one of the families from Note 033, a run of $2^{37}$ blocks would have to begin above $2^{2^{31}}$. The argument covers six families, each with its own bound. It applies at the beginning of the run, which might be far into the orbit.

A related result for powers of $9/8$ rules out all positive real seeds through $2^{3750000}$ under a narrow distance condition. These bounds leave the question of arbitrarily large starts open.

[Read the proof](collatz/notes/034-heights.md) · [Check the arithmetic](collatz/checks/heights.js)

[**When only two step patterns remain possible**](collatz/notes/033-windows.md)

At one of the cutoffs in Note 032, a hypothetical escape that stays within a fixed number of odd steps of the three-quarters baseline must eventually use just two four-step patterns. The same argument works at seven other cutoffs through 100.

There is an exact test for the remaining case involving fractional parts of successive powers. It is still unknown here whether any starting value passes that test forever.

[Read the proof](collatz/notes/033-windows.md) · [Run the checks](collatz/checks/windows.js)

[**How often would a growing path have to take odd steps?**](collatz/notes/032-staircase.md)

For the tightest finite cutoff in Note 029, a hypothetical minimizing escape would need at least 15 odd steps per 19 steps on average, up to a bounded error. Integer arithmetic forces an additional surplus that grows at least as fast as the square of the logarithm of the path length.

Other cutoffs allow much more freedom. The new note gives an exact calculation for each finite cutoff and identifies where the extra argument works. Whether any positive integer has such an orbit remains open.

[Read the table and proof](collatz/notes/032-staircase.md) · [Run the checks](collatz/checks/staircase.py)

[**Two best inverse paths can stay tied for arbitrarily many steps**](collatz/notes/031-ties.md)

Fix an odd target and compare all paths reaching it, allowing any starting value and any number of steps. Two distinct starts can tie for the greatest multiplier. The earliest possible tie is at 22 odd returns.

A second family stays tied through arbitrarily many consecutive first hits of the same ranks. Each length can use different starts. A claim that one fixed pair can keep doing this forever would require a separate proof.

[Read the construction](collatz/notes/031-ties.md) · [Check arbitrary lengths](collatz/checks/extensions.py) · [Check the first tie](collatz/checks/ties.py)

[**Threshold increases sometimes beat the elementary estimate by arbitrarily large factors**](collatz/notes/030-increments.md)

The proof works with finite winning paths. If the increases were all too small, the paths would contain too few blocks with even steps. A polynomial argument forces more of these blocks over successively larger ranges.

The result narrows how a finite ceiling could be approached. It still allows the increases to have a finite sum. The note separates the elementary bounds from a stronger deduction using a December 2026 result.

[Read the proof](collatz/notes/030-increments.md) · [Run the checks](collatz/checks/increments.py)

[**What would a finite ceiling tell us?**](collatz/notes/029-ceiling.md)

If the thresholds stay bounded, only finitely many starts can keep winning. When two starts tie at a first hit, they must meet at the same step. We constructed a pair that reaches rank 13 together to check that case.

At the limiting cutoff, the integers passing the test distinguish two kinds of growth on those paths. A finite upper endpoint forces sustained exponential growth on every interval, with a further restriction on the speed of convergence. The existence of any such path remains open.

[Read the classification](collatz/notes/029-ceiling.md#3-exactly-which-integers-occur) · [Run the checks](collatz/checks/ceiling.py)

[**A finite test for each level of the escape problem**](collatz/notes/028-ladders.md)

Could one path keep growing without bound? The working proof turns that question into a sequence of increasing thresholds. Each threshold can be computed in finitely many steps. Ruling out escape requires proving that the sequence has no finite ceiling.

The lowest cutoff comes from the start 27 for ranks 5 through 17. At rank 18 the minimizing start jumps to 4,255. Two calculations agree on the first 25 exact thresholds. The finite data cannot establish the long-term trend, and a separate argument would be needed to exclude another cycle.

[See the table](collatz/data/thresholds.csv) · [Read the finite test](collatz/notes/028-ladders.md#3-a-finite-test-at-every-rank) · [Run the checks](collatz/checks/ladders.py)

[**Following both partners through several stretches**](collatz/notes/027-projection.md)

Two pairs of numbers can share a total and then have different totals after a single Collatz step. Keeping track of the range of new totals lets us follow both numbers much farther.

For an interval of $D$ integers the working proof improves the bound on pairs from two simple trajectories from $O(D^{0.9261})$ to $O(D^{0.91584})$. There is also a result for pairs whose totals are only close together.

[See the estimates](collatz/notes/027-projection.md#1-bounds) · [Check the calculations](collatz/checks/projection.py)

[**How much of a climb survives the next drop?**](collatz/notes/026-retained.md)

Starting from 27, five odd steps take the path from 31 to 242. After hitting 242 it drops to 91, the lowest it goes through step 45. Only part of the rise survived.

What if a path escapes to infinity at a positive lower exponential rate? The working proof limits the share of permanent logarithmic growth that can come from long stretches of repeating parity to about 36.91%. The note gives precise length and period conditions, an equality example for finite paths, and a broader test using base-three digits.

[Read the conditions](collatz/notes/026-retained.md#1-statement) · [Run the checks](collatz/checks/retained.py)

[**Two starting numbers that add to the same total**](collatz/notes/025-parity.md)

Pick a total and pair each positive integer with the number needed to reach it. How often can both numbers avoid dropping below their respective starting values for many steps?

For example, in any interval of $2^{100}$ consecutive integers, fewer than 1.2% of the entries can form such a pair of positive numbers for the first 100 shortcut steps. The code checks 8,388,608 cases in the arithmetic behind the general bound.

A second estimate counts pairs of values on two trajectories. The note separates the self-contained argument from a sharper estimate that relies on a recent manuscript.

[Read the bounds and assumptions](collatz/notes/025-parity.md#1-two-questions-about-the-same-pairs) · [Run the certificate](collatz/checks/parity.cs)

[**How often can one sum occur along a Collatz path?**](collatz/notes/024-blocks.md)

Choose a total and mark every value whose partner appears somewhere on the path. Counting the matches between every two short stretches gave a quadratic bound in the number of stretches. The working proof now counts all the matches together, bringing that bound down to near-linear.

For example, if a path has $N$ distinct states and the total is at least $2^{\sqrt N}$, at most $O(\sqrt N\,\log^2(2N))$ values can have partners. This still allows a path to avoid 1.

[Read the proof](collatz/notes/024-blocks.md#1-result) · [Run the exact checks](collatz/checks/blocks.py)

[**One sum, two windows, at most three matches**](collatz/notes/023-multiplicity.md)

Starting from 373,075, three pairs of values add up to 479,670. Each pair takes one number from the first seven values and another from steps 108 through 115.

We give a proof that three is the most possible once the sum exceeds a threshold set by the two stretches. Their distance apart is unrestricted. Only two matches are possible if the distance between the paired dates stays fixed. The same example reaches both limits.

[See the arithmetic certificate](collatz/checks/multiplicity.py) · [Read the conditions](collatz/notes/023-multiplicity.md#1-statement-and-consequences)

[**Equal sums force a low point**](collatz/notes/022-sidon.md)

Starting at 589,760, the values at steps 0 and 10 have the same sum as those at steps 12 and 16. The search checks pair sums for every positive starting integer through a span of 16 shortcut steps by solving one linear equation per candidate in each parity class.

The working proof shows that on much longer stretches an exact equality forces the path to visit a comparatively small number. An escape whose values eventually grow at least exponentially could have only finitely many equalities of this kind. Whether an escape exists remains open.

[See the full counts](collatz/data/sidon.csv) · [Reproduce the search](collatz/checks/sidon.py)

[**Four windows can cancel without matching in pairs**](collatz/notes/021-four.md)

On the path from 27, four stretches starting at steps 8, 23, 39 and 60 have different odd and even patterns. Their four additive terms cancel exactly when we subtract one pair of results from the other.

We give a bound on how long this cancellation can persist under specified conditions. It works even when the path falls very low. Exact equalities of pair sums are one reason the argument can lose information.

[See the example on one path](collatz/notes/021-four.md#3-four-windows-on-one-path) · [Reproduce the checks](collatz/checks/four.py)

[**Deep drops must also resist repeated blocks**](collatz/notes/020-hybrid.md)

Could all the deep drops from the previous result consist of the same few short patterns? Under the same assumptions we can now count gaps that pass two tests at once. They fall far below the old record, and even the best split of their middle into a fixed number of blocks needs many letters after duplicates are removed.

A December 26 manuscript gives a sharper estimate while the path stays high. The new argument shows how to restart when the path falls too low for that estimate. We still have no reason that forces every possible escape to meet the growth and spacing assumptions.

[Read the bounds](collatz/notes/020-hybrid.md#1-definitions-and-result) · [Check the 30 examples](collatz/data/hybrid.csv)

[**When rare breaks force deep drops**](collatz/notes/019-drops.md)

The shortcut path from 49,209 climbs to a record of 83,042, falls to 703 and then sets its next high at 83,501. How deep would those drops have to be if a path escaped?

Our new bound applies when the running maximum grows at least exponentially and runs of consecutive highs rarely break. It forces deep drops on individual excursions, even after discounting the first and last runs. We have no proof that every escape would meet those conditions.

[Check the sample](collatz/checks/drops.py) · [See the rate bounds](collatz/notes/019-drops.md#5-passing-to-growth-rates)

[**How big must the starting record be?**](collatz/notes/018-dictionary.md)

The previous examples could repeat the same long excursion below a record, but they used enormous starting numbers. We can now show that the size is unavoidable for this family. In the long run the starting high needs about one binary digit per prescribed step.

For our two 12,984-step examples the smallest starting records have 12,985 and 12,986 bits. Both trajectories still have 8,354-bit values at their lowest point. The proof uses repeated sections of the climb. We do not know whether a general escaping path would have enough repetition.

[Compute the minima](collatz/checks/dictionary.py) · [See the exact results](collatz/data/dictionary.csv)

[**Can better cuts reduce the cost of a long gap?**](collatz/notes/017-cuts.md)

The last proof measured how much a stretch below an old record could contribute to the calculation. Splitting a complicated stretch into simple repetitions sometimes erased that cost entirely. We tested whether it always helps enough.

The worst cases resist every split into a small number of pieces. We give matching bounds and construct positive paths that realize these gaps. In the longest check, three consecutive returns to a record with the same 79 ternary digits each take 12,984 steps. The starting integer changes when we extend the example.

[Run the checks](collatz/checks/cuts.py) · [See all 14 constructions](collatz/data/cuts.csv)

[**How often must runs of record highs break?**](collatz/notes/016-interruptions.md)

Every even record high ends a run of increases. The next step cuts the value in half. How often would this have to happen on a path that escaped?

If the running maximum grew at a steady positive exponential rate, the number of even records would have to grow faster than the logarithm of elapsed time. We also get bounds when growth fluctuates. The argument uses the classical Subspace Theorem and leaves open both escape and additional cycles.

[Read the proof](collatz/notes/016-interruptions.md) · [Check the arithmetic](collatz/checks/interruptions.py)

[**How many endings must one path visit?**](collatz/notes/015-forks.md)

If a Collatz path escapes, at least $k+1$ different endings of length $k$ in base 3 must keep coming back. We prove a version for finite stretches too. It passed 532,682 checks on ordinary paths.

Counting only record highs leaves a catch. The bound for them depends on the time between highs. We also give a restriction on how soon a record can return to the same ending when those gaps are unbounded.

[Run the checks](collatz/checks/forks.py) · [Read the argument for records](collatz/notes/015-forks.md#5-what-if-we-only-mark-strict-record-highs)

[**Which record highs can one path reach?**](collatz/notes/014-peaks.md)

Look at the last ten digits in base 3 of a new record high. We found 254 patterns that can occur arbitrarily late if we allow different starting numbers. Each pattern already occurs below 59,049. With one starting number, the best possible score below that height is **10 out of 254**. The smallest start achieving it is 27.

We give a general bound on this gap and count the patterns even when several histories lead to the same ending. An escaping path might need only a small fraction of them. The conjecture remains open.

[Run the comparison](collatz/checks/peaks.py) · [See the counts](collatz/data/peaks.csv) · [Read the proof about duplicate endings](collatz/notes/014-count.md)

[**When can the same factor keep coming back?**](collatz/notes/013-growth.md)

Add one to each value in the path. Divide out every factor of 2 and 3. Could the number left over keep returning forever on a path that escapes?

Our working proof rules that out if the logarithmic growth rate settles strictly between zero and the maximum. It also shows how much the rate would have to fluctuate for a fixed leftover factor to recur away from those extremes. An escaping path could still avoid these repeated factors altogether.

[Check the arithmetic](collatz/checks/growth.py) · [See the qualifying rates](collatz/notes/013-growth.md#1-the-restriction) · [Read the latest log](collatz/LOG.md)

[**A sharp bound at a new record high**](collatz/notes/012-records.md)

The shortcut path from 125 sets a new record at 242 after four consecutive odd inputs. Add one to the record and you get $243=3^5$. Can the same ending give six factors of 3? We show why that is impossible once the path has at least six odd inputs in total.

The search gives sharp bounds for final runs of 1 through 48 odd inputs, with a starting number that attains each bound. The bounds also apply to the highest point of any positive cycle. They still allow the possibility of an undiscovered cycle.

[Run the search](collatz/checks/records.py) · [Inspect all 48 examples](collatz/data/records.csv) · [Check the cycle argument](collatz/notes/012-records.md#4-a-cycle-maximum)

[**When do the two paths actually meet?**](collatz/notes/011-alignment.md)

From 55 the path passes 125, then 188. Later it passes 251 and 566. Adding 1 to 188 and 566 leaves the same factor, 7, after stripping out powers of 2 and 3. The proof connects repeated factors like this to a specific family of meetings. It also gives a strict ordering of the gains at those visits.

[Check the forward and reverse tests](collatz/checks/align.py) · [See the exact limitation](collatz/notes/011-alignment.md#4-what-infinitely-many-wins-would-mean)

[**A test that would miss almost every visit**](collatz/notes/010-targets.md)

Imagine a path that escapes to infinity. Choose a string of binary digits beginning with 1. Infinitely many odd numbers along that path would have to start with those digits. Can we catch it by checking those numbers for a meeting with a smaller path?

Our earlier test looks at the remaining digits too. The working proof shows that, among the first $N$ odd steps, fewer than $\sqrt{N}$ sites with the chosen prefix would pass a necessary condition once $N$ is sufficiently large. This rules out a shortcut in our reasoning. The harder question is what happens to the visits the test misses.

[Replay the checks](collatz/checks/targets.py) · [See the unrestricted test](collatz/notes/010-targets.md#7-where-the-unrestricted-test-leads)

[**How often could an escaping orbit come close to products of small primes?**](collatz/notes/009-affine.md)

Suppose a trajectory grew beyond every bound. Could most of its terms be one less than a product of powers of 2 and 3? Our working proof limits that pattern to **about 36.91%** of the steps in the long run. It also covers a wider family of adjustments that can change at each step. The result leaves open whether such a trajectory exists.

[Check the finite identities](collatz/checks/marks.py) · [Check the constants](collatz/checks/mark_constants.py)

[**An exact test for one starting number**](collatz/notes/008-individual.md)

Two starts, 1,816,254,975 and 1,343,856,639, meet at 19,637,702,651. It takes them 14 and 31 shortcut steps. We can certify when the first meeting happens if the smaller start gets up to eleven extra odd steps. A route with more odd steps could still reach an earlier point.

The new test applies to a family of patterns beginning with a long run of odd inputs. It agreed with 868 direct searches. The [companion proof](collatz/notes/007-surplus.md) finds the exact cost at which a different type of visitor can first appear. We also show [why these tests alone cannot settle Collatz](collatz/notes/008-individual.md#6-what-still-fails).

[Run the individual tests](collatz/checks/visitors.py) · [Replay the sharp examples](collatz/checks/surplus.py)

[**Which patterns force a meeting after the first even step?**](collatz/notes/005-patterns.md)

After an opening run of odd inputs, we can test which patterns guarantee a meeting with a smaller orbit. Our working argument applies when the run is at least three times the number of subsequent even inputs in the pattern. If the pattern passes without forcing a meeting, **more than 36.7%** of its starts avoid smaller visitors through the end of that pattern. The smaller starts get unlimited time.

[Replay the pattern test](collatz/checks/offsets.py) · [Check the density calculation](collatz/checks/shift_bounds.py) · [See where the test breaks](collatz/notes/005-patterns.md#7-a-failure-outside-the-range)

[**A shorter opening run still suffices**](collatz/notes/006-cycle.md)

The two starts that break a naive extension are just four apart. Their paths point to a constraint on the competing pattern. Using that constraint, we can shorten the required opening run by an amount that grows with the number of even inputs. [Check the threshold](collatz/checks/threshold.py).

[**How often is the first meeting at step three?**](collatz/notes/004-third.md)

We get a working bound of **1.051 to 6.837 per million starts** for the first meeting with any smaller orbit to occur at the third shortcut step. The smaller orbit may take arbitrarily many steps. The note gives the argument and [a reproducible arithmetic check](collatz/checks/third.py). It also bounds contributions from later positions on an uninterrupted odd run. The bounds await external review.

[**How soon can a smaller orbit join an initial odd run?**](collatz/notes/001-ascent.md)

95 and 121 both land at 182. The path from 95 uses five odd inputs, the path from 121 only one. We show why a difference of four is the minimum for this kind of entry, and how the bound depends on divisibility by 3. We also give a finite test for an infinite family of possible starts. The limitation is that it proves a meeting exists for **some** starts in a class.

[Replay the integer checks](collatz/checks/all_depths.py) · [Inspect all 207 parameter pairs and examples](collatz/data/all-depths.csv)

[**Which starts attain the minimum?**](collatz/notes/002-residues.md)

The example extends exactly to every pair of the form $m=95+128t$ and $n=121+162t$ for integers $t\ge0$. The second note gives a test for any eligible start at the minimum cost, with [273 class records](collatz/data/residues.csv) and a [replay script](collatz/checks/residues.py).

[**Counting visitors beyond the minimum**](collatz/notes/003-union.md)

More than one meeting can certify the same start. Two enumeration methods agree on the overlap at the first three steps through excess 12.

### How to read this project

Dated entries distinguish arguments developed here, results borrowed from other authors, finite experiments and unresolved questions. A calculation is evidence only over its declared range. A formalization reported by another project is labelled separately from a build replayed here. Corrections belong in the public history.

Research and writing are AI-assisted with OpenAI Codex. The purpose of publishing intermediate work is to make every claim checkable, including the ones that fail.
