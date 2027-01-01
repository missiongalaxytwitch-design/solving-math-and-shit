# First counted mergers can take superlinear time

1 January 2027 · Working proof with a finite certificate · [Certificate and replay](../checks/slow-mergers.py) · [Log](../LOG.md)

Use the shortcut map $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. At a common shortcut date, a counted merger occurs when two paths have both the same current value and the same number of odd departures. Let $L(J)$ be the latest **first** counted merger of two adjacent positive starts with at most $J$ odd departures per path.

**Claim.** For all sufficiently large integers $J$ there are adjacent starts whose first counted merger has exactly $J$ odd departures per path and takes at least
$$
J\log_2 J-J\log_2\log_2 J-O(J)
$$
shortcuts. This rules out a linear deadline even at width two. The quadratic upper bound in [Note 161a](161a-merger-census.md) leaves a gap. The proof uses one finite certificate, described in full below. [Paper 287](https://rstation.ai/problems/collatz/papers/287) studies the minimum horizon under translation. Here we choose adjacent starts for which the first counted merger is late. Nothing in the argument forces these starts to diverge.

## 1. Which parity choices can be made?

Write $X,Y$ for the current sites, with counts $i,j$. When $i\ge j$ put
$$
d=i-j,\qquad D=3^dY-X.
$$
At equal counts $D=Y-X$. We call this a tie in counts. The first counted merger occurs at the first $(d,D)=(0,0)$.

After any fixed prefix of $t$ steps from adjacent starts, shifting both starts by $2^t v$ shifts the sites by $3^i v,3^j v$. Thus the next bit of the lift toggles both parities while preserving $D$. If $D$ is even we can choose either equal parity pair. If $D$ is odd we can choose either opposite pair. Every finite sequence of these choices is realized by positive adjacent starts, by taking a sufficiently large final lift. States here describe differences. A cycle of states need not be a cycle of integer orbits.

For $d>0$ the four updates are given below.

| Odd sites | New gap | New difference |
|---|---:|---:|
| Neither | $d$ | $D/2$ |
| Both | $d$ | $(3D+3^d-1)/2$ |
| $X$ only | $d+1$ | $(3D-1)/2$ |
| $Y$ only | $d-1$ | $(D+3^{d-1})/2$ |

The first three formulas also apply at $d=0$. At a tie the two labels can be exchanged.

## 2. Reaching arbitrary differences at equal counts

**Lemma.** Every positive integer $D$ is reachable as a tie difference from adjacent starts at cost $O(1+\log D)$ odd departures per path.

For a parity word $w$ with nine ones at dates $0\le a_1<\cdots<a_9<14$, set
$$
N=2^{14},\qquad M=3^9,\qquad c(w)=\sum_{s=1}^9 3^{9-s}2^{a_s}.
$$
The word gives $T^{14}(z)=(Mz+c(w))/N$. It occurs exactly when $Mz+c(w)\equiv0\bmod N$. Indeed each parity word specifies one starting residue by the odd-slope lift above, and this congruence also has a unique residue.

Here is the finite certificate. For every $2\le r\le M+1$ there are words $w_X,w_Y$ as above such that
$$
p=\frac{Nr+c(w_X)-c(w_Y)}{M}\in\mathbb Z,
\qquad 0<7|p|\le6r.
$$
The check enumerates the $\binom{14}{9}=2002$ words. For each ordered pair set
$$
r=2+\big((c(w_Y)-c(w_X))N^{-1}-2\bmod M\big),
$$
using the least nonnegative residue in parentheses. Mark $r$ if the division for $p$ is exact and the inequalities hold. All $19683$ representatives are marked. The accompanying Python function **certificate()** performs this whole check with integers.

Given $D\ge2$, write $D=r+kM$ with $2\le r\le M+1$ and $k\ge0$. The same words give a predecessor $P=p+kN$ satisfying
$$
MP+c(w_Y)-c(w_X)=ND,\qquad 7|P|\le6D,
$$
since $7N\le6M$. Also $P\ne0$. Otherwise the two words have the same starting residue, hence are identical and $D=0$.

By induction reach a tie with difference $P$, swapping labels if necessary. At this tie the common odd slope lets us place $X$ in any residue modulo $N$. Place it in the class for $w_X$. The displayed identity then puts $Y=X+P$ in the class for $w_Y$. The two words end at difference $D$ with nine more odd steps each. The base $|D|=1$ is immediate at the initial pair. The factor $6/7$ gives the stated logarithmic cost. A counted merger cannot have occurred earlier because it would persist.

## 3. A repeatable delay with one odd step per path

Fix $h\ge3$, put $m=2^h-3$ and take $d$ to be the least positive exponent with $3^d\equiv1\bmod m$. This exists and $d\le m$ since $m$ is prime to three. Set
$$
D_*=\frac{3^d-1}{m}.
$$
This is positive, even and prime to three. At $(d,D_*)$ one simultaneous odd step gives $2^{h-1}D_*$, since $3D_*+3^d-1=2^hD_*$. Now take $h-1$ simultaneous even steps. This returns to $(d,D_*)$ at cost one odd departure each. The gap stays positive throughout, so we may repeat the delay any finite number of times before the merger.

**Entry.** Work backwards from $(d,D_*)$. At gap $s>0$ and positive difference $A$ prime to three, choose $1\le k\le4$ such that
$$
B=(2^kA+1)/3
$$
is integral and prime to three. One of $k=1,2$ gives divisibility by three. If it also gives divisibility by nine, increasing $k$ by two changes the numerator from $0$ to $-3\bmod9$. From $(s-1,B)$ an odd step on $X$ alone followed by $k-1$ simultaneous even steps reaches $(s,A)$. Indeed $B$ is odd and $(3B-1)/2=2^{k-1}A$.

After $d$ backwards choices we have a positive tie difference at most $6^d D_*<18^d$ because $B\le6A$. Reach it by the lemma, then play the choices forwards. The entry costs $O(d)$ odd steps on each path.

**Exit.** While the gap is positive, halve both sites when $D$ is even. When it is odd take an odd step on $Y$ alone. The difference stays positive, and each run of halvings terminates. The gap decreases to zero after exactly $d$ odd steps on $Y$. The resulting tie difference is at most $3^d$ because halving decreases it and each other update averages it with a power of three at most $3^d$.

At a tie with $D>1$ halve both sites for even $D$. For $D\equiv1\bmod4$ take $X$ odd alone then $Y$ odd alone, giving $(3D+1)/4$. For $D\equiv3\bmod4$ reverse the order, giving $(3D-1)/4$. In each case the intermediate parities permit the second choice. Each operation reduces $D$ by a factor at most $4/5$. At $D=1$ the words $001$ on $X$ and $100$ on $Y$ give the first counted merger. The exit costs $O(d)$ odd steps on each path.

## 4. Spending the budget

With no repetitions the common final count is some $q(h)\le C d\le C2^h$ for an absolute constant $C$. For a large budget take
$$
h=\big\lfloor\log_2 J-\log_2\log_2 J\big\rfloor.
$$
Then $q(h)=O(J/\log J)<J$. Insert exactly $J-q(h)$ delays. The first merger now has count $J$ on both paths and takes at least
$$
h(J-q(h))\ \ge\ J\log_2 J-J\log_2\log_2 J-O(J)
$$
shortcuts, as claimed.

**Small example.** At $h=4$ we have $m=13,d=3,D_*=2$. A shorter entry is available. Use the following parity words, read left to right, with $X$ starting one above $Y$. A superscript means repetition of a word.
$$
\begin{aligned}
X&:\quad (10)^5\,0^8\, (1000)^b\,000000001,\\
Y&:\quad 0^{10}\,(1000)^2\, (1000)^b\,011001100.
\end{aligned}
$$
After 18 steps the pair is at $(3,2)$. For $b=2$ the starts $34179060736,34179060737$ first merge with equal counts at step $35$ at site $6527$, with eight odd departures each. The example illustrates the mechanism. The superlinear estimate uses growing $h$.

## 5. The ordinary clock

The first **ordinary** meeting with equal odd counts in these constructions occurs at $t+J-1$, where $t$ is the first counted shortcut meeting. The last pair of shortcuts has one odd and one even departure. If the pre-step sites are $X$ odd and $Y$ even then $3X+1=Y$. Thus the ordinary paths already agree with equal odd counts just before the common halving. An earlier such meeting is impossible. At equal ordinary dates and odd counts the numbers of halvings agree. If both paths are at shortcut boundaries this would be an earlier counted shortcut meeting. If either is waiting for the halving after an odd step, their common value is even and one more ordinary step puts both at a shortcut boundary. A meeting before $t+J-1$ would then give a counted shortcut meeting at most by ordinary date $t+J-1$, whereas the first one requires $t+J$ ordinary steps.

Run **python collatz/checks/slow-mergers.py** with assertions enabled. It checks all 19,683 cases and constructs actual starting integers by lifting one bit at a time. It then replays both the shortcut map and the ordinary map. The short entry in §4 and the general recipe at $h=4$ take different routes.

| Construction | Repetitions | Odd steps each | First counted shortcut meeting | First counted ordinary meeting |
|---|---:|---:|---:|---:|
| Short entry at $h=4$ | 2 | 8 | 35 | 42 |
| General entry at $h=4$ | 2 | 51 | 97 | 147 |
| General entry at $h=10$ | 1,000 | 3,042 | 13,272 | 16,313 |

The largest example starts at two consecutive integers of about 13,271 bits. A counted merger is stronger than a mere equality of sites. The argument only controls the first time both site and odd count match.
