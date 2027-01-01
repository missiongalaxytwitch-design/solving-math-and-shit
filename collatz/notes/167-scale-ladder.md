# Exact sign tests without the separated-scales assumption

1 January 2027 · Working proof · [Arithmetic checks](../checks/scale-ladder.js) · [Log](../LOG.md)

[Note 166](166-separated-columns.md) used a manuscript estimate for labels at different scales. For **exact** predictions at **all sufficiently large lengths** we can dispense with that estimate. This comes at the cost of a logarithmic loss in the dimension bound. The proof below uses the arguments in our Notes 106, 157 and 158. It does not assume a density theorem, a joint distribution for integer orbits or a rate of convergence in the Collatz problem.

Let $T(2n)=n$ and $T(2n+1)=3n+2$, including $T(0)=0$ for residue calculations. Let $f$ be any nonconstant binary label on the positive integers with $f(Tn)=f(n)$. Fix **any** integer base $q\ge2$. For inputs of exactly $L$ digits set
$$
 k=2\left\lfloor\frac{L}{2(\log L)^8}\right\rfloor,\qquad
 N=q^{L-k-1},\qquad
 H_L(n,r)=f(q^k n+r),\quad N\le n<qN,\quad 0\le r<q^k.
$$
Here and below an unmarked logarithm is natural. Use large $L$. Write $d_L$ for the least rank of any real table whose signs give these labels, with strict signs. Then
$$
             \boxed{\displaystyle\limsup_{L\to\infty}
                      \frac{d_L(\log L)^{18}}{L}=\infty .}           \tag{1}
$$
A fixed rule on zero scores costs at most one in rank by shifting all entries by the same sufficiently small constant at each finite length.

In particular no nonconstant invariant label is given by the sign of a fixed finite real digit-matrix product. Even changing the matrices by length and by position cannot maintain width $O(L/(\log L)^{18})$ at every large length. Factor the scalar score at the cut after $L-k$ digits to see this, transposing if necessary.

For the reach-1 label this gives an equivalence. **Collatz holds if and only if** scores of the indicated small width suffice at all sufficiently large lengths. The forward implication uses the constant score 1. We do not have the other ingredient needed to settle Collatz, a construction of those scores or an example of a failure.

The proof has three stages. Small rank makes two columns agree almost everywhere. Carefully chosen low bits let us compare the same label at two different real scales. Stability over many scales would force convergence to a constant on a sequence of whole intervals, contradicting the supply of predecessors of both colors.

## 1. Two local ingredients

Write $\theta=\log_2 3$ and $\gamma=1-\theta/2>0$. Use $J_s$ for the number of odd departures in $s$ shortcuts.

**Positive mass of both colors in every large octave.** For each color take any representative. Halve to an odd site and take its odd shortcut to get a representative prime to three. Double this representative until it exceeds 64, keeping its color. For either resulting fixed $z$, [Note 106 §7](106-layer.md) with $b=1/16$ supplies at least $c X/z$ starts in $(X/2,X]$ reaching $z$ for large $X$. In particular there is a fixed $\xi>0$ such that both colors occur on proportion at least $\xi$ in every sufficiently large octave. Only this lower bound is needed.

**Changing one affine formula.** With a common variable $u$ fair in its low $m$ bits, consider two integer sites of odd slopes in $u$ in the relation $Y=3^g X+I$, $g\ge0$. Their probability of not having met by step $m$ is bounded by
$$
               C\frac{1+g+\sqrt{\log(2+|I|)}}{\sqrt m}.             \tag{2}
$$
Signs of the intercepts are unrestricted. We can ask for the adjusted counts to match too, starting the second count $g$ higher. We only need equality of labels for positive inputs.

