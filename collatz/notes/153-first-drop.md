# When does a large drop first occur?

1 January 2027 · Conditional asymptotics · [Checks](../checks/first-drop.js) · [Log](../LOG.md)

**Follow-up.** [Note 155](155-entropy-split.md) gives a stationary-process proof of the weighted inverse-block estimate cited below. That argument is also open to review.

Start at a positive odd $x$. Go from each odd value to the next by tripling, adding one and removing all factors of two. Write the resulting sequence as $x=x_0,x_1,\ldots$. We charge a little extra for each step of waiting. Given $d>0$ and $H>0$, set
$$
       \tau_H=\min\{k\ge1:\log_2(x/x_k)\ge H+dk\},
$$
with value infinity if there is no such step. This is a drop by a factor **at least** $2^H$ with an additional factor of $2^d$ per odd step. All logarithms below are binary.

Choose the starting odd integer with probability proportional to $x^{-p}$ for fixed $p>1$. For example, at $p=2$ and $d=1/5$ our prediction under the inverse estimates below is
$$
 \Pr(\tau_H<\infty)=2^{-1.361758226\ldots H+o(H)},\qquad
 \tau_H/H\ \longrightarrow\ 0.987942178\ldots
      \quad\text{in probability conditional on a hit}.
$$
The clock is the count of odd departures. The example is a statement about a weighted experiment as $H$ grows. It does not give the time to reach 1 from an arbitrary integer.

We obtain the same exponents inside **any** single component of paths that eventually meet, including the component of 1. This is a limitation as well as a result. Even an escaping component would have paths with the same weighted statistics of large drops. Restricting the experiment to a fixed difference of odd counts introduces an additional rate that could matter for the [visitor problem](146-visitor-rates.md).

## 1. The laws

Use the following functions from [Note 151](151-level-mass.md).
$$
 \theta=\log 3,\quad P(s)=\theta(s-1)-\log(2^s-1),\quad
 B(q)=q\log q-(q-1)\log(q-1).
$$

Consider two experiments.

* **Ordinary.** Use the distribution above on all odds or restrict and renormalize it on one component. Write $M(A)$ for the probability of an event $A$ and take $\chi=0$.
* **By level.** Suppose there is an escaping component. Fix an odd anchor there. For each odd $x$ in this component, let $r(x)$ be the number of odd steps to a common meeting minus that number from the anchor. This includes multiples of three. Set
$$
 W(x)=x\prod_{j\ge0}\left(1+\frac{1}{3x_j}\right),\qquad
 S_R=\sum_{r(x)=R}W(x)^{-p}.
$$
At each integer $R\ge1$ use the probability $\Pr_R$ proportional to $W^{-p}$ on that level. Set
$$
 M(A)=\sup_{R\ge1}\Pr_R(A),\qquad
 \chi=\lim_{k\to\infty}\frac1k\log\sup_{R\ge1}\frac{S_R}{S_{R+k}} .
$$
Here $M$ is an upper envelope of probabilities. We prove existence of the limit below.

**Exact date.** For integers $k$ with $k/H\to a>0$, put $q=\theta+d+1/a$. If $q\ge2$, then
$$
 \boxed{\displaystyle
    \lim_{H\to\infty}\frac{\log M(\tau_H=k)}H
             = a\,[B(q)-\theta+\chi]-p(1+da).}                    \tag{1}
$$
This part needs no relation between $d$ and $\chi$.

**Eventual hit.** Suppose $(p-1)d>\chi$, automatic in the ordinary experiment. Let $s_*$ solve
$$
       P(s_*)+\chi=(p-s_*)d,\quad 0<s_*<1,\qquad
       q_*=\frac1{1-2^{-s_*}},\quad a_*=\frac1{q_*-\theta-d}.
$$
Then
$$
 \boxed{\displaystyle M(\tau_H<\infty)=2^{-(p-s_*)H+o(H)}.}         \tag{2}
$$
For every fixed $\epsilon>0$, the mass of hits with $|\tau_H/H-a_*|\ge\epsilon$ is smaller than (2) by an exponentially small factor in $H$. This implies conditional concentration in the ordinary experiment and for levels whose hit probabilities are within a factor $2^{o(H)}$ of the supremum. A statement for every individual level does not follow.

