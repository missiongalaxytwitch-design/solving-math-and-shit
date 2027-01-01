# A threshold for isolation and a rank test for the basin of 1

1 January 2027 · Conditional proof · [Finite checks](../checks/columns.js) · [Log](../LOG.md)

At the next scale the linear calculation of [Note 056](056-isolation.md) no longer works. We use a different manuscript input. If there are two possible outcomes of positive density, a center divisible by a high power of two can still be the only point of its kind in a very wide interval. The relevant parameter is the gap between the exponent of two and the number of binary digits needed for the radius.

As a consequence, a single counterexample to Collatz would force large identity submatrices in the table of answers to “does this start reach 1?” Section 5 gives an equivalent rank criterion and explains the remaining gap.

## 1. Statement and inputs

Write $T$ for the shortcut and suppose $f(Tn)=f(n)$ is binary of natural mean $0<h<1$. Choose $u$ uniformly among the integers in $[2^B,2^{B+1})$, optionally in one prescribed class modulo $3^\ell$ for $\ell=O(\sqrt B)$. Take
$$
 m/\sqrt B\to A\in(0,\infty),\qquad 1\le R<2^m,\qquad
 \Delta=(m-\lfloor\log_2 R\rfloor)/\sqrt B .
$$
Take $e=0$ or $1$. Ask that $f(2^m u)=e$ and **every** neighbor at distance from 1 to $R$ have label $1-e$. Then

* if $\liminf\Delta>0$, the probability has positive lower limit,
* if $\Delta\to0$, the probability tends to zero.

The first lower bound can depend on $A$, the gap and $h$. There is no claimed effective onset.

We use the **uniform deterministic-family estimate** [Skryl, Critical Sets §3, (5)](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCriticalSets.md#L57-L68), with the [coalescing Brownian rule](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzRotationProfile.md). The averaged error in the headline result of Critical Sets would not by itself justify these rare classes. These are manuscript inputs. This note does not verify their proof chains. It uses the finite bound of [Note 055](055-crossings.md) and just the elementary first contraction in [Note 056, §3](056-isolation.md), without needing the permanent disagreement theorem of that note.

## 2. Preparing a family on a common quotient

Expose $v=128m$ low bits of $u$, writing $u=r+2^v U$. With $0\le r<2^v$ the prefix law differs from uniform in total variation by $O(2^{v-B}3^\ell)$. Write $U=3^\ell Z+s$ with $0\le s<3^\ell$ determined by the required trits and $r$. Up to an error $O(2^{-y})$ in total variation, $Z$ is uniform on $[2^y,2^{y+1})$ with
$$
 y=B-v-\ell\log_2 3=B-O(\sqrt B).
$$
Indeed substituting into the original interval shifts the endpoints for $Z$ by less than one.

For every offset $j$ in the window the state after $m+v$ steps is
$$
 3^{z_j+\ell}Z+b_j,\qquad z_j=P_{m+v}(2^m u+j),\qquad
 b_j=3^{z_j}s+T^{m+v}(2^m r+j).
$$
The shortcut is extended to signed integers just in the last term. The exponents are nonnegative and $O(\sqrt y)$, and $|b_j|\le\exp(O(\sqrt y))$. Every sampled state is positive for large $B$. The packing and contraction through $128m$ in Note 056 give an expected $O(m)$ distinct pairs of exponent and intercept for fair prefixes. Thus the probability of more than $y$ pairs tends to zero by Markov's inequality, also for the actual prefixes by the total variation estimate. Retain a single copy of each affine state, tracking whether it represents a neighbor, the center or both.

With $\gamma=1-(\log_2 3)/2$, form the coordinates
$$
 a_j=(z_j+\ell)/(\gamma\sqrt y).
$$
They lie in a fixed bounded interval. By Note 055 the signed distance from the center coordinate to the smallest neighbor coordinate satisfies
$$
 \min_{j\ne0}a_j-a_0=\Delta/(2\gamma)+o_{\Pr}(1). \tag{1}
$$
In particular the center lies to the left of all neighbors with high probability when the gap is bounded below.

## 3. Comparing the entire punctured window

Use the mark $1_{\{f=e\}}$, of mean $p$ equal to $h$ or $1-h$. On a retained prefix, apply the uniform estimate twice, first to all neighbors, then to all starts. Subtract the probabilities of having no mark. Thus the conditional probability of isolation equals, up to uniform $o(1)$, the corresponding probability for coalescing Brownian motions from the $a_j$. Each path has variance rate $1/(4\gamma^3)$ and each distinct survivor at time one independently receives the mark with probability $p$.

Let $N$ be the number of distinct neighbor survivors and $D$ the event the center has a separate survivor. The required Brownian probability is
$$
                  p\,\mathbb E[1_D(1-p)^N]. \tag{2}
$$
In this model two points at separation $s$ stay separate through time one with probability $\operatorname{erf}(\gamma^{3/2}s)$ by reflection. This applies to any pair by consistency. For neighbor coordinates spanning length at most $W$, ordering the distinct coordinates and counting adjacent survivors gives
$$
 \mathbb E N\le 1+2\gamma^{3/2}W/\sqrt\pi=:H .
$$
In fact, one plus the number of adjacent pairs still separated is the number of survivors because paths do not cross. Use $\operatorname{erf}(z)\le2z/\sqrt\pi$ and sum the spacings. Here $W$ can be fixed independently of $B$.

When (1) gives a gap at least some fixed $\eta>0$, the center survives separately if it stays separate from the nearest neighbor, again by order. Hence $\Pr(D)\ge d=\operatorname{erf}(\gamma^{3/2}\eta)>0$. Since $\mathbb E(N\mid D)\le H/d$, Jensen's inequality bounds (2) below by
$$
                        p d(1-p)^{H/d}>0.
$$
This applies on a set of prefixes of probability tending to one when $\liminf\Delta>0$, choosing $\eta$ sufficiently small.

If $\Delta\to0$, the absolute distance to a minimum neighbor in (1) tends to zero in probability. Staying separate from this one neighbor is necessary, regardless of which side of the center it lies on. The two-point formula bounds the mean of (2) by a quantity tending to zero. This proves both assertions of §1.

## 4. One exceptional row anywhere in a ternary table

We adapt [Plasma L15549, §§1 and 4–5](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof.md). That argument works up to a sufficiently small constant times $\sqrt B$ and also allows finitely many defects of invariance. Here we assume exact invariance and can take **any fixed** positive multiple of $\sqrt B$.

Let $k/\sqrt B\to K\in(0,\infty)$, $M=3^k$, and form the binary-valued matrix
$$
 A_{t,n}=f(Mn+t),\qquad 0\le t<M,\quad 2^B\le n<2^{B+1}.
$$
Choose a row $s$, and fix any $\epsilon>0$. Use the exponent
$$
                 m=\lceil k\log_2 3+\epsilon\sqrt B\rceil.
$$
Restrict to columns with $Mn+s=2^m u$. Since $M$ is odd this has fraction $(1+o(1))2^{-m}$. The quotient $u$ runs through a single class modulo $3^k$ on the octave with lower logarithm $B'=B+k\log_2 3-m$, up to a bounded endpoint error. The errors are negligible even within the restricted sample.

At $R=M-1$, the gap with $B'$ in the denominator tends to $\epsilon$, and $m/\sqrt{B'}\to K\log_2 3+\epsilon$. Every other row lies among these neighbors. Both orientations of §1 therefore occur for at least a constant times $2^{-m}$ of all columns, uniformly in $s$ by the same sequence argument as in Note 056. In particular **every unit column and its complement occur**, and $A$ has rank $3^k$ over every field. The fraction for each prescribed pattern is at least
$$
          c_{K,\epsilon,f}\,3^{-k}2^{-\epsilon\sqrt B}