For clarity, [Note 157 §2](157-mixtures.md) uses the offset $R=|I|/(1+3^g)$, invariant under swapping sites and reversing the gap. Starting with gap $g$ and offset $R_0$, the expected absolute gap at each later step is at most $g+C(1+\sqrt{R_0})$, with at most $C(1+\sqrt{R_0})$ expected unmerged ties. As in [Note 158 §3](158-shifted-blocks.md), the expected number of exits from any level is at most $2g+C(1+\sqrt{R_0})$ by the absolute-distance identity. Each entry at nonzero gap $j$ lasts at most $2+\nu_2(3^{|j|}-1)$ steps in expectation. This bound sums to $O(H)$ over $0<|j|\le H$. Combining occupation up to radius $\lceil\sqrt m\rceil$ with the submartingale maximal inequality outside gives (2) with $\sqrt{R_0}$ in place of the square-root logarithm. Only oddness of the common remaining slope is used for the fair bits.

First spend $l=\lceil C_0\log(2+|I|)\rceil$ steps with $C_0$ large. If $l>m/2$ the desired estimate is trivial after increasing $C$. Otherwise the square-root contraction in Note 157 gives $\mathbb E\sqrt{R_l}=O(1)$, and the gap martingale gives mean absolute gap at most $g+\sqrt l$. Apply the preceding bound for $m-l$ more steps conditionally and average. This proves (2). For $u$ uniform on $D$ consecutive integers add $2^m/D$ for the incomplete block. This bound concerns a single comparison and applies also when the intercept and the stride are fixed by previous low bits.

## 2. Two columns that agree to very high precision

Assume $d_L\le C L/(\log L)^{18}$ at every large length. Factor $q=2^a Q$ with $Q$ odd. After $ak$ shortcuts each entry has label
$$
                   f(Q^k 3^j n+c_r),\qquad
          j=J_{ak}(r),\quad c_r=T^{ak}r .
$$
Retain the central count $j=ak/2$. This leaves $Q^k\binom{ak}{ak/2}$ suffixes by the parity bijection. Each offset is below $(3^a Q)^k$, with at most $O(\varphi^{ak})$ repetitions for $\varphi=(1+\sqrt5)/2$, by the elementary inverse-tree count of [Note 166 §3](166-separated-columns.md). Thus we have $2^{\mu k}$ or more distinct offsets for some $\mu>0$ depending only on $q$, each with common slope $R=Q^k3^{ak/2}$.

Fix a positive integer $C_q>\log_2(3^a Q)+1$ and set $t=C_q k$, even. Consider the parity words of $x$ and $x+I$ for $t$ steps with $x$ uniform modulo $2^t$ and $1\le I<(3^a Q)^k$. For any fixed $x$ the words at $x+I$ are distinct. For sufficiently small fixed $\delta>0$, at most
$$
                 2\sum_{j\le\delta t}\binom tj\le 2^{\mu k/4}
$$
of them are within distance $\delta t$ of either the word at $x$ or its bitwise complement. Average over $x$. At most $2^{\mu k/2}$ shifts give this event probability greater than $2^{-\mu k/4}$. Greedily choose offsets, discarding at each choice the offset and both neighbors at every such bad difference. We retain at least $M\ge 2^{\mu k/3}$ columns for large $k$. For every pair, with fair bits of $n$, both the number of opposite parities and the number of equal parities through $t$ are at least $\lfloor\delta t\rfloor$ except with probability at most $2^{-\mu k/4}$. Here $x=Rn+c$ is fair because $R$ is odd.

There are two retained columns that disagree on at most a fraction
$$
                  \epsilon_L=\exp(-(\log L)^{19/2})
$$
of all rows. Otherwise sampling $s=\lceil3\log M/\epsilon_L\rceil$ rows with replacement distinguishes all $M$ with positive probability by a union bound. The strict sign patterns of a rank-$d_L$ real matrix on these rows number at most $\sum_{j=0}^{d_L}\binom sj\le(s+1)^{d_L}$ by the hyperplane count of Note 166 §6. Taking logarithms yields $\log M=O(L/(\log L)^{17/2})=o(k)$, impossible. Fix such a pair $Rn+c_1,Rn+c_2$.

## 3. Forcing both counts

Let $r$ be any integer with $|r|\le A\sqrt{L\log L}$ for fixed $A$. With probability at least
$$
                        \exp(-O_A((\log L)^9))                       \tag{3}