**Dependencies.** The upper bound for fractional powers uses [Note 145 §3](145-width.md) and its [Plasma L14301 manuscript input](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof.md). The lower bound uses the inverse entropy construction associated with [Skryl's inverse cost work](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), as developed in [Notes 050](050-abundance.md), [054](054-reserve.md) and [145 §5](145-width.md). These are working deductions subject to those inputs. The checks below do not verify the asymptotics.

## 2. Preparation at a specified level

An inverse label $e\ge1$ at a unit $u$ (an integer prime to three) gives $(2^eu-1)/3$ whenever integral. A list of $k$ labels with total $t$ has gain $G=3^k2^{-t}$. In the escaping case its odd endpoint $x$ has $W(x)=W(u)/G$ by the product formula. This product converges by [Note 107 §2](107-density.md).

Each $S_R$ is positive and $\sum_{R\in\mathbb Z}S_R\le\sum_{n\ge1} n^{-p}$. Indeed the forward path supplies units at all sufficiently negative levels, and unit predecessors exist indefinitely. The unit share of $S_R$ is bounded below uniformly. Group all sites by the next odd unit. The total multiplier per parent is at most $\sum_{e\ge1}(3/2^e)^p$, whereas some label among 1 through 6 produces a unit and contributes at least $(3/64)^p$. This also gives a uniform upper bound on $S_R/S_{R+1}$ by summing over the unit share at $R$.

Let $C_k=\sup_{R\ge1} S_R/S_{R+k}$. It is submultiplicative and $C_k\ge1$ since $S_R\to0$. This proves existence and finiteness of $\chi\ge0$. In particular for each $\eta>0$,
$$
    2^{\chi k}\le C_k\ll_\eta 2^{(\chi+\eta)k},\qquad
    \frac{S_{R-k}}{S_R}\ll_\eta 2^{(\chi+\eta)k}\quad(R\ge1).       \tag{3}
$$
For $R-k<1$ use the finite sum over all levels to bound the numerator and compare $S_1$ to $S_R$ by $C_{R-1}$, taking $C_0=1$.

At $p=2$, [Note 146 §§2 and 4](146-visitor-rates.md) implies
$$
          0\le\chi\le2(\kappa-\theta)=0.1136632401\ldots,
               \qquad B(\kappa)=\theta,\quad\kappa>1 .
$$
In that note the anchor minimizes $(W(x),x)$ and the masses have an extra common factor. With that anchor we may also compute $\chi$ by using the visitor probabilities $p_R$ in the ratios, because the two sequences agree up to bounded factors. For $d=1/5$ this gives a range from approximately 1.21891 to 1.36176 for the exponent in (2). It does not identify the actual value of $\chi$.

## 3. An upper estimate at first crossing

Let $\tau_H=k$ and $u=x_k$. For $0\le j<k$,
$$
    x_j>2^{d(k-j)}u,\qquad
    \frac{x}{u}=\frac{1}{G\,C},\qquad
    C=\prod_{j<k}\left(1+\frac{1}{3x_j}\right)
      \le \exp\!\left(\frac{1}{3u(2^d-1)}\right).                    \tag{4}
$$
The first inequality follows by comparing the failed earlier tests with the hit, using $H>0$ at $j=0$. The middle identity comes from multiplying the odd steps. It holds on every suffix with its own gain and product. Consequently every nonempty reverse prefix has gain below one and $G\le 2^{-H-dk}$. For the ordinary experiment, $x^{-p}\ll_{p,d} u^{-p}G^p$. For the level experiment the corresponding $W$ identity is exact.

Call reverse paths with all prefix gains below one strict. Uniformly at a unit root, for each fixed $0<s\le1$,
$$
               \sum_{\text{strict, } k\text{ labels}}G^s
                            \le2^{P(s)k+o(k)}
$$
by [Note 151 §§3–4](151-level-mass.md), allowing the final endpoint to be a nonunit. Use $G^p\le2^{-(p-s)(H+dk)}G^s$ and sum over roots. In the ordinary experiment $\sum u^{-p}$ is finite. By level, insert (3) since the roots are at $R-k$ and divide by the mass at $R$. In either case, for every $\eta>0$,
$$
 M(\tau_H=k)\ll_{s,\eta}
                 2^{-(p-s)H+[f(s)+\eta]k},\qquad
 f(s)=P(s)+\chi-(p-s)d .                                           \tag{5}
$$
The implied constant may depend on the fixed experiment. Take the two errors in the level ratio and strict sum smaller than $\eta/2$.

When $q=\theta+d+1/a\ge2$, take $s=\log(q/(q-1))\le1$. The identity
$$
                   B(q)-\theta=s(q-\theta)+P(s)
$$
gives the upper half of (1) by letting $\eta$ decrease.

## 4. Hitting on the specified step

For a fixed $b>\kappa$ and any small tolerance $\epsilon>0$, sufficiently long fixed blocks of $L$ inverse labels are available uniformly at every odd unit. There are at least
$$
                    2^{L(B(b)-\theta-O_b(\epsilon))}
$$
choices ending at units with cost in $(b\pm\epsilon)L$. This is the block statement of Note 145 §5. To see why the same argument applies outside its stated application range $[2,3]$, Note 054 constructs its finite-cap law for every $b>\kappa$. Its mean approaches $b$ and its entropy per label approaches $B(b)$ before conditioning on the root. The mean lower bound also follows from the entropy bound $B(\text{mean})$ per label. Conditioning on the first $n+1$ ternary digits loses at most $\theta n$ bits with the first digit fixed. The closing step, small stationary mixture and uniform subblock estimates of Note 050 §§2–3 use only fixed finite caps, positive entropy surplus and arbitrarily small tolerances. These apply for each fixed $b>\kappa$ separately. No uniformity in unbounded $b$ is needed here.

Fix $k/H\to a$, $q=\theta+d+1/a\ge2$. Choose a small $\epsilon>0$ with $q-\epsilon>\kappa$ and $q-\theta-d-2\epsilon>0$. In the ordinary experiment take one nonperiodic odd unit $u$ in the specified component, or take 5 for the full experiment. Such a unit exists in any component. After one odd step we have a unit, with infinitely many odd unit predecessors, at most one of them on a cycle.

Build paths backwards from $u$ as follows.

1. Choose an initial inverse label between $\lceil 2\epsilon k\rceil$ and $\lceil 2\epsilon k\rceil+5$ ending at a unit.
2. Fill the remaining $k-1$ labels with the blocks above at $b=q-\epsilon$ and tolerance $\epsilon/4$. Use unit labels of cost at most six for the bounded remainder.

The long initial inverse label is the **last** forward gap. This placement is important. Any proper forward prefix of $j$ gaps has total cost at most $(q-3\epsilon/4)j+O_\epsilon(1)$ by the complete blocks and at most a bounded partial block and remainder. Thus
$$
       \log(x/x_j)-dj\le(q-\theta-d-3\epsilon/4)j+O_\epsilon(1)<H
$$
for all $j<k$ and large $k$, since $H=(q-\theta-d)k+o(k)$. The full cost lies between $(q+3\epsilon/4)k-O_\epsilon(1)$ and $(q+5\epsilon/4)k+O_\epsilon(1)$. There are no repeats up to $u$ since $u$ is nonperiodic. Therefore the log correction $\log C$ in (4) is $O(\log(k+1))$ even without knowing it is a first crossing, by summing reciprocals of $k$ distinct positive integers. So the full path crosses and its first crossing is exactly $k$.

There are at least $2^{(B(q)-\theta-O_q(\epsilon))k-O_\epsilon(1)}$ distinct endpoints, by continuity with bounded derivative near $q$ and forward determinism. Each has weight at least $u^{-p}2^{-p(q-\theta+5\epsilon/4)k-O_{p,\epsilon}(1)}$ in the ordinary experiment before normalization.

By level, choose $r\ge1$ with $S_r/S_{r+k}\ge C_k/2$. Use **every** odd unit on level $r$ as a root. They are all nonperiodic. At fixed $k$ the constructed families are disjoint since the endpoint has a unique $k$th successor. Use the same weight lower bound with $W(u)$ in place of $u$, sum over roots and divide by $S_{r+k}$. The unit share and (3) give the additional factor $\gg 2^{\chi k}$. Letting $\epsilon$ decrease proves the lower half of (1).

## 5. The time of the drop

The function $f$ of (5) is strictly convex, tends to infinity at zero and has $f(1)<0$ when $(p-1)d>\chi$. Its unique zero in $(0,1)$ has
$$
               f'(s_*)=\theta+d-q_*<0 .
$$
Thus $a_*>0$. For any $s$ just above the zero, choose $\eta<-f(s)$ positive and sum the geometric bound (5) over all $k$. Sending $s$ down to $s_*$ gives the upper bound in (2). For the lower bound use (1) at $a_*$, where $q=q_*>2$ and the identity following (5) yields the matching exponent.

For the concentration assertion consider the exponent per $H$ in (5) at $k/H=z$, ignoring $\eta$ for the moment. It is $s-p+zf(s)$. At $s=s_*$ it has derivative $1-z/a_*$. For $z\le a_*-\epsilon$, take $s$ slightly below $s_*$ to get a strict uniform improvement, then choose $\eta$ small. There are $O(H)$ such dates. For $z\ge a_*+\epsilon$ take $s$ slightly above $s_*$ and choose $\eta$ small enough that the exponent still has negative slope in $z$ and is strictly improved at the left endpoint. The remaining dates sum geometrically. This proves the exponential concentration without an assumed bound on possible crossing times.

## 6. Reproduction and limits

Run **node collatz/checks/first-drop.js**. The script tests seven thresholds on all 20,001 positive odd starts through 40,001 with $d=1/5$. It compares integer fifth powers, stopping at 1 since no later hit can arise. The tests produced 92,169 hits in 140,007 trials, 11,943 first hitting at 1. They checked 998,237 suffixes in (4). A separate inverse test checked disjointness of 42,752 endpoints. Floating-point tests of the calculus cover 180 parameter choices.

The finite trials are unweighted checks of the proof steps. They do not estimate the limiting probabilities. The remaining level question is whether $\chi$ can be positive for a genuine escaping component and, if so, how its value is restricted by the same component’s pattern of smaller visitors.
