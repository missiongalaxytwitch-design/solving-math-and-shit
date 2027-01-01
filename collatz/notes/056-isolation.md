# How far away is the nearest start with the same outcome?

1 January 2027 · Conditional deduction · [Finite checks](../checks/isolation.js) · [First contacts](055-crossings.md) · [Log](../LOG.md)

Consider the label “eventually reaches 1.” If even one positive orbit misses 1, recent density results would give both labels positive frequency. Here is a consequence that would then have to hold. Pick a large multiple of $2^m$ at random. On the rare occasions when **both immediate neighbors** have the other label, the distance to the nearest matching label has a simple distribution on a logarithmic scale.

This argument uses the pair law described below. We have checked the relevant statements in the manuscripts, without independently verifying their full proofs. The conclusion does not assert that the exceptional label exists.

## 1. Isolation and its radius

Let $f$ be a binary label on the positive integers with $f(Tx)=f(x)$ for the shortcut map, and with natural mean $0<h<1$. Write
$$
 \gamma=1-\tfrac12\log_2 3,\qquad
 c=h(1-h)\sqrt{\gamma/\pi}.
$$
Choose an integer $u$ uniformly from $[2^B,2^{B+1})$. We may also restrict it to any one class modulo $3^\ell$ with $\ell=o(B)$. For $e=0$ or $1$, let $E_e(m,R)$ be the event
$$
 f(2^m u)=e,\qquad f(2^m u+j)=1-e\quad(1\le |j|\le R).
$$
As $B\to\infty$, $m\to\infty$, $m=o(\sqrt B)$, uniformly for $1\le R<2^m$,
$$
 \Pr(E_e(m,R))=
 \frac{c}{\sqrt B}\big(m-\lfloor\log_2 R\rfloor\big)
       +o(m/\sqrt B). \tag{1}
$$
The error is additive. In particular this gives a relative asymptotic when $\log_2 R/m$ stays bounded away from one. Sampling is among multiples of $2^m$, without requiring exact divisibility.

Let $D_m$ be the least positive distance to another positive start sharing the center's label. It is finite because doubling preserves the label. Equation (1) yields
$$
 \left.\frac{\log_2 D_m}{m}\ \right|\ E_e(m,1)
             \quad\Longrightarrow\quad \mathrm{Uniform}[0,1]. \tag{2}
$$
Indeed the conditional probability of exceeding $\delta$ tends to $1-\delta$ for $0<\delta<1$, by using $R=\lfloor 2^{\delta m}\rfloor$. These tails determine the stated limit, including tightness above 1.

**Relation to earlier work.** [Plasma L15549](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof.md) forces a long initial string of halvings, sorts the remaining starts and subtracts directed changes to get a lower bound for singleton columns of ternary sections. We use that method. [Note 055](055-crossings.md) controls the nearest count for all radii. This permits a matching upper bound, the coefficient in (1) and the distance law (2). Related arguments for unconditioned windows are in [Skryl, §§2–3](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzShortWindows.md). The class $0\bmod 2^m$ can be exponentially rare, so an averaged error over classes would not suffice.

## 2. External pair estimates

For $x$ and $3^g x+I$ with $g\ge0$ integral and $I$ integral, call them merged at a given time if their states coincide and the odd count of the first equals that of the second plus $g$. This persists. We use two estimates.

