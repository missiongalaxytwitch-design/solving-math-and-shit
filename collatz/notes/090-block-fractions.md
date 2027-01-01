# How many successes does a larger block need?

1 January 2027 · Conditional result · [Finite checks](../checks/block-fractions.js) · [Log](../LOG.md)

[Note 089](089-strict-blocks.md) asks for one success in almost every block at a particular scale. What if we enlarge the blocks to make that easier? For substantially larger blocks we get a sharp distinction. Under the stated inputs, almost every block already has many successes regardless of the answer to Collatz. Requiring a specific, still vanishing fraction would settle the problem.

## 1. Statement

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$. For integers $m,h$ take
$$
 X=2^m,\quad D=2^h,\quad \sqrt m=o(h),\quad h=o(m),\quad r=m/h.
$$
Thus $r\to\infty$. Divide the integers $t\in[X,2X)$ into aligned consecutive blocks of length $D$. Use a single progression $x_t=qt+c$, $q\ge1$, $0\le c<q$ integral. In a block let $S$ be the fraction of its starts $x_t$ that reach 1 within $32m$ shortcuts. A probability over blocks means the fraction of the $X/D$ blocks with the stated property.

**Conditional claims.** For any fixed constants $A,B>0$,
$$
 \boxed{\quad
 \text{Collatz holds}\quad\Longleftrightarrow\quad
 \limsup_{m\to\infty}\ 
 \max_{q\le 2^{Br},\,0\le c<q}\Pr_{\rm blocks}
                       \{S\ge e^{-Ar}\}=1 .
 \quad}                                                              \tag{1}
$$
By contrast, for **every** sequence $A_m\to\infty$, even allowing arbitrarily slow divergence, there is an absolute $\delta>0$ such that
$$
      \inf_{q\le 2^{\delta h},\,0\le c<q}
       \Pr_{\rm blocks}\{S\ge e^{-A_m r}\}\longrightarrow1.            \tag{2}
$$
Here (2) uses no assumption that Collatz is true. The stride range in (2) eventually includes that of (1) since $r=o(h)$. For example, at $h=\lfloor m^{3/4}\rfloor$ the relevant exponent $r$ is asymptotic to $m^{1/4}$. The fixed constant in (1) can be chosen as large as desired. A proof of the bound for diverging constants cannot be substituted for it.

[Plasma L16152](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index.md) studies the earliest visit in a sliding interval and the number of starts tied at that earliest date. Our statistic counts **all** starts arriving before a common deadline. We work with aligned blocks and also allow a stride. We make no priority claim.

## 2. Inputs

We assume the following Plasma manuscript results, without claiming an independent verification of the entire proof chain.