$$
for all sufficiently large $B$ along the sequence. The lower bound on the minimum frequency has the correct leading exponential rate, since the $M$ different unit patterns have total frequency at most one.

## 5. A criterion for convergence and a consequence for repeated passes

Let $f$ indicate membership in the basin of 1. In addition to the input in §1, assume the [natural-density reduction](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzNaturalDensity.md). Then the following conditions are equivalent.

1. Every positive orbit reaches 1.
2. For some sequence $B\to\infty$ with $k/\sqrt B\to K\in(0,\infty)$, the matrix $A$ has rank less than $3^k$ over the reals.

Indeed universal convergence makes $A$ all ones. A single counterexample would give $0<h<1$ and hence eventual full rank along **every** such sequence by §4. In particular it would suffice to find a nontrivial exact linear relation among the rows for arbitrarily large tables on one such sequence. No such relation has been established here.

Here is a second formulation using computational resources. For either base two or three, consider deterministic procedures reading canonical $N$-digit inputs by $d_N\ge1$ full passes, each in a prescribed direction, with only a state among $q_N$ possibilities carried between digits or passes. Transitions may depend on position, pass and length. Output is determined by the final state. Under the same assumptions, in the event of a counterexample, every such exact reader of the basin label would satisfy
$$
             \frac{d_N\log_2 q_N}{\sqrt N}\longrightarrow\infty. \tag{3}
$$
The rest of this section explains the transfer from ternary rank, following L15549. This is a restriction on a specific reading model.

**Binary rows.** For each $0<t<3^k$ prime to three, construct $0<r<2^{6k}$ with
$$
             T^{6k}(2^{6k}n+r)=3^k n+t .
$$
Starting at $y=t$, choose $1\le j\le6$ with $2^j y\equiv4$ or $7$ modulo 9, possible since powers of two run through all units. Replace $y$ by $(2^j y-1)/3$, a positive odd unit modulo three that reaches the old $y$ in $j$ steps with exactly one odd departure. After $k$ replacements of total length $L$ the result is less than $2^L t/3^k<2^L$. Multiply by $2^{6k-L}$ to obtain $r$. The displayed identity follows by lifting the resulting $6k$ parities, containing $k$ odd departures. The suffixes are distinct by evaluation at $n=0$. The binary low-block matrix with entries $f(2^{6k}n+r)$ thus contains $2\cdot3^{k-1}$ independent rows by restriction of the identity columns from §4.

**Passes.** Choose any fixed $C>0$, $k=\lfloor C\sqrt N\rfloor$. In base two take $B=N-1-6k$, and in base three take $B=(N-k-1)\log_2 3$. The designated high blocks $n$ then give canonical $N$-digit inputs with the chosen suffix lengths. In either case $k/\sqrt B$ tends to a positive finite constant.

Record the state on leaving each of the two blocks on each pass. For a fixed record, the entry states are fixed as well, so testing the record imposes separate conditions on the high and low blocks. The corresponding inputs form a rectangle. The answer matrix is a sum of indicators of disjoint accepting rectangles, each of rank at most one. Thus
$$
 q_N^{2d_N}\ge 2\cdot3^{k-1}.
$$
Taking logarithms gives a lower limit in (3) at least $C(\log_2 3)/2$ for every fixed $C$, proving (3). The onset may depend on $C$. This gives no particular rate of divergence.

**Checks and limitation.** The [script](../checks/columns.js) checks the two changes of variables, the binary suffix construction and the counting formula for ordered survivors. No hypothetical nonconstant invariant label is used as data. We have neither an exact reader with the opposite resource bound nor an independent proof of a rank deficiency. The rank criterion quantifies what must be ruled out.
