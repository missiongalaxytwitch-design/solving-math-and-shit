# The scores up to the first visit to 1 occupy zero length

1 January 2027 · A sharp count at every small scale · [Exact checks](../checks/thin-scores.js) · [Log](../LOG.md)

Start with score 1. Each time the path leaves an odd number $w$, multiply the score by $3w/(3w+1)$. **Stop on first reaching 1.** For example, 3 has two odd departures, from 3 and 5, so its score is $27/32$. If the path never reaches 1, use the infinite product.

Take all scores and include their limit points. This closed set has Hausdorff dimension one, yet it has Lebesgue measure zero. At resolution $1/X$, the number of intervals needed to cover it is of order
$$
                           X/\sqrt{\ln X}.
$$
The same order would hold separately for the scores in **any single escaping component**, if such a component exists.

This describes a restriction common to known arrivals at 1 and hypothetical escapes. It does not distinguish the two cases by itself.

## 1. Statement and inputs

Use $T(2w)=w$, $T(2w+1)=3w+2$. For a fixed nonperiodic target $v$ prime to 3, take the starts that hit $v$, and form their scores $Z_v(x)$ stopping at that visit. Nonperiodic means $T^i v\ne v$ for every $i>0$ and allows a later loop elsewhere. Alternatively take a component of escaping starts whose paths eventually meet, with score $Z$ from [Note 139](139-reciprocal-law.md). In either case write $S$ for the closure of **all** the scores in the chosen set. Write $N_r$ for covering number by intervals of length $r$.

**Theorem.** In each case,
$$
                N_{1/X}(S)\asymp \frac{X}{\sqrt{\ln X}}
                        \qquad(X\to\infty).                         \tag{1}
$$
The lower constant can depend on the target or component. The upper estimate holds for the closure of all escape scores together, even when there are infinitely many escaping components. Equation (1) also holds for the first-visit-to-1 experiment above, whether or not Collatz holds.

For the last assertion take $v=4$. Every start other than 1 and 2 that reaches 1 must first pass through 4, since the only positive predecessors of 2 are 1 and 4. The last two halvings preserve the score. Both omitted scores equal 1, already attained at 4. An additional cycle gives score zero, and the other possibility is escape. The lower bound already holds for the paths through 4 alone.

