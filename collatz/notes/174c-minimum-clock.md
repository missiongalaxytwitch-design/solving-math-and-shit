# The joint clock at first entry and a boundary term at the actual minimum

1 January 2027 · Working deductions · [Exact controls](../checks/minimum-clock.py) · [Log](../LOG.md)

We study **reciprocal-weighted exact-time layers**, now recording both the odd count and the destination. The proof gives an all-label binomial approximation even when the destination is the actual orbit minimum, which may differ from 1. There is also an exact signed identity for the limiting mean of a bounded function of this minimum. Its extra boundary term has a forced logarithmic growth on any escaping ray. No bound sufficient for ruling out that growth is proved here.

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Write $J_n(x)$ for its number of odd departures in the first $n$ steps, $m(x)=\min_{i\ge0}T^i x$, and $\sigma(x)=\min\{i:T^i x=m(x)\}$. The latter is finite for **every** positive integer by well-ordering. Write $K=\frac12\ln(4/3)$, $\delta=0.091$, and $P_n(j)=2^{-n}\binom nj$ (zero outside $0\le j\le n$).

**Sources and scope.** The scalar first-entry clock is not new. Christopher D. Long's recent [Sharp reciprocal antichain bounds for Collatz first-entry trees, §2](https://hexagonmath.org/pdf/2612.09277v1), December 2026, proves sharp reciprocal antichain capacities and a scalar charge-layer limit for a finite stopping set, recovering the Plasma shortcut level law. Long's Lemma 2.2 cancels ternary residues on high shells by pushing forward to a pair of site and accumulated count. The [Plasma overview, Part III](https://github.com/plasma-ai/collatz/blob/main/paper/README.md) also describes comparisons of first-visit weights with two-count walks. For related forward inverse-clock and first-hit density results see [Valbuena, October 2026](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex). We use the uniform **event** version of the digit estimate already developed in [Note 106 (4)](106-layer.md) and the head law of [Note 108](108-slopes.md), to derive the following joint assertion and the signed source for the infinite forest of actual minima. No claim of priority; the manuscript dependencies and numerical checks have not been formally rebuilt. The stronger weighted fractional range below uses [Note 174b](174b-fractional-resolvent.md), including its ineffective high-path input.

## 1. The result for the actual minimum

Let
$$
 H_{n,j}(y)=\sum_{\substack{m(x)=y,\ \sigma(x)=n\\J_n(x)=j}}\frac1x,
 \qquad \mu(y)=d\{x:m(x)=y\},
$$
where the natural density exists by Note 108. The assertion is
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}\sum_{y\ge1}\sum_{j\in\mathbb Z}
          y^p\big|H_{n,j}(y)-K\mu(y)P_n(j)\big|=0
                    \quad(0\le p<\delta).}                     \tag{1}
$$
For $p=0$ the elementary head-count exponent of Note 108 suffices, without the Subspace Theorem input of Note 126. In particular the total reciprocal mass of these layers tends to $K$. Their minimum-label probability tends to the natural minimum law, independently in the total-variation sense of the central count. This holds whether or not escapes occur. A test of only the *normalized* late count shape therefore cannot decide that the destination is 1: the shape is the same for any destination with positive mass.

The proof of (1) also works for first entry to an arbitrary fixed nonempty **finite** set $B$ with label $y\in B$, first-hit time instead of $\sigma$, and $p=0$. In that case paths that never enter $B$ are omitted; $\mu_B(y)$ is the density of starts first entering $B$ at $y$. We discuss identification of the mass in §4. Unlike a scalar result for an odd-step clock or for a fixed linear combination of counts, (1) compares the full odd-count profile *conditional on the exact shortcut time*, together with all destination labels.

## 2. A high-shell residue discrepancy summed over all labels and clocks

We need the following uniform bounds on starts, established in Notes 108 and 174b:
$$
 \#\{x\le X:m(x)\ge Y\}\ll XY^{-\delta},\qquad
 \#\{u\le X:m(u)=u\}\ll X^{1-\delta}.                          \tag{2}
