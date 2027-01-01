# What the branching proof can detect in a finite graph

1 January 2027 · Working proof · [Verifier and experiment](../checks/routing.js) · [Branching certificate](066-branching.md) · [Log](../LOG.md)

The branching proof never uses the shortcut edge from 5 to 8. This gives a control experiment. We can force a growing number of pairs that differ on **visiting 5**, unconditionally. In the finite sample below every checked orbit reaches 1. This identifies a limitation of the proof and also turns it into a bound for finite-height convergence tests.

## 1. Paths with no shared tests

Use the shortcut graph $T$ on positive integers, with $T(2n)=n$ and $T(2n+1)=3n+2$. Ordinary edges can be traversed in either direction. Delete the edge $5\to8$ in both directions. Add directed test edges
$$
                 3v\longrightarrow3v+1,\qquad
          v\equiv5\pmod6,\qquad Y<v\le25000Y.
$$
These are comparisons of labels. They are not extra steps of the Collatz map.

**Theorem.** For every integer $Y\ge113$ the finite graph on $[1,132000Y]$ contains at least
$$
     \frac{1000}{2014}\left(\frac Y{113}\right)^{1/12}
$$
routes **in each direction** between 1 and 5. No directed test edge is shared by any two routes, including routes of opposite directions. Ordinary edges may be shared. For the direction from 1 to 5, the denominator 113 can be replaced by 89.

### The ordinary edges used in the certificate

For a test at $x=3u$, each of the two [Note 066](066-branching.md) words replaces the test by an ordinary walk interspersed with tests at child arguments. The [verifier](../checks/routing.js) checks the following facts on all 104 words.

* Every vertex in such a replacement lies between $x/17$ and $44000x$.
* Every ordinary odd edge traversed in either direction has **odd source at least 13**.

For **o**, check the source and take its odd shortcut before removing common twos. For an inverse letter with exponent $j$, the predecessor is $p=(2^jz-1)/3$ with $T(p)=2^{j-1}z$. All further steps back to $z$ are halvings, so checking $p$, $2^{j-1}z$ and $z$ bounds this entire segment. The script checks normalizations at both ends. These are coefficient inequalities on progressions, including their first terms.

### Counting routes

Start with any test at $u\le Y$. Recursively replace each test of argument at most $Y$ by both of its words in parallel. Within a word use its test occurrences in series. A terminal test has argument greater than $Y$, and at most $25000Y$ since it came from a parent at most $Y$. This is a finite construction since every child is at least twice its parent. Every expansion stays below $44000\cdot3Y$. We use the disjointness of **all** candidate outputs in Note 066 §3, before looking at any labels.

For a single terminal test put its capacity equal to 1. For a word, take the minimum capacity of its test occurrences, with the empty minimum infinite since a purely ordinary path may be reused. For an expanded test, sum the capacities of its two words. This is a constructive lower bound on how many routes can be used without repeating a test edge. Within a word concatenate the first routes for each occurrence, then the second routes, and so on up to the minimum. Across words all descendant tests are disjoint. We need no equality with the maximum possible number of routes.

For $x\equiv18i+15\bmod1296$, the capacity at argument $u=x/3$ is at least
$$
                     \frac{h_i}{2014}\left(\frac Yu\right)^{1/12},
$$
using the [weights of Note 066 §4](066-branching.md). This holds at a terminal test since $u>Y$ and $h_i\le2014$. For word $d$, every child with index $j$ satisfies
$$
             h_jv^{-1/12}\ \ge\ B_{i,d}u^{-1/12}.
$$
The bound survives the minimum within the word. Summing the two bounds gives the induction step since $B_{i,0}+B_{i,1}\ge h_i$.

The roots 89 and 113 correspond to edges $267\to268$ and $339\to340$. Follow the ordinary trajectories to the **first** arrival at either 1 or 5. From 267 and 340 the arrival is at 1, and from 268 and 339 it is at 5. All four prefixes stay below 2,200. Thus we can attach ordinary paths at the ends to give the two claimed directions. Neither root can descend from the other since $89<113<2\cdot89$. The two constructions therefore share no descendant test. This proves the theorem.

## 2. A genuine unconditional count

Let $F(n)$ indicate whether the ordinary trajectory ever visits 5, with time zero allowed. It is constant on both ends of every ordinary edge except the deleted one. In particular $F(1)=0$ and $F(5)=1$. Every route in §1 from 1 to 5 has a first transition from 0 to 1, and conversely for the other direction. Because $v>Y\ge113$, the identity $3v+1=2T(v)$ gives $F(3v+1)=F(v)$.

Consequently each orientation of $F(3v)\ne F(v)$ occurs at least as often in this band of $5\bmod6$ arguments as the corresponding route bound. This count makes no assumption on convergence. In the infinite statement a trajectory avoiding 5 might also avoid 1.

For a finite check, the script constructs the two trees, evaluates the capacity recursion, and follows both ordinary trajectories for **every** terminal test until 1. The counts in the last two columns are over distinct terminal arguments in these trees, rather than the entire band.

| $Y$ | Terminal tests | Routes 1 to 5 | Routes 5 to 1 | Only $v$ visits 5 | Only $3v$ visits 5 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10,000 | 175 | 2 | 3 | 9 | 7 |
| 1,000,000 | 2,278 | 4 | 4 | 102 | 96 |
| 100,000,000 | 25,555 | 4 | 6 | 891 | 877 |

Run **node collatz/checks/routing.js**. It first runs the full branching certificate. At the largest cutoff both members of all 25,555 pairs reached 1. The 1,768 differing pairs are examples for the visit-5 label only.

[Paper 355](https://rstation.ai/problems/collatz/papers/355) also uses visiting 5 as an unconditional example in its analytic work on affine disagreements. The specific point here is the finite route guarantee, with a height and an explicit scale for each direction.

## 3. Consequence for finite-height verification of Collatz

Restore the edge from 5 to 8. For integers $H,Y\ge1$ with $H\ge132000Y$, write $G_H(n)$ if $n$ reaches 1 without first exceeding $H$. This label is decidable on $[1,H]$ by following the orbit until hitting 1, exiting the interval or repeating a state. It agrees across every ordinary edge whose endpoints both lie in that interval. For the edge out of 1 both endpoints succeed.

Assume some start at most $B$ fails this finite test and $Y\ge34B$. Then at least
$$
            \frac{1000}{2014}\left(\frac{Y}{34B}\right)^{1/12}
$$
distinct $v\equiv5\bmod6$ in $(Y,25000Y]$ satisfy $G_H(v)$ and $\neg G_H(3v)$.

Indeed remove powers of two from the failed start and take an odd shortcut. This produces a failing unit (an integer coprime to three) at most $2B$ without exceeding $H$. Let $N\le2B$ be the least failing unit. Its [Note 060](060-tripling.md) word ends at a smaller unit. All vertices stay within $H$ because the 21 words each contain at most 17 occurrences in total of the two types **o** and **d** that can increase a value. Each increases it by at most a factor of two, and $2^{17}N\le H$.

As in that note the first change from failure to success gives a test at $u\le17N\le34B\le Y$ with $G_H(u)$ and $\neg G_H(3u)$. Since $3u+1\le H$, the route construction from $3u$ to $3u+1$ applies, using only edges inside the box. Each route forces its own change from failure to success. At a terminal test $3v+1\le75000Y+1\le H$, so the change is the stated finite violation.

**Limitation.** Failure of $G_H$ can come just from a high excursion. The conclusion does not prove the existence of a true nonconvergent start. Conversely, checking a whole band naively can cost more than verifying the original inputs directly. An upper bound strong enough to contradict the forced number of violations would be needed.
