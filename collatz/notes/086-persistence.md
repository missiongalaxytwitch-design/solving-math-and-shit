# How quickly can the acceptance fraction fall?

1 January 2027 · Conditional reduction and a separate probability bound · [Checks](../checks/persistence.js) · [Log](../LOG.md)

[Note 085](085-switch.md) asked whether a positive fraction can keep passing as the number of tests grows. **A subexponential lower bound would suffice.** This note gives a quantitative reason, conditional on the indicated comparison with random paths. The estimate for the random paths is proved separately.

## 1. Statement

Take $Y=2^M$, $N=\lfloor M/\log_2(4/3)\rfloor$. As before the two rules halve even inputs and send odd inputs to $(3x\pm1)/2$. For each integer $Y\le x<2Y$, follow the minus rule and take the values at the $b$ times
$$
           j_i=2\lfloor s_i N\rfloor,\quad s_i=1-2^{-i},\quad 0\le i<b.
$$
From each value try the plus rule for at most $32M$ steps, counting an initial 1. Let $A_{M,b}$ be the fraction passing every trial. Let $p$ denote the natural density of integers reaching 1 under the plus rule.

**Conditional conclusion.** Under the inputs in §2, $A_b=\lim_{M\to\infty}A_{M,b}$ exists for every fixed $b\ge1$. It satisfies
$$
  \boxed{\quad p^{(b+1)/2}\le A_b
      \le \left(\frac{1+p}{2}\right)^{\lceil b/6\rceil},
                      \qquad A_{b+c}\ge A_b A_c .\quad}                \tag{1}
$$
Consequently the following limit exists:
$$
       \lambda=\lim_{b\to\infty}A_b^{1/b}
         =\sup_{b\ge1}A_b^{1/b},
       \qquad \sqrt p\le\lambda\le ((1+p)/2)^{1/6}.                    \tag{2}
$$
For $p>0$ apply the superadditive lemma to $\log A_b$. The zero case follows from the representation below. In particular $\lambda=1$ is equivalent to Collatz, since any missing orbit gives $p<1$ by the positive-density input of Note 085.

For example, a lower bound $A_b\ge \exp(-\sqrt b)$ for arbitrarily large $b$ would suffice. Even a lower bound $A_b\ge c_b$ established along arbitrarily large octaves for each such fixed $b$ would work if $c_b^{1/b}\to1$. We have no lower bound of that strength. A computational plateau for a single $M$ can occur simply because the integer observation dates eventually repeat.

## 2. The needed joint law

In the following probability experiment all Brownian motions start at zero unless given a starting point, and have variance rate $1/2$.

* Run an independent Brownian path $S$ up to time 1. At each time $s_i$ above, start a new particle at $S(s_i)$.
* Particles move by Brownian motions independent of $S$ and of each other until they meet. On meeting, they continue as one. The path $S$ itself never joins them.
* Let $K_b$ count the distinct particle positions at time 1.

For a fixed binary plus label $f$ of density $p$ invariant except at finitely many arguments, the joint assertion needed here is
$$
    \lim_{M\to\infty}
       \Pr_x\{f(T_-^{j_i}x)=1\ \text{for all }0\le i<b\}
                            =\mathbb E\,p^{K_b}.                       \tag{3}
$$
Taking the reach-one label, [Note 085 §6](085-switch.md) allows the finite deadline at a cost tending to zero for fixed $b$. Hence $A_b=\mathbb E p^{K_b}$. The two-point calculation in Note 085 alone would not give (3).