$$
For just the unweighted case, replace $\delta$ by any positive exponent furnished by the elementary fixed-tilt count and strict-arrival bound of Note 108. Ordinary roots $u=m(u)$ are heads for every positive tilt, so the second bound follows from the same head count. By summing minimum ranges, for $0\le p<\delta$,
$$
          X^{-1}\sum_{\substack{x\le X\\m(x)>A}}m(x)^p
                               \ll_p A^{p-\delta}\quad(A\ge1).  \tag{3}
$$

Write $\ell(x)=(m(x),\sigma(x),J_{\sigma(x)}(x))$, and
$$
                  \chi(x)=3\mathbf1_{x\equiv2\pmod3}-1.
$$
On the shell $I_k=[2^k,2^{k+1})$ we prove, for every $D>0$,
$$
  \sum_{y,n,j} y^p\left|
    \sum_{\substack{x\in I_k\\\ell(x)=(y,n,j)}}\frac{\chi(x)}x
                       \right|\ll_{p,D}(1+k)^{-D}.              \tag{4}
$$
The underlying digit estimate in Note 106 (4) is that for every interval $I$ of $L$ integers and every event $E$ determined by $(T^t x,J_t(x))$,
$$
       \left|\sum_{x\in I\cap E}\chi(x)\right|
                     \ll_D L(1+t)^{-D}+2^t.                      \tag{5}
$$
In particular its constant does not depend on the event; this is important for summing over all labels, not merely proving a separate bound for each.

Take $t=\lfloor k/2\rfloor$. For $x\in I_k$, every site through $t$ is at least $2^{k-t}$ because each step is at least a halving. Call $x$ good if its minimum is strictly less than $2^{k-t}$. On good starts the label is exactly
$$
 \ell(x)=\big(m(T^t x),\ t+\sigma(T^t x),\ 
                    J_t(x)+J_{\sigma(T^t x)}(T^t x)\big).
$$
Goodness itself is the test $m(T^t x)<2^{k-t}$. Hence for **any** union of triple labels, the event of being good and in that union is determined by the pair in (5). On every interval clipped inside the shell, (5) bounds its signed count by $O_D(2^k(1+k)^{-D}+2^t)$. Summation by parts with $1/x$ gives $O_D((1+k)^{-D}+2^{t-k})$ for its signed reciprocal sum. For a signed vector the sum of absolute values is at most twice the supremum of the absolute sum on subsets of labels. The same bound therefore controls the entire good signed vector in unweighted $\ell^1$ norm. The bad starts have total reciprocal weight $O(2^{-\delta(k-t)})$ by (2); $|\chi|\le2$. This proves (4) at $p=0$, also for any clipped shell.

For a positive $p<\delta$, split the labels at $y=A=(1+k)^L$. Small labels cost a factor at most $A^p$ in the unweighted estimate. For large labels ignore cancellation; by (3) their weighted norm is $O_p(A^{p-\delta})$. Given $D$, first take $L$ large and then use (5) with a sufficiently large decay exponent. This proves (4) as stated, also for intervals clipped inside the shell.

For finite first-entry set $B$, take $k$ large enough that $2^{k-t}>\max B$. No first entry occurs during the initial $t$ steps on that shell. The first-entry triple (or a miss) is then determined by the pair in (5), with *no* bad starts, and the same unweighted signed norm proof applies. The finitely many low shells cost a finite sum. Thus (4) is a common cancellation statement for the finite-entry and actual-minimum trees.

## 3. The signed source and binomial convolution

For the minimum forest stop each path at the first visit to its actual minimum. A root $u$ is precisely a start with $m(u)=u$, and every root is odd, since halving any positive even integer decreases it. Equation (2) gives
$$
                    \sum_{u:m(u)=u}u^{p-1}<\infty
                               \qquad(0\le p<\delta).           \tag{6}
$$
For fixed $n$, all arrays $H_{n,j}(y)$ have finite sum weighted by $y^p$: there are at most $2^n$ ancestors at depth $n$ per root, and each has size at least $y$ since its actual minimum is $y$. Define the signed source by
$$
 e_0(y,j)=H_{0,j}(y),\qquad
 e_{n+1}(y,j)=H_{n+1,j}(y)-\tfrac12H_{n,j}(y)-\tfrac12H_{n,j-1}(y).
