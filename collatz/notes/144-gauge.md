# An exact Hausdorff gauge for the score set

1 January 2027 · Working proof · [Exact checks](../checks/gauge.js) · [Log](../LOG.md)

[Note 141](141-thin-scores.md) asks what happens if we cover the scores with intervals of **different** sizes. With equal sizes $r$, we need on the order of $1/(r\sqrt{\log(1/r)})$ intervals. It turns out that using several sizes really helps. The correction to the equal-size estimate involves a third logarithm.

## 1. Statement

Use $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$, and $J_i$ for the number of odd departures before time $i$. The score $Z(x)$ is the product of $3w/(3w+1)$ over the odd departures $w$. Take the closure $S$ of the scores in any of these experiments.

1. Stop at first arrival at a fixed nonperiodic target $v$ prime to three, using only starts arriving there. Nonperiodic means $T^i v\ne v$ for $i>0$.
2. Take the infinite product on one component of escaping paths that eventually meet, or on all escaping paths together if there are any.
3. Use all positive starts and stop on reaching 1, taking the infinite product otherwise.

For small $r>0$ set
$$
 m=\log_2(1/r),\qquad f(r)=r\sqrt{m\ln(2+\log_2 m)},\qquad
 g(r)=r\sqrt m .
$$
The Hausdorff measure $\mathcal H^f$ uses the infimum of the sums $\sum_j f(|I_j|)$ over countable interval covers with every length at most $\eta$, followed by the limit as $\eta$ decreases to zero.

**Claim.** In each experiment,
$$
                0<\mathcal H^f(S)<\infty,\qquad \mathcal H^g(S)=0.   \tag{1}
$$
The second assertion follows from the first by $g/f\to0$. The result concerns the closure, since the realized scores by themselves are countable. It is conditional on existence in the escape case.

We prove (1) for the first two experiments. For the third use $v=4$ as in Note 141, together with the closed set for all escapes if present, and possibly the point 0 from other cycles. An infinite product along any cycle vanishes.

The lower estimate is [Note 139 §4](139-reciprocal-law.md). The main work here is the upper estimate. We show that at widely spaced resolutions the distribution of scores repeatedly places unusually large mass inside small intervals. We also need a localized covering bound, since a set missed by almost every start might itself have large Hausdorff measure. For comparison, the Plasma manuscript treats [terminal score measures](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L535-L584) with gauge $r(1+\ln(1/r))$ and [neighborhoods at one scale](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1982-L2002).

## 2. The density measure

Call the chosen family of starts $F$. Write $S_0$ for the closure using units, i.e. starts prime to three. The difference $S\setminus S_0$ is countable. After removing initial halvings, any odd nonunit $w$ has a unit successor with score differing by at most $1/(3w)$. Bounded odd parts give only finitely many scores. In the terminal experiment stripping stops at $v$ if necessary.

Write $\nu(I)$ for the natural density among all positive integers of $x\in F$ with $Z(x)\in I$. It is a finite atomless measure on intervals, supported on $S_0$. For some $\delta>0$ we have, at all sufficiently small $r$,
$$
 \nu([z-r,z+r])\gg r\quad(z\in S_0),\qquad
                    \nu(I)\ll |I|^\delta .                           \tag{2}
$$
Constants may depend on the family. We use $W=x/Z(x)$ and
$$
 2^{-48}\le Z(x)\le1,\qquad W(T^ix)=3^{J_i(x)}2^{-i}W(x)
$$
up to the stopping time. These statements for escape follow from [Note 139 §§1–6](139-reciprocal-law.md) and [Note 141 §2](141-thin-scores.md), including the closed union case.

