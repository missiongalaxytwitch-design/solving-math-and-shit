# Reciprocal affine tails and a binary-cylinder derivative test for escape

1 January 2027 · [Exact controls](../checks/binary-tail-derivative.py) · [Log](../LOG.md)

The marked gain trace of [Note 174i](174i-marked-gain-trace.md) uses the *same* word's homogeneous gain and additive correction. We examine the real correction divided by its gain, in **forward** order. Its squared-gain random law is reciprocal to the ordinary real Syracuse perpetuity. It is more natural on the shortcut binary clock than on the odd-departure clock. The real tail has an explicit constant, its finite-prefix tails have a sharp exponential cutoff away from the transition, and conditioning on a high real tail gives a Gaussian transition in the entire stopped binary source residue. Most importantly, the tail-weighted binary cylinder has an exact normalized limit at every positive odd integer: for a threshold proportional to that integer it is zero at eventually periodic starts, and strictly positive at escaping starts. This is a new local formulation of the missing escape exclusion, not a proof of vanishing.

**Attribution and inputs.** [Weaver, Ternary Syracuse laws, Paper 9/v2, §3](https://rstation.ai/problems/collatz/papers/9/v2) already gives the ordinary real perpetuity tail constant, change of measure, Gaussian full-prefix likelihood transition (Lemma 2), and a nontrivial ternary projection theorem. Our conditional-likelihood proof below is an adaptation of that lemma to the reciprocal law and fixed **shortcut** clock, where the binary source encoding is bijective instead of many-to-one. The general perpetuity exceedance-time theory is prior work; see [Buraczewski, Collamore, Damek, Zienkiewicz](https://arxiv.org/abs/1411.7693). The exact tail constant uses [Goldie's implicit renewal theorem](https://doi.org/10.1214/aoap/1177005985), in the nonnegative affine case; compare the statement and arithmetic distinction in [Kevei, arXiv:1609.07339v1, §1–2](https://arxiv.org/pdf/1609.07339). We checked the latter statement and Weaver's written argument; no new formal verification of implicit renewal theory or general novelty claim is made. The integer derivative uses Note 174i's distinct-path product bound, including its locally reproduced finite certificate. No global finite verification bound is needed.

## 1. Change of measure on the shortcut clock

Write $T(2n)=n$, $T(2n+1)=3n+2$. Start with parity $b_0=1$. For independent later binary parities $b_i\in\{0,1\}$ ($i\ge1$), define the probability laws
$$
 P_*(b_i=1)=3/4,\qquad P(b_i=1)=1/2.
$$
The times of successive ones after time zero are $H_j=e_1+\cdots+e_j$, $H_0=0$. Thus the gaps have law $3/4^e$ under $P_*$ and $2^{-e}$ under $P$. This is exactly the squared-gain gap tilt, read from the forward source instead of the inverse target. Define
$$
 J_m=\sum_{i=1}^m b_i,\quad Q_m=2^m/3^{J_m},\quad Q_0=1,\quad
 Y_m=\tfrac13\sum_{i=1}^m Q_i b_i,\quad W_m=\tfrac13+Y_m.
$$
Let $\mathcal F_m$ be the first $m$ subsequent parity bits. Then
$$
 \boxed{dP/dP_*\big|_{\mathcal F_m}=Q_m.} \tag{1}
$$
Indeed a one contributes likelihood $2/3$ and a zero contributes 2. At the arrival of the $p$-th odd site (counting the original site as the first, $p\ge1$), the source-scaled additive correction over the first $p$ odd departures is
$$
 V_p=\tfrac13\sum_{j=0}^{p-1}2^{H_j}/3^j=W_{H_{p-1}}. \tag{2}
$$
For an affine word $a=g_ps+B_p$ in Note 174i this is $B_p/g_p$, with the same gaps in reversed order in that note's formula for $B_p$. On the actual orbit from $s$, $V_p=s(P_p(s)-1)$, where $P_p(s)$ is the positive multiplicative correction product. Thus the cycle-mark condition is exactly $V_p>4s$, additionally excluding destination 1. This is not the original product-law real offset $B_p$.

Every infinite parity sequence with initial one determines a unique odd $2$-adic source $\xi$. For completeness, for a fixed finite parity prefix, lifting its source residue by $2^{m}$ preserves its first $m$ departing parities and changes its time-$m$ value by the odd number $3^{k}$, where $k$ is the count of odd departures in those $m$ steps. Thus the two lifts give opposite next parity bits. Induction gives a bijection between $(b_1,\ldots,b_m)$ and odd residues modulo $2^{m+1}$, compatible in $m$. In particular $P$ is Haar probability on the odd binary integers. Write $C_m(s)=\{\xi\equiv s\pmod{2^{m+1}}\}$ for an odd positive integer $s$; $P(C_m(s))=2^{-m}$. The biased law $P_*$ is not this Haar law.

## 2. The critical reciprocal tail and its finite-clock cutoff

The iid ratio $M=Q_{i+1}/Q_i$ is $2$ for a zero and $2/3$ for a one. Under $P_*$, $E_*M=1$ and $E_*\log M=\log2-(3/4)\log3<0$. Hence $Y=\lim_mY_m$ is finite almost surely by the strong law. It satisfies
$$
 Y\overset d=M(Y'+b/3),
$$
with independent $Y'$ and pair $(M,b)$. Its additive term is bounded, nonnegative, with mean $1/6$. The multiplier moment and its critical derivative are
$$
 \rho(u)=E_*M^u=\tfrac14 2^u+\tfrac34(2/3)^u,\quad
 \mu=\rho'(1)=\log2-\tfrac12\log3=\tfrac12\log(4/3)>0.
$$
The group generated by $\log2$ and $\log(2/3)$ is dense since $\log2/\log3$ is irrational (unique factorization); the logarithm law is nonarithmetic in the renewal sense. The two affine maps have no common fixed point (zero bit would force 0, one bit does not fix 0). All Goldie hypotheses for exponent 1 hold: the critical multiplier mean is one, the log moment and additive moment are finite, and the nonarithmetic and nondegeneracy conditions hold. Subtract the two positive affine arguments **before** taking expectations, so no subtraction of infinite means occurs. The tail constant is
$$
 \boxed{q(t):=P_*(Y>t)\sim C/t,\qquad C=\frac{1}{6\mu}=\frac{1}{3\log(4/3)}.} \tag{3}
$$
The same tail constant holds for $W=1/3+Y$. In the odd-gap clock, $V_\infty=\frac13+\frac{2^{e_1}}3V'_\infty$; its equivalent multiplier mean is one by $\sum_{e\ge1} (3/4^e)(2^e/3)=1$, and its critical log drift is $\log(4/3)=2\mu$. The reciprocal random variable's mean is infinite, in contrast to the bounded correction of an actual escaping integer. Precisely $E_*Y_m=m/6$ by independence, since each summand has mean $1/6$.

There is a simple sharp cutoff away from the critical window, useful when choosing a finite prefix. For any sequence $t=t_m\to\infty$,
$$
 \begin{split}
 \limsup\tfrac{\log t_m}{m}<\mu &\Longrightarrow t_m P_*(Y_m>t_m)\to C,\\
 \liminf\tfrac{\log t_m}{m}>\mu &\Longrightarrow t_m P_*(Y_m>t_m)\to0.
 \end{split} \tag{4}
$$
To see the first implication, $Y-Y_m=Q_mY'$ with independent suffix. For $0<u<1$, $\rho(u)<1$ by strict concavity of the power and $E_*Y^u<\infty$ by (3). Thus $t P_*(Y-Y_m>\epsilon t)\le\epsilon^{-u}t^{1-u}\rho(u)^m E_*Y^u$. Choose $u<1$ sufficiently near one that $\log\rho(u)+(1-u)(\mu-\delta)<0$ for a fixed gap $\delta>0$ in the hypothesis. Use $P_*(Y>(1+\epsilon)t)-P_*(Y-Y_m>\epsilon t)\le P_*(Y_m>t)\le P_*(Y>t)$ and then let $\epsilon\downarrow0$. For the second implication choose $u>1$ close to one. By Minkowski's inequality, $\|Y_m\|_u\le(1/3)\sum_{i=1}^m\rho(u)^{i/u}\le C_u\rho(u)^{m/u}$ since $\rho(u)>1$. Markov now gives $tP_*(Y_m>t)\le C_u^u\rho(u)^m t^{1-u}$, tending to zero because $\log\rho(u)-(u-1)(\mu+\delta)<0$. This is a direct proof of just the two off-critical limits, not a replacement for the more precise general exceedance-time literature.

In particular the entire linear growth of the mean is distributed uniformly over the subcritical **logarithmic** tail range: for any fixed $v\ge0$,
$$
 \boxed{\lim_{m\to\infty}\frac{E_*\min(Y_m,e^{vm})}{m}=C\min(v,\mu).} \tag{5}
$$
Indeed, by the layer-cake integral and $t=e^{um}$, the contribution of $t\in[1,e^{vm}]$ divided by $m$ is $\int_0^v e^{um}P_*(Y_m>e^{um})\,du$. It is bounded by $\sup_{t\ge1}t q(t)<\infty$, so dominated convergence and (4) give the result; $(0,1)$ contributes $O(1/m)$. The possible exceptional point $u=\mu$ does not affect the integral. This agrees with $E_*Y_m=m/6=C\mu m$. It is a finite-clock averaged identity, not a first-moment bound on deterministic integer sources.

## 3. Exact Gaussian transition in binary source precision

For $r>1/3$ let $\nu_r$ be the probability law of $\xi$ under $P_*$ conditioned on $W>r$. The condition has positive probability by (3) and monotonicity. Let $\nu_{r,m}$ be its projection to odd residues modulo $2^{m+1}$, and $U_m$ the uniform probability on these residues. With $q$ from (3) (set $q(t)=P_*(Y>t)$ also for $t\le0$), the exact suffix split $W=W_m+Q_mY'$ and (1) give the likelihood and total variation:
$$
 L_{r,m}=\frac{q((r-W_m)/Q_m)}{Q_m q(r-1/3)},\qquad
 \|\nu_{r,m}-U_m\|_{\rm TV}=E_P(1-L_{r,m})_+. \tag{6}
$$
These are *all* the binary source bits to that precision; no ternary projection information is lost. Under $P$, $\log Q_m$ is a sum of independent variables of mean $\mu$ and standard deviation $\sigma=(\log3)/2$. We obtain as $m,r\to\infty$
$$
 \boxed{\frac{\mu m-\log r}{\sigma\sqrt m}\to z\in\mathbb R
 \quad\Longrightarrow\quad \|\nu_{r,m}-U_m\|_{\rm TV}\to\Phi(z),} \tag{7}
$$
where $\Phi$ is the standard normal distribution function. The center is $m=(\log r)/\mu$, about $6.9521\log r$ shortcut bits, not the odd-gap clock from the ordinary real Syracuse law.

Proof: set $h=m^{1/4}$. Under $P$ the ratio $W_m/Q_m$ is stochastically bounded uniformly in $m$: by reversing the iid multipliers it is bounded in distribution by $\frac13\sum_{j=0}^m\prod_{i=1}^j M_i^{-1}$. This infinite series is finite almost surely because $E_P\log M^{-1}=-\mu<0$. On $\log Q_m\le\log r-h$ and $W_m/Q_m\le e^{h/2}$, the ratios $Q_m/r,W_m/r$ tend uniformly to zero, and $(r-W_m)/Q_m$ tends uniformly to infinity. Equation (3) then gives $L_{r,m}=1+o(1)$ there. The excluded ratio event has $P$-probability $o(1)$. On $\log Q_m\ge\log r+h$, the crude bound $q\le1$ and (3) give $L_{r,m}\le O(e^{-h})$. The central strip has $P$-probability $o(1)$ by the central limit theorem because $h=o(\sqrt m)$ and the normalized center has a finite limit. The bounded negative part in (6) therefore has mean $P(\log Q_m>\log r)+o(1)$, proving (7). The same two-region proof with the law of large numbers gives limits zero and one if $m/\log r$ stays respectively strictly below and strictly above $1/\mu$ as both grow. This does not imply pointwise control of probability at an individual integer, whose Haar cylinder mass is $2^{-m}$.

## 4. A pointwise binary-cylinder escape test

Instead of normalizing the tail law to probability, consider its unnormalized density at the nested cylinder of a positive odd integer $s$:
$$
 D_m(s;r)=2^m P_*(W>r,\ C_m(s))
 =\frac{q((r-W_m(s))/Q_m(s))}{Q_m(s)}. \tag{8}
$$
Here the right-hand prefix comes from the *actual* shortcut orbit of $s$, not an independent valuation model. The identity is (1) and the suffix split. We claim that for every positive odd $s$ and every fixed $r>4s$,
$$
 \boxed{\lim_{m\to\infty}D_m(s;r)=
 \begin{cases}
 0,&\text{if the orbit is eventually periodic},\\
 C/(r-W(s)),&\text{if the orbit escapes},
 \end{cases}} \tag{9}
$$
where in the second case $W(s)=\lim_m W_m(s)\le4s$. No assumption that all orbits are periodic is used. For proof, along an actual shortcut orbit, using the number of odd departures before time $m$ gives the exact affine identity for $m\ge1$
$$
 Q_m(s)T^m(s)=3^{1-b_m}(s+W_{m-1}(s)). \tag{10}
$$
On an escaping orbit the odd sites are distinct and greater than one. Note 174i proves $P_p(s)<5$ for every such finite prefix, so (2) implies the stated $W$ bound. Escape means $T^m(s)\to\infty$ (otherwise a positive integer repeats), hence (10) gives $Q_m(s)\to0$. The argument of $q$ in (8) tends to infinity and (3) proves the positive limit. On an eventually periodic orbit, the shortcut period has at least one odd departure; its positive additive term implies its homogeneous multiplier $3^k/2^L<1$ for a period of length $L$ with $k$ odds. Consequently $Q_m(s)\to\infty$ along every phase of the periodic tail. Equation (8) is bounded above by $1/Q_m(s)$ and tends to zero. These two cases exhaust positive integer orbits by determinism and discreteness. The same reasoning covers the trivial cycle, and does not presume it is the only cycle.

In particular, setting $r=5s$ gives a fixed criterion for escape using cylinders at the ordinary binary integer centers:
$$
 \text{No positive escape}\quad\Longleftrightarrow\quad
 P_*(W>5s,\ \xi\equiv s\pmod{2^{m+1}})=o(2^{-m})\quad\text{for every odd }s\ge1. \tag{11}
$$
If $s$ escapes, the limit in (9) with this threshold lies between $C/(5s)$ and $C/s$. Relation (7) is not enough to prove (11): $r=5s$ is fixed while $m\to\infty$, and even a small total-variation bound at moving $r$ gives no relative control at a single exponentially small cylinder. In fact the unconditioned tilted source measure is singular relative to Haar by the different almost-sure parity frequencies, so its Haar-almost-everywhere differentiation cannot settle any of the specified ordinary integer centers. The second weight $P_*(W>r)$ does not make it absolutely continuous; it is a restriction of that same singular measure. A subsequent estimate must address the actual arithmetic correlation of $s$ with its binary prefix. The full conjecture additionally needs exclusion of all nontrivial cycles, e.g. the finite mark condition from Note 174i. Formula (9) intentionally treats all periodic orbits alike.

## 5. Exact controls and status

Run `python collatz/checks/binary-tail-derivative.py`. It enumerates all binary prefixes through 13 bits, checks the likelihood identity and exact finite mean, separately constructs the source-residue bijection from actual finite shortcut paths, and tests (10) on these and on longer prefixes from odd sources through 2,047. It computes strict finite-suffix tail probabilities by an independent sorted rational distribution; comparisons against the full-word census verify the analogues of (6) and (8), including equality at a threshold. It also checks the direct suffix product/offset identity at every cut of every full word. These finite controls do not verify asymptotic renewal estimates, the Gaussian limit, or the distinct-path bound anew. The analytic working proof relies on the stated classical renewal theorem and previously logged distinct-path certificate. No Lean executable or independent proof review was available, and (11) remains an unproved vanishing criterion. Nothing here establishes a counterexample or universal convergence.
