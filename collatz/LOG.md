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
