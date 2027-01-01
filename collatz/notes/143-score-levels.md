# The scores at one arithmetic level

1 January 2027 · Working argument · [Exact checks](../checks/score-levels.js) · [Log](../LOG.md)

The full score sets in [Note 141](141-thin-scores.md) have the same order of covering number. Here we keep track of one more piece of information. If two paths meet, how many extra odd steps does one path take to get there?

At a fixed difference, the score set for arrivals at 1 is very small. At resolution $2^{-m}$ it needs only polynomially many intervals in $m$. On a hypothetical escape it would need exponentially many. There is also a distinction that just uses repeated removal of isolated points. Neither conclusion rules out escape.

## 1. Recovering the difference from the scores

Use $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. Multiply $3u/(3u+1)$ over the odd departures $u$ to get $Z(x)$. Consider two separate experiments.

* For starts reaching 1, stop on first arrival. Use anchor $y=4$. All such paths except those from 1 and 2 pass through 4. We take the tree ending at 4, which gives exactly the same scores, since the two omitted starts also have score 1.
* In **one** component $E$ of nonrepeating paths that eventually meet one another, take the infinite product and any fixed odd anchor $y$ prime to three. The product is bounded away from zero by [Note 107 §2](107-density.md). Such a component may not exist.

Here a unit is a positive integer prime to three. We retain unit starts, which stay units. Set
$$
 W(x)=x/Z(x),\qquad h(x)=\nu_3\big(Z(x)/Z(y)\big),
$$
where $\nu_3$ counts factors of three in the numerator minus those in the denominator. Before stopping we have
$$
 W(Tx)=3^{x\bmod 2}W(x)/2 .
$$
Taking the two paths to their meeting gives $W(x)/W(y)=2^t3^{-h(x)}$ with $t$ the difference of the two step counts and $h(x)$ the difference of the odd counts, both taken from $x$ minus from $y$. Indeed the $W$ ratio is a product of powers of two and three, and $x/y$ is a rational unit at three. This proves the score ratio is rational even if the scores themselves are irrational. The level $h$ falls by one on odd departures. Two odd units with equal scores coincide, since their ratio can have no prime factors other than two and three.

For example $5$ has score $15/16$ and level one. The unit $13$ goes to $20,10,5$ and then through 8 to 4, giving score $117/128$ and level two.

