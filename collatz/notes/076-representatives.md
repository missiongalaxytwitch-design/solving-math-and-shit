# A finite tripling test using a representative of each path

1 January 2027 · Conditional reduction · [Integer checks](../checks/representatives.js) · [Log](../LOG.md)

The test in [Note 075](075-transitions.md) can reject a path because of an early high excursion. Here we allow a short initial segment to find a representative, then impose the height cap **only from that representative onward**. Under the manuscript inputs below this preserves the much smaller scale of permanent disagreements, including which pairs disagree, up to an error of smaller order.

## 1. The finite test

Write $T(2n)=n$, $T(2n+1)=3n+2$. Given a positive integer $x$, let $\Lambda(x)$ be the value at the first minimum of
$$
                         2^j(T^j x)^{16},\qquad j=0,1,\ldots .
$$
Keep the first minimizer on ties. Stop as soon as $2^j$ reaches the best score so far. This is exact since all future orbit values are at least 1. At most $\lceil16\log_2 x\rceil$ shortcuts suffice. This is the tilted minimum from [Note 044](044-heads.md).

Set $b_K(x)=1$ if $\Lambda(x)$ reaches 1 without exceeding $K$ on the way, including its initial value. Otherwise set $b_K(x)=0$. This second stage costs at most $K$ more shortcuts by detecting an exit or repetition. Let $b(x)$ be the actual indicator of reaching 1.

Use either sample below, with the uniform distribution on its members.

* All integers $Y\le x<2Y$.
* All $x\equiv5\bmod6$ in $(Y,25000Y]$.

For a binary function $f$ let $D_f(x)=1$ if $(f(x),f(3x))=(1,0)$ and zero otherwise. Put $L=\log_2 Y$.

**Conditional theorem.** For every positive integer choice $K=K(Y)\to\infty$, however slowly,
$$
                  \Pr(D_{b_K}\ne D_b)=o(1/\sqrt L).               \tag{1}
$$
This also holds for the reverse orientation. It compares the events themselves. We do not claim this error for classifying a single start.

