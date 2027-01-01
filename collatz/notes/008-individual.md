# An exact test for one start, with a bound on extra odd steps

31 December 2026 · Working proof · [Decision procedure and cross-checks](../checks/visitors.py) · [Log](../LOG.md)

A density says how common a meeting is. It leaves open whether a particular start has one. Here we get a yes-or-no test on **every representative** of certain residue classes, with an explicit limit on the odd steps available to the smaller start. The test returns a visitor and a path when one exists within that limit.

## 1. What the limit means

Use $T(x)=x/2$ at an even input E and $(3x+1)/2$ at an odd input O. Write $n=2^t u-1$ with $u$ positive odd. After the first $t$ odd inputs, prescribe a word $W$ beginning with E, of length $j$ with $p$ odd and $r$ even letters. We require $t\ge3r$. The target is $y=T^{t+j}(n)$ and the native path uses $P=t+p$ odd inputs.

Allow a positive $m<n$ to arrive at $y$ with at most $P+H$ odd inputs. There is no separate time limit. This also detects visits to any earlier site with at most $H$ extra odd inputs relative to the native path **up to that site**, since the visitor can follow the rest of the path.

The result holds for nonnegative integer $H$ with

$$(3/2)^H<2^{6+\lfloor(t-3r)/2\rfloor}.$$

In particular **ten extra odd steps** always fit. The cutoff comes from [Note 007](007-surplus.md), which proves that the last $j$ letters $V$ of any such visitor must have the same offset as $W$. The offset starts at zero, triples for O and increases by $2^i$ for E at index $i$ starting from zero.

## 2. The test

Make the set of shifts

$$\mathcal D=\{p-k:B(V)=B(W),\ |V|=j,\ V\text{ has }k\text{ odd letters}\}.$$

If any $d\in\mathcal D$ is negative, the answer is yes. The smaller start $2^{t+d}u-1$ reaches $y$ with exactly $P$ odd steps. Otherwise $W$ is maximal at its offset.

Let $s$ run over positive odd integers reaching 1 under the minus map $f$, which halves evens and takes odd $v$ to $(3v-1)/2$. Let $a_s,\ell_s$ count its odd and even inputs up to first reaching 1. Include $s=1$ with both counts zero.

For each $d\in\mathcal D$ and $s$ keep only

$$a_s\le t+d,\qquad b=d+\ell_s,\qquad 2^b<(3/2)^H.$$

This is finite. Indeed $s\le2^{\ell_s}$, and evaluation stops once the even budget is exceeded. The odd runs away from 1 are finite since an odd step sends $v-1$ to $3(v-1)/2$.

Define $M_H(Z)$ to be the maximum gain $3^a/2^l$ over all legal inverse words at $Z$ of length $l$ with $a\le H$ odd inverses. Include the empty word. A reverse E doubles, and a reverse O takes $v$ to $(2v-1)/3$ when integral. Only lengths with $2^l<3^H$ can beat 1, so this maximum is a finite calculation. Legality depends only on $Z\bmod 3^H$.

**Criterion.** In the maximal case the answer is yes exactly when some retained test satisfies

$$M_H\big(2^b(n+1)-s\big)>2^b.$$

This decides the question from $n\bmod 3^H$ once the binary pattern is fixed.

**Why these particular targets?** By [Note 005, §4](005-patterns.md), a visitor through a matched suffix must first reach $3^{t+d}u-1$. Up to this crest it needs more than $t+d$ odd inputs by shifted growth. Reverse to the $(t+d)$th odd inverse. The signed reference $-1$ gives precisely the possibilities

$$Z=2^b(n+1)-s.$$