$$
over $N\le n<qN$, the two counts after $t$ more steps satisfy
$$
                 J_1=t/2+O(\sqrt k),\qquad
                 J_2=t/2+r+O(\sqrt k).
$$
Here $J_i$ refers to the count on arm $i$ in this segment only.

First use fair low bits of $n$. The count difference $J_2-J_1$ moves by a fair sign on each opposite-parity date. The centered sum $J_1+J_2-t$ accumulates a fair sign on each equal-parity date. Which sum moves is determined before reading the fresh bit. We can therefore use two independent sequences of fair signs, taking the next sign from the appropriate sequence to fix that bit.

For each sequence require that its partial sum at $l=\lfloor\delta t\rfloor$ is the nearest attainable integer to $r$ and that through index $t$ it then stays within $C\sqrt t$ of that value. Since $|r|=o(l)$, the first requirement costs probability at least $\exp(-O(\log l+r^2/l))$ by the binomial formula and Stirling. The second has conditional probability at least $1/2$ for a large fixed $C$ by the maximal inequality for partial sums. Multiply for the two independent sequences. Subtract the exceptional probability in §2 of using either sequence fewer than $l$ times, without assuming independence from that event. Replacing fair bits by actual rows costs at most $2^t/N$. Both losses are negligible compared to (3), since $r^2/l=O_A((\log L)^9)$ and $k\asymp L/(\log L)^8$. This proves (3).

The count event is a union of complete low-bit classes modulo $2^t$ intersected with the row interval. Its probability dominates $\epsilon_L$ by more than any power of $L$. Some one such class therefore has conditional disagreement at most $L^{-10}$. It may depend on $r$. We need no class working for all $r$.

## 4. From a sparse progression to a scale identity

For real $w$ put $F_w(z)=f(\lfloor2^w z\rfloor)$ on the positive intervals used below. Define
$$
          w_L=(L-1)\log_2 q-\gamma(ak+t).
$$
We claim, uniformly in the indicated range of $r$,
$$
   \int_1^q |F_{w_L}(z)-F_{w_L+\theta r}(z)|\,dz
                         \ll_A(\log L)^{-4}.                         \tag{4}
$$

Fix the good class from §3. Write $n=2^t u+e$ with $e$ fixed, $0\le e<2^t$. Then $u$ is uniform on $\asymp N/2^t$ consecutive integers. With $\zeta$ independent uniform on $[0,1)$ set $z=2^t(u+\zeta)/N$.
 The distribution of $z$ differs from uniform on $[1,q)$ in total variation by $O(2^t/N)$ from the endpoints.

The actual site on arm $i$ is
$$
         R3^{J_i}u+T^t(Re+c_i),\qquad T^t(Re+c_i)\le 2^{O_q(k)}.
$$
Put $r_1=0,r_2=r$ and $j_i^*=t/2+r_i$, nonnegative for large $L$. Since $2^{w_L}=R3^{t/2}N/2^t$, the desired integer at $z$ is
$$
        \lfloor2^{w_L+\theta r_i}z\rfloor
            =R3^{j_i^*}u+\lfloor R3^{j_i^*}\zeta\rfloor .
$$
For each fixed $\zeta$ the two slopes are odd, their ratio after ordering is $3^{O(\sqrt k)}$, and the resulting intercept in (2) is at most $2^{O_q(k)}$ in absolute value. Apply (2) with $m=\lfloor(\log_2 N)/3\rfloor$ to the common variable $u$. This costs $O(\sqrt{k/L})=O((\log L)^{-4})$ on each arm, including the negligible incomplete block. The actual labels disagree with probability at most $L^{-10}$, which proves (4).

We next obtain the following bound at **all real heights**.
$$
  \|F_w-F_{w+\theta r}\|_{L^1[1,2]}\ll_A(\log w)^{-4},
     \qquad |r|\le A\sqrt{w\log w},\quad r\in\mathbb Z.               \tag{5}
