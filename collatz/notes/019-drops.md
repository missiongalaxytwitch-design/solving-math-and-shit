# Rare breaks between record runs force deep drops

1 January 2027 · Working proof · [Arithmetic checks](../checks/drops.py) · [Starting point](016-interruptions.md) · [Log](../LOG.md)

On the shortcut path from 49,209 a record of 83,042 at step 4 is followed by a record of 83,501 at step 88. In between, the path drops to 703. The first and last runs in this gap are short. Most of the drop happens away from those ends.

We show why that distinction matters for a hypothetical escape. Suppose its running maximum grows at least exponentially and the number of breaks between consecutive-record runs can stay as low as logarithmic along some subsequence. Then **some individual excursions must lose a prescribed fraction of the binary digits of the high**, even after discounting the initial halving run and the final odd run.

For example, if the limiting lower ratio of the number of breaks to the natural logarithm of the number of records were 3, the forced fraction would be at least $0.67630\ldots$ in the limit. This example specifies a hypothesis. It is not a measured law for Collatz paths.

## 1. Quantities and statement

Use the shortcut $T$ with E for an even departure and O for an odd one. Write $x_t=T^t(x_0)$ for an escaping positive path, $t_j$ for the $j$-th strict record date including baseline $t_0=0$, and $d_j=t_{j+1}-t_j$. Measure heights by

$$h(t)=\log_2(x_t+1),\qquad H(t)=\max_{s\le t}h(s),\qquad H_j=h(t_j).$$

Define

$$g=\liminf_{t\to\infty} h(t)/t,\quad
\gamma=\liminf_{t\to\infty} H(t)/t,\quad G=\limsup_{t\to\infty}H(t)/t.$$

The assumption on growth is $\gamma>0$. We do not assume $g>0$ or a limit for either ratio. Put

$$\lambda=\log_2 3,\qquad\beta=\lambda-1,\qquad
\delta=\frac{\beta}{1+\beta},\qquad A=\frac{\beta\delta}{1+\delta}=0.1576926\ldots.$$

One can take $D=1$ throughout. Then a gap longer than $D$ starts at an even record, apart from the baseline convention. As in [Note 016, §1](016-interruptions.md), we also allow fixed $D>1$ if $D(r_k+1)\le k+1$ at some fixed depth $k$, where $r_k$ counts residues modulo $3^k$ recurring infinitely often at records.

Assume

