# How often can one word occur after a record?

1 January 2027 · Finite upper bound, conditional rate comparisons and limit · [Checks](../checks/window.js) · [Log](../LOG.md)

[Note 102](102-fan.md) showed that counting first visits at one record site can cost at least a factor proportional to the length of the observation. We prove that a **quadratic** factor suffices, even allowing repeated visits. A conditional refinement reduces the exponent to $1.905947$.

We then count parity words on one path at a time. This gives the same limiting peak as [Note 101](101-ranked.md) using a different experiment. The new experiment admits a quantitative comparison with the smallest start still above the coefficient threshold. Proving decay remains open.

## 1. The experiment

Use $T(2b)=b,\ T(2b+1)=3b+2$. Write $J_i(x)$ for the number of odd departures before date $i$ and put
$$
 A_i(x)=2^i3^{-J_i(x)},\quad
 \sigma(x)=\min\{i\ge1:A_i(x)>1\}.
$$
Use infinity when the set is empty. This is the first drop of the **coefficient** $1/A_i$ below one. We make no assumption about the first time the actual site drops below the start. The record dates for $A_i$ are the same as for $R_i=A_i/x$ in Note 101.

Fix an integer $k\ge2$, $X=2^{k+1}$ and $S=17(k+1)$. Use all integers $1\le x\le X$. Count a pair $(x,s)$ if

* $0\le s\le S$ and $A_s(x)>A_i(x)$ for every $0\le i<s$,
* $A_{s+j}(x)<A_s(x)$ for every $1\le j\le k$.

Date zero is allowed. The second condition is $\sigma(z)>k$ at $z=T^s x$. Group counted pairs by the next $k$ departure parities, beginning at $s$. As in Note 101, this is exactly grouping by $z$ modulo $2^k$, decoded to $1,\ldots,2^k$. Normalize each group size by $X$, writing $f_k(v)$ for the frequency at code $v$ and extending by zero for larger codes. The frequencies need not sum to one. A start may contribute more than once. Define
$$
           B_k=\max_{v\ge1} f_k(v),\qquad
           a_k=\min\{z\ge1:3\nmid z,\ \sigma(z)>k\}.
$$
Here a **unit** means prime to 3. The all-odd word has two representatives in $[1,X]$ differing by $2^k$, so at least one is a unit and $a_k\le X$.

**Results.** For $k\ge7$ the elementary bound is
$$
                      B_k\le12(S+1)^2/a_k.                              \tag{1}
$$
With the manuscript inputs in §3, for $g=0.094053$ and absolute positive constants,
$$
        \frac c{a_k}\le B_k\le C\min\left\{
                  \frac{(k+1)^{2-g}}{a_k},\ a_k^{-g}\right\}.            \tag{2}
$$
Consequently, under those inputs,

* $B_k\to0$ along any unbounded subsequence implies absence of escape, and absence of escape gives convergence to zero on the full sequence.
* A bound $B_k=O(k^{-b})$ for **some** $b>0$ is equivalent to a polynomial upper bound on $\sigma(z)$ for all units.
* Exponential decay of $B_k$ is equivalent to $\sigma(z)=O(\log(2z))$ on all units. More precisely $-\log_2 B_k=\log_2 a_k+O(\log(k+1))$.

These are comparisons of rates. No rate of decay to zero has been established. Periodic paths have finite coefficient drop because the multiplier over a lap is strictly below one. Thus even the first test cannot by itself exclude additional cycles.

## 2. Counting all records at a site

For arbitrary real $X\ge1$, integer $S\ge0$ and integer $z\ge1$, let $C(X,S,z)$ count $(x,s)$ with $1\le x\le X$, a record at $s\le S$ and $T^s x=z$. There is **no condition on the future**. We claim
$$
                        C(X,S,z)\le 3(S+1)^2X/z .                      \tag{3}
$$
Indeed, with $A=A_s(x)$, the affine identity gives
$$
           A z=x+\frac13\sum_{i<s,\ T^i x\ {\rm odd}} A_i(x),
       \qquad A(z-s/3)\le x\le Az.                                    \tag{4}
$$
The inequality uses the record. Also $A\ge1$, so $z\le X+S/3$.

