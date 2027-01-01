# What the score set would reveal about the speed of escape

1 January 2027 · Conditional on a manuscript estimate · [Checks](../checks/width.js) · [Log](../LOG.md)

**Follow-up.** [Note 155](155-entropy-split.md) gives a stationary-process proof of the weighted inverse-block estimate cited below. That argument is also open to review.

Suppose there is an orbit that escapes. Group the paths that eventually meet it by how many extra odd steps they take before meeting. [Note 143](143-score-levels.md) found a difference between these groups and the corresponding groups for paths to 1. This note asks a more quantitative question.

**Can the shape of just one group tell us how fast the smallest sites further along the component grow?** On the assumptions below the answer is yes for the lower exponential rate. In particular the box dimension of a single level exists exactly when the normalized logarithms of those minima converge. The rate concerns minima taken across the component. A particular path could grow faster.

We give a formula at each resolution up to subexponential factors, including when the growth rate oscillates. Nothing in the argument produces an escaping integer or contradicts the existence of one.

## 1. Statement

All logs are binary unless marked otherwise. Write $\theta=\log 3$, $g=\theta-1$, and $\sigma=2-\theta$. Use $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. Work in one hypothetical component $E$ of nonrepeating paths that eventually meet one another. Use units, meaning starts prime to three. Recall from [Note 143 §§1–2](143-score-levels.md)
$$
 Z(x)=\prod_{w\text{ odd departure from }x}\frac{3w}{3w+1},
 \qquad W(x)=x/Z(x),\qquad h(x)=\nu_3(Z(x)/Z(y)),
$$
where $y$ is a fixed odd unit of $E$. Here $\nu_3$ is the exponent of three in a nonzero rational. The ratio is rational by meeting, and $W(x)=W(y)2^t3^{-h(x)}$ for an integer $t$. At the next odd site the level $h$ has fallen by one.

Fix an integer $a$. Let $C_a$ be the closure of the scores of odd units at level $a$. It is also the closure using **all** levels at most $a$. Define
$$
 D_j=\sup_{h(v)\le a-j}(1-Z(v)),\quad d_j=-\log D_j,\quad
 B_j=\min_{h(v)\le a-j}v,\quad b_j=\log B_j\qquad (j\ge0),
$$
using odd units in $E$ throughout. Here $D_j$ measures the largest remaining score change, allowing arbitrarily many small increments. It equals the diameter of $C_{a-j}$, which contains 1.

With $H_2(p)=-p\log p-(1-p)\log(1-p)$ and $0\log0=0$, put
$$
 k=\min(j,R/\sigma),\qquad
 \Phi(R,j)=(R+\theta k)H_2\left(\frac{k}{R+\theta k}\right)-\theta k
 \quad(R,j\ge0),
$$
taking $\Phi(0,j)=0$. Write $N_r$ for covering number by closed intervals of length $r$.

**Scale formula.** For $J=\lceil m/\sigma\rceil$ and $m\to\infty$,
$$
 \boxed{\displaystyle
      \log N_{2^{-m}}(C_a)=
         \max_{0\le j\le J}\Phi((m-d_j)_+,j)+o(m).}                 \tag{1}
$$

**Dimension consequence.** Let $c=\liminf b_j/j$. The upper box dimension of $C_a$ is $\beta(c)$, the unique number in $[g,1]$ satisfying
$$
                 3(2^\beta-1)=2^{(\theta-c)\beta}.                  \tag{2}
$$
The lower box dimension equals the upper one if and only if $b_j/j$ converges. For instance, if $b_j/j\to1/4$, the dimension would be about $0.72329$. These statements are unchanged by a fixed shift of level.