$$

To understand this recurrence, a parent $x$ with label $(y,n,j)$ always has even predecessor $2x$ with label $(y,n+1,j)$. If $x\equiv2\pmod3$, it also has an odd predecessor $u=(2x-1)/3$. This gives the label $(y,n+1,j+1)$ **only if $u>y$**. Otherwise $m(u)=u$ and this child belongs at time zero, not at time $n+1$. This is the only omitted extension. Even equality $u=y$ must be omitted, since a first arrival at the minimum has already occurred at date zero. The omitted odd children, across all parents, are precisely the roots, each once at its own parent $T(u)$.

Consequently $e_{n+1}(y,j+1)$ is the sum, over parents with label $(y,n,j)$, of
$$
 \frac{\chi(x)}{2x}
 +\mathbf1_{x\equiv2\pmod3}\left(\frac3{2x-1}-\frac3{2x}\right)
 -\mathbf1_{\substack{x\equiv2\pmod3\\u\le y}}\frac1u.         \tag{7}
$$
The first term summed over all cells has finite weighted norm by (4), summing shells. The second costs $O(\sum_x x^{p-2})<\infty$, since $m(x)\le x$. For the third, $y=m(Tu)\le Tu\le 2u$, and it costs $O_p(\sum_{u:m(u)=u}u^{p-1})<\infty$. The initial source costs (6). Thus
$$
           \sum_{n\ge0}\sum_{j,y}y^p |e_n(y,j)|<\infty.          \tag{8}
$$
Although the original residue summands need not be absolutely summable over the integers, the cellwise signed sums are, and the vectors of partial integer sums converge in this weighted norm by (4) and clipping.

For finite $B$ the even and odd source corrections are needed only for children that are themselves in $B$; these are a finite set. The unweighted (4) proves the analogue of (8) for all finite first-entry labels. This argument does not need to know which low inputs miss $B$.

Put $M(y)=\sum_{s,j} e_s(y,j)$. The exact recurrence is solved by convolution in time and odd count:
$$
             H_{n,j}(y)=\sum_{s=0}^n\sum_l e_s(y,l)P_{n-s}(j-l).
$$
For fixed $(s,l)$ with $0\le l\le s$,
$$
  \sum_j|P_{n-s}(j-l)-P_n(j)|\longrightarrow0.
$$
For $s\le n/2$ the difference is $O(s/\sqrt{1+n})$: convolve $P_{n-s}$ with $P_s$ and use the fact that the norm of a one-cell shift of a binomial probability array equals twice its maximum atom, by unimodality. Summing (8) therefore proves
$$
             \sum_{y,j}y^p|H_{n,j}(y)-M(y)P_n(j)|\longrightarrow0.\tag{9}
$$
Quantitatively, for $1\le H\le n/2$, the left side is at most a constant times
$$
 \frac{H}{\sqrt{1+n}}\sum_{s,j,y}y^p|e_s(y,j)|
                     +2\sum_{s>H,j,y}y^p|e_s(y,j)|.
$$
There is a height-dependent bound for the late source. Put $A_X=\max_{1\le x\le X}\sigma(x)$, a finite integer, not asserted computable uniformly in $X$. If $s>A_X+1$, every contributing parent in (7) exceeds $X$. Sum (4) over the remaining shells (including a clipped first shell); the affine adjustment costs $O(X^{p-1})$ and the omitted roots then exceed $(2X-1)/3$, costing $O(X^{p-\delta})$ by (2). Consequently
$$
       \sum_{s>A_X+1,j,y}y^p|e_s(y,j)|
                      \ll_{p,D}(1+\log_2 X)^{-D}
                      \quad(D>0).
$$
For $n\ge2(A_X+1)$ the error in (9) is therefore $O_p((1+A_X)/\sqrt n)+O_{p,D}((1+\log_2 X)^{-D})$. The missing estimate on the late source is real: we have no quantitative exclusion for very late first-minimum dates of small parents. Summability in height shells is not an unconditional rate in layer time.

