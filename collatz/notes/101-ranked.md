# Ranking the neighbors before the first arrival

1 January 2027 · Exact finite observations and a conditional limit theorem · [Code](../checks/ranked.js) · [Log](../LOG.md)

[Note 100](100-neighbor.md) left a hard case. When one path reaches 1, its neighbor can have many more odd steps, whether or not the neighbor will eventually finish. Here we ask whether the neighbor **used to have fewer** odd steps. Sorting the pair early gives a different sample.

The main conditional result concerns a string of parities collected on the other path. Even though the string grows longer, any escape would force **a single string at each sufficiently large scale to account for a positive fraction of the selected sample**. We have no upper bound that rules this out.

## 1. A finite experiment

Use $T(2a)=a$, $T(2a+1)=3a+2$. Let $J_i$ count odd departures before date $i$, and $\tau$ be first visit to 1, infinite on avoidance. Set
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad X=2^m,\quad
 N=\lfloor m/\gamma\rfloor,\quad n=\lfloor(m-m^{0.90})/\gamma\rfloor,
 \quad k=\lfloor\sqrt N\rfloor .
$$
For each integer $X\le x<2X$, take $x,x+1$, including the edge to $2X$. Use $m\ge7$.

1. At date $n$, name the path with **more** odd steps $H$ and the other $L$. Discard ties. Keep only gaps $q=J_n(H)-J_n(L)\ge\sqrt N/4$.
2. Select the pair if $n<t=\tau(H)\le N$. No answer beyond $N$ is needed.
3. Record $d=J_t(L)-J_t(H)$, positive for a reversal. Find the date $s$ maximizing
$$
                 R_i(L)=\frac{2^i}{L3^{J_i(L)}},\qquad 0\le i\le t.
$$
There is no tie since no positive power of 2 is a power of 3.
4. If $t-s\ge k$, accept the word of $k$ departure parities beginning at $s$ on $L$. Otherwise record a rejection. For an accepted word let $Z_m$ be the least positive starting value producing it. Set $Z_m=0$ on rejection.

All fractions below use **all selected pairs** as denominator, including rejections. The record date only needs counts, since $L$ cancels. For each accepted word every nonempty prefix of length $j$ with $b$ ones satisfies $3^b>2^j$. This follows by comparing $R_{s+j}$ with $R_s$.

Decoding gives $Z_m\in[1,2^k]$ congruent to $T^sL$ modulo $2^k$. Indeed adding $2^j$ to a start preserves its first $j$ bits and changes its site at date $j$ by the odd integer $3^{J_j}$. The two lifts therefore give opposite next bits, proving the parity bijection by induction.

## 2. Two facts before taking limits

**The range shrinks.** Suppose the departures of $L$ through date $n-1$ are distinct and at least $B=2^{20}$. Put $h=J_t(H)-J_n(H)$. Comparing the two paths gives
$$
 T^n L=\frac{L}{H}\frac{P_n(L)}{R_t(H)}
                     \frac{2^{t-n}}{3^{q+h}}
             <\frac{129}{128}\frac32\frac{2^{t-n}}{3^{q+h}},            \tag{1}
$$
where $P_n(L)=R_n(L)T^n L$. Use [Note 099](099-branches.md) for $P_n(L)<\exp(0.401)<3/2$ and $R_t(H)\ge1$. In particular any escape in the sample has a representative below $2^{1+N-n}=2^{O(m^{0.90})}$ on the same path. For all sufficiently large $m$ this is below $2^m$. So **the selection cannot directly capture a least escaping start** at those scales. The statistical argument concerns its larger predecessors.

**A long stretch costs odd steps.** If $L$ succeeds and $t-s\ge2$, then $t<\tau(L)$. Indeed after arrival the maximum is at the last occurrence of 1, since every score before first arrival is below 1 and each complete lap increases the score. Thus $d>0$ by [Note 100](100-neighbor.md). Moreover
$$
    T^s L=\frac{P_s(L)}{R_s(L)}
       \le\frac{P_s(L)}{R_t(L)}<\frac{15}{8}\frac{129}{128}\,3^d.
