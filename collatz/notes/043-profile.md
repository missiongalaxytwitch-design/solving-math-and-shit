# The fraction reaching 1 from a count of different arrival times

1 January 2027 · Conditional on the cited manuscript results · [Finite checks](../checks/profile.js) · [Log](../LOG.md)

Start with an interval of large integers and count how many **different** ordinary first-arrival times at 1 occur in a central window. The count has a leading constant that determines the natural density of the basin of 1. We also obtain a distribution for the number of starts sharing one of these times. The same calculations apply when sampling just one residue class, with a time adjustment for a fixed string of initial parities.

The argument sharpens the fixed-target part of [Note 042](042-times.md). Its main limitation is that even after summing over **all** times, the normalization is still the unknown density. Section 8 gives a finite counting criterion and spells out why the limiting formula alone cannot settle it.

## 1. What is being counted

Fix an odd positive target $y$ coprime to three. We now count the first visit to $y$, allowing earlier visits to smaller numbers. For $y=1$ this is precisely the question of first arrival at 1. Let $d(y)$ be the natural density of starts visiting $y$. Write
$$
\theta=\log_2 3,\quad P=1+\theta,\quad \gamma=1-\theta/2,\quad
\kappa=\gamma\ln 2,\quad a_0=\gamma^{3/2}.
$$
Choose a start uniformly among integers of one residue modulo an **odd** $p$ in $[B,B+H)$, with $1\le p\le B^\epsilon$ for a sufficiently small fixed $\epsilon>0$. We allow real endpoints, $0<H\le B$. Set
$$
U=\log_2 B,\quad v=\log_2(B/y),\quad h=\log_2(1+H/B),\quad
J=\log_2(2/h).
$$
Let $p_N$ be the probability of first visiting $y$ at ordinary step $N$. It is a fraction of **all** starts sampled, with zero contribution from nonvisitors. Set
$$
m=\frac{3v}{2\gamma},\quad b=\frac{P}{2\gamma}\sqrt{v/\gamma},
\qquad g_N=\frac1b\varphi((N-m)/b)
$$
where $\varphi$ is the standard normal density.

Use a window $W$ of $n$ consecutive integer times in $|N-m|\le A\sqrt U$ for any fixed $A>0$. Our conditions are
$$
h\to0,\qquad n^{1/13.3} h\to\infty . \tag{1}
$$
For example, take $h$ of order $U^{-1/40}$ and $n=\lceil U^{1/3}\rceil$. We call $N$ occupied if $p_N>0$.

**Number of occupied times.** Uniformly over such windows and residue choices,
$$
\#\{N\in W:p_N>0\}\sim
\frac{2a_0\,d(y)}{P\sqrt{\pi J}}\ n . \tag{2}
$$
**Size of each group.** Sample a time uniformly among occupied times in $W$. The variable
$$
Z_N=\frac{a_0 p_N}{P g_N\sqrt J}
$$
converges in distribution to the Rayleigh law with density $2z\exp(-z^2)$ on $z>0$. Its mean also converges, to $\sqrt\pi/2$. In particular, typical occupied times carry a fraction of order $\sqrt{J/U}$ of the sample. If we sample by the number of starts per date instead, still restricting to $W$, the limit has density $4z^2\exp(-z^2)/\sqrt\pi$.

**Total mass.** We obtain
$$
\sum_{N\in W}p_N=(d(y)+o(1))\sum_{N\in W}g_N,\qquad
\sum_{N\ge0}p_N=d(y)+o(1). \tag{3}
$$
For moduli containing powers of two use the recentering in §7.

## 2. The profile and what it uses

Use the shortcut $T$, with even branch $x/2$ and odd branch $(3x+1)/2$. At a first visit after $t$ shortcuts with $j$ odd departures, $N=t+j$ and the terminal mark is $u=x3^j/(2^t y)$. Skipped intermediate states are even, so the odd target is never skipped. With $[\,\cdot\,]_P$ denoting reduction to $[0,P)$, set
$$
K_h(r)=\frac{P\ln2}{2^h-1}\,2^{[r]_P}\mathbf1_{[r]_P<h}.
$$
Its mean around the circle of circumference $P$ is one. Let $\mu_y$ be the limiting distribution of marks among starts through $X$ assigning each visiting start mass $1/X$. Its total mass is $d(y)$.

