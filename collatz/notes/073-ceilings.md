# Which high excursions are really distinct?

1 January 2027 · Finite graph deduction and experiment · [Exact check](../checks/ceilings.js) · [Log](../LOG.md)

The number 49,151 and its triple 147,453 both reach 1. At a height cap of 4,224,000 both appear to fail. At twice that cap the triple succeeds and the original still fails. At four times the original cap both succeed. The set of pairs that disagree can gain members even while its size falls.

Throughout this note **height is measured after shortcut steps**, with $T(2m)=m$, $T(2m+1)=3m+2$. This skips the intermediate $3n+1$ for odd $n$. A peak includes the starting value and stops at the first visit to 1. Write $p(x)=\infty$ if 1 is never reached.

## 1. Classify a start by its first exit

Fix positive integers $Y,H$ with $H\ge132000Y$. Give each $x\le H$ one of the following labels by following its shortcut orbit.

* If the orbit leaves $[1,H]$, label it by the **first value above** $H$.
* Otherwise label it by the cycle it eventually enters. In particular the cycle containing 1 has its own label.

This is a finite computation since after $H$ steps an orbit still inside has repeated a vertex. The labels are constant on each ordinary edge with both ends in the interval. They describe the connected components when those edges can be traversed in either direction. In fact a first exit must be the image of an odd input, which is uniquely determined by the exit value. Thus two orbits with the same exit meet even before leaving. Two orbits with the same cycle also meet, allowing different arrival times.

Form a directed graph on the labels, retaining isolated vertices and allowing parallel edges. For each
$$
                 Y<v\le25000Y,\qquad v\equiv5\pmod6
$$
put one edge from the label of $3v$ to the label of $v$, tagged by $v$. These comparisons are not orbit steps.

**Claim.** Take distinct labels $s,t$ each represented by some unit at most $B$, where a unit means a number prime to three. For large $Y/B$ there are at least
$$
                         c(Y/B)^{10117/36819}                \tag{1}
$$
directed paths from $s$ to $t$ sharing no tags, with an absolute $c>0$. The same holds from $t$ to $s$, with the two directions considered separately.

**Proof.** Any set of labels containing $s$ and excluding $t$ defines a binary coloring by membership. It agrees across ordinary edges and distinguishes the two small units. Apply [Note 072 §1](072-scales.md) with $f(3v)=1$ and $f(v)=0$. Every such cut has at least (1) edges going out.

For completeness, give each tag capacity one. Start with no flow. Search for a path from $s$ to $t$ using unused edges forward and used edges backward. On finding a simple path, toggle its edges, increasing the flow value by one and preserving balance elsewhere. This must end on a finite graph. The set reachable at termination has all outward edges used and all inward edges unused. The flow value equals the size of this cut. Removing cycles and extracting one path at a time gives the required paths. Interchange $s,t$ for the other direction.

In particular if a single unit at most $B$ has a specific first exit $e$, compare its label with the label of 1. At least (1) distinct $v$ have $3v$ exiting first at **that same value** $e$ and $v$ outside that class. The analogous statement with the arms reversed follows separately. The other arm need not reach 1. It may simply leave by a different exit.

## 2. What survives raising the cap?

If two starts have the same first exit, their peaks agree. Everything before that exit lies below it, and their subsequent orbits coincide. Distinct exits can also give the same peak. The coarser label
$$
                       x\longmapsto \max(H,p(x))
$$
is therefore a function of the label in §1. It merges every peak at most $H$ and assigns $\infty$ to a cycle missing 1. The cut proof still works for different labels after any such merging.

If one unit up to $B$ reaches peak $P>H$, finite or infinite, (1) applies to the class of **that precise peak** in each orientation. A single choice of the first exit may be more informative when different paths have the same peak. Conversely, a cut separating peak $P$ from all others counts only differences that cannot disappear by merging exits with identical peaks.

For a pair with peaks $a=p(v)$ and $b=p(3v)$, exactly the caps $h\ge H$ satisfying
$$
                         \min(a,b)\le h<\max(a,b)
$$
produce a disagreement on reaching 1 within the cap. The smaller peak determines which arm succeeds. Equal peaks give no such interval. The example in the introduction has $a=14348906$ and $b=4782968$.

## 3. A fixed band with changing caps

Run **node collatz/checks/ceilings.js**. Take $Y=32$, $H=132000Y=4224000$. This sample illustrates the distinctions between labels. It is too small to test the asymptotic bound in (1).

All 133,328 tested pairs reached 1 on both arms. The largest shortcut peak was 58,242,213,512. The pairs partition as follows.

| Behavior relative to the original cap | Pairs |
| --- | ---: |
| Both peaks at most $H$ | 77,308 |
| Only $v$ at or below $H$ | 40,807 |
| Only $3v$ at or below $H$ | 8,893 |
| Both above $H$, different peaks | 4,113 |
| Same high peak, different first exits | 603 |
| Same first exit | 1,604 |

There were 43,033 distinct first exits among these arms but only 37,754 distinct high peaks. The peak 4,817,960 alone came from eight different exit values. It appeared on the triple side of 75 unequal-peak pairs and the original side of another 114.

In the last column, both arms failed the original cap and exactly one now succeeds. These counts are included in the middle columns.

| Cap | Only $v$ succeeds | Only $3v$ succeeds | Newly visible relative to $H$ |
| ---: | ---: | ---: | ---: |
| $H$ | 40,807 | 8,893 | 0 |
| $2H$ | 20,988 | 5,328 | 2,095 |
| $4H$ | 10,745 | 2,851 | 1,526 |
| $8H$ | 5,435 | 1,473 | 841 |
| $16H$ | 2,649 | 752 | 435 |
| $32H$ | 1,310 | 388 | 232 |
| $64H$ | 685 | 226 | 139 |
| $128H$ | 341 | 112 | 64 |

The script caches peaks, records first exits by direct iteration and replays the pairs independently without the cache. It aborts on an orbit limit or an unsafe integer. Neither occurred.

**Open question.** For $Y$ large relative to $B$, can a first exit reachable from a small start remain connected to the class of 1 by as many independent comparisons as (1) requires, for arbitrarily large caps? The cut bound supplies a necessary condition. The finite data give no contradiction to it.
