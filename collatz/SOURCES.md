# Collatz reading notes

Originally reviewed 2026-12-31. Selected updates on 2027-01-01. This is a working bibliography. The links label the source of each claim and the level of checking done here.

## Why the target matters

For a start $n$, write $M(n)$ for the smallest positive integer its orbit ever visits. Write $A(X)$ for the count of $1\le n\le X$ with $M(n)=1$.

| Source | What the source says | What remains |
| --- | --- | --- |
| [Tao, *Forum of Mathematics, Pi* (2022)](https://doi.org/10.1017/fmp.2022.8) · [corrected v7, 16 July 2026](https://arxiv.org/abs/1909.03562v7) | For any function tending to infinity, almost all orbits get below it in logarithmic density. The revision corrects the statement of Lemma 7.9. | A constant threshold of 1 is outside that quantifier. |
| [Mazur, natural-density descent](https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/) | The Lean record reports a version with natural density one and a logarithmic time bound. | The threshold still tends to infinity. |
| [Mazur, positive lower density of predecessors](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) | For each fixed positive target coprime to 3, a positive lower proportion of starts visit it. The constant can depend on the target. | A proof of $\limsup_{X\to\infty} A(X)/X=1$ would suffice. The record does not prove this premise. |
| [Banthia, localized fast convergence](https://github.com/anotb/collatz-density) · [pinned Lean source](https://github.com/anotb/collatz-density-local/tree/4054f88bfe7775b873b2da95805eb8a397bfb1f9) | The release reports at least $N/2^{38053}$ odd starts in $(N/3,N)$ reaching 1 within two time bounds for every integer $N\ge4$. | This gives an explicit positive fraction. It leaves a large gap to density one. |
| [Bařina, *Journal of Supercomputing* (2025)](https://doi.org/10.1007/s11227-025-07337-0) | A published computational verification for all positive starts below $2^{71}$. | A finite benchmark. No assertion that this is the current record. |
| [Göransson, project report, 8 December 2026](https://collatz.talonsystems.no/) | Reports a complete pass from $2^{71}$ to $2^{73}$, relying on the earlier verification below that range. | The report describes the independent second pass as underway. This is a reported computation. We have not reproduced it or used it as a proof input. |

The formal projects above were read as external reports. Their full Lean dependency chains and the large computational verification have not been independently rerun here.

### Checking the reduction to density one

Assume the predecessor result in the table. If a positive orbit misses 1, choose an odd term on it by stripping powers of 2. Its next ordinary value $a=3n+1$ is coprime to 3 and still misses 1. Every start that reaches $a$ misses 1, since an orbit which already visited 1 stays in the cycle $1,4,2$ and cannot reach $a$. The lower density of exceptions is therefore strictly positive. Taking the contrapositive gives the stated reduction. This argument requires no uniform lower bound over all targets.

## Competing paths and limits of local methods

The links below are public research manuscripts. Their status differs from a peer-reviewed paper or a proof checked locally.

* [*Source floors and the least competing peak before the first Collatz descent*, Lemma 2](https://rstation.ai/problems/collatz/papers/177/v1) gives an odd-step bound and a peak bound for a smaller start joining an initial run of odd steps when the larger start is divisible by 3.
* [*The least peak of a Collatz meeting with a smaller start*, Lemma 10](https://rstation.ai/problems/collatz/papers/213) explains the comparison with a second backward path. This is the key method used in our first experiment.
* [*The first meeting with a smaller Collatz orbit*, §7](https://rstation.ai/problems/collatz/papers/178/v1) studies the conditional density of starts protected from smaller visitors during an initial odd run.
* [*Which smaller sources can visit a long Collatz rise?*, §§3–4](https://rstation.ai/problems/collatz/papers/230) uses comparison paths on positive and negative integers to optimize an odd-step allowance and count the qualifying residue classes. Its principal meeting site extends beyond the ascent. Our first note adapts this method to even entries during the ascent itself.
* [*Sharp time and height bounds for tripling comparisons*, §3](https://rstation.ai/problems/collatz/papers/228/v1) uses signed affine words and compares orbits with those of 0 and 1.
* [Long, *Sharp reciprocal antichain bounds*](https://hexagonmath.org/pdf/2612.09277v1) and [*An obstruction to splitting-cost bounds*](https://hexagonmath.org/pdf/2612.09278v1) distinguish finite records from true minima of infinite tails. The second preprint constructs long finite paths defeating a proposed uniform estimate. It does not construct a divergent positive orbit.
* [Plasma AI, research map updated 26 December](https://github.com/plasma-ai/collatz/blob/main/wiki/research/frontiers.md) indexes open routes and the verification status of individual claims. Use the precise source statements before importing any of them.

## Unlimited visitor time

* [Paper 178, Proposition 1 and Theorem 4](https://rstation.ai/problems/collatz/papers/178/v1) supplies the reference interval for first meetings at time three, the inverse-word bound and the negative reference paths used in Note 004.
* [Paper 229, §5](https://rstation.ai/problems/collatz/papers/229) bounds the number of sites reachable late from a bounded interval. This justifies taking the limit over visitor clocks.
* [Paper 337, §§2–3](https://rstation.ai/problems/collatz/papers/337) gives the simple-path reciprocal sum and weighted summability technique for another pattern. We apply it to an uninterrupted odd ascent.

These are research manuscripts. Note 004 spells out the parts of their arguments used in our calculation.

## After the opening odd run

* [Paper 180, §2](https://rstation.ai/problems/collatz/papers/180) studies the eight-letter pattern 01000001 and its replacement, with extra residue restrictions in its delayed-first-meeting theorem.
* [Paper 230, §§2–4](https://rstation.ai/problems/collatz/papers/230) gives the equal-offset classification with a bound on odd departures and the exact two-crest example.
* [Paper 339](https://rstation.ai/problems/collatz/papers/339) handles unrestricted incoming times after prescribed repetitions of the negative cycle through $-17$, including a growing free continuation.
* [Avitia, *Cheaper Collatz visitors after an odd rise at the four-thirds horizon*, §§3–4](https://rstation.ai/problems/collatz/papers/484) · [v1 text](https://rstation.ai/api/v1/papers/collatz_484/versions/1/download) defines the maximal-offset condition and simultaneous inverse tests. [Our check](checks/shift_bounds.py) verifies the gain and squared-weight inequalities for a finite replay. It does not verify the manuscript's asymptotic theorems.

All four are public research manuscripts. Note 005 combines these methods with a bound on other offsets that is uniform over the prescribed word.

## Individual starts and near equality of gains

* [Lagarias, *Ternary expansions of powers of 2*, proof of Lemma 2.2, p. 11](https://arxiv.org/pdf/math/0512006#page=11) quotes the explicit logarithm bound of Simons and de Weger derived from Rhin. Note 008 invokes this for odd counts above 256. Its ten-step criterion has a separate elementary argument.
* [Paper 382, *Where even steps must occur on competing Collatz paths*](https://rstation.ai/problems/collatz/papers/382) gives a stronger asymptotic count for a related comparison with signed input $-10$. [Paper 385](https://rstation.ai/problems/collatz/papers/385) studies a relation with sparse subtractions. These manuscripts were read for context. Their asymptotic claims are not used in Notes 007–008.

The sharpness examples in Note 007 and the direct searches in Note 008 are supplied with local replay code. No external proof certification is claimed.

## Patterns on a single trajectory

* [Matveev, *An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers II*, §2](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf) supplies the published theorem used in Note 009. We checked the normalized parameter in (1.3) and the constant in Corollary 2.3. [Ziegler, Lemma 2](https://doi.org/10.1007/s40590-022-00450-7) gives another statement of the normalization.
* [Paper 455](https://rstation.ai/problems/collatz/papers/455) tracks the part of $x+1$ left over after removing 2 and 3. [Paper 460](https://rstation.ai/problems/collatz/papers/460) studies concentration in selected runs and demonstrates limitations of such tests via a modified map.
* Plasma's [L13743](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_proof.md) already uses normalized Matveev estimates on rational ratios. [L13772](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index.md) gets the same numerical share for long odd runs. [L13851](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index.md) compares divisibility with height changes on lists of odd-return dates.
* [L14070](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index.md) treats affine expressions under a hypothesis on large increases. [L15315](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index.md) treats polynomial expressions and the coverage of neighborhoods of selected dates.

These repository notes and forum manuscripts are related work. Note 009 uses the published logarithm inequality directly. We have not verified the entire Plasma dependency chain or established novelty.

## Visits to a fixed binary prefix

* [Paper 64, Proposition 14](https://rstation.ai/problems/collatz/papers/64) gives a leading-digit density argument on the full orbit. [Ilakkuvaselvi Manoharan, 27 December 2026](https://www.alphaxiv.org/abs/2612.collatz-irrational-rotations-arithmetic-closure) studies the rotation on the odd sites in an alphaXiv manuscript. We give the short rotation argument directly.
* The signed first-arrival labels are from [paper 178, §7](https://rstation.ai/problems/collatz/papers/178). [Paper 339, Appendix](https://rstation.ai/problems/collatz/papers/339) bounds the logarithmic correction on a simple minus path. The [Plasma sparse-values chapter](https://github.com/plasma-ai/collatz/blob/main/paper/parts/p05_non_reaching_orbits/sparse_values.tex) treats counts of visits to intervals. Note 010 uses elementary estimates and an explicit 18-residue table for its inverse count.
* [Bondareva, Luchin and Salikhov, Theorem 1](https://doi.org/10.22405/2226-8383-2018-19-1-15-25), Chebyshevskii Sbornik 19(1), 2018, pp. 15–25. We use the stated linear-form estimate with extra room in the exponent. Its single-logarithm corollary alone would not suffice here.
* [OpenAI's Lean solution](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L42-L64) and the [period-field logarithm lemma](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodBasic.lean#L142-L195) supply the sharper approximation input. [Andrew Sutherland's verification report](https://math.mit.edu/~drew/leopoldt/) records independent checks of the general challenge at that revision. The application to $\ln3/\ln2$ and the counting argument in Note 010 are our deductions. We checked the relevant source statements without a local rebuild.

## Meetings and maxima on one orbit

* [Paper 230, §7](https://rstation.ai/problems/collatz/papers/230) uses the shifted normalized trajectory to rule out infinite matched classes at synchronized clocks. [Plasma L15665](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/_index.md) uses the reflected first hit with padding. Note 011 relates the normalized ratio at an even endpoint to the test at the earlier odd site.
* [Plasma L14331](https://github.com/plasma-ai/collatz/blob/main/wiki/theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof.md) transports the terminal portion of a path near a rational ternary limit to a signed orbit. [Paper 196](https://rstation.ai/problems/collatz/papers/196) studies sharp multiplicative correction estimates. Note 012 uses the logarithmic inequality cited for Note 008 and an elementary termination bound.
* Two comparisons in Note 012, §5 depend on [paper 28, Theorem A](https://rstation.ai/problems/collatz/papers/28) and [Skryl's Theorem 1 on inverse costs](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), respectively. We checked the statements and give the reductions. We have not independently certified those manuscripts. The record table uses neither.

## Ternary patterns at strict records

* [Plasma, Sparse values](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p05_non_reaching_orbits/sparse_values.tex) gives the elementary visit estimate used in Note 014. We include its argument and add an elementary confinement estimate for a segment entirely under a height cap. The manuscript's stronger power bound is a separate, conditional comparison.
* [Plasma L14389](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof.md) and [L14390](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof.md) develop bounds on common endpoints of biased parity histories. The companion to Note 014 specializes their pairing and displacement arguments, with weaker decay sufficient to sum after conditioning. It does not require the full moment or late-merger theorems.
* Related research manuscripts include [paper 184](https://rstation.ai/problems/collatz/papers/184) on inverse cost, [paper 467](https://rstation.ai/problems/collatz/papers/467/v2) on parity multiplicity and [paper 473](https://rstation.ai/problems/collatz/papers/473) on forward restrictions. Note 014 tests all reverse prefixes at a strict record. These comparisons supply context, with no assertion of priority or independent formal verification.

## Recurrent ternary endings

* [Plasma L15202](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index.md) compares agreement of future parity factors to the size of the starting values. In Note 015 we use simultaneous congruences modulo a power of 2 and a power of 3.
* [Paper 173](https://rstation.ai/problems/collatz/papers/173) studies the number of parity factors on signed rational trajectories, [paper 235](https://rstation.ai/problems/collatz/papers/235) studies return loops in factor graphs, and [paper 150](https://rstation.ai/problems/collatz/papers/150) includes a ternary occupation result. These manuscripts are context for the distinction between word complexity and the number of recurrent residues. The proofs in Note 015 are independent of their theorems.

## Interruptions between records

* [Corvaja and Zannier, p. 741](https://www.numdam.org/article/JTNB_2005__17_3_737_0.pdf#page=5), Journal de théorie des nombres de Bordeaux 17 (2005), state the finite-place Subspace Theorem for rational forms and integer points used in Note 016. We checked the statement in the original PDF.
* [Paper 173](https://rstation.ai/problems/collatz/papers/173) uses independent coordinates and a 2-adic remainder in a factor-complexity argument. Note 016 uses a rational basis of a bounded list, treating long interruptions via individual affine offsets.
* [Plasma L16198](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_index.md), [L13809](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index.md) and [L15467](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index.md) treat periodic pieces, bounded interruptions and separated even steps respectively. We checked their statements as research context. None is needed as a theorem in Note 016.

## Cutting individual excursions

* [Allouche and Shallit, The ubiquitous Prouhet–Thue–Morse sequence](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf) surveys the sequence and its repetition properties. Note 017 uses the binary digit-sum definition and proves the absence of cubes directly. The gap construction, estimates and positive lifts are given in the note.

## Repeated blocks and source size

* [Paper 402, §2](https://rstation.ai/problems/collatz/papers/402) develops the dimension argument for shifts in a moving interval of weights. Its entrance and signed comparison problems differ from our positive-trajectory application. Note 018 derives the required estimates and pivot selection using the classical Subspace Theorem cited above.
* [Paper 104](https://rstation.ai/problems/collatz/papers/104) treats aligned blocks of odd-return exponents. [Paper 147](https://rstation.ai/problems/collatz/papers/147) treats unusually close returns and profiles of periodic fragments. They give context for the difference between low description complexity and low source height.


## Simultaneous meetings and eventual outcomes

* [Paper 374, §§2–3 and 7](https://rstation.ai/problems/collatz/papers/374) gives the two-arm estimate and a method for counting surviving classes. [Note 039](notes/039-meetings.md) uses Lemma 3 as an input. [Paper 248](https://rstation.ai/problems/collatz/papers/248) treats a family with different initial clock offsets in the Mersenne setting.
* [Lagarias, proof of (2.4)](https://arxiv.org/pdf/math/0512006#page=11) records the bound for a linear form in the logarithms of two and three that we use to control a rotation grid.
* [Paper 355](https://rstation.ai/problems/collatz/papers/355) distinguishes permanent disagreements from finite deadline failures. Its example of visiting 5 is useful for testing arguments that claim eventual equality of outcomes from frequent early meetings.