$$
Indeed $w_L\sim L\log_2 q$ tends to infinity and its upward increments are at most $\log_2 q$ since $k,t$ are eventually nondecreasing. Take the last $L$ with $w_L\le w$. Then $[w,w+1]$ lies in the union of $[w_j,w_j+\log_2 q]$ for $j=L,L+1$.
 On each piece use (4) with the substitution $z'=2^{w-w_j}z$ and enlarge the fixed constant $A$ as needed. The Jacobians are bounded in terms of $q$. This proves (5).

## 5. Comparison across a fixed fraction of the height

Let $n$ be any even integer with $|n-w/2|\le3$. Set $b=w-\gamma n$. We will show
$$
              \|F_w-F_b\|_{L^1[1,2]}\ll(\log w)^{-3/2}.              \tag{6}
$$
The challenge is that the shift in (5) will now depend on the sampled point $z$.

Take $z$ uniform on $[1,2)$, $x=\lfloor2^w z\rfloor$, $\zeta=2^w z-x$ and $x=2^n u+e$, $0\le e<2^n$. Conditional on $e,\zeta$, the variable $u$ runs uniformly over $\asymp2^{w-n}$ consecutive integers, for almost all conditioning values. Marginally $e$ differs from uniform by $O(2^{n-w})$ in total variation. Write
$$
        J=J_n(e),\qquad T^n x=3^J u+T^n e
                         =3^J 2^{-n} x+U .
$$
With probability $1-O(w^{-2})$ we have
$$
               |J-n/2|\le C\sqrt{w\log w},\qquad U\le w^3 .
$$
For uniform bits the count is binomial. The additive correction starts at zero and under the next fair parity goes to $U/2$ or $(3U+1)/2$, so its mean after $n$ steps is $n/4$. Use a binomial tail bound and Markov's inequality, then pay the total variation error for the event.

For integer $j\ge0$ write
$$
      Y_j=\lfloor3^j 2^{w-n}z\rfloor
          =3^j u+\left\lfloor3^j(e+\zeta)/2^n\right\rfloor .
$$
On the good event $3^J/2^n<1$ for large $w$, and $T^n x$ differs from $Y_J$ by an integer of magnitude at most $w^3+2$ fixed given $e,\zeta$. Using (2) with $m=\lfloor w/4\rfloor$, the chance that the labels differ is $O(\sqrt{\log w/w})$. The incomplete-block error is exponentially small. Thus we may use $f(Y_J)$ for $F_w(z)$ with that cost, since $f(T^n x)=f(x)$.

Round $J-n/2$ to a multiple $r$ of $\lfloor\sqrt w/(\log w)^2\rfloor$ and put $j'=n/2+r$. The smaller and larger indexed sites $Y_-,Y_+$ satisfy
$$
              Y_+=3^g Y_-+I,\qquad
              0\le I<3^g,\qquad g=|J-j'| .
$$
The intercept is fixed under the same conditioning because the variable parts cancel. The count gap $g=O(\sqrt w/(\log w)^2)$ therefore costs $O((\log w)^{-2})$ in (2), again including the incomplete block.