## 4. Identifying mass and adding observations

We identify the limiting mass directly for the global forest using Note 108. Choose its fixed earliest tilted head $w=Y_b(x)$, with $0<b<\gamma=1-\frac12\log_2 3$. Let $h(w)=\sigma(w)$. Every prefix site before the selected head is strictly greater than $w$, so the first actual minimum of $x$ occurs precisely $h(w)$ steps after that head. Conversely a strict incoming arrival at a genuine global head has that head as its earliest tilted minimum. Thus, with $M^b_t(w)$ and $\mu_b(w)$ as in Note 108 (4),
$$
 \sum_j H_{n,j}(y)= K\sum_{\substack{w\in H_b,\ m(w)=y\\h(w)\le n}}
                               M^b_{n-h(w)}(w).
$$
These weights tend to $\mu_b(w)$ and are dominated by $O_b(1/w)$; the reciprocal sum of heads is finite. Dominated convergence and the head law give $M(y)=K\mu(y)$. This establishes (1), including the total mass $K$. For finite first-entry trees, the scalar mass identification $M(y)=K\mu_B(y)$ is the shortcut case of Long's Proposition 2.1 (logarithmic density); for natural density one may use the finite-target density input and a finite tree partition. Specifically, at a depth above every finite positive return time from a member of $B$ to $B$, the finitely many nodes in the first-entry tree have ordinary basins wholly inside that tree. An earlier $B$ visit in any such basin would give a longer return between consecutive $B$ visits. Summing their densities and ignoring finitely many shallower nodes proves existence of the natural density and equality with the logarithmic one. The joint limit (9) itself does not assume the scalar identification.

As a consequence, on a fixed positive-mass label the standardized odd count $(J_n-n/2)/\sqrt n$ under reciprocal weights converges to a centered normal of variance $1/4$. Also the first-hit path is distinct, so its additive correction product $P(x)$ is uniformly bounded by Note 114 §3. Its exact affine relation at a fixed destination $y$ gives
$$
              \log_2 x=n-\theta J_n+\log_2 y-\log_2 P(x),
                 \qquad \theta=\log_2 3 .
$$
The bounded last term proves a centered Gaussian height clock with variance $\theta^2/4$ on that label after subtracting $\gamma n$ and dividing by $\sqrt n$. This is a statement about reciprocal sampling at an exact inverse layer, not a uniform stopping-time bound for arbitrary starts.

## 5. A root-flux identity and a necessary obstruction

For any bounded real $f$ on positive integers, let the ordered signed sum be
$$
 D_f=\lim_{X\to\infty}\sum_{x\le X} f(m(x))
              \left(\frac{3\mathbf1_{x\equiv2\pmod3}}{2x-1}
                                  -\frac1{2x}\right).
$$
It exists by the unweighted form of (4), including clipped shells, and the absolutely summable affine correction in (7). Summing (7) plus the initial source, with (8) justifying the summation by cells, gives the exact identity
$$
 \boxed{\displaystyle
 K\sum_y f(y)\mu(y)=D_f-
       \sum_{u:m(u)=u}\frac{f(m(Tu))-f(u)}u.}                    \tag{10}
$$
The second sum is absolutely convergent for bounded $f$ by (6). The two terms reflect moving a root's reciprocal weight from its parent's label to the root's own label. For $f\equiv1$ the root term cancels. Indeed on the integer cutoff $X=3N$ the source without the root term is exactly
$$
 D_{1,X}=\sum_{k=0}^{N-1}\frac1{2k+1}-\frac12\sum_{x=1}^{3N}\frac1x
           =H_{2N}^{\rm harm}-\tfrac12H_N^{\rm harm}
                                  -\tfrac12H_{3N}^{\rm harm},
$$
where $H_n^{\rm harm}$ denotes the harmonic number, not a layer. Its limit is $\ln2-\tfrac12\ln3=K$. This independently checks the total mass of the minimum-forest source.

Take $f_Y(y)=\min(y,Y)$ with real $Y\ge1$. Every root satisfies $m(Tu)\ge u$. Write
$$
 \Phi(Y)=\sum_{u:m(u)=u}
                \frac{\min(m(Tu),Y)-\min(u,Y)}u\ge0.
