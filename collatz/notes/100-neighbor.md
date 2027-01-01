# How much longer can the neighbor take?

1 January 2027 · Finite theorem and reproducible census · [Code](../checks/neighbor.js) · [Log](../LOG.md)

Stop when one path first reaches 1. On the same clock, compare how many odd steps its neighbor has taken. Even if the neighbor is still high, **twelve extra odd steps or fewer** give a finite decision. This addresses the unresolved-neighbor question in [Note 099](099-branches.md). The threshold comes from a local computation. No sharpness is claimed for it.

## 1. Statement

Use $T(2a)=a$ and $T(2a+1)=3a+2$. Count departures at dates $0,\ldots,t-1$ in $J_t$ if the departing site is odd. A path continues on $1,2,1,2,\ldots$ after arriving. Let $\tau$ be the first visit to 1, infinite if absent.

Take neighbors $H,L\ge128$ in either order. Assume only that $H$ reaches 1. Write
$$
       t=\tau(H),\qquad d=J_t(L)-J_t(H),\qquad Y=T^t L,\qquad B=2^{20}.
$$

**If $d\le12$, exactly one of the following holds.**

| Observation | Consequence |
| --- | --- |
| $Y<B$, $d\le0$ | $L$ has reached 1 by $t$. |
| $Y<B$, $1\le d\le12$ | $L$ first reaches 1 after $t$, by $t+329$ at the latest. |
| $Y\ge B$ | $L$ has already repeated a site on a cycle missing 1. |

When **$J_t(L)\le2B$** the third row is impossible. In this range the odd counts alone at $t$ suffice for the first two conclusions. This range refers to the number of odd steps, so it includes every $t\le2B$.

For arbitrary $t$, if $d\le12$ and the path has never repeated by $t$, it will reach 1. In particular an escaping neighbor must have $d\ge13$. **The converse fails**, even for small inputs. There is no bound here for the remaining time when $d\ge13$.

## 2. Proof

Set
$$
 P_t(x)=\prod_{\substack{0\le i<t\\T^i x\ {\rm odd}}}
          (1+1/(3T^i x)),\qquad
 R_t(x)=\frac{2^t}{x3^{J_t(x)}}=\frac{P_t(x)}{T^t x}.
$$
Use the local part of [Note 099, §§3–5](099-branches.md) and its [integer certificate](../checks/branches.js). Before or at the first visit to 1, $1\le P_t<15/8$ on a successful path. On a segment of distinct departure sites all at least $B$ the log product is less than $0.401$. Every positive start below $B$ reaches 1. The check here also computes the maximum of those first times, 329 at 837799.

At the specified stop the exact identity is
$$
    R_t(L)=a3^{-d},\qquad a=\frac HL R_t(H),
    \qquad \frac{128}{129}\le a<\frac{15}{8}\frac{129}{128}.             \tag{1}
$$
If $L$ succeeds, before its first visit its score is less than $15/16$ since its current site is at least 2. At the visit its score is at least 1. From then on each pair of steps multiplies it by $4/3$ with an intervening factor of $2/3$. Thus after arrival its score is at least $2/3$. In (1), $d\le0$ gives a score above $15/16$, while $d\ge1$ gives a score below $2/3$. This proves the sign rule on **all** successful neighbors.

In particular a successful neighbor with $d\le0$ has $Y=1$ or 2. For a late success,
$$
       \frac{8\cdot128}{15\cdot129}\,3^d < Y
            < \frac{15\cdot129}{8\cdot128}\,3^d .                     \tag{2}
$$
This follows from $Y=P_t(L)3^d/a$. The upper bound at $d=12$ is less than $1\,004\,237<B$.

If $L$ fails, every site is at least $B$. For $d\le12$,
$$
 P_t(L)=YR_t(L)\ge \frac{B\cdot128}{129\cdot3^{12}}
            >\frac{41}{21}\ge e^{2/3}>e^{0.401}.                       \tag{3}
$$
For the exponential comparison bound the series from the quadratic term by a geometric series of ratio $2/9$. Hence the departure sites cannot be distinct. Some site already recurred, and determinism puts the orbit on a cycle missing 1. Moreover each odd step costs at most $1/(3B)$ in natural logarithm. Inequality (3) forces $J_t(L)>2B$. This proves the table and the extra assertion about shorter observations.

## 3. More information for small gaps

For late success, $J_t(L)=J_t(H)+d\ge1$. An odd departure sends the path to a unit modulo 3, and later departures preserve that property. Thus $3\nmid Y$. Enumerating only the integers in (2) prime to 3 gives the following bounds. The middle column maximizes the remaining time over this enlarged set. Some candidates need not occur on any neighbor pair.

| $d$ | Bound on remaining shortcuts | Largest observed among the pairs in §4 |
| ---: | ---: | ---: |
| 1 | 4 | No examples |
| 2 | 12 | 5 |
| 3 | 69 | 16 |
| 4 | 75 | 73 |
| 5 | 85 | 76 |
| 6 | 113 | 92 |
| 7 | 131 | 111 |
| 8 | 166 | 127 |
| 9 | 196 | 168 |
| 10 | 215 | 179 |
| 11 | 256 | 206 |
| 12 | 329 | 206 |

**Separate consequence with an external input.** For $d=1$ the only success candidates are $2,4,5$. Assuming the external delay record in [Note 099 §2](099-branches.md), one may replace $15/8$ by $1.31$ in the upper bound in (2) and $8/15$ by $1/1.31$ in the lower bound. At $d=1$ this gives $2<Y<4$, impossible since $3\nmid Y$. So a single extra odd departure would itself certify a nontrivial cycle under that premise. We did not replay the external computation.

## 4. Checks and remaining problem

Run **node collatz/checks/neighbor.js**. The program checks first descents below $B$ and uses already checked tails. Every intermediate step is checked for exact integer arithmetic. It then uses both orientations of all consecutive pairs in $[128,B)$, observing each neighbor on the first path's clock.

| Odd-count excess $d$ | Ordered pairs |
| --- | ---: |
| Nonpositive | 1,549,305 |
| 1 to 12 | 531,788 |
| 13 or more | 15,801 |
| Total | 2,096,894 |

For example $H=966$ first reaches 1 at date 18. Its neighbor 967 is then at 73 with four extra odd departures and takes another 73 shortcuts. The sign rule works on the whole census. All 15,801 cases outside the decision range eventually arrive as well.

A least counterexample $L$ would be odd and both even neighbors would succeed, since their halves are smaller. On either neighbor's clock, before any repetition on $L$, the bound in (3) has a stronger form. Every site of $L$ is at least $L$, so
$$
              d\ln3>\ln(L\cdot128/129)-0.401.
$$
This follows by combining $P_t(L)<e^{0.401}$ with $Y\ge L$ in (1). The difficult case permits an excess growing with the size of the start. Can we separate these large gaps from ordinary late arrivals using an earlier observation of the odd counts?