$$
Consequently $d\le12$ on a success forces $t-s<329$ by the local census, since $T^s L<B$ and $L$ has yet to arrive at $t$. Hence for $k\ge329$, an accepted word with $d\le12$ would certify an extra cycle. Escape is excluded by Note 100.

## 3. Conditional results and input

The limit arguments use the December 27 Plasma manuscript [L16115, (1)–(3)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index.md). We have not independently verified its full proof chain. We use its joint law on neighbors as in [Note 093](093-run-profile.md). No external delay record is needed here.

Let $e,c,p$ be the natural masses of escapes, paths entering cycles missing 1 and paths reaching 1. These sum to 1, since a nonrepeating integer path eventually leaves every finite set. A component consists of starts meeting at possibly different dates. The manuscript gives positive natural mass to every component, with total mass one.

**Count test.** The three selected fractions tend to the following limits.

| Observation at $t$ | Limiting fraction |
| --- | ---: |
| $d>0$ | $e$ |
| $-q\le 2d\le0$ | $c$ |
| $2d<-q$ | $p$ |

The first cut $d>0$ can be replaced by $d\ge13$ with the intervening fraction tending to zero. Thus a proof that the last fraction tends to 1 along an unbounded sequence would settle Collatz under the input.

**Word test.** For an escaping start $y$, define $Z_*(y)$ as the site at the global maximum of $R_i(y)$ over all dates. It exists since $R_i(y)\le \exp(0.401)/T^iy\to0$. Give every eventually periodic start the label zero. Let $w_z$ be the natural density of starts with label $z$.

We obtain convergence in total variation, with no summation cutoff on the decoded values,
$$
           \sum_{z\ge0}\big|\Pr_{\rm selected}(Z_m=z)-w_z\big|
                           \longrightarrow0,\qquad w_0=1-e.            \tag{2}
$$
In particular the acceptance fraction tends to $e$. If $M_m$ is the largest number of occurrences of any one accepted word divided by the number selected, set to zero if no word occurs, then
$$
                  M_m\longrightarrow\sup_{z\ge1}w_z .                \tag{3}
$$
Thus **absence of escape is equivalent to $M_m\to0$ along some unbounded sequence.** A zero peak cannot rule out another cycle. The middle count in the table addresses that separate question.

## 4. Why sorting works