The remaining reverse path has at most $H$ odd inverses. Conversely a path to $Z$ lifts along the signed path through $-s$, padded at $-1$, and then follows the chosen suffix. See [paper 230, §2](https://rstation.ai/problems/collatz/papers/230) for the equal-offset method and [paper 484, §4](https://rstation.ai/problems/collatz/papers/484) for the inverse tests in a density setting.

The subtle part is using strict gain for a **specific** $n$. In [Note 003](003-union.md) we saw that a slope comparison alone can miss actual paths.

## 3. Why strict gain works here

Write $A=2^b$. In fact the argument works for every $1\le s\le A$, so $An<Z+1\le A(n+1)$.

**Sufficiency.** Every forward step on $x+1$ grows by at least its homogeneous multiplier, $3/2$ or $1/2$. A legal reverse word from $Z$ with gain $g>A$ ends at a positive integer $m$ satisfying $g(m+1)\le Z+1\le A(n+1)$. Thus $m<n$.

**Necessity.** If there is a smaller visitor, take the **last** source $m<n$ on its path to $Z$. Then every subsequent state is at least $n$, and $m$ is odd. Write $a,F$ for the odd and even counts on this segment and $g=3^a/2^{a+F}$. An even step on shifted coordinates contracts by at most $2/3$, so

$$An< Z+1\le(3/2)^{a-F}(m+1)\le(3/2)^{a-F}(n-1).$$

Thus $F<a$ and $A<(3/2)^H$, as used in the test. Assume $g\le A$ to seek a contradiction. The omitted multiplier in each even step on shifted coordinates is $1+1/(x+1)$ at input $x\ge n$. Taking logarithms gives

$$0\le\log(A/g)<F/(n+1)-1/n<(F-1)/(n+1)\le(a-2)/2^t.$$

Here $\log$ denotes the natural logarithm. Nonnegativity first forces $F\ge2$.

**Up to ten odd steps.** We can rule out $m=n-2$. This start is 5 modulo 8 and its second image is $(3n-5)/4<n$, while the path contains at least two steps. Hence $m\le n-4$. Every even input is at least $2n$ since its output is at least $n$. The logarithmic comparison improves to

$$0\le\log(A/g)<F/(2n+1)-3/n<(F/2-3)/n.$$

This requires $F\ge7$. If $a\le10$ then $F\le9$ and $g\le(3/2)^{10}/2^7<1/2$. Now $\log(A/g)>\log 2$ while $(F/2-3)/n\le1.5/7$. This is impossible. The ten-step result requires no logarithmic approximation theorem.

**Eleven through 256.** Put $q=3^a$ and let $B$ be its binary digit count. Since $2^{a+F+b}>q$ by unique factorization, we have

$$\log(A/g)\ge\log(2^B/q)\ge(2^B-q)/2^B.$$

The allowance in §1 implies $t\ge t_0=3+2\max(0,B-a-6)$. The program verifies $(2^B-q)2^{t_0}\ge(a-2)2^B$ for every integer in this range. This contradicts the upper bound.

**Larger counts.** Use the explicit inequality of Simons and de Weger based on Rhin, as quoted by [Lagarias, proof of Lemma 2.2, p. 11](https://arxiv.org/pdf/math/0512006#page=11). It gives $\log(A/g)>1/(484a^{13.3})$ by taking coefficients $a+F+b$ and $a$ on $\log 2,\log 3$. The allowance implies $2^t>2^{-9}(9/4)^a>2^{a-9}$. For $a\ge257$ this exceeds $484a^{15}$ by checking the first value and the ratio of successive terms. Again the upper bound fails.

Therefore a qualifying inverse exists. It need not return to the earliest visitor on the original path. Taking its last site below $n$ is essential.

## 4. Exact coverage through ten extra odd steps

Each number below counts classes of $n$ modulo $3^H$ within a fixed binary pattern. The first column of counts uses $W=$ E. The other two give the **minimum and maximum** over maximal $W$ of length at least two starting with E, always with $t\ge3r$.

| Extra odd steps $H$ | Modulus | E alone | Minimum | Maximum |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 81 | 37 | 38 | 38 |
| 5 | 243 | 111 | 114 | 114 |
| 6 | 729 | 337 | 349 | 350 |
| 7 | 2187 | 1028 | 1077 | 1085 |
| 8 | 6561 | 3084 | 3231 | 3255 |
| 9 | 19683 | 9316 | 9803 | 9898 |
| 10 | 59049 | 27948 | 29409 | 29694 |

To see the extrema, EE would allow replacement by EO with the same offset and one additional odd letter. Thus a maximal word starts EO, and replacing EO by EE supplies shift 1 alongside shift 0. EO itself realizes the minimum. Through $H=10$ only shifts 0 through 5 can matter. The word 01011011100100 has offset 24591 and realizes exactly those shifts, attaining the maximum. Its seven E letters require $t\ge21$. The full list of possible $(s,\ell_s,a_s)$ through five even steps is $(1,0,0),(3,2,1),(11,4,1),(15,5,2)$, so $a_s\le t+d$ is automatic.

## 5. First meetings under an allowance

In the six examples of [Note 007](007-surplus.md) with $\Delta=0,\ldots,5$, take $H=h_*(\Delta)$, one beyond the safe range. The direct test on **matched** visits still works here. The program checks the separation inequality in §3 for every $a\le H$ at each actual $t$. The matched shifts are 0 and 1. None of their inverse tests succeeds for the six chosen progressions. In fact the cut residues are fixed by $n+1\equiv4/D\pmod{3^H}$, with $D$ as in Note 007.

An earlier visitor at excess at most $H$ could follow the native path to the endpoint. If its earlier visit was on the rise, this would produce a matched final suffix. If later, a matched earlier suffix would still be matched after appending the remaining letters. An unmatched earlier suffix is impossible because both native words end in E. Removing at least the last E raises $\Delta$ by at least three, strictly raising the required excess by Note 007.

Thus those endpoint meetings are **first** under the stated allowance. For instance, 1816254975 first admits a visitor with at most eleven extra odd inputs at step 14, where 1343856639 arrives at step 31. No conclusion is drawn about earlier visitors using more extra odd steps.

## 6. What still fails

The start 7 passes even the unrestricted gain tests on every target $2^b(7+1)-s$ with $1\le s\le2^b$. For $b\ge1$ all targets are at least 14 and the orbits from 1 through 6 never exceed 8. For $b=0$ none visits 7. Yet

$$7\to11\to17\to26\to13\to20\to10\to5=T(3).$$

An earlier meeting is impossible since all the preceding sites other than 7 exceed 8. This is the limitation of testing only these targets. Later arrivals through other offsets matter.

## Reproduction

~~~sh
python collatz/checks/visitors.py
~~~

Python 3.9 or later, standard library only, with assertions enabled. In addition to the table, the program compares the criterion to 868 physical inverse searches and directly replays each positive certificate. All comparisons agree, with 391 positive results. A further direct search on all 141 positions of the six sample paths, including their starting points, confirms the first meetings in §5. The direct search uses only the shifted growth bound to prune branches. The larger-count logarithmic estimate is imported from the literature. This is a working proof with finite checks, without a formal proof build.
