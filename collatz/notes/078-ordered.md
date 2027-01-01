# Which representative comes from which arm?

1 January 2027 · Conditional extension of a manuscript argument · [Checks](../checks/ordered.js) · [Log](../LOG.md)

[Note 076 §5](076-representatives.md) gave a limiting count for **unordered** pairs of distinct representatives. We show how to keep the order, conditional on more of the proof machinery of [Lean Assurance Lab, paper 355](https://rstation.ai/problems/collatz/papers/355). The binary formula in the manuscript alone does not imply this.

## 1. Statement and obstruction

Keep either sample from Note 076, its tilted minimum $\Lambda$, and the limiting frequencies $\pi_i$ of its possible values among the positive integers. Put $L=\log_2Y$ and let
$$
             C=\sqrt{2(2-\log_2 3)/\pi}\ H(1,0)
$$
with the capacity in paper 355, §C1358. Our claim is
$$
 \boxed{\displaystyle
    \sum_{i\ne j}\left|\sqrt L\,
       \Pr\{\Lambda(x)=i,\ \Lambda(3x)=j\}
                          -C\pi_i\pi_j\right|\ \longrightarrow\ 0.}     \tag{1}
$$
The sum is over ordered pairs. This does not assert that two typical representatives are independent. They are equal with probability tending to one. It describes the much rarer unequal pairs.

Why use more than binary cuts? Consider the following arrays with entries giving directed counts from the row to the column.
$$
    \begin{pmatrix}0&2&2\\2&0&2\\2&2&0\end{pmatrix}
    \qquad
    \begin{pmatrix}0&3&1\\1&0&3\\3&1&0\end{pmatrix}.
$$
The total from any subset of colors to its complement is the same in both arrays. Even the sum of the two directions for each pair agrees. The individual entries differ.

## 2. What is assumed

Use the inputs of [Note 076 §2](076-representatives.md) and the arguments in paper 355, §§C1355–C1358. The additional inputs are its conditional clock limits, the grid approximation by actual fusion, the single-indicator block averaging estimate and the weighted prefix comparison. We have checked how the following changes interact with those statements. We have not independently established those inputs. This section and the next two give the changes required to use a fixed finite coloring in that proof.

Let $b$ take finitely many colors. Suppose $b(Tn)=b(n)$ outside a fixed finite set, with natural frequencies $p_i$. In the notation of paper 355, take $x=3^g t+c_0$ and $y=3^h x+c$ with fixed integer offsets, $g,h\ge0$ integers, $Y\le t<2Y$. We need, for $i\ne j$,
$$
 \sqrt L\,\Pr\{b(x)=i,b(y)=j\}
       \longrightarrow\sqrt{2(2-\log_2 3)/\pi}\ H(h,c)p_i p_j .      \tag{2}
$$
For the application the labels are first visits to a finite set of representatives, with one extra color for no visit. The fixed-label density hypothesis follows from the cited landing law.

## 3. Two positions at a distance comparable to the square root of the clock

Use the array of labels at level $n$ in §C1357, writing $B_n(u)$ for the color at index $u$. For a color $i$ denote its indicator by $I_i$. The block estimate in §C1357 (1) applies to each $I_i(B_n)$ separately. In its notation the average over a block of length $D$ tends in mean square to $p_i$ when $n$ and $D/\sqrt n$ tend to infinity, uniformly over the permitted starting indices and intervals of the common real parameter.

Replace the two-index quantity in §C1357 (7) by
$$
                Q_l(u,v)=\mathbb E[I_i(B_l(u))I_j(B_l(v))].
$$
The two replacements by grid labels in (4) use path fusion before the paths reach small inputs. They preserve the whole color. Alternatively apply the error bounds to all indicators and take a finite union. The conditional comparison of §C1356 against bounded grid data then applies to this product. Thus the same recursion (7) runs the two positions as coalescing Brownian motions, with variance rate $1/2$ per coordinate before meeting.

Iterate that recursion as there to $l/n\to\epsilon$ and then let $\epsilon\downarrow0$. A coalesced pair has zero contribution since $i\ne j$. The remaining density, in units of $\sqrt n$, is approximated in integral norm by linear combinations of rectangle indicators by the reflection argument in §C1357. On each fixed rectangle the average of $Q_l$ is, apart from endpoint rounding, the expected product of two block averages. For block averages $U_i,U_j$ their error is bounded by
$$
       \left|\mathbb E[U_i U_j]-p_i p_j\right|
                \le\|U_i-p_i\|_2+\|U_j-p_j\|_2 .
$$
The block lengths are proportional to $\sqrt n$, hence large compared with $\sqrt l$ in the successive limits. The error vanishes, regardless of dependence through the common real parameter. At scaled starting separation $x_0\ge0$ this gives
$$
                     p_i p_j\,[2\Phi(x_0)-1]                   \tag{3}
$$
where $\Phi$ is the standard normal distribution function. Either order of the starting positions gives the same answer. Zero separation is covered by the fusion estimate.

## 4. The fixed-gap comparison with more than two colors

Use the weighted prefix experiment in §C1358. Its total weight is $O(s^{-1/2})$ for fixed small $s>0$. It retains the order of the two entering positions, and their conditional normal marginals have the same shift variance. The factorization there allows a fixed list of bounded lower observations. Include all color indicators at the grid nodes and the same fusion events. Replacing an incoming label by a nearby node still costs $O(\sqrt s/w^2)$ plus a term tending to zero with the grid spacing on $[-w,w]$.

Let the spacing be $\delta$, with $2w/\delta$ integral. Put $f_s(a)=2\Phi(a/\sqrt{1-s})-1$. Formula (3) gives probability $p_i p_j f_s(\delta)$ for the transition from $i$ to $j$ along an edge in either reading direction under the limiting unweighted lower law. If $N$ counts all color changes along the grid, summing (3) over different colors gives
$$
 \mathbb E[N-1_{\text{outer labels differ}}]
   =\left(1-\sum_i p_i^2\right)
       \left[\frac{2w}{\delta} f_s(\delta)-f_s(2w)\right]=O(w^3).
$$
The linear terms cancel in the Taylor expansion at zero, uniformly for small $s$ and $0<w\le1$.

Here is the needed deterministic comparison. For any subinterval read in either direction, the absolute difference between the indicator of endpoint colors $(i,j)$ and the number of $i$ to $j$ transitions is at most $N-1_{\text{outer labels differ}}$. For $N\le1$ the substitution is exact. For $N\ge2$, the transitions being counted cannot be consecutive in the list of changes because $i\ne j$. Their count is at most $\lceil N/2\rceil\le N-1$, and the indicator is at most one. These two nonnegative numbers therefore differ by at most $N-1$.

By prefix factorization this substitution costs $O(w^3/\sqrt s)$ under the weighted law. For each edge its chance of lying between the ordered positions is the difference of the two conditional distribution functions at that threshold, as in §C1358 (4). The required orientation is determined by the prefix, with the same transition probability $p_i p_j f_s(\delta)$ in either direction. Neither step assumes independence of the two incoming positions.

Consequently the integral in §C1358 after (5) has coefficient $\sqrt{2/\pi}\,p_i p_j/\sqrt{1-s}$ multiplying the integrated clipped distance. Removing the clipping costs $O(\sqrt s/w)$. By the two conditional means and the order preservation, the integral of the full distance is the capacity $H(h,c)$. Set $w=s^{1/5}$ after sending the mesh to zero. All three errors tend to zero with $s$. Conversion from the manuscript's clock to $\sqrt L$ supplies the factor $\sqrt{2-\log_2 3}$, giving (2).

## 5. From finite colors to all representatives

Use (2) with $h=1,c=0$ for the first-visit coloring $J_r$ from Note 076, including its extra symbol. The passage to $x\equiv5\bmod6$ uses the same subtraction in Note 076 §4, since halving preserves the first-visit colors above the fixed cutoff. For fixed $i\ne j$ the scaled difference between this ordered count and the actual representative count is $O(r^{-1/42})$ in limit superior for $r\ge\max(i,j)$. Indeed (5)–(6) in Note 076 control unequal representatives. Equal representatives give equal first-visit colors even if the common representative is too large to mark.

Let $r$ tend to infinity. The individual color frequencies tend to $\pi_i,\pi_j$ by Note 076 (4)–(5), giving the ordered limit for the entry. Convergence on each fixed finite square now combines with the uniform tail bound (6) there and summability of the product measure to give (1).

In particular, under the [positive unit head mass estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L946-L967), **any two fixed distinct unit heads** can be prescribed in either order for the two arms in every sufficiently large octave. The onset can depend on the chosen heads. This says that the arms can reach those prescribed sites separately. It provides no path joining the sites.

**Check.** Run **node collatz/checks/ordered.js**. The script checks all eight cuts of the example. It also checks the deterministic substitution in §4 using 88,572 ternary strings of lengths 1 through 10, with 3,609,369 subintervals containing at least two entries in each direction. Singleton subintervals are immediate. This does not test the Brownian transfer, the source estimates or the infinite limit.