For clarity, here are the details extending the density proof to a fixed terminal. Fix the rational tilt $d$ of Note 139. A strict coefficient arrival at $u$ has every nonempty suffix of length $i$ with $k$ odds satisfying $2^i/3^k>2^{di}$. By Note 139 §§2–4, the number of such starts through $Y$ is $O(Y/u)$, and at a unit $u$ their density is $\asymp1/u$. Their scores lie in $[Z(u)-C_d/u,Z(u)]$. Their density measure on an interval of length $l\le1/u$ is
$$
                    O(l(1+\ln(1/(ul)))) .
$$
The same proof applies because every segment arriving at any $u\in F$ has distinct sites and cannot have stopped earlier. Indeed, a repeated site before the hit would put $v$ on a cycle. The strict measure at a unit is positive and vanishes on $\mathcal H^f$-null sets by (9) of Note 139. This proves the positive part of (1) by choosing a unit in $F$.

Assign each start to the site $u$ maximizing $2^{(1-d)i}/3^{J_i}$ through the hit, including time zero and the hit. There are no ties and the assigned starts are precisely the strict arrivals to sites whose subsequent ratios stay below 1 until stopping. For $2^s\le u<2^{s+1}$ with $s$ large, these sites have at least $s$ steps left, since hitting earlier would give $v\ge u2^{-ds}$. Thus $J_s(u)>(1-d)s/\log_2 3$. The threshold fraction exceeds one half. The parity bijection and a binomial tail give $O(2^{(1-\delta)s})$ such sites for some $0<\delta<1$. This summable reciprocal tail and the finite counting bound justify adding their interval limits. Summing the preceding interval estimates above and below $1/l$ by octaves proves the upper part of (2). The lower part and support assertion are exactly the unit argument in Note 141 §2. This construction uses natural density only on finite unions of intervals.

## 3. Tests on the first few binary digits

Let $X=2^m$ with large integer $m$, $I$ any finite union of intervals and $I^r$ its closed $r$-neighborhood. Write $P_Y(I)$ for the number of family starts in $[Y,2Y)$ with score in $I$, divided by $Y$. A test $A$ on the bottom $j$ binary digits accepts a fraction $p$ of residues. Write $P_X(A,I)$ when imposing this test as well. For some fixed small $\lambda,c_0>0$ and $j\le\lambda m$, put $r_m=2^{-c_0m}$. We claim, uniformly in the test and in the number of intervals,
$$
\begin{aligned}
 P_X(A,I)&\ll p\big(\nu(I^{r_m})+m^{-4}\big),\\
 P_X(A,I^{r_m})&\ge c p\big(\nu(I)-C m^{-1/2}\big).
\end{aligned}                                                       \tag{3}
$$
The estimates hold with any smaller positive $c_0$ as well.

**A digit lemma.** On a fair parity word of length $n$, put $K=J_n$ and $T^nz=3^Kz/2^n+U$. Read ternary digits of $U$ from the low end, inverting powers of two. Write $[U]_i$ for the low $i$ digits. Uniformly for $k\le c_1 n$, the joint law of $K,[U]_{K+k}$ changes in total variation by $O(n^{-6})$ if the last $k$ digits are replaced by independent uniform digits. Here $c_1$ is an absolute positive constant which can be very small.

To verify this, use $I(n,s)$ of [Note 106 §4](106-layer.md), the mean squared conditional character of digit $K+s$ given $K,[U]_{K+s-1}$. The entropy argument there gives
$$
                 \sum_{s=1}^{3b} I(64b,s)\ll\log(b+2).
$$
Indeed for $K\le36b$ these positions are within the first $40b$ digits, and the complementary probability is $O(1/b)$. Split a word of length $n$ into blocks of lengths $b,b,64b,n-66b$ with $b=\lfloor n/66\rfloor$. Reveal all counts and, for each block, its own low offset digits through position $p_i+k_i+s-1$, where $p_i$ precedes that block in odd count and $k_i$ is its own count. The offset sum of Note 106 shows this determines the global conditioning data. The next character is a known phase times the product of independent next characters or their conjugates. Jensen's inequality and dropping factors two and four give, for $1\le s\le b$,
$$
             I(n,s)\ll b^{-1/2}\log(b+2)\, I(b,s).