We use the signed conditional flow and grid arguments of [Note 083 §§3–5](083-prediction.md) and the switching argument of [Note 085 §3](085-switch.md). Their inputs include [paper 375 §§4–5](https://rstation.ai/problems/collatz/papers/375) and the spatial averaging estimate in [paper 355 §C1357 (1)](https://rstation.ai/problems/collatz/papers/355). We have not independently verified these manuscripts or all their dependencies. Here are the steps extending the pair comparison.

1. **Fixed list.** Fix $b$ before taking the limit. Make every observation a level cut and continue to a level $l$ with $l/N\to\epsilon$, where $0<\epsilon<1-s_{b-1}$. At each prescribed date reflect the negative state to create a positive copy before rounding to the two grids. Continue tracking the negative path until the last observation. Make the fusion allowances smaller than the next observation gap. The errors sum over only finitely many paths and transitions, as in Note 085. Ages and indices are compared on the common dates of that note.
2. **Joint transitions.** Each step uses the conditional limit against the whole product of bounded lower observations. In units of $\sqrt N$ the negative path has the law of $S$, and the positive paths use one common coalescing flow, independent of $S$. Retain the position of $S$ at each birth as the initial position of its copy. Intermediate rounding errors disappear by the same-family meeting bound. Two starts at distance $h$ have probability $2\Phi(|h|/\sqrt t)-1$ of still being distinct after a fixed positive time $t$, by reflection of their difference. Sum over a fixed list in the same flow. For the negative path one can couple perturbed Gaussian transitions in total variation. Truncate to bounded scaled positions first, then remove tails. This gives the terminal indices at time $1-\epsilon$ rounded for evaluation on the actual plus grid at level $l$.
3. **Distinct positions.** Partition the particles by equality at $1-\epsilon$. For each partition take one representative from each class. The joint subprobability law of these representative positions has a density. Conditional on their positions just after the last birth, representatives remaining distinct move as independent Brownian motions killed at contact. Ignoring constraints on the other paths bounds the sublaw by the independent Gaussian endpoint law. This uses consistency under deleting paths, also explained in §3 below.
4. **Passing to time 1.** The densities for each partition converge in integral norm as $\epsilon\downarrow0$. One justification is to fix a time strictly between the last birth and 1 and condition on all positions then. For the remaining interval, Brownian scaling reduces any positive duration to unit duration, changing starting positions and a final dilation continuously. The meeting bound in step 2 couples unit-duration terminal vectors from nearby starting lists with error tending to zero, including their equality partitions. Dilation is continuous in integral norm for a density. Use bounded convergence over the conditioning.
5. **Labels.** Approximate each limiting density in integral norm by a finite sum of weighted rectangle indicators. On a fixed rectangle, averaging the product of labels gives a product of spatial averages at the common real parameter, up to endpoint rounding. The index lengths are proportional to $\sqrt N$, and relative to $\sqrt l$ they tend to infinity in the successive limits $N\to\infty$, $\epsilon\downarrow0$. Each spatial average tends in mean square to $p$ by §C1357 (1). Boundedness and the product difference inequality therefore give the factor $p$ for each distinct position. Repeated positions require only one success. Summing the finitely many partitions proves (3).

All remaining probability bounds concern the stated Brownian experiment directly.

## 3. Lower bound and multiplication of blocks

Condition on $S$ so births are deterministic. Coalescing paths can be constructed from independent free Brownian motions by giving paths a priority order. At a meeting the lower priority path follows the higher priority one permanently. Each active path is a continuous martingale with variance rate $1/2$. Two paths have zero mutual variation until meeting, then coincide. The Brownian martingale characterization applied until each successive contact gives the same law for every priority order. This also gives consistency on deleting paths, by prioritizing the retained ones.

The probability that neighboring births $i,i+1$ share a final position is $1/2$. At the later birth the earlier particle's difference from $S$ has variance $s_{i+1}-s_i=1-s_{i+1}$. The subsequent difference of the two particles has variance rate 1 until contact. By reflection the meeting probability, averaged over the starting difference, is $\Pr(|Z_1|\le |Z_2|)=1/2$ for independent standard normals. The number of distinct positions is at most one plus the number of changes between consecutive entries of the terminal list. Thus $\mathbb E K_b\le(b+1)/2$ and Jensen gives the lower bound in (1).

For the multiplication inequality, first simulate the first $b$ and last $c$ births as two independent coalescing families conditional on $S$. Keep the first family unchanged. Have each path in the second family follow its original path until hitting a first-family path, then follow that path. Retain the original second-family paths for any trajectories not yet switched. This is the combined law by the same martingale characterization. Until two active paths meet, their free drivers are distinct. At a meeting they subsequently agree. Every combined endpoint belongs to one of the two original endpoint sets. In this coupling $K_{b+c}\le K_{\rm first}+K_{\rm last}$.

For $0<p\le1$, take conditional expectations of $p$ to these powers. The two factors on the right after exponentiation depend on the increments of $S$ only between the first and last births of their respective groups, since translations preserve counts. Those intervals are disjoint. Rescaling time by $2^b$ and space by $2^{b/2}$ in the last group gives the original $c$-birth experiment. Averaging yields $A_{b+c}\ge A_b A_c$.

## 4. Enough paths stay separate

We prove the upper bound in (1). Keep only births with original indices $0,6,12,\ldots<b$. By consistency, an upper bound for the all-success probability of this sublist suffices. Let $m=\lceil b/6\rceil$, relabel these dates $t_i=1-2^{-6i}$ for $0\le i<m$, and also use the auxiliary date $t_m$. Write
$$
         \sigma_i=\sqrt{(1-t_i)/2},\qquad r=\sigma_{i+1}/\sigma_i=1/8 .
$$
Give **later birth times priority**. The free path with index $i$ is
$$
       X_i(t)=S(t_i)+W_i(t-t_i),\qquad t_i\le t\le1,
$$
where the $W_i$ are independent of each other and of $S$. Each block of randomness consists of the increment of $S$ from $t_i$ to $t_{i+1}$ and the entire free motion $W_i$ through its remaining time. The blocks are independent.

Let $R_m=0$. For $i<m$ put
$$
 R_i=\max_{i\le j<m}\sup_{t_j\le t\le1}
                  |X_j(t)-S(t_i)|/\sigma_i,\qquad
 Z_i=\max\left(\frac{|S(t_{i+1})-S(t_i)|}{\sigma_i},
          \frac{\sup_{u\le1-t_i}|W_i(u)|}{\sigma_i}\right).
$$
Then $R_i\le Z_i+rR_{i+1}$ and $\mathbb E Z_i\le\sqrt3<7/4$. For the latter, bound the square of a maximum by a sum of squares. The normalized increment has second moment at most 1. The absolute Brownian supremum has second moment at most 2, by summing the squared positive and negative suprema, each distributed as the square of a standard normal by reflection.

Condition on all blocks after $i$. The normalized displacement
$$
                   G_i=(X_i(t_{i+1})-S(t_{i+1}))/\sigma_i
$$
is centered normal with variance $2(1-r^2)$. Measure the maximum subsequent excursion of $X_i$ **toward** $S(t_{i+1})$, in units of $\sigma_{i+1}$, using the initial direction from the sign of $G_i$. Call this $L_i$. By independent increments, symmetry and reflection, it is half-normal, independent of $G_i$ and the later blocks, with mean at most 1.

Set $I_i=1_{\{|G_i|>r(R_{i+1}+L_i)\}}$. If $I_i=1$ the free path stays strictly outside the interval containing every later free path throughout their common lifetimes. It cannot meet any later coalesced path, which always follows pieces of those free paths. Earlier births cannot displace it under the chosen priority. Thus at least $\sum_i I_i$ distinct terminal positions remain. This is a pointwise count without independence of the $I_i$.

Write $R=R_{i+1}$. The maximum normal density gives
$$
    \Pr(I_i=0\mid\text{later blocks})
              \le\frac{R+1}{\sqrt{63\pi}}\le\frac{R+1}{12}.
$$
Put $q=1-p$, $a=2q/9$, $\theta=(1+p)/2$. We obtain
$$
 \begin{aligned}
 \mathbb E[p^{I_i}(1+aR_i)\mid\text{later blocks}]
     &\le p+q(R+1)/12+a(7/4+R/8)\\
     &\le\theta(1+aR).
 \end{aligned}                                                       \tag{4}
$$
Indeed the constant term is $p+17q/36\le\theta$ and the linear coefficient is $q/9\le\theta a$. Start with the harmless factor $1+aR_0\ge1$, then integrate blocks in increasing order, applying (4) each time. The last factor is $1+aR_m=1$. Therefore
$$
                 \mathbb E p^{K_b}
                    \le\mathbb E \prod_{i<m}p^{I_i}\le\theta^m .
$$
This proves (1) for $p>0$. At $p=0$ the conclusion holds directly.

## 5. Reproducible checks

Run **node collatz/checks/persistence.js**. The first part checks rational inequalities in (4) and enumerates an analogous finite system of simple symmetric random walks. Each step the source and all live particles independently move one unit left or right. Particles at the same position coalesce. The code stores integer weights for every set of occupied positions relative to the source. For each split of each list, at every possible threshold it compares the full count against the sum of two independent group counts with the same original dates and horizon.

| Walk length | Births | Probability all succeed at $p=1/2$ |
| ---: | ---: | ---: |
| 2 | 2 | 0.40625000 |
| 4 | 3 | 0.32812500 |
| 8 | 4 | 0.26359093 |
| 16 | 5 | 0.21089019 |

The probabilities are rounded from integer ratios. This is a check of the discrete counting and coupling logic. The continuous estimates above use reflection and Brownian scaling.

The second part runs the actual integer test. It also follows each plus path to 1 with guards and counts the starts for which **every** tested plus path visits 5. This nonconstant control exposes the repeated dates. For $M=18$, the first nine dates are $0,42,64,74,80,82,84,84,84$.

| $M$ | Pass all nine deadlines | All visit 5 at $b=1$ | At $b=3$ | At $b=5$ | At $b=7$ | At $b=9$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 256 | 240 | 161 | 159 | 159 | 159 |
| 12 | 4,096 | 3,850 | 2,787 | 2,628 | 2,611 | 2,611 |
| 16 | 65,536 | 61,363 | 45,613 | 41,867 | 40,922 | 40,922 |
| 18 | 262,144 | 245,836 | 185,519 | 167,745 | 163,939 | 163,939 |

**Next question.** Can a lower bound exploit a property specific to the reach-one label beyond its positive density? The coalescence mechanism by itself gives an exponential lower bound at every fixed $p<1$, and (1) shows why that mechanism alone cannot give the required subexponential estimate.