Let $A$ denote never having equal sites **and** equal odd counts at a common date. With $n'=n-\lceil4m^{0.60}\rceil$, the cited input gives
$$
 \Pr(A)\sim\Pr(\text{no such match through }n')\sim
                    \frac{2L_{\rm fair}}{\sqrt{\pi N}},
 \qquad 1\le L_{\rm fair}<\infty.
$$
A match by $n'$ precludes selection since counts thereafter stay tied. The probability of a selected pair outside $A$ is therefore $o(1/\sqrt N)$.

Given $A$, sort the two coordinates $(2J_n-n)/\sqrt N$ as $v\le w$. The input gives limiting density
$$
              \sqrt\pi(w-v)\phi(v)\phi(w),\qquad v<w,
$$
where $\phi$ is the standard normal density. Any fixed finite label invariant under $T$ above a fixed cutoff gives two independent draws from its natural law in this limit, independent of the coordinates. This still holds after sorting, by symmetry of the two label draws. Jointly track finitely many labels by taking their product.

On a cyclic row of coordinate $r$, cycle entry date and count have the estimates
$$
 N+\frac{\theta r\sqrt N}{2\gamma}+o_{\Pr}(\sqrt N),\qquad
 \frac N2+\frac{r\sqrt N}{2\gamma}+o_{\Pr}(\sqrt N).                    \tag{4}
$$
The same estimates apply to the first visit through $K$ on either row, with the error probability including missed visits tending to zero as $m\to\infty$ then $K\to\infty$. These are the two versions of L16115 (3). On the standard cycle the first visit to 1 is within one step of entry.

Now $q=(w-v)\sqrt N/2$. Up to vanishing probability given $A$, selection means that $H$ reaches 1 and
$$
                        w\le0,\qquad w-v\ge1/2.
$$
The boundaries have zero limiting probability and $(N-n)/\sqrt N\to\infty$. Thus the selection probability given $A$ tends to $p$ times the integral of the sorted density on this region, strictly positive. All the conditional estimates survive this selection. The label on $L$ keeps its natural limiting law.

For a fixed cyclic component $C$ of $L$, let $u$ be its entry date, $P$ its least period and $\lambda_C$ its fraction of odd departures per lap. By (4),
$$
 t-u=\frac{\theta q}{\gamma}+o_{\Pr}(\sqrt N),\qquad
 J_t(H)-J_u(L)=\frac{q}{\gamma}+o_{\Pr}(\sqrt N).
$$
In particular $u<t$ with probability tending to one. Counting whole laps and an error of at most $P$ gives
$$
                \frac d q\longrightarrow
                     -\frac{1-\theta\lambda_C}{\gamma}
                  \quad\text{in probability}.
$$
The limit is $-1$ for the standard cycle. For any other cycle every site is at least $B$, so the log product over one lap gives
$$
       0<1-\theta\lambda_C\le\frac1{3B\ln2}<\gamma/2.
$$
This places the limit strictly inside the middle range. First keep finitely many cycles and then let their omitted mass go to zero. On escape $d\ge13$ deterministically by Note 100. This proves the count test.

## 5. Recovering the record site

On a fixed cyclic component, pre-entry scores are bounded uniformly. For the standard cycle use Note 099 before first arrival. Otherwise all pre-entry sites are distinct and high, giving the same bound $\exp(0.401)$ for their products. At entry the score is at least the reciprocal of the largest cycle site. Every complete lap increases it by a fixed factor greater than 1. Since $t-u$ tends to infinity in probability, the maximizing date is within the final lap with probability tending to one. Thus rejection occurs with probability tending to one on each such component. Truncate the list of cycles as before.

On escape let $u$ now be first entry through $K$. Applying the date estimate to this visit, the available time $t-u$ is at least
$$
            \frac{\theta}{4\gamma}\sqrt N+o_{\Pr}(\sqrt N),
                \qquad \theta/(4\gamma)>1.9
$$
in the successive-limit sense of (4). Fix $K$ large to make the errors small. At date $u$ the score is at least $1/K$. The actual global maximizing site is at most $K \exp(0.401)$ since the whole escaping path has bounded product. The maximizing date either precedes $u$ or occurs within a bounded number of steps after $u$. Indeed each of the finitely many escaping entry sites through $K$ has a finite date of maximum on its own tail, and the earlier prefix multiplies all tail scores by the same constant. Thus with arbitrarily high limiting probability on this event the global maximum has already occurred by $t-k$, and $2^k>K \exp(0.401)$. Decoding recovers the actual site. This uses no bound on how far any one escape has climbed by a prescribed date.

Consequently $Z_m$ differs from $Z_*(L)$ with probability tending to zero on the selected pairs, and the latter labels are tight. For each fixed $z>0$, membership in $\{Z_*=z\}$ is invariant above $z$. Deleting a first site $x>z$ cannot remove a maximum at $z$. Conversely if the remaining path has its maximum at $z$, the score there in the full path is at least $1/z>1/x$, beating the deleted site. The zero label is invariant everywhere. The finite-label law therefore gives the natural densities $w_z$ and pointwise convergence. Tightness gives $\sum_z w_z=1$ and convergence in the sum in (2), by keeping a finite set and bounding the two tails. As decoding is a bijection on words of length $k$, (3) follows.

## 6. Exactly which words can persist?

For the quantitative statements here we also use the Plasma [lower](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L846-L860) and [upper](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L952-L976) bounds on tilted landing masses. Write $M=\sup_{z>0} w_z$. For $z>0$,
$$
 w_z>0\quad\Longleftrightarrow\quad
       3\nmid z\quad\text{and}\quad 3^{J_j(z)}>2^j\quad(j=1,2,\ldots).   \tag{5}
$$
In that case $w_z\ge c_0/z$ for an absolute $c_0>0$. Moreover
$$
                         M\le e\ll M^{1/42}.                           \tag{6}
$$

Indeed, a global record requires the strict inequalities on every subsequent prefix. Multiples of three have only doubling predecessors and zero visiting density. Conversely the inequalities force every later site above $z$ and preclude periodicity, since repeated laps would make the score unbounded. Thus $z$ is a head in the terminology of [Note 044](044-heads.md). Every start whose earliest minimum of $2^{j/16}T^j x$ lands at $z$ has every earlier site strictly larger than $z$. Its score at $z$ beats all earlier scores, as the numerator $P_j$ is nondecreasing. The strict inequalities at $z$ ensure that all later scores are smaller. The lower landing bound now proves (5) and the mass estimate.

When $M>0$, almost every escaping start in the density sense has a positive-mass label $z$, since their masses sum to $e$. Each such $z$ is at least $c_0/M$. At every date on that path,
$$
       \frac1{T^i x}\le R_i(x)\le \exp(0.401)/z .
$$
So its tilted landing site is at least $\exp(-0.401)c_0/M$. The upper landing bound gives mass $O(1/y)$ per tilted label $y$. The reciprocal tail in [Note 044 §2](044-heads.md) sums these bounds to give (6), enlarging the constant for small cutoffs. The case $M=0$ follows from (2). All these conclusions concern limiting frequencies. No finite rate of approach is claimed.

## 7. Finite checks

Run **node collatz/checks/ranked.js**. It certifies the two floor choices by rational bounds on logarithms and integer powers, compares record scores by powers of 2 and 3, and enumerates the parity dictionary for the short observed lengths. Direct example replays use arbitrary-precision integers. The code makes no simulated assumption about an infinite trajectory.

| $m$ | $n,N,k$ | Selected | $d>0$ | Middle | $2d<-q$ | $d\ge13$ | Accepted | Largest word count |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 12, 57, 7 | 626 | 284 | 156 | 186 | 0 | 216 | 76 |
| 16 | 18, 77, 8 | 7,100 | 2,976 | 1,933 | 2,191 | 0 | 2,110 | 674 |
| 18 | 21, 86, 9 | 27,922 | 11,928 | 7,351 | 8,643 | 2 | 7,895 | 2,424 |
| 20 | 24, 96, 9 | 115,515 | 48,938 | 30,246 | 36,331 | 18 | 31,142 | 9,467 |

At $m=20$ one of the longest observed stretches in this search occurs on $L=1\,370\,768$ at $s=6$. At date 24 it trails $H=1\,370\,767$ by three odd steps. When $H$ reaches 1 at date 95, $L$ is at $13\,202\,189$ with **15 more** odd steps. Its accepted word is 111111110. It arrives at 1 at date 195.

For a separate example at $m=39$, use $H=1\,008\,133\,956\,391$ and $L=H-1$. At $n=57$ the odd counts are 34 and 29. At $t=143$ they are 65 and 89. The record is at date 66 and the neighbor is at $263\,039\,242\,106$ at the stop. Despite $d=24$ and the 77-step stretch, it arrives at 1 at date 308. Only this example was checked at height 39.

**What remains.** The two examples pass both the large-gap and long-stretch checks. Neither observation certifies escape at a finite height. To exclude escape via (3) we need an upper bound on the largest multiplicity of a single word, relative to all selected pairs, along unbounded heights. Treating the parities after the record as new fair bits is unjustified. The date itself was chosen using the subsequent bits.