For $z<2(S+1)$ use $C\le X(S+1)$. Otherwise $A\le2X/z$. At fixed $s,p=J_s$ the interval in (4) contains at most $1+sA/3\le A(1+s/3)$ integers. As $p$ varies the allowed values of $A=2^s/3^p$ sum to at most $3X/z$ by geometric spacing. Summing over $s$ proves (3).

Return to §1. For $k\ge7$, $X+S/3<3\cdot2^k$, so each code has at most three possible actual sites. A unit site that contributes is at least $a_k$. A nonunit $z$ can be reached only by $s$ consecutive halvings, giving at most one start per $s$ since an odd departure produces a unit and units stay units. Thus (3) and $a_k\le X$ give (1).

## 3. Inputs for the improvements

The rest is conditional on the indicated results in the Plasma research repository. We did not independently verify the full proof chains. No joint law for neighbors is required.

* We use the [strict first-visit lower bound, part (b)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L634-L670) for any unit $y\le X$. At least $cX/y$ starts through $X$ first visit $y$ at a date $s$ with $T^i x>2^{(s-i)/16}y$ for $i<s$. Thus $s\le16\log_2(X/y)$, and the positive correction product $A_iT^ix/x$ is nondecreasing, making $s$ a record. Apply this to $a_k$ to get the lower bound in (2). Finite survival alone need not make $a_k$ a tilted head.
* We use the [record cell estimate in L16028 §1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof.md#L25-L159) and its [interval estimate in §4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof.md#L248-L280). The numerical exponent depends on the cited projection result L15440 and the finite-place rational Subspace Theorem. The constants are ineffective.
* Only for the distributional identification in §6 we use the [one-start landing law, parts (b), (d), (e)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L391).

Here is the precise form needed from L16028. For fixed $a>0$, integer $K\ge1$ with $aK<1/2$ and $g$ as above, put
$$
       D_i(x)=\log_2 A_i(x)-ai,\qquad C_a=1/(3(2^a-1)).
$$
We use the following two properties of the chosen parameters.

1. For every $w\ge2C_a$ the number of pairs $(x,i)$ with $x\le X$, a strict $D$ record at $i$ (allowing zero) and $T^i x=w$ is $O(X/w)$.
2. In any interval of $2^b$ consecutive integers, $b\ge1$, at most $O(2^{(1-g)b})$ starts have $D_j\le0$ for all $j\le Kb$.

For the first assertion, at such a record $w-x/A_i\le C_a$ by (4) with $A_l/A_i\le2^{-a(i-l)}$. Thus $A_i\le2X/w$. The cited cell estimate bounds each date and count by $A_i$ times a weight whose sum on every unit strip of $\log_2 A_i$ is bounded. Summing the strips geometrically gives the assertion with multiplicities. The second is the prefix estimate in §4 of the source, increasing the constant for small $b$.

## 4. Saving a power of the observation length

For the unrestricted record count in (3), we now obtain
$$
                      C(X,S,z)\ll (S+1)^{2-g}X/z.                     \tag{5}
$$
For $z<\max(2(S+1),4C_a)$ the trivial bound $X(S+1)$ suffices with an enlarged absolute constant. For the rest, given a record at $s$, cut at the earliest maximum $i$ of $D$ through $s$. Set
$$
           w=T^i x,\quad h=s-i,\quad p=J_h(w),\quad A=2^h/3^p.
$$
Then $i$ is a strict $D$ record, $D_j(w)\le0$ through $h$, and $1\le A\le2^{ah}$. The suffix still ends at an ordinary record, so (4) gives
$$
                     Az/2\le A(z-h/3)\le w\le Az.                       \tag{6}
$$
At fixed $h,p$ put $b=\lceil\log_2(2(S+1)A)\rceil$. The integer candidates in (6) fit in an interval of $2^b$ integers.

If $h\ge Kb$, the second input of §3 bounds the candidates by $O(((S+1)A)^{1-g})$. By the first input each admits $O(X/(Az))$ incoming pairs $(x,i)$. Once $h$ is given, $s=i+h$ is fixed. The resulting contribution is
$$
                         \ll (X/z)(S+1)^{1-g} A^{-g}.
$$
At fixed $h$ the sum of $A^{-g}$ over $p$ with $A\ge1$ is at most $(1-3^{-g})^{-1}$. Summing over $h$ gives the desired bound.

If $h<Kb$, then $h<K(\log_2(2(S+1))+1+ah)$, so $h=O(\log(2S+2))$. For each $p$ we may use the entire interval in (6), of at most $(1+h/3)A$ integers. Multiplying by the incoming bound and summing over $p=0,\ldots,h$ and these $h$ costs $O((X/z)\log^3(2S+2))$, absorbed in (5). This proves the first upper bound of (2) by the argument following (4).

## 5. A uniform tail for long stretches

In the experiment of §1 we claim that the total number of accepted pairs with **actual** site $z\ge Y$, divided by $X$, satisfies
$$
                   \ll Y^{-g}+2^{-\eta k}\quad(Y\ge1)                  \tag{7}
$$
for some absolute $\eta>0$. This time it is important to count occurrences, including a possible return to the same site.

First we show every site through the record is at least $c_1 z$ for a fixed $c_1>0$. Write $P_j=A_jT^jx/x$. For a successful start, $s$ precedes arrival at 1. By [Note 099](099-branches.md), the score at that arrival beats every preceding score, and subsequent records are two steps apart. No record from arrival onward passes a window of length $k\ge2$. Thus $P_s<15/8$ on success.

On a failure all sites are at least $2^{20}$. A repeated site through date $s$ puts $z$ on a cycle. Its period must exceed $k$, since one lap increases the score. In particular any block of at most $k+1$ consecutive departures through date $s-1$ has distinct sites. With $s\le17(k+1)$, [Note 099 §3](099-branches.md) gives $P_s\le\exp(17\cdot0.401)$ by partitioning into at most 17 blocks. The same bound works without repeats. In both cases
$$
             T^j x=xP_j/A_j\ge x/A_s=z/P_s\qquad(j\le s).              \tag{8}
$$

Take the earliest $D$ maximum through $s+k$. It is at $i\le s$ because every subsequent score up to $s+k$ is smaller than at $s$. Then $w=T^i x\ge c_1Y$, $w\le X+C_a$ and $D_j(w)\le0$ for $j\le k$. A start has at most 18 accepted dates since consecutive dates are spaced by at least $k+1$. Hence when charging the same incoming pair $(x,i)$ we lose at most this constant, regardless of the number of possible suffix lengths.

For $Y$ bounded in terms of $C_a,c_1$ use this same trivial bound. Otherwise group $w$ into $[2^b,2^{b+1})$. Up to $b_0=\lfloor k/K\rfloor$ the prefix bound and the incoming bound of §3 give a normalized charge $O(2^{-gb})$ per octave, summing to $O(Y^{-g})$. For $b>b_0$ split the octave into blocks of length $2^{b_0}$ and apply the prefix bound in each. The charge is $O(2^{-g b_0})$ per octave. There are $O(k+1)$ octaves in all, since $w\le X+C_a$. This proves (7), for example with $\eta=g/(2K)$ after adjusting the constant for small $k$.

Use (7) at $Y=a_k$ on unit sites. For a single code the nonunit terms cost $O((S+1)/X)$ as in §2. If $a_k\le2^{\eta k/g}$ the exponential remainder is absorbed into $a_k^{-g}$. Otherwise the first upper bound in (2) is already $O(a_k^{-g})$ by exponential growth of $a_k^{1-g}$ on those indices. This finishes (2).

**Rate implications.** The numbers $a_k$ are nondecreasing. They tend to infinity exactly when every unit has finite coefficient drop. An infinite survivor must escape, since a periodic tail eventually makes $A_i$ arbitrarily large. Conversely, take a unit site on any escaping orbit, for example the result of an odd departure. Its score tends to zero by the distinct-site product bound. The site at its global record is a unit with infinite survival. This proves the first criterion using (2).

For the others, $a_k\gg k^b$ is equivalent to $\sigma(z)\ll z^{1/b}$ on units for any fixed $b>0$, by testing $k=\sigma(z)-1$ on the one hand and $z=a_k$ on the other. A lower bound tending to infinity first excludes infinite times. Likewise an exponential lower bound on $a_k$ is equivalent to a logarithmic upper bound on $\sigma$. Equation (2) transfers the power statement with a possible loss in exponent. Its lower bound and (1) give the claimed additive logarithmic error.

## 6. Connection to the neighboring experiment

Let $e$ denote the natural density of escape. For an escaping start the global score maximum is unique. Let $w_z$ be the natural density of escaping starts whose record there occurs at site $z$. The indicator for fixed $z$ is invariant above $z$, as proved in [Note 101 §5](101-ranked.md), so these densities exist by the one-start landing law. We claim
$$
             \sum_{v\ge1}|f_k(v)-w_v|\to0,\qquad
             \sum_{v\ge1}w_v=e,\qquad
             M=\lim B_k=\sup_{v\ge1}w_v,\qquad M\le e\ll M^g.           \tag{9}
$$
This improves the exponent $1/42$ of Note 101 under the extra projection estimate. The identification with the neighboring experiment itself still uses that note's pair law.

First count actual sites without reducing modulo $2^k$. At fixed $z$ with finite $\sigma(z)$, eventually no occurrence can count, and $w_z=0$. With infinite $\sigma(z)$, any record at $z$ is permanent. Its start escapes, and there is just one such date. The only possible loss is a global record later than $S$.

To control this loss use the earliest minimum of $2^{j/16}T^j x$. Its date $u$ is at most $16(k+1)$ since $x\le2^{k+1}$. Its site is tight by the landing law. Given a bound $L$ on that site, the additional delay to the global record on an escape, if it comes after $u$, is bounded by the largest record date among the finitely many escaping starts through $L$ (zero if none). This is eventually below $k+1$. Taking $L$ large shows the missed fraction tends to zero. It also shows that the global record sites on escapes are tight, since (8) on an escape holds at its global record by the distinct-site bound, and every earlier or later site is at least a fixed multiple of the record site. For later sites this follows directly from the global score inequality and $P_j\ge1$. Thus the $w_z$ sum to $e$.

We have pointwise convergence on actual sites and (7) controls their tails. This proves convergence in the sum of absolute differences. Decoding moves only terms with actual site above $2^k$, whose total tends to zero by (7). This proves the first three conclusions in (9). Passing (7) to the limit gives $\sum_{z\ge Y} w_z\ll Y^{-g}$. Every positive atom satisfies $w_z\ge c/z$ by the strict-arrival lower bound, as in [Note 101 §6](101-ranked.md). Thus all such sites are at least $c/M$ when $M>0$. This gives the last inequality, with $M=0$ immediate by countable summation.

## 7. Finite checks

Run **node collatz/checks/window.js**. The program compares scores by exact powers. Up to $k=10$ it independently reconstructs each group by testing the future from every candidate record. The larger scans use one pass through the trajectory. The census counts pairs. The final column counts starts contributing more than once.

| $k$ | $X$ | $a_k$ | Accepted pairs | Largest group | Smallest code at peak | Multiple records |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 32 | 7 | 17 | 8 | 7 | 2 |
| 6 | 128 | 7 | 61 | 22 | 7 | 2 |
| 8 | 512 | 31 | 207 | 39 | 47 | 12 |
| 10 | 2,048 | 31 | 1,128 | 185 | 47 | 171 |
| 12 | 8,192 | 31 | 5,539 | 764 | 47 | 1,105 |
| 14 | 32,768 | 31 | 24,395 | 3,058 | 31 | 5,362 |
| 16 | 131,072 | 31 | 88,716 | 12,190 | 31 | 17,255 |
| 18 | 524,288 | 31 | 379,411 | 49,172 | 47 | 78,886 |

For $k=18$ the largest group accounts for about $9.38\%$ of $X$. Both 31 and 47 reach 1 in the small census, so the observed leaders cannot persist at all lengths. The tests give no decay estimate at unbounded lengths.

**Open step.** Can the upper bound in (5) be reduced closer to the linear dependence forced by Note 102? More importantly, can the peak be made to vanish without first assuming a bound on coefficient stopping times? Replacing a selected word by an independent fair string would assume exactly the uniformity we lack.