$$
Indeed the third factor is averaged at positions $s+k_1+k_2\le3b$, and $k_2$ has maximum atom $O(b^{-1/2})$. Iterate a fixed 40 times, choosing $c_1$ so $s$ stays admissible all the way down for large $n$. The resulting square roots are $O(n^{-9})$. For a ternary digit the absolute character controls distance from uniform by Fourier inversion. Cauchy–Schwarz and replacing digits from the last backwards prove the lemma.

**Exact output after a block.** Condition on $x=2^j z+c$ in the octave, $0\le c<2^j$. Write
$$
 k=J_j(c),\quad q=3^k,\quad C=T^jc,\quad y=T^jx=qz+C,\qquad 0\le C<q.
$$
The last inequality follows by evaluating at $c-2^j$, which stays negative. Compare $y$ with an unrestricted uniform integer in $[Y,2Y)$, $Y=q2^{m-j}$. The unrestricted law simply mixes the $q$ choices of $C$ uniformly.

Take $n=\lfloor m/2\rfloor$, $D=2^n$, and split $z$ into full blocks $[bD,(b+1)D)$. For each fixed $C$ the parity word from $y$ of length $n$ is fair because $q$ is odd. Given $K,U$ from that word, the output $T^n y$ is the unique integer in
$$
              [bq3^K,(b+1)q3^K)
$$
congruent to $U+3^KC/2^n$ modulo $q3^K$. For the bounds, subtract $bqD$ and $(b+1)qD$ respectively from $y$. These preserve the word and give a nonnegative and a negative input. Both signs persist. Thus the prediction here is exact, even at the two edges.

For fixed $K,[U]_K$, adding $3^K C/2^n$ permutes the next $k$ digits and makes them uniform when $C$ is uniform. With $\lambda$ sufficiently small the digit lemma applies, so the pair $(T^n y,K)$ under each fixed $C$ differs from the unrestricted law by $O(m^{-6})$ in total variation. All sites along the two initial segments of length at most $j+n$ are at least $2^{m-j-n}$, giving total score change at most $O(m2^{-(m-j-n)})$. There is no early hit of the fixed terminal for large $m$, and membership is determined by the final site in either experiment. Consequently the conditional score probabilities are bounded above by $P_Y$ on slightly enlarged sets plus $O(m^{-6})$, and conversely, with the same enlargement.

