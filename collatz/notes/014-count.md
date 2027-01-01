# Counting distinct ternary patterns at record highs

31 December 2026 · Companion proof to [Note 014](014-peaks.md) · [Finite counts](../data/peaks.csv)

Let $N_k$ be the number of residue classes modulo $3^k$ that occur at arbitrarily late strict records when the starting integer may change. Write $\lambda=\log_2 3$, $\alpha=1/\lambda$, $h=H_2(\alpha)$. We show

$$N_k\asymp 3^{hk}/k^{3/2}.$$

The two-sided comparison allows absolute constant factors. It gives no limiting constant. The issue is that counting admissible histories counts some endpoints repeatedly.

**Sources and scope.** The argument adapts the sampling and short-block method of [Plasma L14390, §§1–5](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof.md) and the pair estimate in [L14389](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof.md). We give an elementary version with a weaker decay rate, sufficient here. Compare [paper 467](https://rstation.ai/problems/collatz/papers/467/v2) on multiplicities and [paper 473](https://rstation.ai/problems/collatz/papers/473) on forward constraints. The constraint here is on every **reversed** prefix, while the counting of possible mergers must run forwards. All estimates used below are derived here. No priority claim is intended.

## 1. A ballot estimate with one end fixed

Put $n=\lfloor\lambda k\rfloor$. In chronological order let the letters be independent with probability $\alpha$ of O. Under the event $A$ that there are exactly $k$ O's and that all nonempty backwards prefixes satisfy $\lambda p-d>0$, the words are uniform. By the padding bijection in [Note 014, §2](014-peaks.md), these words are in bijection with the histories to count before removing duplicates.

Use a centered walk with increments $\lambda-1$ at O and $-1$ at E. The probability of staying strictly positive from 0 for $m$ steps and ending at a specified height $y\ge0$ is

$$\ll(1+y)m^{-3/2}.\tag{1}$$

First, from $x\ge0$ the probability of staying positive for $l$ steps is $O((1+x)/\sqrt l)$, also for the negated increments. For $x<U=\sqrt l$, stop at the first positive time outside $(0,U)$ or at time $l$, whichever comes first. The stopped position is in $[-1,U+1]$. The martingale given by position plus one bounds the chance of an upper exit by $(1+x)/(U+1)$. The quadratic $(z+1)(U+1-z)$ has mean decrement equal to the step variance before stopping and is nonnegative at the stopped position. Thus the expected stopped time is $O((x+1)(U+1))$. This bounds the chance of surviving to $l$ without exit by $O((x+1)/\sqrt l)$. Larger $x$ are trivial.

Split the $m$ steps into thirds, allowing rounding. The first third must survive from 0 and the last third, run backwards with negated increments, must survive from $y$. For fixed outer thirds the middle must hit one specified endpoint, costing $O(m^{-1/2})$ by Stirling's formula for the maximum binomial probability. Independence gives (1).

The endpoint of the full reversed walk on $A$ is $\lambda k-n\in(0,1)$. Thus $\Pr(A)\ll n^{-3/2}$. Conversely, condition on the total count $k$, which costs $\asymp n^{-1/2}$ by Stirling since $k-\alpha n=O(1)$. At least one cyclic shift of any such walk stays positive, by starting just after its minimum. Partial sums at distinct dates cannot be equal because $\lambda$ is irrational. Cyclic invariance yields

$$\Pr(A)\asymp n^{-3/2}.$$

Every word in $A$ has unconditioned probability $\asymp 2^{-hn}\asymp3^{-hk}$, giving the claimed order for the number of words.

We need one more consequence. For any nonnegative function $f$ of the first $t$ **chronological** letters,

$$\mathbb E[f\mid A]\le C(1+t)^{3/2}\mathbb E f.\tag{2}$$

For $t\le n/2$, fixing those letters leaves an independent backwards segment of length $n-t$ that must stay positive and reach a prescribed height at most $1+t$. Use (1) and divide by $\Pr(A)$. For $t>n/2$ just divide by $\Pr(A)$. Both bounds imply (2).

## 2. Multiplicity and a random pair

Use the affine formula $2^t T^t(x)=3^p x+B_w$ for a chronological word $w$ with $p$ odd inputs. Group all length-$t$ words by $(p,B_w\bmod3^p)$. Write $K_t$ for the size of the class of the first $t$ letters, with $K_0=1$. There is no ballot constraint in $K_t$.

Appending or cancelling a common suffix preserves class equivalence, by $B_{wu}=3^{p(u)}B_w+2^{|w|}B_u$ with $p(u)$ the count in $u$. In particular $K_t$ is nondecreasing on each path.

We prove for independent letters

$$\mathbb E\ln(K_{2m}/K_m)\ll \exp(-c m^{1/5}).\tag{3}$$

Draw $W$ of length $2m$ under the product law and $V$ uniformly from its class, allowing equality. Each word separately has the product law since probability is constant within a class. Choose a common sufficiently large positive terminal for each class. Its residue is fixed by $2^{2m}y\equiv B_W\bmod3^{p(W)}$. Then both words arise from positive integers, by the parity bijection and the affine formula.

Write $D_i$ for the count in $V$ minus the count in $W$ before step $i$, and $b_i$ for the second state minus the first there. Let $E$ be the event that the final $m$ letters of the two words differ somewhere. Given $W$, the class members with identical last $m$ letters are exactly the $K_m$ extensions of its prefix class with that suffix. Hence

$$\Pr(E\mid W)=1-K_m/K_{2m}.$$

For $1\le x\le 2^{2m}$ we have $\ln x\le(1+2m\ln2)(1-1/x)$ since $\ln x\le x-1$. Thus an exponentially small bound on $\Pr(E)$ of the form (3) suffices after decreasing $c$.

Set $R=\lceil m^{3/5}\rceil$. Except with probability $O(\exp(-c m^{1/5}))$, every contiguous block in either word satisfies $\lambda p-d\ge-R/3$. Indeed a centered sum of length at most $2m$ has lower tail $O(\exp(-c R^2/m))$ there by the bounded independent increments inequality, and there are $O(m^2)$ blocks. For example, the log moment generating function of one centered increment has second derivative at most $\lambda^2/4$ under every exponential tilt, giving this estimate by optimization.

At any cut $i$ with $D_i=0$, the two remaining suffixes $u,v$ have equal counts $p$ and a common endpoint, so $b_i=(B_u-B_v)/3^p$. Each term of $B_u/3^p$ is $2^{a_j}/3^j$, at most $2^{R/3}$ by the bound on the prefix of length $a_j$ before that O. The same holds on the other side. Therefore for all large $m$,

$$|b_i|\le 4m2^{R/3}\le 2^R\qquad(D_i=0).\tag{4}$$

On $E$ the states cannot agree at any cut through $m$, because the future would then coincide. In particular a run of identical letters from a cut with $D_i=0$ through time at most $m$ has length at most $R$, since agreement for $g$ letters requires $2^g\mid b_i$.

## 3. One fixed displacement on one fixed interval

Fix an interval $I=[t,t+l)$ of length $l\le m$ and an integer $b$. Let $M$ count mismatched letters in $I$ and $N$ count indices $i$ there with $D_i\ne0$. We claim, uniformly for large $m$ and $u\ge C_0(\ln m)^2$,

$$\Pr(D_t=0,\ b_t=b,\ M+N\ge u)\ll\exp(-c u/\ln m).\tag{5}$$

This is a joint probability. Selecting $t$ or $b$ after seeing the words and then using a conditional product law would be invalid.

On $b_t=b$, the second block word is forced by the first. Translate its starting residue by $b$ modulo $2^l$ and read off the resulting word. For any fixed pair $w,v$ of block words, its probability is at most either marginal probability, hence at most $\sqrt{P(w)P(v)}$ with $P$ the product law. Sum this upper bound over the allowed pairs, computing the count difference from zero at the left endpoint.

For a fixed translation, each next pair of letters must either agree for both possible next bits or disagree for both. Indeed increasing the initial lift by $2^i$ flips both letters at local index $i$ without changing either past. Define a probability law $Q$ by choosing the first letter with O probability $\alpha$ at agreements and $1/2$ at disagreements. Here “first” means the letter of the first word at that step. The second letter is forced. Multiplication gives

$$\sqrt{P(w)P(v)}=Q(w)\rho^M,\qquad \rho=2\sqrt{\alpha(1-\alpha)}<1.$$

Thus $M\ge s$ costs at most $\rho^s$.

When the two counts differ by $r>0$ in absolute value, order the current states so that the larger count belongs to $z'$. The fixed pair of pasts gives $z'=3^r z+C$ by the affine formula, at the remaining binary precision. A run of $g$ agreements there requires $(3^r-1)z\equiv-C\bmod2^g$. There are at most $2^{v_2(3^r-1)}\le4r\le4m$ solutions. For odd $r$ the valuation is 1, while for even $r$ repeated factorization of a difference of squares gives $2+v_2(r)$. Each solution fixes one common word of length $g$, of conditional $Q$ probability at most $\alpha^g$ given the past.

For clarity, take $s=\lfloor\delta u/\ln m\rfloor$ for a sufficiently small fixed $\delta>0$. With $M<s$ and $M+N\ge u$, agreements at unequal counts occupy at least $u-2s\ge u/2$ positions. They form at most $s+1$ intervals because the count difference can change only on a mismatch. There are at most $(m+1)^{2(s+1)+1}$ choices of these intervals for large $m$ (list the endpoints and number of runs). For any disjoint choice the preceding conditional bound applied successively gives at most $(4m)^{s+1}\alpha^{u/2}$ under $Q$. Summing costs $O(\exp(-c' u))$ for small $\delta$. Together with $\rho^s$ this proves (5).

## 4. Reduce the list of possible displacements

On $[0,m)$ sum (5) over the $O(2^R)$ choices from (4). Apart from the earlier exceptional event and probability $O(\exp(-cR))$, we have $M+N\le C_1R\ln m$ for a sufficiently large absolute $C_1$.

Partition the first half of $[0,m)$ into full blocks of length $4R$, dropping a remainder. There are $\gg m/R$ full blocks for large $m$. In one such block

$$M+N\le C_2 R^2(\ln m)/m=:H=o(R).$$

Within its first $R$ positions some cut $t$ has $D_t=0$, as otherwise $N\ge R$. In $[t,t+2R)$ the same bound $H$ holds.

**Encoding the gap at that cut.** Let $w_i,v_i\in\{0,1\}$ be the letters on this shorter interval, indexed locally from 0, and $p_i,q_i$ their local odd counts before step $i$. Solving the two affine formulas modulo $2^{2R}$ gives

$$b_t\equiv\sum_{i=0}^{2R-1}2^i(w_i3^{-p_{i+1}}-v_i3^{-q_{i+1}})\pmod{2^{2R}}.$$

Record the positions and both letters at every mismatch or unequal-count site, at most $H$ positions. In each intervening run of agreements at equal counts, record only its number of O's. The terms in such a run cancel, and the data restore both counts at the next recorded position. This specifies the displayed sum in $O((1+H)\ln m)$ bits. By (4) at most one integer in the allowed range has the specified residue, for $R>1$.

Consequently there is a deterministic list of size at most $\exp(O(m^{1/5}(\ln m)^2))$ covering all such $b_t$. Neither the cut nor an observed pair needs to be fixed when forming the list.

On $E$ in $[t,m)$ every run of agreements at equal counts has length at most $R$ by (4). If $S=M+N$ on this interval, there are at most $S$ other sites and at most $S+1$ such runs. Thus $m/2\le S+(S+1)R$ and $S\gg m/R$. Now sum (5) over the list and at most $m$ cuts in the first half. This costs at most

$$C m\exp\!\left(O(m^{1/5}(\ln m)^2)-c m^{2/5}/\ln m\right).$$

The negative term dominates. Including the earlier exceptions proves $\Pr(E)\ll\exp(-c' m^{1/5})$ and hence (3).

## 5. Transfer to records

Extend the independent chronological sequence indefinitely and put $Z_t=\ln K_t-\ln K_{t-1}\ge0$. By (2) and (3), for a dyadic block $m<t\le2m$ we have

$$\sum_{m<t\le\min(n,2m)}\mathbb E[Z_t\mid A]
\le C(1+2m)^{3/2}\mathbb E\ln(K_{2m}/K_m)
\ll (1+2m)^{3/2}e^{-cm^{1/5}}.$$

The first step contributes at most $\ln 2$. Summing shows $\mathbb E[\ln K_n\mid A]\le C'$ uniformly in $n$.

Let $L(w)$ be the number of words **in** $A$ with the same endpoint residue as $w$. Since all these words have length $n$ and count $k$, $L(w)\le K_n(w)$. If $W_k$ is the total number of words in $A$, uniformity and Jensen's inequality give

$$\frac{N_k}{W_k}=\mathbb E[1/L\mid A]\ge \exp(-\mathbb E[\ln K_n\mid A])\ge e^{-C'}.$$

Together with §1 and $N_k\le W_k$, this proves the two-sided estimate. It gives a constant fraction of distinct endings across histories. It does not bound the maximum multiplicity of a particular ending or assert that any one trajectory samples the product law.