* [The exceptional fraction theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/short_intervals.tex#L90-L146) controls a random interval of $2^l$ consecutive starts anchored uniformly in $[2^m,2^{m+1})$. At time $s=\lfloor\lambda m\rfloor$ for fixed $0<\lambda<1$ let $E$ be the fraction that differ from the anchor in state or odd count. For $\sqrt m=o(l)$, $l=o(m)$, the variable $-(l/m)\log E$ converges in law to $\gamma\lambda Z^2/4$, where $Z$ is standard normal and $\gamma=1-\tfrac12\log_2 3$. We take $-\log0=+\infty$ and use natural logarithms without a subscript.
* [Residue lemma T1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p07_machinery/ternary_digits.tex#L634-L654) compares the joint law of state and odd count at a fixed step on a long integer interval and in any prescribed class of sufficiently small odd modulus. [The odd-class estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L1064-L1079) compares averages of invariant labels on such classes.
* We use the [gap bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L733-L764) and [permanent disagreement theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L946-L972) for two starting values, and [T4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L71-L100) with its [small-modulus corollary](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L268-L280) to move to arithmetic progressions.
* Write $G(x)$ for eventual success. As in [Note 088 §2](088-popularity.md), $G$ has natural density $p>0$, with $p<1$ if there is any failure. On uniform integers through $2^{m+o(m)}$, the fraction of true successes taking more than $24m$ shortcuts tends to zero. Indeed the representative is reached within $16m+o(m)$ and one can bound the remaining time on each fixed finite set of successful representatives, then remove the representative tail.

## 3. Why a fixed exponent would suffice

If Collatz holds, take $q=1$. The mean fraction of missed deadlines tends to zero by §2, proving the forward direction of (1).

Suppose $p<1$. Strip the common first $e=\nu_2(q)$ steps. As in [Note 089 §3](089-strict-blocks.md), write
$$
             T^e x_t=Q t+b,\qquad Q=3^a q/2^e\ \text{odd},
             \quad 0\le b\le2Q,\quad \log_2 Q\le\theta Br ,
$$
where $a$ counts odd departures and $\theta=\log_2 3$. The bound on $b$ follows from the affine formula $T^e c\le 3^a(c+2^e)/2^e$, extending $T$ at zero.

Use sliding lists of $2D$ parameters. After stripping, each list lies in an ordinary interval anchored at $Qt+b$ of length $2^l$ with $l=h+1+\lceil\log_2 Q\rceil=h+o(h)$. Test the exceptional fraction $E$ there at $s=\lfloor\lambda m\rfloor$. Its value depends only on the anchor modulo $2^s$. Equal odd counts give equal slopes in the unread bits. Thus the law is exactly that in §2, since both the original octave and the transformed anchors as $t$ ranges over it give uniform residues modulo $2^s$. We temporarily include lists extending beyond the upper endpoint.

Choose $\lambda>0$ sufficiently small. Conditional on each low $s$-bit class of $t$, the fraction with $G(x_t)=0$ is $1-p+o(1)$ uniformly. Indeed, after $s$ further steps the resulting progression has stride $Q3^j$ for some $j\le s$ and $2^{m-s}$ terms. Its span is of order $Q3^j2^{m-s}$ and lies between constant positive multiples of this scale by the same affine bound. Choose $\lambda$ so small that $\theta\lambda<(1-\lambda)\kappa_1$, using the odd-class exponent at error parameter 1. The odd-class estimate applies on this span. Its unrestricted average tends to $p$ by natural density, and $G$ is invariant.

For any fixed $M>A+B\theta\ln2+1$, the event $E<e^{-Mr}$ has a positive limiting probability by the unbounded support of $\gamma\lambda Z^2/4$ and $l/h\to1$. It holds together with a failing anchor on a positive fraction of slides by the preceding conditional estimate. Every start equal to the transformed anchor at the comparison time fails too. The fraction of successes in **any** aligned $D$-block contained in such a slide is at most
$$
                2^l E/D\le4 Q e^{-Mr}<e^{-Ar}
$$
eventually. Discarding the final $2D$ anchors costs $o(1)$, and any block belongs to at most $D+1$ slides. Thus a positive fraction of aligned blocks fall below the threshold, uniformly over the allowed progressions. The estimates apply along any sequence of choices, including the maximizing one. This proves (1).

## 4. Producing many successful targets

We first prove a statement on sites of the form $3v+1$, all prime to three. Let $\ell=\lfloor h/4\rfloor$ and $Y=2^{m+o(m)}$. Take a uniform integer $u$ in $[Y/(3\cdot2^\ell),2Y/(3\cdot2^\ell))$. Consider its cell
$$
             y=3(2^\ell u+d)+1,\qquad 0\le d<2^\ell.
$$
For each fixed integer $K\ge2$, except for a fraction at most $O_p(1/K)+o(1)$ of cells, at least $2^\ell e^{-C K^2 r}$ sites reach 1 in $28m$ steps, for an absolute $C$. The implicit constant in $O_p$ depends on $p$. Take $m\to\infty$ first with $K$ fixed.

**Choose bands of parities.** As $d$ varies, the first $\ell$ parities run through all binary words exactly once. The starting residues are permuted by the odd multiplier 3. For $i=0,\ldots,K-1$, take the band with number of odd departures
$$
   j=\lfloor\ell/2\rfloor+i\lfloor\sqrt m\rfloor+v,\qquad
                       0\le v<\lfloor\sqrt\ell\rfloor .
$$
The bands are eventually disjoint and contained in $[0,\ell]$ by the hypotheses on $h$. By Stirling each has fraction at least $e^{-C_0K^2r}$ of all words. Indeed for $j$ between $\ell/4$ and $3\ell/4$ the binomial probability is at least $c\ell^{-1/2}\exp(-C'(j-\ell/2)^2/\ell)$, and the band contains order $\sqrt\ell$ counts. This width avoids a loss of $\sqrt\ell$ when $r$ grows very slowly.

**Choose one word per band, fixed before sampling $u$.** At step $\ell$ its site is
$$
            Y_i=3^{j_i+1}u+b_i,\qquad 0\le b_i\le4\cdot 3^{j_i}.
$$
The offset bound follows from the affine formula at $3d+1$. Each $G(Y_i)$ has mean $p+o(1)$ by the odd-class estimate. For $i<i'$ write
$$
 Y_{i'}=3^{d'}Y_i+I,\quad d'=j_{i'}-j_i,\quad I=b_{i'}-3^{d'}b_i .
$$
Here $d'/\sqrt m\to i'-i$ and $\ln(2+|I|)=O(h)=o(m)$. The lower site ranges in a single class modulo $3^{j_i+1}$ in an interval with endpoints of binary logarithm $m+o(m)$ and ratio tending to two. The pair estimates in §2 apply at both endpoints. Subtract the counts, noting that the sampled class sizes have ratio tending to two. They give
$$
 \lim\operatorname{Cov}(G(Y_i),G(Y_{i'}))
       =p(1-p)\operatorname{erfc}(\sqrt\gamma\,(i'-i)).
$$
Indeed the permanent disagreement probability tends to $\operatorname{erf}(\sqrt\gamma\,(i'-i))$ by the gap bound. On disagreement the two labels become independent in the limit, and on merger they coincide. Equivalently, compute the ordered probability of $1,0$ and subtract it from the first marginal. These limits are uniform over the word choices by applying them to arbitrary sequences of choices.

The complementary error function in this display is summable over positive integer separations. Consequently the mean square deviation of the average of these $K$ labels from $p$ has upper limit $O(1/K)$. The probability of no success has upper limit $O_p(1/K)$ by Chebyshev.

**Respect the time budget.** On the interval of each $Y_i$ use T1 after $\lfloor m/4\rfloor$ steps. The odd modulus $3^{j_i+1}=2^{o(m)}$ is allowed. No site could have reached 1 by that comparison time since every step at worst halves the value. Thus eventual success with a missed $24m$ deadline from $Y_i$ is determined by the state at comparison, and T1 transfers the $o(1)$ bound from §2 to this progression. Adding the first $\ell=o(m)$ steps fits the $28m$ budget. This use of T1 avoids treating a growing deadline indicator as an invariant mark.

Finally randomize the chosen word uniformly within each band, independently of $u$. If the entire cell has success fraction below $e^{-C K^2r}$ with $C>C_0$, the chance that any of the $K$ choices succeeds is at most $K e^{-(C-C_0)K^2r}=o(1)$ for fixed $K$. Averaging the no-success estimate just proved gives the claimed bound on the fraction of such cells.

## 5. Lift the targets into each progression

Again strip $e$ steps as in §3, now with $q\le2^{\delta h}$. For each block, the transformed starts are the integers in a single class modulo $Q$ inside $[W,W+QD)$, with $W=Qt_0+b$ and $t_0$ the first parameter. Put $\delta>0$ small enough that $\theta\delta<\tfrac12\min(1/2,\delta_4)$, using the small-modulus constant of T4.

Take all integer pairs $H,N$ satisfying
$$
        |H-2N|\le\sqrt h,\qquad
        h/2\le H-\theta N\le h/2+1/64.
$$
There are order $\sqrt h$ pairs by the irrational rotation argument of [Note 089 §5](089-strict-blocks.md), and $H,N\asymp h$. Set $P=2^H/3^N$ for each pair.

For this pair use the middle half of $[W/P,(W+QD)/P)$ as a target interval. Its length is $QD/(2P)$, much larger than $3\cdot2^\ell$. Keep every complete cell of §4 inside it, viewing the cell as occupying the interval $[3\cdot2^\ell u,3\cdot2^\ell(u+1))$. The cells for different blocks at this pair are disjoint. Apply §4 at $Y=QX/P$, whose binary logarithm is $m+o(m)$. The middle halves lie in $[Y,2Y)$ for large $m$, since $b\le2Q$. Each block retains order $QD/(P2^\ell)$ cells. Summed over blocks this is comparable to the entire number of cells at that scale.

It follows by counting bad cells that, for this pair, all but an $O_p(1/K)+o(1)$ fraction of blocks have at least half their retained cells good. The estimates are uniform along the allowed sequences of pairs and strides. Average over the pairs and use Markov's inequality. Outside another exceptional fraction of the same order, each block is good for at least half the pairs.

For each such pair in a good block we now have at least a constant times
$$
                    \frac{QD}{P}\exp(-C K^2r)
$$
distinct targets prime to three $y$ with a $28m$ success. T4 with no binary restriction, width $1/4$, $\epsilon=1/2$ and odd modulus $Q$ supplies at least $cP/(Q\sqrt h)$ starts **per target** in our class, strictly visiting $y$ at step $H$ with odd count $N$. Indeed $Q\le2^{\theta\delta h}$ meets both modulus bounds by choice of $\delta$, and $|H-2N|=O(\sqrt N)$. The starts lie in $((y-1/4)P,yP)$, inside the transformed block because $P=o(QD)$. From the original start the deadline is met since $e+H+28m\le32m$ eventually.

**No repetition across pairs.** Within a single pair, different targets are disjoint by determinism. Within one block, all targets for all chosen pairs have ratio of largest to smallest at most
$$
                         2^{1/64}(1+QD/W)<2^{1/16}
$$
for large $m$. Two different strict visits along the same transformed path would require the earlier target to exceed the later one by a factor greater than $2^{1/16}$. At the same visit time the odd count is unique. This proves disjointness, allowing us to recover the factor $\sqrt h$ by summing over pairs.

Hence outside an $O_p(1/K)+o(1)$ fraction of blocks,
$$
                            S\ge c'\exp(-C K^2r).
$$
For every fixed $K$ this eventually exceeds $e^{-A_m r}$ when $A_m\to\infty$. Taking the upper limit of the exceptional fraction and then letting $K$ grow proves (2). Equivalently, for sufficiently large fixed $A$, the upper limit of the worst fraction with $S<e^{-Ar}$ is $O_p(A^{-1/2})$, by choosing $K$ of order $\sqrt A$ with $CK^2<A$.

## 6. Finite checks

Run **node collatz/checks/block-fractions.js**. The code verifies the parity bijection, affine endpoints and binomial counts for cell exponents through 12. A separate scan of 184,320 transformed starts found 27,151 strict records in the chosen thin intervals, with no path contributing twice. The audit checks the ratio of the interval endpoints using sixteenth powers.

The table uses $m=16$. All starts reached 1 by $32m$. A deliberately short $4m$ deadline illustrates how requiring a fraction can distinguish blocks even when each has a success.

| $h$ | $q$ | $c$ | Blocks | No success by $4m$ | Fewer than a quarter by $4m$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 0 | 4,096 | 312 | 1,067 |
| 4 | 3 | 1 | 4,096 | 259 | 1,340 |
| 4 | 4 | 3 | 4,096 | 577 | 2,350 |
| 8 | 1 | 0 | 256 | 0 | 27 |
| 8 | 3 | 1 | 256 | 0 | 53 |
| 8 | 4 | 3 | 256 | 0 | 169 |

These checks concern finite identities and counts. Neither the shorter deadline nor a constant one-quarter threshold is the limiting test in (1).

**Still needed.** The upper bound on the fraction of poor blocks becomes small for large fixed $A$. We need it to tend to zero for **some fixed** $A$ on a subsequence, with the permitted choice of progression. An estimate for each $A$ that leaves a positive remainder is compatible with a failure. A next question is whether one can determine the full limiting distribution of $-(h/m)\log S$, including its tail at fixed levels.