**Dependencies.** The upper bound uses the maximum-mass estimate [Plasma AI L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md) and the cut argument of [Critical weights in the inverse Collatz tree, Part II §§2–3, equation (5)](https://www.principia-math.com/api/ws/files/5ae7c2eb03b09d19853b8519022c7d73#page=6). Section 3 derives the needed special case from L14301, whose [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof.md) remains an external manuscript input. The lower bound uses the inverse entropy construction of [Notes 050](050-abundance.md) and [054](054-reserve.md), with the additional cost check in §5. This is a working mathematical deduction, without formal verification.

## 2. Two estimates used in both directions

A departure from an odd unit $v$ to its next odd site $w$ increases the score by
$$
                   \Delta(v)=1/(3W(v)).
$$
Since $W(w)=3W(v)2^{-e}$ for $e\ge1$, the next increase is at least $2\Delta(v)/3$. The sum of all increases is $1-Z(v)$ by convergence of the product, hence is at least $3\Delta(v)$. At least two thirds of it remains at $w$. Consequently
$$
     0\le d_{j+1}-d_j\le g,\qquad d_j\le b_j+O(1),\qquad d_j\to\infty. \tag{3}
$$
For the second bound use $v=B_j$ and the uniform lower bound on $Z$ from [Note 107 §2](107-density.md). The last assertion follows from the uniform convergence to 1 in Note 143 §2.

For $0<p<1/2$ define
$$
 \beta_p=-\log(1-p),\qquad
 \alpha_p=\theta\beta_p+\log((1-p)/(3p)).
$$
Both are positive, with $\beta_p\uparrow1$ and $\alpha_p\downarrow0$. Differentiation gives
$$
 \Phi(R,j)=\inf_{0<p<1/2}(\beta_p R+\alpha_p j).                     \tag{4}
$$
Indeed the derivative has the sign of $p(R+\theta j)-j$. Use the endpoint limit at $1/2$ in the saturated case $R\le\sigma j$, where $\Phi=R$, and the limit at zero for $j=0$. Thus $\Phi$ is nondecreasing in both arguments, homogeneous and 1-Lipschitz in $R$. On bounded rectangles a finite list of $p$'s suffices up to any fixed additive error, by continuity and compactness.

Up to $O(1)$ the maximum in (1) can be restricted to
$$
                  j\ge (m-d_j)_+/(3-\theta).                        \tag{5}
$$
Before the first such crossing, the choice $p=1/3$ in (4) bounds the term by $g(m-d_j+gj)$, nondecreasing by (3). At the crossing $m-d_j=(3-\theta)j+O(1)$ since the increments are bounded. Here the same expression is within $O(1)$ of $\Phi$ by equality on the line and the Lipschitz bound. This explains why only mean costs between two and three are needed below.

## 3. Counting at one root

Read a reverse word from a unit $u$ using $z\mapsto2z$ for zero and $z\mapsto(2z-1)/3$ for one when integral. If $k_i$ is its count of ones through time $i$, call the word strict when $i-\theta k_i>0$ for every nonempty prefix. We need, for each fixed $0<p<1/2$, the uniform estimate
$$
  \sum_{\substack{\text{legal strict words}\\\text{of length }n}}
      (3p)^{k_n}(1-p)^{n-k_n}\le 2^{o(n)}.                           \tag{6}
$$

Here are details of the zero-test specialization of the cited cut argument. The block input L14301 applies to any fixed list of alphabets of words, each alphabet having fixed length $l$ and fixed count $k\le K$, with $K$ fixed independently of $n$. For $N$ choices of equal weight $w$ in each alphabet, the total weight of legal concatenations at a root is at most
$$
                 C(K,\epsilon)2^{\epsilon n}
                      \prod_{\rm blocks} w\max(1,N/3^k).            \tag{7}
$$
Indeed replace each zero by a doubling and each one by a doubling followed by subtraction of 1 and division by 3. The expanded length is at most $2n$. A legal concatenation requires the one ternary residue in L14301. This gives (7) after adjusting $\epsilon$.

Any complete block with $k\le l/\theta$ has both factors $w\le1$ and $wN/3^k\le1$ for the weight in (6). For the latter use the binomial probability of $k$ ones. For the former, if $3p\le1$ it is immediate. Otherwise the largest log weight per step is bounded by the value at fraction $1/\theta$, which increases to zero as $p\uparrow1/2$.

Here is how to find suitable blocks without a uniformity assumption on $C$. Mark each date where $k_i-i/\theta$ exceeds all later values, including the endpoint and, by strictness, zero. A piece between successive marks has length $l$ and count $k$ with $-1/\theta\le k-l/\theta<0$. All strictly interior values are less than the value at the end of the piece. Thus its endpoint at an entering site $z$ lies in
$$
                     [\,2^l3^{-k}z-k/3,\ 2^l3^{-k}z\,].
$$
In fact each one at date $s$ in the piece subtracts $2^{l-s}3^{-(k-k_s)}/3$ at its end, with local counts and multiplier at most one. Forward determinism gives at most $1+k/3$ choices. Their combined weight is at most one for sufficiently long pieces, since $k/l\to1/\theta$ and the log weight there is strictly negative.

Take $M\ge1/\epsilon$ successive length bands $(K_i,K_{i+1}]$ with $K_0$ large enough for that last bound and $(1+\log K_0)/K_0\le\epsilon$. After selecting $K_i$, take $K_{i+1}$ so large that
$$
             K_i+\log\max(1,C(2K_i,\epsilon))\le\epsilon K_{i+1}.
$$
For each word some band $(K,R]$ accounts for at most $\epsilon n$ letters. Keep pieces longer than $R$ separate. In each run of pieces of length at most $K$ group them greedily to reach $K$, obtaining blocks shorter than $2K$ and a remainder shorter than $K$. All these blocks have count at most length divided by $\theta$. Fix the bits of the medium pieces and remainders. Their total length is at most
$$
              \epsilon n+K(1+\epsilon n/K+n/R)\le K+3\epsilon n.
$$
Treat them as singleton letters in (7), whose weights multiply to at most one over each specified piece or remainder.

The choices of boundaries, types and grouped counts cost $2^{O((1+\log K)n/K)+o_K(n)}$ by choosing $O(n/K+1)$ cuts and at most $2K+1$ counts per grouped block. Apply (7) once per gap between long pieces, including outside gaps. The constant costs at most $\max(1,C(2K,\epsilon))^{1+n/R}$. Long pieces have total weight at most one each at any entering site, so the estimates multiply by summing from the last portion backwards. Summing also over the finite band choices, the log upper bound is $O(\epsilon n)+o_\epsilon(n)$. This proves (6).

## 4. Upper cover without a growth hypothesis

Put $r=2^{-m}$ and $U=\max(r,D_J)$. It suffices to cover scores of exact level $a$ by finitely many closed intervals. Follow the first $J$ odd departures. If all their $W$ values exceed $1/U$, the score is within $(1+J/3)U$ of 1. The cost of this interval is at most $O(1+J)2^{(m-d_J)_+}$, allowed by the saturated term $j=J$ in (1).

Otherwise choose the least $W$ among those departures, at $u$ of level $a-j$ for $0\le j<J$. There are only $O_{E,a}(m^3)$ possible such sites. Indeed $1\le W(u)\le1/U\le2^m$, so at each level the representation in §1 allows $O(m)$ values. Moreover
$$
           W(u)-u=W(u)(1-Z(u))\le (J-j)/3+W(u)D_J\le J/3+1 .
$$
Thus there are only $O(m)$ integers per value. Also $\log W(u)\ge d_j$ by $1-Z(u)\ge1/W(u)$.

Drop initial odd departures until the first one with $W\le J2^m$. This discards score change at most $r/3$ and cannot pass $u$. Reverse from $u$ to the retained start. All prefixes are strict because every earlier odd site has larger $W$ and the intervening even sites have larger $W$ than the odd site they lead to. Ties at different times are impossible by unique factorization.

If the retained word has length $t$ and count $k$, then
$$
             k\le j,\qquad t-\theta k\le m-d_j+\log J .
$$
In particular $t=O(m)$. Its negative log weight at $p$ is exactly $\beta_p(t-\theta k)+\alpha_p k$. By (6) the possible words for each root and length therefore number at most
$$
                2^{\beta_p(m-d_j)_++\alpha_p j+o(m)}.
$$
The error is uniform over all the relevant lengths by separating bounded ones. Take a finite list of $p$'s approximating (4) to within $\epsilon$ after division of both arguments by $m$. Then sum over roots and lengths, covering within radius $r/3$ per retained score. Letting $\epsilon\downarrow0$ gives the desired upper bound.

## 5. Putting many scores inside one increment

The inverse labels here are positive integers $e$ giving $z\mapsto(2^ez-1)/3$ with an odd unit result. Cost is their sum. Fix $2\le b\le3$ and small $\epsilon>0$. There is a sufficiently large fixed block length $B$ such that **at every odd unit** we have at least
$$
          2^{B(bH_2(1/b)-\theta-O(\epsilon))}
$$
legal $B$-label blocks with cost between $(b-\epsilon)B$ and $(b+\epsilon)B$.

The upper cost and count are the stationary transfer of [Note 050 §§2–3](050-abundance.md) using [Note 054 §4](054-reserve.md), before any step about tilted minima. Here we also need the lower cost. In Note 054 with the large composition length fixed, the mean per label tends to $\lfloor bL\rfloor/L$ as the number of compositions tends to infinity. Alternatively, at mean cost $\mu$ per label, entropy is at most $B\mu H_2(1/\mu)$ bits by comparison with independent geometric labels. The entropy lower bound before conditioning on the root forces $\mu\ge b-o(1)$. Closing with one label of cost at most six and taking a sufficiently small stationary mixture preserve the two-sided mean estimate. Use the same two-sided subblock variance bound of Note 050 for cost together with the information estimate, starting with tolerances smaller than $\epsilon$. This gives the asserted block at all roots. The cap, block length and constants may depend on the choices.

Put $\ell=1/W$. Within each block $\ell$ increases by at most a factor $(3/2)^B$ at any intermediate endpoint, and the final factor is at most $2^{-B(b-\epsilon-\theta)}<1$. Each label reduces the score by one third of the new $\ell$. Thus **arbitrary concatenations** of these blocks from $u$ have total score loss at most $K\ell(u)$ by a geometric sum. Use a finite $\epsilon$-mesh of $b$ in $[2,3]$ and take $K=K_\epsilon$ large enough for the entire mesh.

Now consider an odd step to the next odd site $w$ from $v$ with $h(v)\le a-j$. Write $3v+1=2^e w$ and $\Delta=Z(w)-Z(v)$. Choose a sufficiently large bounded integer $c$ such that
$$
       u=(2^{e+c}w-1)/3
$$
is an odd unit. Two choices in any six consecutive labels work. Then
$$
 h(u)=h(v),\qquad \ell(u)=3\Delta\,2^{-c},\qquad
                Z(u)=Z(w)-\Delta\,2^{-c}.
$$
By taking $(1+3K)2^{-c}<1/2$, with the six-label window depending only on $\epsilon$, every constructed score lies strictly in the right half of the interval from $Z(v)$ to $Z(w)$. This choice of root uses no extra level.

Suppose $\Delta\ge r$, and put $R=\log(\Delta/r)$. Under (5), $R\le m-d_j\le(3-\theta)j$. We claim that covering these scores in $C_a$ requires at least
$$
                       2^{\Phi(R,j)-O(\epsilon m)-O_\epsilon(1)}    \tag{8}
$$
intervals. Indeed for $R>0$ the optimizer $k=\min(j,R/\sigma)$ gives $b_*=\theta+R/k\in[2,3]$. Choose a mesh point $b$ within $\epsilon$ and concatenate through the largest multiple $n$ of its block length with
$$
                 n\le j,\qquad n(b+\epsilon-\theta)\le R.
$$
The difference $k-n$ is $O(\epsilon m)+O_\epsilon(1)$ since the denominators are at least $\sigma$. At $n=k$, $b=b_*$, the main log count would equal $\Phi(R,j)$, and $bH_2(1/b)$ has bounded derivative on this compact range. This proves the required count of words. Their odd endpoints are distinct by forward determinism and have level at most $a$. At total cost $s$ each score equals the integer endpoint times $\ell(u)3^n2^{-s}$. Thus even with varying costs the scores are on the single grid of spacing
$$
             \ell(u)3^n2^{-\lfloor(b+\epsilon)n\rfloor}\gg_\epsilon r.
$$
They are distinct because odd units with the same score coincide. This proves (8), with the $R=0$ case given by the root alone.

## 6. Adding a possibly infinite list of increments

Choose any $j$ as in (5) with $D_j\ge r$, and an odd unit of level at most $a-j$ with remaining increase $D>D_j/2$. The disjoint successive open increment intervals on its forward path have total length $D$. All endpoints belong to $C_a$.

If at least half that length comes from increments smaller than $r$, enlarging each covering interval by $r$ on both sides covers all those short increments. Thus at least $D/(6r)$ intervals are needed, enough since $\Phi(R,j)\le R$. Otherwise use (8) on all the larger increments. A closed interval of length $r$ can meet the interiors of at most two disjoint intervals of length at least $r$. Also, for each such increment the Lipschitz estimate in §2 gives
$$
       2^{\Phi(\log(\Delta/r),j)}
                \ge\frac{\Delta}{D_j}2^{\Phi(m-d_j,j)} .
$$
Summing recovers at least a fixed fraction of the wanted count, apart from the common error in (8). Terms with $D_j<r$ are trivial. Now maximize using (5), and let $\epsilon$ decrease. This proves (1). In particular no assumption that a single increment captures most of $D_j$ is needed.

## 7. Recovering the lower rate of growth

We have $0\le c\le g$ since $B_{j+1}\le(3B_j+1)/2$. If $c=0$, (2) gives 1 and both dimension assertions follow from [Note 143 (6)](143-score-levels.md). Suppose $c>0$. We can now replace $d_j$ by $b_j$ up to $O(\log(j+2))$. Indeed
$$
          D_j\le\frac13\sum_{i\ge0} 2^{-b_{j+i}}\ll (j+1)2^{-b_j}.
$$
For $i$ up to a sufficiently large constant times $j+1$ use monotonicity. Beyond that cutoff use $b_{j+i}\ge c(j+i)/2$ and $b_j\le gj+O(1)$. For the other direction use (3).

Let $p\in[1/3,1/2)$ be determined by $\alpha_p=c\beta_p$. The ratio $\alpha_p/\beta_p$ decreases continuously from $g$ at $1/3$ to zero at $1/2$. Substituting $p=1-2^{-\beta_p}$ gives (2). For $s\in[0,1/\sigma]$ consider
$$
    F_c(s)=\Phi((1-cs)_+,s).
$$
On $1-cs>0$ the tangent in (4) bounds this by $\beta_p$ with equality only at
$$
                       s_*=\frac1{1/p-\theta+c}.
$$
This point is strictly inside the range. On the rest $F_c=0$. Since $d_j\ge(c-o(1))j$, the normalized terms in (1) are bounded by $F_c(j/m)+o(1)$ uniformly, extending slightly past the endpoint for rounding. On a subsequence with $b_j/j\to c$, take $m$ nearest $j/s_*$. The corresponding term reaches $\beta_p+o(1)$. This proves the upper box dimension. When the ratio converges, $j$ nearest $m s_*$ works for every large $m$.

Finally suppose $b_j/j$ does not converge. For some $\eta>0$ choose arbitrarily large $j$ with $d_j\ge(c+\eta)j$ and $m$ nearest $j/s_*$. By (3), in a fixed sufficiently small neighborhood of $s_*$ every index $i$ there, meaning $i/m$ in this neighborhood, satisfies $d_i\ge ci+\eta j/2$. The tangent in (4) then loses a fixed positive amount after normalization, or the term is zero. Outside that neighborhood the continuous function $F_c$ has a strict gap from its unique maximum. This subsequence forces the lower box dimension to be strictly smaller than the upper one. Integer $m$ suffice throughout by monotonicity between successive scales.

## 8. Checks and open question

Run **node collatz/checks/width.js**. For actual paths stopping at 1, the script takes finite windows, uses the exact remaining score change as a tail bound and checks the root selection and strict suffix arguments. It also places inverse subtrees inside individual increments, with three labels of cost two through seven. All of these tests use integers. A separate floating-point grid tests the tangent formulas.

| Check | Count |
|---|---:|
| Windows and resolutions passing the root cutoff | 7,017 |
| Initial odd sites discarded | 30,747 |
| Strict suffix inequalities | 317,485 |
| Individual score increases tested | 999 |
| Endpoints placed on the grids | 15,984 |
| Numerical comparisons with linear upper bounds | 470,450 |

The script does not test the existence of escape or the asymptotic manuscript input. The proof separates two kinds of information. Covering numbers describe how many possible histories remain. To disprove escape we still need a restriction on which histories can continue from a single positive integer. One concrete next question is whether a rapidly increasing minimum at successive levels could coexist with the first-visit constraints on that same component.
