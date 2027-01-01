# Long runs with a prescribed first arrival

1 January 2027 · Working proof · [Exact checks](../checks/land-blocks.js) · [Log](../LOG.md)

Pick any sufficiently late ordinary Collatz time $H$ and put $J=\lfloor H/3\rfloor$. There are **exponentially many disjoint blocks, each exponentially long in $H$**, in which every start first reaches 1 at time $H$, making exactly $J$ odd moves. One can replace 1 by any positive integer prime to three, uniformly in its size. Every earlier site can be required to exceed the target.

The proof chooses where to put the blocks. The same construction feeds every possible target prime to three, regardless of its future. If there is a counterexample among those targets, this also constructs long blocks of counterexamples.

## 1. Quantitative statements

Write $\theta=\log_2 3$, $\lambda=2-\theta$ and use the ordinary map $C$ and the shortcut map
$$
 T(2x)=x,\qquad T(2x+1)=3x+2 .
$$
An itinerary of $N$ shortcuts with $J$ odd departures takes $H=N+J$ ordinary steps. For an integer target $a\ge1$ define the ideal starting position
$$
                      L=a\,2^{H-J}/3^J .
$$
For any such path to $a$ with $J>0$ the actual start is strictly below $L$ by the affine formula.

**Width and location.** For each $\epsilon>0$ there exist $c,\eta>0$ such that for all sufficiently large $J$, all $H\ge3J$ and all $3\nmid a$, we can find at least
$$
                      2^{(\lambda-\epsilon)J}
$$
disjoint blocks of $\lfloor 2^{cJ}\rfloor$ consecutive positive integers each, with first arrival at $a$ at time $H$, exactly $J$ odd departures and every earlier state above $a$. All their members $x$ satisfy
$$
                   0<L-x<2^{(\lambda-\eta)J}.                        \tag{1}
$$

The width bound still holds with any prescribed residue of the first member modulo $2^{\lfloor cJ\rfloor}$, shrinking $c$ if needed. For $3\mid a$ the only predecessors come by doubling, so there are no such paths with $J>0$.

**A matching exponent near $H=3J$.** Write $S=H-3J\ge0$. Even allowing isolated starts with the same count and all earlier states above $a$, their number is at most
$$
                         1+(J/3)2^{\lambda J+S}.
$$
Indeed let $k_i$ count odd inverse steps through reverse date $i$, $W_i=2^i3^{-k_i}$. At every positive reverse date the site is at most $aW_i$, hence $W_i>1$. Iterating the two inverse formulas gives
$$
                L-x=\frac{2^{H-J}}{3^J}
                     \sum_{i\text{ odd inverse}}\frac{1}{3W_i}.
$$
The interval length bounds the number of integers as claimed, independently of $a$. In particular for $0\le S=o(J)$, (1) and this bound give $(\lambda+o(1))J$ for the base-two logarithm of the number of individual starts, uniformly over $a$. For the lower bound we can use just one start per block for each fixed $\epsilon$ and then let $\epsilon$ decrease.

**Number of blocks over a wider interval.** Fix a sufficiently small absolute $c_0>0$. Let $F$ be the maximum number of disjoint blocks of width $\lfloor2^{c_0J}\rfloor$ satisfying the arrival and count requirements in $[L/2,L)$. Uniformly for the same $a,H,J$,
$$
             \log_2 F\asymp J\log_2(H/J).                            \tag{2}
$$
This comparison is for the logarithm. It allows arbitrarily large $H/J$.

**Choosing the octave first.** In §6 we give a version for $[X,2X)$ with a specified first odd landing at or below $M$. The width is at least a fixed positive power of $X/M$, uniformly in the target. This trades some of the number of blocks in [Note 041](041-landings.md) for width. We do not recover that note's full counts or short-interval conclusion.