For comparison, the Plasma manuscript defines [escape levels by meeting times](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/odd_first_visits.tex#L261-L290) with the opposite sign and studies [extrema within levels](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/profile_endpoints.tex#L101-L178). Its [neighborhood theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1982-L2002) gives a stronger local version of the order of magnitude in Note 141 for finite targets. We focus here on the geometry at a fixed relative odd count.

## 2. What survives removal of isolated points

For an integer $a$ let $C_a$ be the closure of the unit scores with $h\le a$. For a closed set $C$ let $C'$ be the set of its accumulation points. Then
$$
                        C_a'=C_{a-1}.                              \tag{1}
$$

To see this, strip initial halvings to get an odd unit $v$, or stop at 4. Infinitely many odd unit predecessors are available,
$$
              w=(2^e v-1)/3,\qquad 2^e v\equiv4,7\pmod 9,\quad e\ge1 .
$$
Exactly two labels in every six consecutive labels work. Each new score is $Z(v)(1-1/(2^e v))$, approaching $Z(v)$ from below, with level raised by one. For $v=4$ these predecessors all reach 4 for the first time at the end of the indicated segment. This proves one inclusion by closedness. It also shows that $C_a$ equals the closure of just the scores of **exact** level $a$, by iterating the approximation a finite number of times for each lower level.

Conversely approximate any accumulation point by distinct actual scores, discarding the possible terminal score 1. Their first odd sites $w$ tend to infinity, since only finitely many scores come from bounded first odd sites. Their successors have levels at most $a-1$ and the score changes by at most $1/(3w)$. This proves (1).

For arrivals, $C_0=\{1\}$ and $C_{-1}$ is empty. Thus $a+1$ removals empty $C_a$ when $a\ge0$. For escape, every level occurs. The forward odd sites give levels tending to minus infinity and scores tending to 1. Furthermore all future odd sites of any start with $h\le a$ tend uniformly beyond every fixed bound as $a\to-\infty$, since each bounded site has a fixed level. On a distinct path with odd sites at least $B$, [Note 107 §2](107-density.md) gives $1-Z\ll B^{-\delta}$ for an absolute $\delta>0$ by summing reciprocals of the odd sites. Hence on escape
$$
          \bigcap_{k\ge0} C_a^{(k)}=\{1\},\qquad \{1\}'=\varnothing ,
$$
where the superscript denotes repeated application of (1). Each $C_a$ is countable, since the isolated points at each stage are countable. In particular a countable compact set can exhibit the large covering numbers below.

## 3. Arrivals at 1

Write $N_r$ for the least number of intervals of length $r$ covering a set. For each fixed $a\ge0$,
$$
               N_{2^{-m}}(C_a)\sim \frac{m^a}{3^a a!}.              \tag{2}
$$

Follow the inverse labels of §2 from $u_0=4$ to $u_1,\ldots,u_d$, writing $s_i=e_1+\cdots+e_i$. Direct substitution gives
$$
 Z(u_d)=\frac{3^d u_d}{4\cdot2^{s_d}}
       =1-\frac14\sum_{i=1}^d 3^{i-1}2^{-s_i}.                     \tag{3}
$$
The number of depth $d\ge1$ words with $s_d\le M$ is $M^d/(3^d d!)+O_d((1+M)^{d-1})$, uniformly even if we count legal labels from any unit root. For $d=1$ this is periodicity. For each next depth sum the preceding formula at $M-e$ over legal first labels $e$. The two out of six rule replaces the sum of the decreasing main term by a third of its integral with error of order its maximum. Depth zero has one word.

For the lower bound take depth $a$ and $M=m-3$. Different words give distinct starts by forward determinism to the first hit of 4. Their distinct scores lie on the grid of spacing $3^a/(4\cdot2^M)>2^{-m}$. For the upper bound take $M=m+O_a(1)$, with a sufficiently large positive constant. Cut each word just before its cumulative cost exceeds $M$. By (3) the remaining loss is at most $2^{-m}$ and always on the same side. One closed interval per retained prefix covers even the closure. Shorter depths have lower order, proving (2), with $a=0$ immediate.

There is an exact counting interpretation of the same leading term. For integer $m\ge0$ the starts at $W(x)=4\cdot2^m3^{-a}$ are precisely the depth $a$ endpoints of cost at most $m$ padded by $m-s_a$ initial halvings, i.e. multiplied by $2^{m-s_a}$. This statement concerns the tree ending at 4 and unit starts throughout. Negative levels are impossible here.

## 4. A single value of W on escape

For each fixed integer $a$, any $0<\beta<\log_2(3/2)$ and all sufficiently large integers $m$, we have
$$
 \#\{x\in E:3\nmid x,\ W(x)=W(y)2^m3^{-a}\}\gg_{y,a,\beta} 2^{\beta m}.       \tag{4}
$$
Every one of these starts has level $a$. Their scores are distinct and separated by at least $3^a2^{-m}/W(y)$. Allowing a constant number per interval, this gives lower box dimension at least $\log_2(3/2)=0.58496\ldots$ for each $C_a$.

Here is the inverse counting input. Set $H(b)=b\ln b-(b-1)\ln(b-1)$. For $b=2$ or $3$, and any sufficiently small fixed $\epsilon>0$, every odd unit root admits at least
$$
             \exp\big(B(H(b)-\ln3-4\epsilon)\big)                  \tag{5}
$$
legal unit words of $B$ inverse odd labels with cost at most $(b+3\epsilon)B$, for all sufficiently large multiples of a fixed integer. This uses the Skryl entropy construction in [Note 054 §1](054-reserve.md) followed by the stationary transfer and subblock count in [Note 050 §§2–3](050-abundance.md). Both $b$ exceed the entropy threshold in Note 054. The upper restriction on the mean in Note 050 is needed when converting the count to tilted minima in §1, a step we omit. To recall the rates, conditioning the random word on the initial unit costs at most $\ln 3$ per label. The stationary rule then has mean cost at most $b+\epsilon$ and conditional entropy at least $H(b)-\ln 3-\epsilon$. Concentration on fixed subblocks gives the simultaneous cost and information cutoffs of §3 there with probability at least half, giving (5). An alternative manuscript input is the Plasma [prescribed profiles theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/prescribed_histories.tex#L28-L82) with constant profile $1/b$, exponent zero, time $bB$ and odd count $B$.

Let $y_i$ be the $i$th odd successor of $y_0=y$ and $t_i\ge i$ its shortcut time. Then $W(y_i)=W(y)3^i2^{-t_i}$. Take $b=3$ and choose the largest admissible multiple $B\le(m-a)/(2+3\epsilon)$. At the root $y_{B-a}$ apply (5). For each resulting odd endpoint $u$ with total cost $s$,
$$
 W(u)=W(y)2^{s-t_{B-a}}3^{-a},\qquad
                     x=2^{m+t_{B-a}-s}u .
$$
The exponent in the last expression is nonnegative. Different words give distinct odd parts since a forward path determines all the gaps up to its $B$th odd successor. Thus the starts $x$ are distinct and have the required $W$. Letting $\epsilon$ be sufficiently small proves (4) because $(H(3)-\ln3)/(2\ln2)=\log_2(3/2)$.

## 5. When the box dimension reaches one

On escape put
$$
 B_j=\min\{v\in E:v\text{ an odd unit},\ h(v)\le a-j\},
 \qquad b_j=\log_2 B_j\quad (j\ge0).
$$
The minima tend to infinity by §2. Also $B_j\le B_{j+1}\le(3B_j+1)/2$ by taking an odd successor. In particular $b_j\le j\log_2(3/2)+O_{E,a}(1)$. Write $D_m=m^{-1}\log_2 N_{2^{-m}}(C_a)$. Then
$$
\begin{aligned}
 \limsup D_m=1 &\iff \liminf b_j/j=0,\\
 \liminf D_m=1 &\iff \limsup b_j/j=0 .
\end{aligned}                                                       \tag{6}
$$

For the lower bounds take (5) at $B_j$ with $b=2$ and $B=j$ along the allowed multiples. The resulting starts have level at most $a$. Pigeonhole their costs to one value $s$, losing a factor $O(j)$. At this cost their scores lie on a common grid with spacing at least $c\,3^j2^{-s}/B_j$, since $Z(B_j)$ is bounded below. With $\theta=\log_2 3$, at
$$
           m_j=\lceil(2-\theta+3\epsilon)j+b_j\rceil+O(1)
$$
we therefore have
$$
     \log_2 N_{2^{-m_j}}(C_a)
       \ge (2-\theta-4\epsilon/\ln2)j-O(\log j).
$$
Use a fixed large additive constant in $m_j$. Both $b_j$ and $m_j$ have bounded increments, also on the fixed progression for each $\epsilon$. A subsequence with $b_j/j\to0$ can thus be rounded to the progression. If the entire ratio tends to zero, monotonicity of covering number fills the bounded gaps in $m$. Let $\epsilon$ tend to zero and use $D_m\le1$.

For the other implications, there is a direct upper bound for any $j\ge1$,
$$
 N_{2^{-m}}(C_a)\ll 1+2^m B_j^{-\delta}
       +B_j\sum_{i=0}^j\binom{m+\lceil\theta j\rceil+3}{i}.          \tag{7}
$$
If all future odd sites stay at least $B_j$, use the interval at 1 from §2. Otherwise the first smaller odd site $v$ must occur before $j$ odd departures. From each such $v$ count inverse prefixes back to a start, ignoring initial halvings. The loss formula (3) now has factor $Z(v)/v$ in place of $1/4$ and starts at $Z(v)$. Cut immediately before the cumulative cost exceeds $M=m+\lceil\theta j\rceil+3$. The omitted loss is at most $2^{-M}\sum_{i=1}^j3^{i-1}<2^{-m}$. There are at most $\binom Mi$ choices of $i$ increasing cumulative costs, proving (7) by closed intervals.

At $m=16j+O(1)$ the last term in (7) is $O_{E,a}(2^{7j})$, using $\binom Mj\le(eM/j)^j$ and the bound on $B_j$. Thus whenever $b_j/j$ stays above a positive constant on a subsequence, $D_{16j}$ stays strictly below one there for large $j$. If it does so eventually, take $j=\lfloor m/16\rfloor$ for every large $m$. This gives the two converses.

## 6. Reproduction and the remaining problem

Run `node collatz/checks/score-levels.js` from the repository root. The script checks (3), the unit restrictions and forward first hits for all inverse words of depth through five and cost through 46. It also counts the starts in §3 directly at each clock from 0 to 14 and compares the 90 resulting counts with the inverse enumeration.

These tests concern the terminal tree. Equations (4) and (6) are mathematical implications under the assumption of an escape. There is no observed escaping path here. Even if an escape exists, these results concern scores grouped by their relative arithmetic levels. They do not distinguish the unrestricted closed sets by their covering order. The next issue is whether a positive exponential rate for the minima $B_j$ imposes a more precise upper bound on the number of possible starts.