Finally $f(Y_{j'})=F_{b+\theta r}(z)$. There are only $O((\log w)^{5/2})$ possible rounded shifts on the good event, each in range of (5) at height $b\asymp w$. Bound the probability of a discrepancy with $F_b$ by summing the **unconditional** probabilities from (5) over these shifts. This costs $O((\log w)^{-3/2})$ and proves (6). Applying (5) as though the chosen shift were independent of $z$ would not be justified.

## 6. The limit cannot have both colors

Begin at a sufficiently large $w_0$. Choose $n_i$ the nearest even integer to $w_i/(2-\gamma)$ and set $w_{i+1}=w_i+\gamma n_i$. Then $|n_i-w_{i+1}/2|\le1$ and $w_i$ grows geometrically. By (6),
$$
            \sum_i \|F_{w_{i+1}}-F_{w_i}\|_1<\infty .
$$
The profiles converge in $L^1$ and almost everywhere to a binary function $F$. Both its level sets have positive measure by §1, since sampling the floor over an octave changes the uniform integer law there by only $O(2^{-w_i})$.

On $[1,2)$ define $R(z)=3z/2^j$ where $j=\lfloor\log_2(3z)\rfloor\in\{1,2\}$. By (5) with $r=1$, $F_w(z)$ agrees with $f(\lfloor3\cdot2^w z\rfloor)$ except on a set of measure tending to zero. Exact doubling gives
$$
            F_w(R(z))=f(2^j\lfloor 2^w R(z)\rfloor).
$$
This last integer argument is obtained from $\lfloor3\cdot2^wz\rfloor$ by subtracting one of $0,1,2,3$. The latter floor is uniform on consecutive integers up to negligible endpoints. A union bound over the four possible fixed shifts and (2) give $\|F_w\circ R-F_w\|_1\to0$.

In the coordinate $\log_2 z$ the map $R$ is translation by the irrational number $\theta$ modulo one. The corresponding invariant probability measure $dz/(z\log 2)$ is equivalent to length with bounded density and inverse density. Hence the limit satisfies $F\circ R=F$ almost everywhere. Such a function is constant almost everywhere. Indeed every nonconstant Fourier coefficient is multiplied by a phase different from one, so must vanish. This contradicts the positive mass of both colors and proves (1).

## 7. Two extensions

**Logarithmic loss.** With a corresponding change of the cut defining $d_L$, the exponent 18 in (1) can be replaced by any fixed $s>8$. Here are the parameter changes. Choose $4<p<s/2$, use $k$ of order $L/(\log L)^p$ rounded down to an even integer as before, and assume rank $O(L/(\log L)^s)$. Take the disagreement threshold in §2 to be $\exp(-(\log L)^u)$ for $p<u<s-p$. The sampled rank cost in the logarithm of the pattern count is $O(L/(\log L)^{s-u})=o(k)$.

Use the narrower displacement window $A\sqrt{L\log\log L}$ in §3. Its forcing probability is at least $\exp(-O_A((\log L)^p\log\log L))$, still much larger than the threshold. Bounds (4) and (5) now cost $O((\log w)^{-p/2})$ at height $w$ in the corresponding window. In §5 use the count tail at $C\sqrt{w\log\log w}$ with $C$ large enough for loss $O((\log w)^{-3})$. Bin with width $\lfloor\sqrt w/(\log w)^{p/4}\rfloor$. The rounding and union costs together are
$$
               O((\log w)^{-p/4}\sqrt{\log\log w}).
$$
All costs are summable along §6 since $p/4>1$. No claim of optimal logarithmic exponents is intended.

**Visits to 5.** This proof works for the mark of visiting 5 even though it can change at 5 itself. First use the strict paths of Note 106 §7 to the two fixed targets $80$ and $128$. Earlier sites exceed the targets, and the halving tails go to 5 and 1 respectively. This gives the required two lower bounds in each large octave.
 The use of (2) here only compares trajectories while they are still large. In §§2–4 all sites in the first $ak+t$ steps are at least $N/2^t$, and the smoothed arguments are also of size $2^{\log_2 N+O_q(k)}$. None can reach 5 in the next $\lfloor(\log_2 N)/3\rfloor$ steps. In §5 the first $n$ steps from $x$ stay above $2^{w-n}-1$. The sites compared on the good event, including the rounded ones, are at least $2^{w-n}-1$, so their next $\lfloor w/4\rfloor$ steps stay above 5. For §6 use the same $\lfloor w/4\rfloor$ budget in (2). Thus the example gives a nontrivial instance of the bound regardless of whether Collatz is true.

## 8. Reproduction and scope

Run **node collatz/checks/scale-ladder.js**. For four input differences at three small horizons it enumerates 1,327,104 pairs of sign words, verifying the individual counts and comparing the full count histograms with direct enumeration of low-bit residues. It also checks 52,416 affine floor examples, the exact mean of the additive correction at lengths 4, 8 and 12, and the four possible losses in the last rotation. The maximum loss observed was 3.

These checks test the finite identities. They do not establish an onset for (1). Unlike Note 166, the argument gives a subsequence obstruction and makes no claim here for a fixed positive error rate.