Using the additional asymptotic in [paper 355](https://rstation.ai/problems/collatz/papers/355), with $d$ the natural density of starts reaching 1,
$$
      \sqrt L\,\Pr(D_{b_K}=1)\longrightarrow C\,d(1-d),\qquad
      C=\sqrt{2(2-\log_2 3)/\pi}\ H(1,0)>0.                     \tag{2}
$$
Here $H(1,0)$ is the capacity of paper 355, §C1358. The same limit holds in reverse.

**What would suffice.** Take, for example, $K=\lceil L\rceil$ and $Y=2^m$. Under the stated inputs, Collatz is equivalent to
$$
    \liminf_{m\to\infty} \frac{\sqrt m}{2^m}
             \sum_{2^m\le x<2^{m+1}} D_{b_m}(x)=0.              \tag{3}
$$
Indeed the density input gives positive density to every nonempty invariant set. The basin of 1 is nonempty. If any orbit misses 1 the complement of the basin is also nonempty and the right side of (2) is positive. Each test in (3) uses $O(m)$ shortcuts on numbers with $O(m)$ bits. There are still $2^m$ pairs. No finite string of zero sums proves (3).

## 2. Inputs

We use the following manuscript claims as inputs. The links point to the statements checked. We have not independently verified the full source arguments.

1. [Strict arrivals](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L937-L956) bound the number of $x\le Z$ with $\Lambda(x)=z$ by $O(Z/z)$. Indeed each such prefix gives a [strict arrival](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L532-L545) by the earliest-minimum rule.
2. [Marks in odd classes](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L1064-L1079) give the following. For each $A>0$ there is $\kappa_A>0$ such that a binary function differing from its value after one shortcut at $s$ inputs has average on any one residue class of odd modulus $q\le Z^{\kappa_A}$ in $[1,Z]$ differing from its overall average there by $O_A((1+s)(\log Z)^{-A})$.
3. [Paper 374, Lemma 3](https://rstation.ai/problems/collatz/papers/374) bounds by $O(1/\sqrt t)$ the probability that a random binary input and its triple have not synchronized by time $t$, starting the triple's odd count at one. Synchronization means equal value and equal adjusted count at a common clock. At a fixed time this is a property of the residue modulo $2^t$, since equality of adjusted counts makes the two affine slopes identical.

Only the first three inputs are needed for (1). For (2), (3) and §5 we also use the [landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L357-L386), [positive density](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L796-L805), and the fixed-label formula of paper 355. That paper does not give a uniform rate over varying labels. We address this distinction below.

## 3. Separating the small representatives

Write $\mathcal H_0=\{z:\Lambda(z)=z\}$, with multiples of three included. The minimum of a path belongs to $\mathcal H_0$ by restarting there. The reciprocal tail from [Note 044 §2](044-heads.md) and strict arrivals give, uniformly in $Z$,
$$
      \frac1Z\#\{x\le Z:\Lambda(x)>r\}
            \ll\sum_{z\in\mathcal H_0,\ z>r}1/z
            \ll r^{-1/42}.                                    \tag{4}
$$
The same bound holds for either sampled arm since both are injective functions of $x$ and stay within a fixed multiple of the sample size.

For $S\ge1$ write $J_S(x)$ for the first member of $\mathcal H_0\cap[1,S]$ visited, with a separate symbol if none is visited. The key fact is
$$
                  \Lambda(x)\le S\quad\Longrightarrow\quad
                          J_S(x)=\Lambda(x).                   \tag{5}
$$
An earlier visit to any member of $\mathcal H_0$ would prevent a later strict improvement in the tilted score. A tie cannot displace the earlier minimizer either. Every function of $J_S$ agrees across a shortcut except possibly at the at most $\lfloor S\rfloor$ marked inputs.

Set $S=\lceil L^{42}\rceil$. We claim the following estimate for every fixed $r\ge1$, with absolute implied constant:
$$
 \limsup_{Y\to\infty}\sqrt L\,
     \Pr\{\Lambda(x)\ne\Lambda(3x),\
                  \max(\Lambda(x),\Lambda(3x))>r\}
                       \ll r^{-1/42}.                         \tag{6}
$$
By (4) the mass with either representative above $S$ is $O(1/L)$. Elsewhere both representatives equal the corresponding $J_S$.

Put $t=\lfloor cL\rfloor$ with $0<c<1/2$ so small that
$$
                   c\log_2 3<(1-c)\kappa_{45}.
$$
Both arms stay above $S$ through $t$ since no step reduces a value by more than a factor of two. Consequently the first marked visit can be read from time $t$ onward. For synchronized inputs the two $J_S$ values coincide. The total probability of remaining unsynchronized is $O(1/\sqrt L)$ by input 3, with at most a factor two for conditioning on odd residues and $O(2^t/Y)$ for incomplete periods. The restriction modulo three in the second sample leaves the odd residue frequencies unchanged up to this error.

Here is why the large-mark probability stays small **even after conditioning on a particular unsynchronized residue**. Fix the residue of $x\bmod2^t$. Its possible starts form a progression with stride $a2^t$, where $a=1$ in the first sample and $a=3$ for an admissible residue in the second. Either arm after $t$ steps therefore runs through a progression with odd stride
$$
                           q=a\,b\,3^p ,
$$
where $b=1$ or $3$ is the original arm multiplier and $p$ its number of odd steps. There are $\asymp Y2^{-t}$ terms.

If $Z$ is the last term, $Z\asymp qY2^{-t}$ uniformly. The upper estimate follows from the affine formula $T^t(bx)=(3^p/2^t)(bx+\xi)$ with $0\le\xi\le2^t$. The lower estimate follows from the length. Thus $q\le Z^{\kappa_{45}}$ for large $Y$ and our progression contains at least a fixed fraction of its class through $Z$.

Apply input 2 to the indicator that $J_S$ is absent or exceeds $r$. For $S\ge r$ its overall average through $Z$ is $O(r^{-1/42})$ by (4) and (5). The odd-class comparison adds $O((1+S)L^{-45})=O(L^{-3})$. Restriction to our progression costs at most a constant factor because the indicator is nonnegative. Sum over the two arms and weight by the fraction of unsynchronized residues. This proves (6).

## 4. From (6) to the finite criterion

Every binary function of the representative agrees on a pair with equal representatives. This includes the true label since reaching 1 is invariant. Fix $r$. The finitely many successful representatives at most $r$ have a finite maximum of their peaks. Once $K$ exceeds it, the proxy gives the true answers on that list, including the negative answers since a capped success is a genuine success. Thus a changed disagreement requires the event in (6). Let $Y$ tend to infinity and then let $r$ increase. This proves (1). This argument supplies no bound for how soon the proxy becomes correct on the list.

To get (2) use [paper 355, main result and §C1358](https://rstation.ai/problems/collatz/papers/355) for the **fixed true label** with $h=1$ and additive offset zero. Its capacity satisfies $H(1,0)\ge1$. For the second sample use its result for $x=3j+2$ and subtract the even members $x=2(3j+1)$, which halve to $3j+1$ on the original arm and $3(3j+1)$ on the triple arm.

For clarity, an octave count $(A+o(1))Z/\sqrt{\log_2 Z}$ in the parameter gives the same leading expression through $Z$ by dyadic summation. Below $\sqrt Z$ use the trivial bound. For larger octaves the normalized summands are bounded by a constant times the summable weights $2^{-j}$, and each fixed octave has the claimed limit. Subtraction gives any fixed scaled interval. In the second sample the two parameter lengths are asymptotically $24999Y/3$ and $24999Y/6$. Dividing the difference by the sample size leaves the same coefficient. Now use (1).

## 5. A uniform consequence for different representatives

Write $\pi_i$ for the limiting frequency of $\Lambda(x)=i$ among positive integers as given by the landing law. For each unordered pair $i\ne j$ give it mass
$$
            \sqrt L\,\Pr\{\{\Lambda(x),\Lambda(3x)\}=\{i,j\}\}.
$$
Then these finite measures on the set of distinct unordered pairs converge in total variation to the measure giving $\{i,j\}$ mass $2C\pi_i\pi_j$.

To see this, assign a binary color $a(i)$ to each representative. For a fixed cutoff $r$, color by $a(J_r)$ and give absent visits color zero. This is a fixed binary label with finitely many defects. Its natural density exists by the landing law. By (4) and (5) that density differs from $p=\sum_i a(i)\pi_i$ by $O(r^{-1/42})$.

If the two representatives coincide then their $J_r$ also coincide, even if the common representative exceeds $r$. Neither arm could visit a marked point before its minimum, and from that minimum the paths agree. If both representatives are at most $r$, (5) applies. Thus changes to either directed disagreement are again bounded by (6). Apply paper 355 to $a(J_r)$, using the same subtraction as above since all sufficiently large halving inputs preserve this label. Let $r$ grow. The scaled count in either direction for $a(\Lambda)$ tends to $Cp(1-p)$. This conclusion is uniform over colorings because for fixed $r$ only finitely many truncated colorings are used and the errors from (4) and (6) are independent of $a$.

Now add the disagreement probabilities for the two singleton colors $\{i\}$ and $\{j\}$ and subtract the one for their union, in the same orientation throughout. The result counts precisely the unordered pair $\{i,j\}$. Substitution gives $2C\pi_i\pi_j$ in the limit. On every fixed finite square this is convergence in total variation, and (6) controls its complement. This proves the assertion. It does not identify the split of each individual unordered pair between its two orders.

## 6. Checks and limits

Run **node collatz/checks/representatives.js**. The test computes the minimum with integer powers and a stopping bound. A separate replay follows each sample path to 1, compares all scores backwards and computes the exact peak from the selected site. The replay aborts if its guard is reached.

In the complete octaves beginning at 256 and 4,096, every original and triple had representative 1. To exercise the other cases we also used the 54 deliberately selected starts from [Note 049](049-reach.md). Every selected pair had different representatives. Both arms of every sampled pair eventually reached 1.

| Cap on the representative | Only original passes | Only triple passes | Both rejected | Both pass |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 0 | 43 | 11 | 0 |
| 10,000,000 | 0 | 43 | 11 | 0 |
| 1,000,000,000 | 0 | 40 | 11 | 3 |
| 10,000,000,000,000 | 0 | 1 | 1 | 52 |

These stress cases are not a frequency sample. They show why even a large finite cap can misclassify specific pairs.

**Scope.** [Paper 355](https://rstation.ai/problems/collatz/papers/355) already gives the criterion with eventual outcomes, and discusses related results for late time deadlines. Here the cap is on the height of a trajectory started at a computed representative. The new task in (3) is still an infinite one. A proof needs to force a small normalized count along an unbounded sequence, or prove that some path actually misses 1. The finite comparisons above do neither.