We will prove the following intermediate estimate, with an error scaled to the length of the window.
$$
q_N=g_N\int K_h(N-v+\log_2 u)\,d\mu_y(u),\qquad
\sum_{N\in W}|p_N-q_N|=o(n/\sqrt U). \tag{4}
$$
Over all nonnegative times the absolute errors sum to $o(1)$. For (3)–(4) one can omit $h\to0$.

**Dependencies.** We use Plasma's [strict arrival estimates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L532-L624), [summable recurrence errors](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L803-L840), [partition into strict arrivals](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L1071-L1130) and [limiting mark measure](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L1490-L1518). The global profile in [Arrival profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L85-L122) motivates (4). Simply subtracting two global estimates can magnify their errors by a factor of order $1/h$.

The occupied-time statements further use the length law in [Plasma L15452](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index.md), including its stated Subspace Theorem assumption. We distinguish this later result from the neighborhood bounds used in Note 042. All Plasma links are pinned to the same revision. We have checked the input statements and worked through their application here. We have not independently certified the full chains of proofs. No novelty claim is intended.

## 3. Rotations at the scale of the time window

In consecutive steps the phase $N-v$ moves by one on the circle of circumference $P$. Choose an integer $R=o(n)$ with $hR^{1/13.3}\to\infty$, possible by (1). Take coprime $r,q$ with $1\le q\le R$ and $|q/P-r|\le1/R$. By the [linear form estimate used in Note 039](039-meetings.md#5-rotation-on-one-octave), applied to $(q-r)-r\theta$, we have $q\gg R^{1/13.3}$. Thus $qh\to\infty$ and $q=o(n)$.

For any block of $q$ consecutive phases, scaled to circumference one, each point lies within $1/R$ of a distinct point of a translated regular grid. Arc counts have bounded absolute error. For a function of bounded variation the unnormalized sum differs from $q$ times the mean by $O(\operatorname{var} f)$, by integrating arc counts against increments of the function. This holds also for prescribed endpoint values.

In particular any arc of width $h$ has $O(nh)$ hits, by extending the final block to length $q$. The mean of any translate of $K_h$ over $W$ is $1+o(1)$ since its variation is $O(1/h)$, and the incomplete block costs $O(q/n)$ by positivity. Within a block the relative change of $g_N$ is $O_A(q/\sqrt U)=o(1)$. Hence
$$
\sum_{N\in W}q_N=(d(y)+o(1))\sum_{N\in W}g_N. \tag{5}
$$

## 4. The local calculation for a fixed final segment

We detail the inputs so the role of long, possibly rare paths is explicit. By the cited partition, apart from a finite cycle, every visitor is uniquely a strict arrival at a site $z$ from a countable list, followed by the fixed path from $z$ to $y$. Write $t_z,j_z$ for the latter shortcut and odd counts, $N_z=t_z+j_z$ and $d_z=z3^{j_z}/(2^{t_z}y)$. For some $\eta>0$ the list satisfies $\sum_{z>L}1/z\ll L^{-\eta}$.

For a strict prefix of length $l$ and odd count $i$, set $w=l-\theta i$. Its offset $s$ is determined by
$$
x=2^w(z-s),\qquad
u=d_z(1-s/z),\qquad
N=l+i+N_z,\quad j=i+j_z .
$$
Strict means $T^{l-k}x>2^{k/16}z$ for $1\le k\le l$. The offsets lie in $[0,8]$ and $z-s\ge D_* z$, $u\ge D_*$ for some absolute $D_*>0$ on the actual paths. Let $D_l(i;z)$ put weight $2^{-w}$ at each offset in the row, before restricting starts to the interval or progression. Its offset limit after summing in $i$ is the atomless measure $B_z$ of uniformly bounded mass. The same support bounds extend to the limits. The pushforwards under $s\mapsto u$ of
$$
\frac{dB_z(s)}{\kappa(z-s)}
$$
are the positive summands $\mu_z^*$ of $\mu_y$.

**A rate for the strict rows.** Put $b_l(i)=2^{-l}\binom li$, zero off range. For every interval $E$ of offsets,
$$
D_l(i;z)(E)=b_l(i)B_z(E)+O((1+l)^{-1}). \tag{6}
$$
To see the rate, write $E_a=D_a-b_1*D_{a-1}$, using zero for negative indices and convolution in the count. The cited estimates give $\sum_k|E_a(k;z)(E)|\ll_M(1+a)^{-M}$ for every fixed $M$. Their signed sum over $a,k$ is $B_z(E)$ by telescoping. Iteration gives $D_l=\sum_{a\le l} b_{l-a}*E_a$. For $a\le l/2$ and $0\le k\le a$,
$$
\sup_i |b_{l-a}(i-k)-b_l(i)|\ll a/l .
$$
Indeed each one-step comparison costs $O(1/l)$ by the binomial first difference. For instance $b_{m-1}(i)-b_m(i)=(1-2i/m)b_m(i)$ on $0\le i\le m$, and the Gaussian upper bound suffices. Sum the comparisons and use the rapid tail beyond $l/2$ to get (6).

Restrict the original offset row to the prescribed residue and multiply its weights by $p$. By [the odd modulus estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L605-L624) interval masses change by $O(l^{-5})$ for $p\le2^{\delta_5 l}$ with some $\delta_5>0$. It covers all potentially nonempty strict rows by the count restriction there. Both error bounds extend to tests of bounded variation by integrating interval estimates against the increments, with an extra factor bounded by the supremum plus variation.

**Restricting the start.** Temporarily normalize probabilities with denominator $H/p$. This changes their sum by $O(p/H)$. For $z\le\sqrt B$ the prefix length $l$ is at least $U/2$ by the starting formula, and at most $16(U+1)$ by strictness. Choose $\epsilon<\min(\delta_5/2,\eta/2,1/4)$. Write
$$
r=N-v-Pj+\log_2 u=\log_2(x/B).
$$
To count the starts in the interval, integrate the following function against the row rescaled by $p$:
$$
\frac{\mathbf1_{0\le r<h}\,2^r}{(2^h-1)(z-s)}. \tag{7}
$$
Indeed $2^w/H=2^r/((2^h-1)(z-s))$. On the allowed offset range (7) is constant on an interval and zero elsewhere, and its variation plus supremum is $O(1/(hz))$. Since $D_*\le u\le1$, there are only boundedly many possible $j$ for each $N$. Thus (6) and the progression comparison together cost $O(n/(hUz))$ on $W$.

For fixed $z$ and central $N$, all potentially contributing counts have $l=v/\gamma+O_{A,z}(\sqrt U)$ and
$$
2i-l=3j-N+O_z(1)
=\frac{2\gamma}{P}(N-m)+O_z(1).
$$
For large $U$ these counts are inside the binomial range. By Stirling,
$$
b_l(i)=2\sqrt{\gamma/v}\,\varphi((N-m)/b)+O_{A,z}(U^{-1}).
$$
Multiplying by $\kappa$ gives $P\ln2\, g_N+O_{A,z}(U^{-1})$. For each $u$ there is at most one integer $j$ giving $0\le r<h$, and then $r=[N-v+\log_2 u]_P$. Substituting in (7) gives (4) for that final segment with $\mu_z^*$, at total error $O_{A,z}(n/(hU))=o(n/\sqrt U)$.

## 5. Long final segments and times outside the center

We cannot assume a uniform bound on $t_z$ as $z$ varies. For $z>\sqrt B$ the [strict size estimate](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L937-L956) bounds even the unrestricted count up to $2B$ by $O(B/z)$ per site. The total actual contribution in the progression is therefore $O(pB^{-\eta/2}/h)$, exponentially small in $U$.

For $L<z\le\sqrt B$ use (6), but now only $b_l(i)\ll1/\sqrt U$ on its main term. Integrating first in the offset, the arc count of §3 gives $O(nh)$ admissible dates per offset. This cancels $1/h$ in (7). The total actual contribution on $W$ is
$$
\ll\left(\frac n{\sqrt U}+\frac n{hU}\right)\sum_{z>L}\frac1z.
$$
The model tail has the same bound by (5) applied to the remaining measure. Take $L$ fixed, prove (4) on the finite list, then let $L$ grow. The interval restriction in (1) is enough at every step.

Here is the additional tightness argument for summing over all dates. The unrestricted starting identity at $z$ gives
$$
l-\theta i=\log_2(B/z)+O(1),\qquad
l+i=N-N_z .
$$
Thus
$$
2i-l=\frac{2\gamma}P(N-c_z)+O(1),\qquad
c_z=N_z+\frac{3}{2\gamma}\log_2(B/z).
$$
The constants in these three estimates are absolute. For $z\le\sqrt B$ the actual strict rows satisfy $U/2\le l\le16(U+1)$. Their total length in dates for each site is $O(U)$ even if the center is shifted arbitrarily far.

Use a slightly more precise version of (6). In its convolution, truncate at $a\le U^{1/4}$. The remaining terms cost $O(U^{-4})$ uniformly by the rapid tail. For each retained shift the binomial Gaussian bound yields
$$
D_l(i;z)(E)\ll U^{-1/2}\exp(-c(N-c_z)^2/U)+U^{-4}
$$
for an absolute $c>0$. To retain the arc restriction under integration we use (6) in $|N-c_z|\le U^{3/5}$ and this last bound outside. Inside, the errors in (6) cost $O(U^{-2/5}/(hz))$ per site. Outside, the exponential is smaller than every fixed negative power for large $U$, so the total is $O(U^{-3}/(hz))$. These errors sum to $o(1)$ by (1).

For the main term of (6), divide the dates into blocks of $\lceil\sqrt U\rceil$ steps starting from $c_z$ in both directions, rounding to integers. For blocks at distance $k$ blocks from the center, the binomial upper bound is $O(U^{-1/2}\exp(-c' k^2))$ after adjusting constants. Each fixed offset has $O(h\sqrt U)$ admissible dates per block. Thus the total per site is $O(1/z)$ plus the errors just bounded, and the part more than $K$ blocks from its center costs a Gaussian tail times $O(1/z)$ plus those errors. The model obeys the same estimate around $m$ by the identical arc count.

For each fixed finite list, $c_z-m$ is fixed independently of $U$. Uniform summability over the other sites and then the Gaussian tail remove the central restriction. This proves the full absolute-error estimate and (3) by (5), since the discrete Gaussian has total mass $1+o(1)$ on nonnegative integers.

## 6. Counting occupied dates

Put $\nu=(-\log_2)_*\mu_y$ modulo $P$ and let $F$ be the closure on this circle of the phases of **all** first-visit marks. Set
$$
w_N=[N-v-h/2]_P,\quad
Z(w)=\frac{a_0\,\nu([w-h/2,w+h/2])}{h\sqrt J}.
$$
Every occupied date has $w_N$ in $F_{h/2}$, the closed $h/2$-neighborhood of $F$. The converse can fail for finite samples. Atomlessness and the definition of $K_h$ give, uniformly,
$$
\frac{a_0 q_N}{P g_N\sqrt J}=(1+O(h))Z(w_N).
$$
The cited L15452 length law gives, for every bounded Lipschitz function $f$,
$$
\sqrt J\int_{F_{h/2}} f(Z(w))\,dw
\longrightarrow \frac{2a_0}{\sqrt\pi}\,d(y)\,\mathbb E f(R),
$$
where $R$ has density $2z e^{-z^2}$ on the positive half-line. The integration uses ordinary arc length, with the full circle of length $P$.

For clarity, the passage to discrete dates still works at this changing resolution. Taking $f=1$ shows $|F_{h/2}|\ll1/\sqrt J$. Each component of the neighborhood has length at least $h$, so its indicator has variation $O(1/(h\sqrt J))$. Sliding an interval of length $h$ around the circle counts each point entering and leaving once, so $\operatorname{var} Z\le2a_0 d(y)/(h\sqrt J)$. Thus $\mathbf1_{F_{h/2}} f(Z)$ has variation $O_f(1/(h\sqrt J))$.

By §3 the error after multiplying the block mean by $\sqrt J$ is $O_f(1/(qh))$. Bounding the incomplete block by a complete one with the indicator alone costs $O_f(q/n)$ in the scaled mean. Consequently
$$
\frac{\sqrt J}{n}\sum_{N\in W,\ w_N\in F_{h/2}} f(Z(w_N))
\longrightarrow\frac{2a_0}{P\sqrt\pi}\,d(y)\,\mathbb E f(R). \tag{8}
$$
Since $g_N\asymp_A1/\sqrt U$ in $W$, (4) allows replacement of $Z(w_N)$ by $Z_N$ in (8), setting $Z_N=0$ on empty dates. Indeed the scaled sum of absolute differences from the model using $q_N$ is $o(1)$, and the multiplicative $O(h)$ error costs $O_A(h)$ by (5).

The Rayleigh law has no atom at zero. Apply (8) to a Lipschitz function equal to one at zero and falling linearly to zero at a small positive value. Letting that value decrease to zero shows that candidate dates missing from the sample number $o(n/\sqrt J)$. This proves (2) and the distributional assertion.

The same block computation with $K_h$, now dividing out $g_N$ in (4), gives $\sum_{N\in W}p_N/g_N=n(d(y)+o(1))$. Thus the average $Z_N$ over occupied dates tends to $\sqrt\pi/2$, the Rayleigh mean. For sampling proportional to $p_N$, first weight the date average by $g_N$. The same distribution and first moment follow by §3 and (3)–(4), since $g_N$ is nearly constant on each complete block. Then weight by $Z_N$. Convergence of the first moments for nonnegative variables together with weak convergence justifies this size bias by truncation. The resulting density is $4z^2e^{-z^2}/\sqrt\pi$.

## 7. Fixing binary digits as well

For a modulus $2^e p\le B^{\epsilon'}$ with $p$ odd, the first $e$ shortcut parities are fixed by the class. Let $k$ be the number of odd steps among them. There is an integer $C$ with
$$
T^e x=(3^k x+C)/2^e,\qquad 0\le C<3^k2^e.
$$
The bound follows by summing the contributions of additions at the odd steps. No fixed target can be reached in this prefix for large $B$, since $x/2^e$ tends to infinity. The image is a progression modulo $3^k p$ in the interval scaled by $3^k/2^e$ and translated by $C/2^e$. Dropping the translation changes at most two sampled points since it is less than the progression spacing. This affects at most two date indicators and an exponentially small probability.

Apply the odd case with
$$
U'=U+\theta k-e,\qquad v'=v+\theta k-e,\qquad N'=N-e-k,
$$
using the same $h$. Choose $\epsilon'$ so small that $\theta\epsilon'<\epsilon(1-\epsilon')$. Then the new odd modulus is allowed and $U'\asymp U$. Shift the window by $-e-k$ and center it using $v'$. Equivalently the original central date is
$$
e+k+\frac{3v'}{2\gamma}
=m+\frac{P}{2\gamma}(2k-e).
$$
Use the Gaussian at $N'$ with both center and spread computed from $v'$. The phase is unchanged because $N'-v'=N-v-Pk$. This proves the claims with the stated adjustment for arbitrary moduli up to a sufficiently small power of $B$.

## 8. A test using only finite sums

For a concrete choice let $U$ be a large positive integer, $B=2^U$, $H=\lfloor B U^{-1/40}\rfloor$, $n=\lceil U^{1/3}\rceil$, $p=y=1$ and $W$ begin at $\lfloor m\rfloor$. For each start run only through the end of $W$ and count the different times of first arrival in $W$. Write $C_U$ for this integer. The exponent margin $1/(3\cdot13.3)-1/40$ is positive, so (2) gives
$$
\frac{P\sqrt{\pi J}}{2a_0}\frac{C_U}{n}\ \longrightarrow\ d(1).
$$
By [positive lower density of predecessors and its reduction here](../SOURCES.md#checking-the-reduction-to-density-one), **Collatz is equivalent to the limsup on the left being at least one** under these inputs. For the forward implication every start hits 1, so the density is one. For the reverse implication a single exception would force $d(1)<1$.

This test does not require running any trajectory until it finishes. It also provides no effective error bar for $d(1)$. The mass of the measure in (4) is crucial. Replacing it with a probability measure of total mass one without retaining the factor $d(1)$ would assume the conclusion.

## 9. Checks

Run **node collatz/checks/profile.js**. It compares ordinary and shortcut visits within a budget of 400 ordinary steps for 8,192 starts and each of three odd targets. For the 19,476 visits within the budget, it checks the exact phase relation behind (7) using integer products. The other 5,100 cases have no visit by the cutoff. It also checks the affine image, modulus and time shift in 245,760 cases.

The script implements §8 with integer comparisons for all three rounded parameters. The vector shows counts at consecutive times, beginning in the third column.

| $U$ | $H$ | First time | Occupied times | Numbers of starts |
|---:|---:|---:|---:|:---|
| 12 | 3,849 | 86 | 1 | 0, 0, 57 |
| 14 | 15,337 | 101 | 2 | 0, 6, 260 |
| 16 | 61,147 | 115 | 2 | 919, 0, 197 |
| 18 | 243,869 | 130 | 2 | 3892, 0, 1566 |
| 20 | 972,913 | 144 | 1 | 0, 16927, 0 |

These runs have windows of only three times. They demonstrate the statistic and its finite variability. They cannot assess the limiting law or the unknown limiting constant.