$$
This is a finite sum at each $Y$ since the numerator vanishes for $u\ge Y$. In particular
$$
          D_{f_Y}=K\sum_y\mu(y)\min(y,Y)+\Phi(Y).               \tag{11}
$$
There is no cancellation between a large first minimum moment and this root flux. Both terms on the right are nondecreasing in $Y$.

On an escaping ray start at its minimum and enumerate the successive suffix minima $u_0<u_1<\cdots$ (as in Note 174a). They are roots and satisfy $m(Tu_i)=u_{i+1}$. Whenever $u_i<Y$,
$$
   \frac{\min(u_{i+1},Y)-u_i}{u_i}
                         \ge\ln\frac{\min(u_{i+1},Y)}{u_i}.
$$
Summing along these roots telescopes to
$$
 \boxed{\displaystyle
 \Phi(Y)\ge \sum_{E}\max(0,\ln(Y/u_E)),}                       \tag{12}
$$
where one takes the ray from the least member $u_E$ of each escaping component $E$. Distinct components give disjoint roots; the assertion follows first for finite selections. In particular even one escape forces additional logarithmic growth in the ordered signed correction $D_{f_Y}$, beyond the divergent truncated first mean from Note 174a. All quantities in (11) are finite at a fixed $Y$.

In the finite-cycle/no-escape case the orbit minima are uniformly bounded. Then the set of roots is finite too, so $D_{f_Y}$ is bounded. Conversely, a bound for $D_{f_Y}$ along any unbounded sequence of $Y$ would bound the truncated mean by (11), giving the finite-cycle reduction of Note 174a with its strict-arrival input. This is a different signed-series criterion with the extra divergent boundary flux made explicit. It provides an upper-bound target involving the residue discrepancy, not such an upper bound. For example (4) at $p<\delta$ controls fractional weights but gives no summability for the full weight $m(x)$, and the present mixing estimate cannot be multiplied by an unbounded minimum without a new argument.

## 6. Finite checks and caveat

Run `python collatz/checks/minimum-clock.py`. For $B=\{1\}$, $\{5\}$ and $\{1,5,17\}$ the code generates the stopped inverse layers, independently replays 1,124 path/date/count records through depth 14, and checks the exact signed-source recurrence and convolution using rational arithmetic. It samples the normalized odd-count total variation from $P_n$ through depth 32. These early distances are still large, which is consistent with (9) having no effective rate.

| Stopping set / entry | Depth | Vertices | Reciprocal mass | TV from binomial |
|---|---:|---:|---:|---:|
| 1 / 1 | 32 | 6,682 | 0.113766 | 0.569975 |
| 5 / 5 | 32 | 12,395 | 0.102600 | 0.368726 |
| 1,5,17 / 1 | 32 | 2,752 | 0.011095 | 0.710299 |
| 1,5,17 / 5 | 32 | 7,697 | 0.028603 | 0.354033 |
| 1,5,17 / 17 | 32 | 19,790 | 0.071020 | 0.347458 |

For the root-flux sign the code also constructs finite forward-closed sets from 512 seeds using the ordinary shortcut and illustrative positive odd additives 3, 5, and 7. These are exact finite functional-graph controls, not assertions about the generalized conjectures. In the finite sets the missing-child terms are included explicitly; the signed residual equals the root flux because the late layers vanish. The four sets have 800, 737, 819, and 815 vertices and 1, 2, 12, and 3 roots respectively. Every generated path ended in a repeat or a previously certified finite path. For additive 3 the root flux at cap 4 is exactly 2, illustrating why it must not be discarded. Eight rational checks of the harmonic identity confirm the constant $K$ within its analytic finite error.

These checks do not verify the digit estimate, the external scalar theory, the high-path power input, or the convergence of every orbit. In particular neither (1) nor (10) forces the limiting label to be 1. No Lean executable was available. The next specific gap is an upper estimate for the weighted signed correction in (11), or a nontrivial cancellation when minimum labels are large.