$$C=\liminf_{J\to\infty}\frac{\#\{j<J:d_j>D\}}{\ln J}<\infty.$$

We will have $C\ge1/\ln\lambda$. Write $u=(\exp(1/C)-1)/\beta$ and $M=\min(G,A)$.

For a long gap let $a_j$ count the initial consecutive E's and $b_j$ the final consecutive O's. Set

$$\Delta_j=H_j-\min_{t_j\le t\le t_{j+1}}h(t),\qquad
S_j=\Delta_j-a_j-\lambda b_j.$$

**Individual-gap claim.** Along some sequence of long gaps with $j\to\infty$,

$$\frac{S_j}{H_j+\beta a_j}\ge u-o(1),\qquad H_j/t_j\le M+o(1).\tag{1}$$

In particular the minimum value plus one in these gaps is at most $(x_{t_j}+1)^{1-u+o(1)}$. The stronger statement (1) accounts for the two end runs.

**Growth consequences.** We have

$$g\le\frac{M(1-u)}{1+Mu},\qquad
\gamma\le\frac{M}{1+Mu/\delta}.\tag{2}$$

These bounds refine the sparse-break case of Note 016. They leave open both a path with more frequent breaks and one with $\gamma=0$.

## 2. What the middle of a gap contributes

Write its word as $\mathrm E^a Y\mathrm O^b$, with $Y$ possibly empty, and suppress the gap index. Let $z$ be the value just after $Y$, $w$ the minimum value in the full gap, $y'$ the final high and $L=|Y|$. For the affine offset $B_Y$ of Note 016 we have

$$\frac{c(B_Y)}{2^L}\le (L+1)\frac{z+1}{w+1},\tag{3}$$

where $c$ removes all factors of 2 and 3 and $c(0)=1$. Indeed each O at a value $v$ adds $1/2$ followed by a multiplier at most $z/T(v)$ since later offsets are nonnegative. Its contribution is at most $z/(3v+1)\le(z+1)/(w+1)$. Sum over the odd steps. With no O the right side is at least one.

At O the shifted value $x+1$ multiplies by $3/2$, and at E its log drops by at most one. The new high exceeds the previous one by at most $\beta$ on the log scale. Thus $\log_2(z+1)\le H_j+\beta-\beta b$. Taking logs of (3) gives

$$\log_2 c(B_Y)\le d+S_j+\beta+\log_2(d+1).\tag{4}$$

The coefficient $\lambda$ on $b$ in $S_j$ includes both the removal of those $b$ steps and their gain $\beta b$. This is why trimming both ends improves a bound based only on the depth.

## 3. Inequalities for prefixes of a sparse window

Fix an integer $F\ge2$ and $\epsilon>0$. There are arbitrarily large $J$ that are powers of $F$ such that $[J,FJ)$ contains at most

$$m=\lceil(C+\epsilon)\ln F\rceil$$

long gaps. Otherwise summing over consecutive geometric intervals up to an arbitrary cutoff contradicts the liminf defining $C$.

Since $\gamma>0$ and $H_j\le H_0+\beta j$, we have $j\le t_j=O(j)$. Work in the indicated windows and let $J\to\infty$ **before** increasing $F$. For a prefix ending at a record of date $t$ and log height $H$, denote by $U$ the total duration of completed short gaps, by $V$ the sum of depths of completed long gaps and by $W$ the sum of $\max(0,S_j)$ over those long gaps.

By [Note 016, §§2–4](016-interruptions.md), each run of short gaps decomposes into a bounded number of powers of words from a fixed finite list. For $D=1$ it is simply a string of O's. In the long gaps treat the end runs as powers of E and O and take only $Y$ as an arbitrary interruption. The number of pieces is bounded for fixed $F,\epsilon$.

Just before long gap $j$, extend the prefix through its initial $a_j$ even departures. These are another power of a single letter. At the end of the window use no extension. Let $a$ be the extension length in either case. Apply Note 016, equation (3), and subtract the total duration of the completed long gaps using (4). We obtain

$$U+a\le H_J+W+o(J).\tag{5}$$

Here $O(m\log(FJ+1))=o(J)$ at the fixed parameters. The inequality is needed only before each long gap and at the end of the window, a bounded list. For bounded prefixes it holds trivially, and the remaining prefixes have duration $O_F(J)$ so the asymptotic error is $o(J)$ by subsequences.

At the record before the extension, the elementary height and time inequalities are

$$H\le H_J+\beta U+\beta m,\qquad t-t_J\ge U+V/\delta.$$

For the second one, a fall by $\Delta$ needs at least $\Delta$ steps and recovery at least $\Delta/\beta$ more. Since $W\le V$, eliminating $U$ from these inequalities and (5) yields

$$H+\beta a\le\lambda H_J+\beta W+o(J),\qquad
H\le A t+\left(1+\frac{\beta}{1+\delta}\right)H_J+o(J).\tag{6}$$

For the second bound, $(1+\delta)U\le\delta(t-t_J)+H_J+o(J)$. In particular the coefficients multiplying $H_J$ are independent of $F$ and of the allowed number of long gaps.

## 4. Forcing an individual gap

Fix $\eta>0$. For $0\le r\le1$ suppose that all sufficiently late long gaps starting at records with $H_j/t_j\le M+\eta$ satisfy

$$\max(0,S_j)\le r(H_j+\beta a_j).\tag{7}$$

We claim $1\le C\ln(1+\beta r)$.

Consider the prefixes in §3. At a gap satisfying the height condition, the increment in $W$ is at most $r(\lambda H_J+\beta W)+o(J)$ by (6). If the height condition fails, either $M=G$ and this cannot happen sufficiently late, or $M=A$ and the second inequality in (6) gives

$$\eta t_j\le\left(1+\frac{\beta}{1+\delta}\right)H_J+o(J).$$

In the latter case the increment in $W$ is at most $H_j\le H_0+\beta t_j=O_\eta(J)+o(J)$, with the coefficient of $J$ independent of $F$. Therefore at each of at most $m$ updates,

$$W_{\rm new}\le(1+\beta r)W_{\rm old}+K_\eta J+o(J),$$

where $K_\eta$ is independent of $F$. The initial sum is zero. At the last record, $(\gamma-o(1))FJ\le H_{FJ}$ since $t_{FJ}\ge FJ$. Use the first part of (6) there with no extension. Iterating and then letting $J\to\infty$ at fixed $F,\epsilon$ gives

$$\gamma F\le K'_\eta(m+1)(1+\beta r)^m.$$

Now let $F\to\infty$ through integers. Taking natural logs and dividing by $\ln F$ gives $1\le(C+\epsilon)\ln(1+\beta r)$. Let $\epsilon\downarrow0$.

For $r=1$ the supposition is automatic since $S_j\le H_j$. This proves $C\ge 1/\ln\lambda$ and $0<u\le1$. For every $r<u$, (7) must fail infinitely often. Let $r$ increase to $u$ and $\eta$ decrease to zero while choosing successively later violations. This proves (1). In particular the selected gaps have $\Delta_j\ge(u-o(1))H_j$ and take at least a positive fraction of their starting date, since $H_j\ge(\gamma-o(1))t_j$.

## 5. Passing to growth rates

Use the gaps from (1). At the trough the height is $H_j-\Delta_j$ and the date is at least $t_j+\Delta_j$. At the next record the height is at most $H_j+\beta$ and the date is at least $t_j+\Delta_j/\delta$. Thus

$$g\le\liminf\frac{H_j-\Delta_j}{t_j+\Delta_j},\qquad
\gamma\le\liminf\frac{H_j+\beta}{t_j+\Delta_j/\delta}$$

along that sequence. Both upper estimates increase with the starting rate and decrease with the fraction lost. Apply (1) to obtain (2).

Here are limiting values rounded to five decimal places, using the universal $M\le A$ when $G$ is unknown. All rate units are bits per shortcut step.

| Hypothetical $C$ | Forced fraction $u$ | Upper bound on $g$ | Upper bound on $\gamma$ |
|---:|---:|---:|---:|
| 2.5 | 0.84078 | 0.02217 | 0.11602 |
| 3 | 0.67630 | 0.04613 | 0.12234 |
| 4 | 0.48554 | 0.07536 | 0.13060 |
| 5 | 0.37849 | 0.09249 | 0.13574 |
| 10 | 0.17979 | 0.12577 | 0.14644 |

At the extreme $C=1/\ln\lambda$ the required fraction is one and the actual lower rate $g$ vanishes. This does not require the lower rate of the running maximum to vanish.

## 6. Checks and limits

```sh
python -B collatz/checks/drops.py
```

The program follows each seed from 1 through 50,000 for at most 256 shortcut steps, stopping before a repeated departure. Each seed is included as a baseline high. Among the resulting 14,927 distinct ordered pairs of successive highs with a gap longer than one step, 30 have $S_j>0$. This is an exact integer test,

$$x_{t_j}+1>2^{a_j}3^{b_j}\left(1+\min_{t_j\le t\le t_{j+1}}x_t\right).$$

For the example at the start of the note $a=1$, $b=2$, and $83043>2\cdot9\cdot704$. The code checks the middle-word identity and (3) without floating point, then prints the numerical examples in §5. This sample says nothing about the frequency of such gaps on an infinite escape.

**Dependencies.** The only non-elementary input is the proof of [Note 016, equation (3)](016-interruptions.md), which invokes the finite-place Subspace Theorem. The optional extension to $D>1$ uses the recurring-residue graph of [Note 015](015-forks.md). The present argument does not assume that every escape has sparse breaks or that its running maximum grows exponentially. A universal contradiction would need to address paths outside these hypotheses as well as any additional positive cycles.