* For fair low bits of $x$ the chance of remaining unmerged through time $t\ge1$ is $O((1+g+\sqrt{|I|/3^g})/\sqrt t)$. See [Skryl's fair pair proof, (3)](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFairPairProof.md), following Leen.
* For integers $x$ sampled in $[2^Y,2^{Y+1})$ in one residue modulo $3^p$, $p=o(Y)$, $g=o(\sqrt Y)$ and $\ln(2+|I|)=o(Y)$, the probability of a specified directed change of label is
$$
 (2c+o(1)) L(g,I)/\sqrt Y,\qquad
 0\le L(g,I)-g\ll 1+\sqrt{|I|/3^g}. \tag{3}
$$
Set $L(0,0)=0$. For distinct rows this follows from the [absolute gap theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L733-L764) and [permanent disagreement theorem](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex#L954-L972) in Plasma's manuscript. In detail, their fair limit $L$ is at least one and $L-g\ll\sqrt{\ln(2+|I|/(1+3^g))}$, so $L=o(\sqrt Y)$. Merging implies equal labels. Conditional on never merging, the two component labels tend to independent copies of the limiting distribution. Our invariant $f$ is a function of the component. Thus each direction has factor $h(1-h)$ multiplying $\operatorname{erf}(L\sqrt{\gamma/Y})$ to relative error $o(1)$. Expand at zero and subtract the counts up to the two endpoints. Their sample sizes are in ratio $2+o(1)$, their leading probabilities agree to relative error $o(1)$, and the possible positivity cutoff below the octave costs exponentially little. This gives (3). See also the [directed row calculation](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs.md) for canonical intercepts.

All applications use uniform errors in the stated ranges. If uniformity failed we could select a violating parameter sequence. The fair estimate alone does not imply (3).

## 3. Reducing the list before using (3)

Write $n=2^m u$. Keep all offsets $-R\le j\le R$, including 0. First work with fair low bits of $u$. At time $m+t$ write the state as
$$
 3^{z_i}u/2^t+V_i,
 \qquad z_i=P_{m+t}(n+j_i).
$$
Retain one representative for each pair $(z_i,V_i)$, keeping track of all original offsets belonging to it. Write $N_t$ for their number, $S_t=\sum_i\sqrt{|V_i|}$ and $G_t$ for their count range. Set $s=128m$, $v=3s$. We claim
$$
                  \mathbb E(N_v+S_v)=O(\sqrt m). \tag{4}
$$

Here are details adapting [Note 039, §3](039-meetings.md). At time zero $V_i=T^m(j_i)$ on signed integers. Thus $S_0\le 2^{2m+2}$ by the number of offsets and the bound $|T^m(j)|\le2^m|j|$. At equal count distinct intercepts differ by integers. Packing those with $|V_i|\le4096$ and charging the rest to $S_t$ gives
$$
 N_t\le8193(m+t+1)+S_t/64 .
$$
Each next intercept is $V_i/2$ or $(3V_i+1)/2$ with equal conditional probabilities. Merging only reduces the sum, so
$$
 \mathbb E(S_{t+1}\mid u\bmod2^t)
 \le \rho S_t+2^{-3/2}N_t,\qquad
 \rho=(1+\sqrt3)/2^{3/2}.
$$
Since $\rho+2^{-3/2}/64<0.98$ and $4(0.98)^{128}<1$, iteration gives $\mathbb E(N_t+S_t)=O(m)$ for $s\le t\le 2s$.

Sort at $s$ by count, breaking ties by offset. Two adjacent entries have states $x,3^g x+I$ with
$$
 g=z_{i+1}-z_i,\qquad
 I=V_{i+1}-3^g V_i\in\mathbb Z,\qquad
 \sqrt{|I|/3^g}\le\sqrt{|V_i|}+\sqrt{|V_{i+1}|}.
$$
Integrality follows by cancellation of the common coefficient. Conditional on the prefix, $x$ is fair in all remaining binary digits by its odd slope. At $2s$, each unbroken run of merged edges gives a single class. Applying the fair estimate and summing the gaps just once gives
$$
 \mathbb E(N_{2s}-1)\ll
 \frac{\mathbb E(G_s+N_s+S_s)}{\sqrt s}=O(\sqrt m).
$$
Here $G_s\le m+s$. The number of classes never increases. Iterating the contraction for $S_t$ over another $s$ steps now proves (4).

## 4. Returning to the integers

Write $u=r+2^v U$ at the final prefix, $0\le r<2^v$. Even under the optional restriction on $u$, the distribution of $r$ is uniform to total variation error $O(2^{v-B}3^\ell)$ by counting one period. For each $r$, $U$ runs through one class modulo $3^\ell$ on the octave starting at $2^{B-v}$, up to a shift of less than one unit. This works because $2^v$ is invertible modulo $3^\ell$.

The states have the form
$$
 x_i=3^{z_i}U+b_i,\qquad b_i=3^{z_i}r/2^v+V_i\in\mathbb Z .
$$
All $z_i$ are $O(m)$ and $|b_i|,|V_i|\le\exp(O(m))$ by iterating the affine branches. For any selected edge, reorder so its first count is smaller or equal. The first state runs through one class modulo $3^{\ell+z_i}$ in an octave with lower logarithm $Y=B-v+z_i\log_2 3=B+O(m)$, up to a boundary shift of $\exp(O(m))$. The second is $3^g x_i+I$ with $g=O(m)$ and $\ln(2+|I|)=O(m)$. The boundary cost, even summed over every original entry, is $2^{-B+o(B)}$. Thus (3) applies. All labels are preserved on the way to these states.

On a sorted chain, or such a chain with two extra edges, the sum of $L$ is $O(m+N_v+S_v)$ by (3) and telescoping. So after averaging over the prefix, we may replace all directed probabilities in such a sum by $2c g/\sqrt B$ at total absolute error
$$
 o(m/\sqrt B)+O(\sqrt{m/B})=o(m/\sqrt B).
$$
The first error uses uniformity in (3). The second uses (4) for the cost of replacing $L$ by the count gap. These errors are summed over the surviving edges only.

## 5. Subtracting the neighbor range

At the final prefix write $z_0$ for the center count, and $z_-,z_+$ for the smallest and largest neighbor counts. By [Note 055](055-crossings.md) with $v=384m$,
$$
 \mathbb E|z_- -z_0-(m-\lfloor\log_2R\rfloor)/2|
            \ll\sqrt{m\log(2m)}. \tag{5}
$$
Use one representative of every neighbor class, including any class shared with the center. Sort the neighbors by count. The following bounds are deterministic for any labeling of the classes.

* Isolation implies a change from $e$ at the center to $1-e$ at a minimum neighbor.
* A change from $e$ at the center to $1-e$ at a maximum neighbor implies isolation unless there is a directed $e$ to $1-e$ change somewhere along the sorted chain of neighbors. Indeed if any neighbor has label $e$, follow the list from there to its last entry.

After applying §4, the upper bound has gap $|z_- -z_0|$, and the lower bound has gap
$$
 |z_+ -z_0|-(z_+-z_-)\ \ge\ z_- -z_0 .
$$
This also covers a center tied with a neighbor or above it in the ordering. By (5) the two bounding expectations agree up to $o(m)$ with $(m-\lfloor\log_2R\rfloor)/2$. Multiplying by $2c/\sqrt B$ proves (1). We never need a sharp estimate on the **maximum** count.

## 6. Persistence under repeated doubling

An isolated center at one scale would usually remain isolated over many larger scales **at once**. Fix $A>0$. Conditional on $E_e(q,1)$, for $q\to\infty$, $q=o(\sqrt B)$, with probability tending to one we have
$$
             E_e(q+r,2^r)\qquad (0\le r\le\lfloor Aq\rfloor). \tag{6}
$$
In fact, writing $L=\lfloor Aq\rfloor$, the last event implies every earlier one by doubling a proposed matching neighbor. It is a subset of $E_e(q,1)$, and both probabilities are $(c+o(1))q/\sqrt B$ by (1). This gives (6) without taking a union bound over the scales.

More precisely, conditionally as above,
$$
 \max_{0\le r\le L}
   |\log_2 D_{q+r}-\log_2 D_q-r|/q\longrightarrow 0
 \quad\text{in probability}.
$$
Indeed $D_{q+r}/2^r$ is nonincreasing. Both $\log_2 D_q/q$ and $(\log_2 D_{q+L}-L)/q$ tend in law under this conditioning to the same uniform distribution. For the latter, apply (1) at radius $\lfloor 2^{L+\delta q}\rfloor$ for $0<\delta<1$, again using inclusion. For two ordered variables with this common continuous limit the difference tends to zero in probability, as seen by partitioning the unit interval into a fixed fine grid. Monotonicity gives the claim for every intermediate scale.

## 7. What would settle the original problem?

Apply this to membership in the basin of 1. We also need the [reported natural-density reduction](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzNaturalDensity.md), which gives a positive mean and identifies mean one with universal convergence. See [the reading notes](../SOURCES.md) for why positive predecessor densities suffice for the latter implication.

With these inputs, proving that the **joint** event in (6) has probability $o(q/\sqrt B)$ for even one admissible sequence and either label would rule out a counterexample. A finite certificate sufficient for that upper bound is to show that, except on this small a fraction of quotients, at some allowed scale the center's orbit and a neighbor's orbit intersect. The times on the two paths may differ. We have no such bound. Failure to see an intersection by a finite deadline would not certify different eventual outcomes.

The [checks](../checks/isolation.js) exhaust the deterministic directed inequalities on short lists, check the change of variables and mergers on signed offsets, and test nesting on arbitrary finite labels preserved by doubling. They do not test the external infinite-time pair law.