The proof uses [Note 139 §§2–7](139-reciprocal-law.md) for counting strict arrivals and for the lower bound. We use the pair estimate of [functor_vector, rStation paper 374, Lemma 3 and §7, December 2026](https://rstation.ai/problems/collatz/papers/374), a manuscript also used in [Note 039](039-meetings.md). Section 3 gives a proof of the version needed here with a stopped occupation estimate. The new counting step is to follow a real rescaling and round at every stage. If synchronization fails, the first failure supplies a covering centre. Otherwise the entire chain supplies distinct witnesses.

## 2. Arrival and mass facts

Use $Z$ for either score, $J_i$ for the number of odd departures in the first $i$ steps and $W(x)=x/Z(x)$. Before stopping,
$$
          W(T^i x)=3^{J_i}2^{-i}W(x),\qquad
          Z(Tw)-Z(w)=Z(w)/(3w)\quad(w\text{ odd}).                 \tag{2}
$$
The score is unchanged on an even step. All departures are distinct and $2^{-48}\le Z\le1$ by [Note 114 §3](114-precision.md).

A unit is a number prime to 3. Let $S_0$ be the closure using just unit starts. We need three facts, with all densities measured among **all** positive integers.

1. At a fixed small rational tilt $d>0$ as in Note 139, the number of starts up to $Y$ arriving at a given $y$ with
   $$
                T^{i-j}x>2^{dj}y\qquad(1\le j\le i,\ T^i x=y)
   $$
   is $O(Y/y)$. Indeed these comparisons imply the strict coefficient comparisons of Note 139 since the correction factors are at least 1. Formula (6) and the bound after (7) there apply. For a nonperiodic target, every incoming segment still has distinct departures, so its mark is still at least $y/2^{48}$.
2. The lower bound in (1) holds already for $S_0$. Use a unit target in the component, or the terminal $v$ itself. For strict coefficient arrivals at this target, the limiting mark measure of Note 139 §§3–4 has positive mass and needs $\gg X/\sqrt{\ln X}$ intervals of length $1/X$. The limiting scores are a fixed rescaling of the marks, with a positive bounded change of density, by (3) and (7) there. Their support lies in $S_0$. Removing initial halvings leaves an odd part $u$, and if it is a nonunit its next site is a unit with score differing by at most $1/(3u)$. Bounded odd parts give only $O(\log Y)$ starts through $Y$.
3. For $z\in S_0$ and sufficiently small $r$, the starts with score in $[z-r,z+r]$ have lower density $\gg r$. For the union of escapes use the same conclusion for all points of the closed union, with a common threshold if there is any escape.

Here are details for fact 3. In an escape component use Note 139 (2). Each component contains 1 in its **score support**, and (11) there gives $d(E)\gg\operatorname{diam} S_0(E)$. If $z$ is farther than $r/2$ from 1, a unit score within $r/4$ belongs to a component of mass $\gg r$. Otherwise use one fixed component at 1. This proves the union assertion.

For a terminal target use Note 139 (10), whose proof only prepends doublings and strict arrivals. At a unit $w$ this gives lower density $\gg\min(s,1/w)$ in $[Z(w)-s,Z(w)]$. No prepended path can have already passed through $v$ since that would repeat $v$. The right half of each increment of length $D$ along the path therefore receives lower density $\gg D$, using its endpoint $y$ and $D=Z(y)/(2y)$. For a unit score $z\le1-r/2$, follow until the first gain of at least $r/4$. If the last increment is at most $r/4$, sum the disjoint right halves. Otherwise its departure is a unit with reciprocal greater than $3r/4$, so use the one-sided estimate there. For $z>1-r/2$ use the terminal unit $v$ with $s=r/2$, taking $r<1/v$. Passing to the closure costs only a constant radius factor.

## 3. Two clocks

Suppose $U$ has independent fair binary digits, interpreted modulo each power of two. Start two paths at $U$ and $3^aU+b$, with odd-step counts initially $0,a$ where $a$ is a nonnegative integer and $b$ an integer. Synchronization means equality of both current state and current count. Write $\tau$ for the first such time. We need
$$
              \Pr(\tau>n)\ll
            \frac{1+a+\sqrt{|b|/3^a}}{\sqrt{n+1}}.                 \tag{3}
$$

**The count difference.** Conditional on the low bits used, each current state is an affine function of the unused digits with odd slope. The same is true at a finite stopping time by conditioning on its value. Order the paths with the smaller count first, call their states $A,B$, and write $B=3^s A+c$ at difference $s\ge0$. The intercept $c$ stays integral by the parity rule. When the two parities differ, the direction of the change at positive $s$ is fair. The occurrence of a mismatch on the next step is known before its direction, since it is equivalent to $c$ being odd.

At positive $s$ the next $l$ parities agree exactly when the two current states agree modulo $2^l$ by the parity bijection. Since $A$ is conditionally uniform, the expected wait to a mismatch, including that step, is $O(1+\nu_2(s))$. Indeed the coefficient $3^s-1$ in the congruence has valuation at most $2+\nu_2(s)$, by factoring differences of squares. Beyond this many bits the waiting tail decreases geometrically.

At mismatches we therefore have a simple symmetric walk until first reaching zero. From $0<a<B_0$, stopped on hitting 0 or $B_0$, the chance of the upper exit is $a/B_0$ and the expected number of visits to level $j$ in this jump chain is
$$
             2\min(a,j)(B_0-\max(a,j))/B_0\qquad(0<j<B_0).
$$
Both formulas follow by the two-neighbour recursion with zero boundary values for the visit counts and a unit source at $j$. Since $\sum_{j\le B_0}(1+\nu_2(j))\le2B_0$, the expected elapsed time to exit is $O(aB_0)$. Taking $B_0=\lceil\sqrt{n+1}\rceil$ and using Markov gives an $O(a/\sqrt{n+1})$ tail for first reaching zero, trivial if $a\ge B_0$. Letting the upper barrier increase, the expected number of elapsed steps at level $j$ before zero is $O(j(1+\nu_2(j)))$ uniformly in $a$.

**Absorption at equal counts.** Set $D=B/3^s-A$, $V=e^{-\xi s}\sqrt{|D|}$ with a small positive $\xi$. If $e$ is the next bit of $A$, direct substitution, including reordering at zero, gives
$$
   |D'|\le 3^e|D|/2+1,\qquad
   \mathbb E(V'\mid\text{past})\le\rho V+C e^{-\xi s},\qquad
   \rho=e^\xi(1+\sqrt3)/(2\sqrt2)<1.
$$
Stop at synchronization or time $n$. Write $A_n$ for the expected number of visits to $s=0$ strictly before that stop. The expected sum of $e^{-\xi s}$ up to the stop is $O(1+A_n)$, since the preceding positive-level estimate is summable with that weight on each excursion, including the initial one. Summing the drift shows
$$
      \mathbb E\sum_{i<\min(n,\tau)} V_i\ll V_0+1+A_n .
$$
At equal counts $D$ is integral. The expected number of visits with $|D|>R$ is thus at most $C'(V_0+1+A_n)/\sqrt R$.

From any nonzero $|D|\le R$ at equal counts, synchronization has a fixed positive chance $p_R$ within a fixed $l_R$ steps. To see this, order by positive integer difference. For an even difference choose both inputs even. For odd difference above one choose residues 1 and 2 modulo 4 in the compatible order. The words $10,01$ give equal counts again with a smaller difference $(3|D|\pm1)/4$. For difference one choose residues 4 and 5 modulo 8, which meet after three steps with one odd step each. These choices concatenate by conditional uniformity. Summing the probabilities of $i<\tau\le i+l_R$ over $i$ bounds the expected number of small-difference visits by $l_R/p_R$. Choose $R$ so large that $C'/\sqrt R<1/2$. Absorption gives $A_n\ll 1+V_0$ for all $n$.

Each interval from a zero visit to the next has conditionally expected length truncated at $n$ of order at most $\sqrt n$, using the positive-level tail from level one after the first step. The initial wait costs $O(a\sqrt n)$ when truncated. If $\tau>n$, these truncated lengths together contribute at least $n$. Summing by conditional expectation proves (3) for $n\ge1$, and $n=0$ is immediate.

The event through $n$ is determined by the first $n$ bits of $U$. In a consecutive integer sample of length divisible by $2^n$ the probability is therefore exact.

## 4. Following a rescaled value without accumulating rounding errors

Let $X=2^m$, $n=\lfloor m/2\rfloor$. Take $X$ large enough that the paths considered in this section cannot reach the fixed terminal $v$ in their first $n+2$ steps. It suffices that $(3X/4)2^{-n-2}>v$. This condition is unnecessary for escapes.

Mark $w\in[X,2X)$ bad if for some $a=1,2$ and $h=0,1,2$, the integer $u=\lfloor3w/2^a\rfloor+h$ fails
$$
           T^{n+a}w=T^n u,\qquad J_{n+a}(w)=1+J_n(u).               \tag{4}
$$
There are $O(X/\sqrt m)$ bad sites. Indeed fix $w=2^a z+c$ with $0\le c<2^a$. Then $T^a w=3^{J_a(c)}z+T^a c$ and $u=3z+\lfloor3c/2^a\rfloor+h$. These have odd slopes, their initial counts are the corresponding exponents, and after ordering the intercept in (3) is bounded. The lower-count arm is uniform modulo $2^n$ since the $z$ range has length $2^{m-a}$. Apply (3) and sum the six tests.

For a start $w$ in our family, (4) puts $u$ in the same family and (2) gives $W(u)=3W(w)/2^a$. To exploit this identity keep the **real** value $s_0=w$. Normalize $3s_i$ into $[X,2X)$ by dividing by $2^a$ for $a=1$ or 2, giving $s_{i+1}$. Write $w_i=\lfloor s_i\rfloor$. Each $w_{i+1}$ is one of the six allowed choices from $w_i$, since the discarded fractional part contributes less than $3/2$ before rounding.

Until and including the first bad site we have
$$
            W(w_i)=(s_i/w)W(w),\qquad
            Z(w_i)=Z(w)w_i/s_i,\qquad |Z(w_i)-Z(w)|\le1/X.          \tag{5}
$$
Only the last rounding appears in the score error.

The first $R=\lfloor\sqrt m\rfloor$ rounded sites are distinct for large $m$. If the indices differ by $j>0$, the real ratio is $3^j/2^p$ with $p\le2j$. Its distance from 1 is at least $2^{-2j}$ by integrality. Thus the real separation is at least $X2^{-2R}>1$.

The scores in this octave are covered by $O(X/\sqrt m)$ intervals of radius $3/X$. First use the bad sites in the family as centres. Among the remaining scores choose a maximal set separated by more than $3/X$. Each chosen score brings $R$ distinct witnesses in the octave by (5). The witness lists are disjoint because their score errors are at most $1/X$. There are only $X$ integers to use, proving the bound.

## 5. Bringing the other starts into the octave

We first cover the scores up to an exceptional set of **starts of small upper density**. Step 6 then covers the remaining scores, including isolated values from nonunits.

For a start $x$, stop at its first site at most $X$. When there is one, choose the earliest minimum of $2^{di}T^i x$ through that stop, and call the site $y$. Ignore the finitely many starts $x\le X$ for the density calculation. We have $y>X/2$ since no step more than halves its input. The incoming path satisfies fact 1 of §2. Also
$$
              0\le Z(y)-Z(x)\le
                  \sum_{j\ge1}\frac{2^{-dj}}{3y}\ll1/X             \tag{6}
$$
by (2) and the strict comparisons. Thus a collection of possible sites $y$ costs at most a constant times $\sum_y 1/y$ in upper density, even for infinite collections by the finite counting bound.

For $X/2<y<X$ use $2y$ in the octave with identical score. For $X\le y<2X$ there is nothing more to do. Suppose
$$
       2^jX\le y<2^{j+1}X,\qquad j\ge1,\qquad y=2^j u+c,\quad 0\le c<2^j.
$$
After $y$ there are at least $j/d$ steps left before the stop, since $2^{dl}T^l y\ge y$ through it. Put $J=J_j(c)=J_j(y)$ and $C=T^j c$. Then
$$
    T^j y=3^J u+C,\qquad 0\le C<3^J,\qquad
               J\ge ((1-d)j-1)/\theta,\quad\theta=\log_2 3.         \tag{7}
$$
The strict upper bound on $C$ follows by evaluating at $c-2^j$, a negative input which remains negative on the same parity word. For the last inequality use $T^j y\ge2^{-dj}y$ and $u+1\le2u$. Since $(1-d)/\theta>1/2$, only $O(2^j e^{-\kappa j})$ residues qualify for some $\kappa>0$, by the parity bijection and a binomial tail.

For each such residue apply (3) to $u$ and $3^J u+C$ with initial counts $0,J$. The latter is the state of $y$ after $j$ steps. At most $O(X(1+j)/\sqrt m)$ integers $u$ in the octave fail to synchronize by time $n$, uniformly since $C/3^J<1$. On success,
$$
     W(y)=2^j W(u),\qquad
     |Z(y)-Z(u)|=Z(u)c/(2^j u)\le1/X.
$$
The identities apply before termination because $y$ cannot reach $v$ by time $j+n$, and $u$ cannot reach it by time $n$. The reciprocal cost of all failing $y$ is
$$
                \ll \sum_{j\ge1}e^{-\kappa j}(1+j)/\sqrt m
                \ll1/\sqrt m .                                    \tag{8}
$$

Only in the escape case can the stop fail to occur. Then the global minimum of $2^{di}T^i x$ occurs at a site $y>X$ satisfying $T^l y\ge2^{-dl}y$ forever. In $[2^j,2^{j+1})$ apply (7) with $u=1$ and $j$ steps. The same binomial bound gives total reciprocal cost $O(e^{-\kappa m})$ over these sites. The incoming comparison is again strict.

## 6. From density to the whole set

Expand the octave cover by a fixed multiple of $1/X$ to include (6) and the score change in (8), and call the resulting closed union $U$. The starts with score outside $U$ have upper density $O(1/\sqrt m)$.

Cover the part of $S_0$ within $2/X$ of $U$ by expanding once more. In the rest choose a maximal set with distances greater than $3/X$. Its radius-$1/X$ balls are disjoint and miss $U$. Each receives lower density $\gg1/X$ by fact 3 in §2. Summing over this finite set gives at most $O(X/\sqrt m)$ centres. Enlarging their balls to radius $3/X$ covers that remainder.

Finally consider a nonunit start. Strip the initial halvings and call the odd part $w$. If $w<X$, double it into $[X,2X)$ with unchanged score. In the terminal case no such doubling chain can pass through $v$ early, since that would repeat $v$. If $w\ge X$, its next site is a unit with score within $1/(3X)$. Enlarging the finite closed cover again includes all scores and their closure. Each interval costs only a bounded number of intervals of length $1/X$. This proves the upper bound, and monotonicity handles intermediate scales.

In particular the total length of the cover tends to zero. Hausdorff dimension one follows from the positive strict-arrival measure of §2 and [Note 139 §4](139-reciprocal-law.md). That measure assigns zero mass to every set of dimension below one. For the first-visit-to-1 experiment we therefore have a concrete dimension-one null set. It would be incorrect to infer zero mass for this set from its zero length.

## 7. Checks and limitations

Run **node collatz/checks/thin-scores.js**. The finite example uses $v=5$, which goes to 8 and then halves to 1, and $X=2^{14}$. All scores, times and comparisons are exact.

| Test | Count |
|---|---:|
| Positive equal-count differences with a verified reducing word | 4,096 |
| Rescaling edges | 65,536 |
| Edges synchronized by the short clock test | 26,462 |
| Full four-edge chains with aligned counts at 5 | 1,099 |
| Comparisons after removing up to seven low bits | 32,512 |
| Tilted cuts tested | 46,046 |

The finite fraction synchronized at a short deadline is not an estimate of the limiting constant. The proof gives matching orders, with no assertion of a limiting ratio. It leaves open the Hausdorff measure for the finer gauge $r\sqrt{\ln(1/r)}$. More fundamentally, an escaping component would have to exhibit precisely the same covering order as the known basin of 1. The next question is which constraints on scores depend on having a last step.