**Context.** [Jivatmanx's first-hit construction](https://github.com/Jivatmanx/open-math-agents/blob/a76eaf13a310a8f18033623894d298d770d085d6/first-hit-blocks/CollatzFirstHitBlocks.typ#L86-L105) already prescribes low bits, clock and destination. It combines a [random merger bound](https://github.com/Jivatmanx/open-math-agents/blob/a76eaf13a310a8f18033623894d298d770d085d6/block-fusion/CollatzBlockFusion.typ#L17-L24) with [fixed-sum inverse routing](https://rstation.ai/problems/collatz/papers/48). The resulting width guarantee is exponential in $\sqrt H$. [Paper 307 §§2,6](https://rstation.ai/problems/collatz/papers/307) counts continuations with a fixed merger and fixed extra odd count.

Here we combine [Note 160](160-steering.md) with a ternary residue argument. The two main ideas in the latter are drawn from Plasma's [index digit on a progression](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L665-L778) and [strict arrivals in residue classes](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L606-L685). We give the special case we need using fixed word lengths and the coefficient inequalities of [Note 106](106-layer.md). The deductions rely on the working proofs in this notebook. No priority or formal verification claim is intended.

## 2. Removing several ternary digits

For an interval of $D$ consecutive positive integers, let $E$ be any event determined by the state $(T^n x,J_n(x))$, where $J_n$ counts the odd departures. For some absolute $\delta>0$, $0\le p\le\delta n$, and any $B$,
$$
 \left|3^p\#\{x\in E:x\equiv B\bmod3^p\}-\#E\right|
                  \ll D n^{-2}+3^p2^n .                             \tag{3}
$$
Here $n\ge1$ and all counts are inside the interval. We describe the changes to [Note 106 §4](106-layer.md) in detail because applying its single-digit conclusion directly in a sparse class would lose an exponential factor.

For a fair parity word of length $d$ with $K$ ones write $T^d x=3^K2^{-d}x+U$. Denote the low $j$ ternary digits of $U$ by $[U]_j$, using the inverse of 2, and the $j$th digit from the bottom by $u_j$, numbered from 1.

With $\omega=\exp(2\pi i/3)$ put
$$
 I(d,s)=\mathbb E\left|\mathbb E(\omega^{u_{K+s}}\mid K,[U]_{K+s-1})\right|^2.
$$
The entropy argument there gives
$$
                       \sum_{s=1}^{3v} I(64v,s)\ll\log(v+2).
$$
Indeed the entropy deficit for the first $\lceil64v/\theta\rceil$ digits conditional on $K$ is $O(\log(v+2))$. For $K\le36v$ all the indicated positions lie inside that range. Larger counts cost at most $3v\,\Pr(K>36v)=O(1)$.

For $v=\lfloor d/66\rfloor\ge1$ and **each** $1\le s\le v$, the four consecutive blocks of lengths $v,v,64v,d-66v$ give
$$
                     I(d,s)\ll v^{-1/2}\log(v+2)\, I(v,s).
$$
In fact, write $p_i,k_i,l_i$ for the preceding count, own count and following length of block $i$. Given the counts, reveal $[U_i]_{p_i+k_i+s-1}$ for each block. Since $U=\sum_i 3^{K-p_i-k_i}2^{-l_i}U_i$, this determines $[U]_{K+s-1}$. The next digit is a known translate of the sum of the next block digits times units. Conditional independence multiplies the squared character biases and extra information can only increase their combined mean square by Jensen. Drop factors two and four. Given the first block with count $k$, the second count $j$ has maximum probability $O(v^{-1/2})$. The third factor averages $I(64v,s+k+j)$ at these counts, with index at most $3v$. The sum bound gives the displayed gain independently of $k$, leaving the first factor.

Sixteen iterations suffice for $\sqrt{I(n,s)}\ll n^{-3}$ when $1\le s\le\delta n$, for example with $\delta=66^{-16}$. The sixteen nested floors end at $\lfloor n/66^{16}\rfloor$. The bound before absorbing logarithms is $O(n^{-4}\log^8(n+2))$ for sufficiently large $n$.

Now restrict to the progression $x=B+3^{s-1}u$. On $2^n$ consecutive indices $u$, beginning at $u_0$, the words are still fair because the stride is odd. Given $K,[U]_{K+s-1}$, predict $T^n x$ by the unique integer congruent to $3^K2^{-n}B+U$ modulo $3^{K+s-1}$ in
$$
          3^K2^{-n}(B+3^{s-1}u_0)+[0,3^{K+s-1}).
$$
The true value can leave this interval only at the upper end. Since $0\le U\le(3/2)^K-1$ by putting the ones last, for $K\ge n/3$ only the last $2^{-n/3}$ fraction of indices, up to rounding, is at risk. Smaller counts have exponentially small probability.

With the predicted endpoint $y$, compute the predicted index
$$
                   \frac{2^n(y-U)-3^K B}{3^{K+s-1}}.
$$
It is integral, and modulo three is a fixed translate of $-2^n u_{K+s}$ given the revealed data. Thus the discrepancy for prescribing the index modulo three against any test on the predicted state is $O(\sqrt{I(n,s)})$ in normalized units, by the three-point character identity and Cauchy–Schwarz. Restoring the true state and index costs exponentially little.

Write $A_s$ for the number passing $E$ in class $B\bmod3^s$. Partition the preceding class into complete index blocks and one remainder. We get
$$
      |3A_s-A_{s-1}|\ll(D/3^{s-1}+1)n^{-3}+2^n .
$$
Multiply by $3^{s-1}$ and sum over $1\le s\le p$ to prove (3).

## 3. A central row with a prescribed input class

Fix $b=1/16$. From a target $z\ge64$ prime to three, reverse $t$ shortcuts using doubling and the admissible odd inverse $x\mapsto(2x-1)/3$. If $k_i$ odd inverses have occurred by reverse date $i$, require
$$
                 2^i3^{-k_i}>2^{bi}\quad(1\le i\le t).
$$
Fix $h=k_t$ with $|h-t/2|\le A\sqrt t$, for any fixed $A$. Put $R=2^t3^{-h}$. There is an absolute $\delta_1>0$ such that for all sufficiently large $t$ and $0\le p\le\delta_1 t$, at least
$$
                       \gg_A R\,3^{-p}/\sqrt t                        \tag{4}
$$
distinct starts $y$ of these paths lie in **each** class $B\bmod3^p$, uniformly in $z$. They satisfy $R(z-8)\le y\le Rz$, and every site before arrival exceeds $z$.

For the size and strictness use [Note 106 §§5,7](106-layer.md). At reverse date $i$ the correction inside the scaling factor is at most $(1-2^{-bi})/(3(2^b-1))<8(1-2^{-bi})$. Thus the site exceeds $2^{bi}(z-8)+8$ for $i>0$. The extra ordinary site after an odd departure is larger still.

Without a residue restriction, divide the count by $R$ to obtain $M_t(h)$ of Note 106. Its §6 gives $M=e*P$ with $P_t(h)=2^{-t}\binom th$, uniformly rapidly summable errors and sum $r_b(z)$ bounded below on units. Hence uniformly here
$$
                  M_t(h)=r_b(z)P_t(h)+o_A(t^{-1/2}).
$$
Indeed every fixed shift $(s,j)$ has $P_{t-s}(h-j)/P_t(h)\to1$ uniformly by the factorial ratios. For $s\le t/2$ all shifted terms are $O(t^{-1/2})$, and larger $s$ cost less than any inverse power by summability with weights. Stirling gives $P_t(h)\gg_A t^{-1/2}$.

For the residue test take $n=\lfloor t/256\rfloor$. In forward order write $D_i=(1-b)i-\theta J_i(y)$. The inequalities require $D_t>D_i$ for $0\le i<t$. Under the total count condition $D_t>0.12t$ for large $t$, whereas $D_i\le n$ for $i<n$. The early comparisons are automatic. Hence endpoint, count and all comparisons together are determined by the state at $n$. Apply (3) on the interval $[R(z-8),Rz]$. With $\delta_1=\delta/512$, $p\le\delta n$ for large $t$, and $3^p2^n=o(R/\sqrt t)$ since $\log_2 R>0.18t$. This proves (4).

## 4. Setting the width, location and clock

Let $S=H-3J\ge0$. Choose $\rho>0$ very small, put $k=\lfloor\rho J\rfloor$, and reserve $d=S+k$ final halvings from $z=2^d a$. We may take $J$ large enough that $k\ge6$.

By Note 160, for width $W=2^{\lfloor\alpha J\rfloor}$ with sufficiently small fixed $\alpha>0$, one can make $W$ consecutive starts merge with equal counts in $m_0\le\rho J$ shortcuts, identically in the unread bits. Extend the prefix if necessary so $2^{m_0}\ge W$. Every further parity of the common site can be chosen by the next bit, because the slope in that bit is odd. If the count so far is $p_0$, append $m_0$ steps with $m_0-p_0$ odd departures. Then append $k$ odd departures. We have
$$
 m=2m_0+k,\quad p=m_0+k,\quad 2p-m=k .
$$
Thus for some $0\le r<2^m$ all $x=r+2^m v+i$, $0\le i<W$, have common endpoint $y=B+3^p v$ at shortcut date $m$ and count $p$. Here $0\le B<3^p$ by evaluating the first member at $v=0,-1$, since $T$ preserves both nonnegative and strictly negative integers.

We need $h=J-p$ further odd departures in
$$
          t=H-J-m-d=2J-m-k=2h
$$
shortcuts before the final halvings. Choose $\rho$ so small that $p\le\delta_1 t$ and $4\rho<\min(\epsilon,\lambda/2)$. Apply (4) at $z$ in class $B\bmod3^p$. Distinct $y$ give distinct $v$ and disjoint blocks. Their number is at least a constant times
$$
                 2^{\lambda J-m-k}/\sqrt J \ \ge\
                 2^{(\lambda-4\rho)J}/\sqrt J .
$$
This absorbs the required lower bound for large $J$.

For each member $|x-2^m3^{-p}y|<2^{m+1}$. Since $2^m3^{-p}Rz=L$,
$$
           L-8\cdot2^{\lambda J-k}-2^{m+1}<x<L+2^{m+1}.
$$
In particular $x>L/2$, and even $x/2^m>a$ for large $J$. The entire prefix stays above $a$. The middle segment stays above $z$ up to its arrival, and the final halvings give first arrival at $a$. Positivity of the full affine correction now gives $x<L$. The lower bound proves (1) with $\eta=\rho/2$. A block of length $W$ contains a subblock of any width up to $W/2$ starting in any prescribed residue modulo a power of two at most $W/2$. We may take $c=\alpha/2$.

The proof also works down to $S\ge-\rho J/3$. Then $d$ still grows linearly or faster, and $L\ge a\,2^{(\lambda-\rho/3)J}$ still dominates the errors and $a2^m$. In particular the clock ratio can cross $J/H=1/3$ by a small fixed amount.

## 5. Spending excess time on different final paths

The upper bound in (2) follows from $\binom{H-J}{J}\le(eH/J)^J$ since each word determines at most one start. For $3\le H/J<32$, (1) gives the lower bound, fixing $\epsilon=\lambda/2$. We use a smaller fixed width exponent below.

For $H/J\ge32$ put $J'=\lceil J/2\rceil$, $l=J-J'$ and $D=H-3J'$. First build many different tails taking $D$ ordinary steps with $l$ odd departures. Working backwards from $a$, repeat $l$ times the operation
$$
              u\longmapsto (2^g u-1)/3,\qquad
              4\le g\le K=\lfloor D/l\rfloor-1 .
$$

Choose $2^g u\equiv4$ or $7\bmod9$. There are two choices per six consecutive exponents since 2 generates the units modulo 9, and hence at least $K/4$ choices here as $K\ge 50$. Each resulting unit is odd and larger than $u$, and the operation costs $g+1$ ordinary steps. Spend the remainder of $D$ on doublings at the end of the reverse construction.

This gives at least $(K/4)^l$ different targets $b'$ for the initial $3J'$ ordinary steps. Indeed the deterministic forward path from $b'$ reads off the initial halvings and the gaps between odd departures, including the last gap up to the specified time. All sites before the final arrival exceed $a$. Moreover
$$
            \frac{12}{13}\,a\,2^{D-l}3^{-l}
                       \le b'\le a\,2^{D-l}3^{-l}.
$$
Inside the scaling factor the total subtraction is at most $\tfrac13\sum_{i\ge1}(3/16)^i=1/13$ by $g\ge4$ and $a\ge1$.

Apply (1) at $(3J',J',b')$. Its ideal position is between $12L/13$ and $L$. The error in (1) is $o(L)$ uniformly. Thus the blocks lie in $[L/2,L)$ and are disjoint across tails since the sites at ordinary date $3J'$ differ. Their widths meet the claim with $c_0$ at most half the exponent from (1). Since $K$ is comparable to $H/J$, the number of tails alone gives the lower bound in (2).

## 6. Starting inside a given octave

Let $1\le a\le M$ with $\gcd(a,6)=1$, let $U=\log_2(X/M)$ be large, and let $d$ be the least integer with $z=2^d a\ge64M$.

For every integer pair $(N,J)$ with
$$
          |J-U/\lambda|\le \sqrt U,\qquad
          5X/4\le a\,2^N3^{-J}\le7X/4,                              \tag{5}
$$
and every fixed $\epsilon>0$, we can produce at least $2^{(1-\epsilon)U}$ disjoint blocks in $[X,2X)$, each of width $\lfloor2^{c_\epsilon U}\rfloor$, $c_\epsilon>0$. Every member first encounters an odd value at most $M$ at $a$, after $N$ shortcuts with $J$ odd departures, or $N+J$ ordinary steps. One may again prescribe $\lfloor c_\epsilon U\rfloor$ low bits of the first member.

Use the balanced merger of §4 with $k=0$, choosing width $2^{\lfloor\alpha U\rfloor}$ so $m/U$ is as small as needed, $p=m/2$. The middle segment has $t=N-m-d$ and $h=J-p$. Since $N-d-\theta J=U+O(1)$,
$$
            t\asymp U,\qquad 2h-t=\lambda J-U+O(1)=O(\sqrt U).
$$
Thus (4) applies. It gives $\gg 2^{U-m}/\sqrt U$ blocks since $R3^{-p}=2^{N-d-\theta J-m}$. Taking $m\le\epsilon U/2$ suffices for the count. For $L=a\,2^N3^{-J}$ each member lies between $(1-8/z)L-2^{m+1}$ and $L+2^{m+1}$, inside the desired octave by (5). The prefix stays above $M$ by $X/2^m>M$, the middle segment reaches $z$ from above, and the final halvings are from even sites until the last arrival at $a$.

There are $\gg\sqrt U$ pairs in (5) uniformly in the phase $\log_2(X/a)$. The admissible positions of $\theta J$ modulo one form a translated interval of length $\log_2(7/5)$. A fixed finite initial segment of the irrational rotation is a net with gaps smaller than this length, and every translate is as well. Thus every sufficiently long fixed-size group of consecutive $J$ contributes. As $J$ increases, both $N$ and $N+J$ increase strictly by (5). One can discard lists of up to a sufficiently small constant times $\sqrt U$ dates for each of the three counts and still have that order of choices. Different pairs for the same target yield disjoint starts by uniqueness of the first landing.

**What a counterexample would force.** Write $G(X)$ for the longest run of consecutive starts in $[X,2X)$ that never reach 1, with zero for the empty case. There is an absolute $\beta>0$ such that either $G$ vanishes identically or $G(X)\ge X^\beta$ for every sufficiently large $X$. Indeed a failing orbit contains an odd unit $a$ after an odd departure followed by all possible halvings. Apply this section with $M=a$ fixed. No member can have visited 1 before reaching $a$, and all share its future. The arbitrarily large choice of $X$ absorbs the constant from $a$. Applying the same argument to $M=a=1$ supplies runs of successes as well.

Thus it would suffice to show $\log(1+G(X))=o(\log X)$ along an unbounded sequence. Even proving that failures have density zero would not by itself give such a bound by a counting argument on a single octave.

## 7. Exact examples and limits

Run **node collatz/checks/land-blocks.js**. The script constructs a common 326-bit prefix with 163 odd departures using the greedy variant of Note 160, scans lifts in $[2^{344},2^{345})$ and checks the reverse coefficient inequalities with integers. It then independently replays the ordinary map on every member of these six width-4,096 blocks with $M=7$. It prints the prefix $r$ and full starts $2^{326}v+r$.

| First odd value at most 7 | Lift $v$ | Shortcut steps | Odd steps | Ordinary steps |
|---:|---:|---:|---:|---:|
| 1 | 328280 | 1812 | 926 | 2738 |
| 5 | 328319 | 1797 | 918 | 2715 |
| 7 | 327905 | 1703 | 859 | 2562 |
| 1 | 329663 | 1644 | 820 | 2464 |
| 5 | 329652 | 1629 | 812 | 2441 |
| 7 | 328565 | 1619 | 806 | 2425 |

These are individual witnesses. The last three pairs satisfy (5), using $U/\lambda\approx822.08$ and $\sqrt U\approx18.47$. The first three have higher odd counts. The proof gives no useful numerical onset for (1). In particular, the index-digit estimate above takes an extremely small exponent. The unresolved issue is how to force a prescribed **starting integer** into a successful family. Prescribing a fraction of its low bits leaves the higher bits free, and choosing those bits is doing essential work here.