**Comparison with the density.** For $Y$ as above,
$$
 P_Y(I)\ll \nu(I^{C'/\sqrt Y})+Y^{-1/2},\qquad
 \nu(I)\ll P_Y(I^{C'/Y})+m^{-1/2}.                                  \tag{4}
$$
For the first bound group the integers by their initial number $i$ of halvings. Discard those with odd part below $\sqrt Y$ at total cost $O(Y^{-1/2})$ by geometric summation. In the rest, for each fixed $i$ the odd parts $w$ are distinct in a band $[V,2V)$ with $V=Y/2^i\gg\sqrt Y$. Their immediate successors $Tw$ are distinct units with scores within $O(1/V)$ of the given scores. Strict coefficient arrivals at each successor contribute density $\gg1/V$ in the enlarged set. Their overlap is bounded absolutely. If two such targets are visited by a start as strict arrivals at times differing by $l>0$, the earlier $W$ is greater than $2^{dl}$ times the later $W$. Within a factor-two band these $W$ ratios are bounded by $2^{49}$. Thus at most a fixed number can occur. This proves the required bound per $i$ with factor $2^{-i}$ after dividing by $Y$. Sum over $i$.

For the second bound use the folding argument of [Note 141 §5](141-thin-scores.md) with cutoff $Y$. We give the details relevant to uniformity in $I$. At the first site at most $Y$, look back and pick the earliest minimizer $u$ of $2^{di}T^ix$ through that hit. Then $u>Y/2$ for starts above $Y$, its incoming path is strict, and $Z(u)$ is within $O(1/Y)$ of the initial score by summing the geometric reciprocal bound. The upper density cost per $u$ is $O(1/u)$, valid even for a sum over infinitely many $u$ by the finite count in §2. The no-hit alternative costs exponentially little in $m$ by the last paragraph of Note 141 §5, using the global tilted minimum.

Double $u$ into the octave if necessary for $u<Y$. For $u\ge2Y$ write $u=2^l w+b$ with $Y\le w<2Y$ and $0\le b<2^l$. The minimum property implies
$$
 J_l(b)\ge ((1-d)l-1)/\log_2 3 .
$$
Thus only $O(2^l e^{-\kappa l})$ residues qualify, for some $\kappa>0$. At each residue compare $w$ to $T^lu=3^{J_l(b)}w+T^lb$ with starting counts $0,J_l(b)$. By the two-path estimate of Note 141 §3, failure to agree in both count and state after $\lfloor m/2\rfloor$ more steps has fraction $O((1+l)/\sqrt m)$. The octave length $Y$ is divisible by $2^{\lfloor m/2\rfloor}$, so no incomplete blocks arise. Failure costs $O(m^{-1/2})$ after the reciprocal sum. On success $W(u)=2^lW(w)$, so $w$ is in the family with score within $1/Y$ of $Z(u)$. Each fixed $w$ receives total reciprocal cost $O(1/Y)$ over all $l,b$, by the exponential residue bound. This proves (4). Combining the two comparisons with the output calculation and averaging over accepted residues gives (3).

## 4. Localizing the cover

After decreasing $c_0$ in $r_m=2^{-c_0m}$ if necessary, uniformly for finite unions $I$ we have
$$
       N_{1/X}(S_0\cap I)
            \ll \frac{X}{\sqrt m}\big(\nu(I^{r_m})+m^{-2}\big).      \tag{5}
$$
Here $N_s$ counts intervals of length $s$ required to cover a set. It is enough to use a constant times $1/X$ in place of $1/X$. Below, all enlargements of the form $O(1/X)$ or a bounded sum of exponentially small radii from (3) can be absorbed by decreasing $c_0$ once.

Repeat the octave argument of Note 141 §4 with deadline $n=\lfloor\lambda m/4\rfloor$. A site $w$ in $[X,2X)$ is bad if any of the six comparisons with $u=\lfloor3w/2^a\rfloor+h$ for $a=1,2$ and $h=0,1,2$ fails
$$
                    T^{n+a}w=T^nu,\qquad J_{n+a}(w)=1+J_n(u).
$$
This is a test on at most $n+2$ low bits. Indeed at the aligned clocks the unused-bit slopes are powers of three determined by the total counts, so equal counts make the equality of states independent of the unused bits. Its probability is $O(1/\sqrt m)$ by the pair estimate. By (3), the number of bad family sites with scores within $O(1/X)$ of $I$ satisfies the right side of (5).

To cover octave scores near $I$, follow each real value successively multiplied by three and divided by two or four back into the octave, taking its floor at each observation without feeding rounding errors into the real sequence. Through the first bad site, each observed score differs from the first by at most $1/X$. So take the bad sites as centers. From starts not covered this way select a maximal set of scores more than $3/X$ apart. Each has $\lfloor\sqrt m\rfloor$ distinct octave witnesses by (5) of Note 141 and the separation argument there. Their lists are disjoint. The total supply near $I$ is $O(X(\nu(I^{r_m})+m^{-4}))$ by (3) with the trivial test. This proves the octave count.

Now fold as in (4) at cutoff $X$, using the same shorter deadline $n$. Cover the scores obtained by successful folding with the octave cover just constructed, enlarged by $O(1/X)$. We need only the part originating within a fixed multiple of $1/X$ of $I$. For $1\le l\le\lambda m/4$, both the residue restriction and the failed comparison are a joint test on $l+n$ low bits of $u$ in $[2^lX,2^{l+1}X)$. Its fraction is $O(e^{-\kappa l}(1+l)/\sqrt m)$. The upper part of (3) at $m+l$ bounds the reciprocal cost of failures near $I$ by that fraction times $O(\nu(I^{r_m})+m^{-4})$. For larger $l$ use the exponential residue estimate alone. The no-hit exception is exponentially small too. This gives upper density
$$
                  O\big((\nu(I^{r_m})+m^{-2})/\sqrt m\big)
$$
for scores within $1/X$ of $I$ that miss the enlarged cover.

As in Note 141 §6, cover the part within $2/X$ of the resulting closed cover by a further enlargement. Take a maximal $3/X$-separated list of the remaining points of $S_0\cap I$. Their disjoint $1/X$-balls miss that cover, and each has density at least a constant times $1/X$ by (2). The upper density just proved bounds their number. This proves (5).

## 5. Many simultaneous witnesses

We construct a test $A_m$ on at most $\lfloor\lambda m\rfloor$ low bits with probability
$$
               p_m\gg(\ln m)^{-1/2}                                 \tag{6}
$$
such that each passing $x\in F\cap[X,2X)$ satisfies
$$
          \nu(B(Z(x),C/X))\gg f(1/X).                               \tag{7}
$$
Here $B(z,r)=[z-r,z+r]$. Put $\theta=\log_2 3$, $\gamma=1-\theta/2$, $L=\sqrt{\ln\ln m}$, and $R=\lceil4\alpha L\sqrt m\rceil$ for a small fixed $\alpha>0$ chosen below.

Use an odd input $x$ and form $R+1$ paths, with the $r$th starting at
$$
 a_r=\lfloor\theta r\rfloor,\quad
 w_r=2\left\lfloor\frac{3^rx}{2^{a_r+1}}\right\rfloor+1
 \qquad(0\le r\le R).
$$
In particular $w_0=x$. At common time $t\ge B=a_R+1$ observe
$$
          v_r(t)=T^{t-a_r}w_r,\qquad h_r(t)=r+J_{t-a_r}(w_r).
$$
The test requires oddness and at least $R/4$ indices $1\le r\le R$ synchronized with path zero at $t=\lfloor\lambda m\rfloor$, meaning equality of both $v$ and $h$. Increasing $x$ by $2^t$ adds $3^{h_r(t)}$ to $v_r(t)$ without changing $h_r(t)$. Thus the test uses just the stated bits.

First prove (7). No path can hit the terminal before the deadline for large $m$, since $w_r\in[X-1,4X+1]$. For synchronized indices,
$$
            W(w_r)=3^r2^{-a_r} W(x),\qquad
            |Z(w_r)-Z(x)|\le1/X .
$$
All $w_r$ are distinct. The underlying real quantities have ratios $3^j/2^p$ for $1\le j\le R$ and $0\le p\le2R$ in increasing index order. Hence they differ by at least $X2^{-2R}>2$. Each synchronized odd $w_r$ supplies a different unit target $Tw_r$ at comparable size, with strict arrival density $\gg1/X$ within $O(1/X)$ of $Z(x)$. The bounded-overlap argument of §3 holds in any fixed-ratio band. Summing gives (7), since $R\asymp\sqrt{m\ln(2+\log_2m)}$ for fixed $\alpha$.

**Starting counts.** To prove (6), use independent fair bits conditional on odd $x$. Each $w_r$ has uniform odd residues at every binary precision, because $3^rx$ is uniform odd and we drop $a_r+1$ bits before appending a one. After the first departure its parity bits are fair and independent along that path. No independence between paths is assumed. At $B$ all paths have
$$
              h_r(B)=B/2+\gamma r+O(m^{1/3})
$$
except on an event of probability $O(m^{-3})$, by binomial tails over at most $B=O(\sqrt m L)$ steps and a union bound. Thus the middle half of the indices have their counts between the two extreme counts, which differ by at most $C_1 R$.

**Two extremes.** Conditional on the used bits at time $t$, each state has odd slope $3^{h_r(t)}$ in the unused bits. For two paths ordered by count at gap $s$, the second therefore equals $3^s$ times the first plus an integer. As in Note 141 §3, until the counts tie, their difference observed at changes is a simple symmetric walk on the positive integers, with conditional mean wait $O(1+\nu_2(s))$ at gap $s$. This applies also after stopping times.

Set $K=\lceil C_2 R^2/(\lambda m)\rceil$ and $q=\lceil C_1R/K\rceil$. From gap $s>0$ run the jump walk to one boundary of the symmetric interval with center $s$ and half-width $\min(q,s)$. The chance to leave downwards is one half. The expected elapsed time to exit is
$$
                     O(q(q+\log m)).
$$
Indeed the Green formula of Note 141 §3 bounds the expected visits to each interior site by $O(q)$. On any such interval with $s\le C_1R$ the sum of $1+\nu_2(j)$ over positive interior sites is $O(q+\log m)$ by counting multiples of successive powers of two. For large $m$, $q\gg\log m$ and $Kq^2\ll C_1^2 R^2/K$. Choose $C_2$ large enough that Markov's inequality gives probability at least $1/4$ of a downward exit within $\lfloor\lambda m/(4K)\rfloor$ steps. At most $K$ consecutive downward exits suffice. Thus the extreme counts tie by $B+\lambda m/4$ with conditional probability at least $4^{-K}$. Choose $\alpha$ small enough after $C_2,\lambda$ so $4^{-K}\gg(\ln m)^{-1/2}$.

**From count ties to common states.** At the first tie of the extremes every initially bracketed path has tied in count with at least one extreme at some time since $B$. Indeed it either ends at or below the common count, or at or above it, and differences change by at most one. It remains to show that few of these ties fail to become synchronizations by the deadline.

Write
$$
                 v_r(t)=3^{h_r(t)}2^{-t}x+U_r(t).
$$
The error at time $a_r$ is at most one in absolute value. Each subsequent step replaces $U$ by $U/2$ or $(3U+1)/2$. After the fixed first odd step the next parity is fair conditional on the used low bits. Hence $\mathbb E|U_r(t)|\ll t+1$. These errors are real quantities depending only on the low bits at the indicated time, so the calculation can be made on finite words with a common long extension. By a union bound and Markov, all errors through the deadline are at most $m^4$ except with probability $O(Rm^2/m^4)=O(1/m)$.

At a first count tie of a specified pair, the state difference is consequently at most $2m^4$ outside the exceptional event. Condition on the bits at that tie when the difference meets this bound, leaving future bits free. Order by current count and put $D=v_{\rm high}/3^s-v_{\rm low}$ at gap $s$. As in Note 141 §3,
$$
 |D'|\le3^e |D|/2+1,\qquad
 \mathbb E(\sqrt{|D'|}\mid\text{past})\le
          \frac{1+\sqrt3}{2\sqrt2}\sqrt{|D|}+1
$$
with $e$ the low-count path's parity. The factor is strictly below 1. After a sufficiently large constant times $\log m$ further steps the expected square root is bounded and the gap is $O(\log m)$. The pair tail estimate (3) of Note 141 now gives probability $O(\log m/\sqrt m)$ of failing to synchronize by the deadline, for ties by $B+\lambda m/4$. Here the normalized intercept in that estimate is exactly $D$.

Apply this first to the extremes. For the other pairs use the first count tie at or after $B$ with each extreme, without conditioning on the later success of the extremes. The expected number of these early bounded-difference ties failing to synchronize is $O(R\log m/\sqrt m)$. Markov bounds the probability of more than $R/8$ failures by $O(\log m/\sqrt m)$. This and the other exceptions cost $o(4^{-K})$. Synchronization persists, so at least $R/4$ paths synchronize to path zero on the remaining event. Restoring the factor one half for odd inputs proves (6).

## 6. Covering the points that remain

Take $m_i=2^{Di}$ with a fixed large integer $D$ and set $X_i=2^{m_i}$. Let $H_i$ be the union of closed dyadic cells of length $1/X_i$ meeting the balls of radius $C/X_i$ around the scores of passing family starts in that octave. Choose $C$ large enough to include the strict arrivals at each immediate successor of a passing start, as in §5. At every $z\in H_i$,
$$
                \nu(B(z,C'/X_i))\gg f(1/X_i)                        \tag{8}
$$
for one fixed $C'$. Moreover for every finite union $I$,
$$
        \nu(H_i\cap I^{r_{m_i}})
             \ge c i^{-1/2}\big(\nu(I)-C''m_i^{-1/2}\big).           \tag{9}
$$
Indeed (3) and (6) give enough passing starts with scores close to $I$. Each is odd and supplies strict arrivals of density $\gg1/X_i$ at its immediate successor. These targets are distinct, and their overlap in the arrival counts is bounded as in §3. Decrease $c_0$ once to include the $O(1/X_i)$ enlargement. In (9) the constant $c$ can depend on $D$.

The limsup of the $H_i$ has finite $\mathcal H^f$-measure. To see this, for arbitrarily large $i_0$ take the balls in (8) at all these points and all $i\ge i_0$. Choose a disjoint subcollection whose fivefold expansions cover the limsup, greedily by decreasing radii, taking a maximal disjoint list at each scale. The total $f$-cost is bounded by a constant times $\nu(\mathbb R)$ by (8) and $f(10C'r)\ll f(r)$. The mesh tends to zero with $i_0$.

Fix $i_0$ large and put $I_i=[0,1]\setminus\bigcup_{j=i_0}^{i-1}H_j$. There are $O(2^{m_{i-1}})$ endpoints, since the cells align on the previous grid. Thus by (2) the mass of $I_i^{r_{m_i}}\setminus I_i$ is
$$
             O(2^{m_{i-1}-\delta c_0m_i})=O(2^{-\delta c_0m_i/2})
$$
on choosing $2^{-D}<\delta c_0/2$. The initial interval is harmless. From (9),
$$
 \nu(I_{i+1})\le(1-c/\sqrt i)\nu(I_i)
                 +O(m_i^{-1/2}+2^{-\delta c_0m_i/2}).
$$
It follows that $\nu(I_i)\ll_{i_0}\exp(-c'\sqrt i)$ for some $c'>0$. For example, start the product at $\lfloor i/2\rfloor$ and bound all subsequent additive errors by their exponentially decreasing tail.

Finally cover $S_0\cap I_i$ by (5). At scale $1/X_i$ its total $f$-cost is at most
$$
  O\left(\sqrt{\ln(2+Di)}
           \left[\nu(I_i)+2^{-\delta c_0m_i/2}+m_i^{-2}\right]\right)=o(1).
$$
This covers every point of $S_0$ missing all $H_j$ from $i_0$ onwards. Take the countable union over $i_0$, then add the countable difference $S\setminus S_0$. This proves the upper part of (1).

## 7. Reproduction and scope

Run **node collatz/checks/gauge.js**. The first check uses exact integers for 126,976 output predictions and their negative translates. The second enumerates the odd low-bit classes at a 15-step deadline with seven paths. It checks the unused-bit slopes, the crossing implication on 26,009 bracketed comparisons, and the exact score ratio on 21,043 synchronized pairs. The test clocks are small and do not estimate the asymptotic constants. In particular the tests do not demonstrate (6) or substitute for the density argument.

This sharpens the size comparison of Note 141. The same gauge still works on both sides. No escape or additional cycle has been excluded, and the argument has not been formally verified.
