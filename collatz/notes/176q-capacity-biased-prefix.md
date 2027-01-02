# 176q — Capacity-biased source digits and the final gap excursion

**2027-01-02.** For two fixed power-of-three affine starts, describe the rare event of actual permanent counted disagreement on a growing source digit window. Conditional on that event, the binary prefix has the capacity Doob-transform law, ternary digits are uniform, and the two eventual component labels have their independent natural laws. The window may have any binary and ternary lengths separately sublinear in the logarithm of the source cutoff. A related fair-bit identity gives an exact final-excursion decomposition of the transform, a tail bound on its last zero launch, and an effective finite gap-barrier approximation. Conditioning on *different component labels* is meaningful only if the limiting component law is nonconstant; this note neither proves that fact nor rules it out.

**Dependencies.** Read main through 176p, LOG, Notes 176j, 176l, 176p, 168 and 174e. Rechecked Plasma [pair law at 71b5307](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/pair_law.tex), specifically `pair_low_digits`, `pair_absolute_gap`, `pair_law_fixed_shift`; [several tracks](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p02_two_starts/several_tracks.tex), last-split proof; [landing law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex); [Valbuena's basin-density manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex). The external uniform integer pair law, using the Subspace Theorem, is a substantial **input**, not proved afresh. We need exactly its stated sequential uniformity for varying integer intercept, gap and prescribed ternary class. The physical fair-bit square-root upper bound and capacity are established inputs; prior synchronization results of Leen and Weaver are credited in 176j–l. No novelty claim for the pair law, capacity or the usual killed-random-walk Doob transform. No Lean executable in this environment.

## 1. The fair chain and an integrable harmonic function

Write the shortcut map as $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$. Fix distinct forms $3^a n+c,3^b n+e$, with $a,b$ nonnegative integral and $c,e$ integral. Use fair low bits of the unread variable; after each bit apply one shortcut step to both. The signed count gap is $D$, normalized offset $R=|I|/(1+3^D)$ for the relation between the second site and $3^D$ times the first. Let $S_t$ denote the current pair state, $s$ its initial state, $d=b-a$, and $\sigma$ the first equality of the two affine forms (counted merger). Set the absorbed gap and offset to zero. All fair probabilities and expectations below have initial state $s$ unless indicated.

At a fresh bit the two parity values either agree or are opposite, and in the latter case the signed gap moves by one in a fair direction. Let $J_t$ count the unit departures from zero by time $t$, $J=J_\infty$. By 176j,
$$ E|D_t|=|d|+E J_t,\qquad E_s J\ll 1+\sqrt{\log(2+R)},\qquad E_s J\ll 1+\sqrt R. $$
The fixed initial state's total launches have an exponential tail, fair absorption is almost sure, and $G=\sqrt R$ contracts in mean with some $\kappa<1$ (add a constant only at live dates). Define
$$ h(s)=|d|+E_s J=\lim_t E_s|D_t|.$$
It is zero at merger, positive at all distinct states: at nonzero gap this is immediate; at an unmerged tie a nonzero integer difference forces an opposite-parity step within a finite number of bits. The Markov property and the finite one-step Tanaka identity give
$$ E_s h(S_t)=h(s). \tag{1}$$
This is harmonicity, not a uniform-integrability claim as $t\to\infty$. In fact $h(S_t)$ vanishes eventually on every almost-sure fair absorbed path.

For a length-$p$ binary word $r$, write $s_r$ for its state. Define a consistent probability law $Q_s$ on infinite words by
$$ Q_s([r])=2^{-p}h(s_r)/h(s). \tag{2}$$
Consistency follows from (1). The transform never absorbs. Two useful bounds for a **fixed initial state** follow from the physical fair survival upper bound $P(\sigma>t)\ll_s (1+t)^{-1/2}$ (Plasma pair law, or Notes 157–158). The conditional second moment of the signed unit-or-zero increment is at most the live indicator, so
$$ E D_p^2\le d^2+\sum_{t<p}P(\sigma>t)\ll_s\sqrt{1+p}. \tag{3}$$
And the offset contraction, with $G=0$ after merger, gives
$$ E G_p\le \kappa^p G_0+C\sum_{t<p}\kappa^{p-1-t}P(\sigma>t)\ll_s(1+p)^{-1/2}. \tag{4}$$
For the last step split at $p/2$: the old portion has a geometric tail, the recent portion a uniform square-root bound. In particular,
$$ h(s)-E|D_p|= E E_{S_p}J\ll_s (1+p)^{-1/2},\qquad E h(S_p)^2\ll_s\sqrt{1+p}. \tag{5}$$
For the second bound use the logarithmic-offset estimate on the live states and $\log(2+R)\ll1+G$; (3)–(4) suffice. The first improves the fixed-state asymptotic residual estimate of 176l by using the survived-weighted offset contraction, rather than applying Jensen with an unconditional constant. It does not improve the deliberately large effective constants of that note.

## 2. Exact final-excursion decomposition

The ordinary fair path has an initial nonzero-gap segment if $d\ne0$ and then finitely many zero launches. At each launch the first move is to signed level $1$ or $-1$. Between unit moves, the filler bits give a.s. finite holding intervals as in 176j. Define a measure by the following mixture:
* Give the initial segment mass $|d|/h(s)$ (zero if $d=0$). From its start continue using the harmonic function $|D|$ for the chain killed on hitting zero.
* For **every** finite fair prefix ending just after a zero launch, with fair probability $2^{-t}$ for a date-$t$ prefix, assign mass $2^{-t}/h(s)$. Keep that prefix and continue from its launch using the same killed-chain $|D|$ transform.

Count prefixes with multiplicities at their actual distinct dates, not just distinct terminal affine states. The total weight of all launch prefixes is $E J/h(s)$, so the mixture has mass one. The killed-chain transform is well-defined since $|D|$ is harmonic up to hitting zero, with value zero there. It stays away from zero forever. A specified length-$p$ word under the mixture can come from its last launch at or before $p$ (or the initial segment), if its current gap is nonzero; its contribution is $2^{-p}|D_p|/h(s)$. Or its selected launch is strictly later than $p$; the contribution is $2^{-p}E_{s_r}J/h(s)$. These terms exhaust the possibilities and sum to (2). Therefore the mixture is exactly $Q_s$.

Let $L$ be the date just after the final launch, setting $L=0$ if the initial segment is selected; let $K$ be the number of launches up to and including that launch (zero in the initial-segment case). We obtain exact distributions
$$ Q_s(L>p)=\frac{h(s)-E|D_p|}{h(s)}\ll_s(1+p)^{-1/2},\qquad
Q_s(K=k)=\frac{P(J\ge k)}{h(s)}\quad(k\ge1). \tag{6}$$
The latter has an exponential tail for fixed $s$. The final sign has law
$$ Q_s(\text{final sign}=\pm1)=\frac{h(s)\pm d}{2h(s)}. \tag{7}$$
Each fair launch chooses its sign equally, and the initial segment contributes the weight of its initial sign. In particular the signed coefficient in 176j has an exact infinite-word interpretation, independent of a chronological limit.

After the selected launch, the unit-move absolute gap on levels $j\ge1$ moves up with probability $(j+1)/(2j)$ and down with probability $(j-1)/(2j)$. These probabilities do not depend on the intercept; the same-parity holds do not change the weight $|D|$ and retain their conditional fair holding law until the next actual move. This is the usual simple symmetric walk killed at zero, transformed by the positive harmonic distance to zero. From starting absolute gap $a>0$, its expected number of visits to level $k>0$ in the unit-move clock is
$$ \frac{k}{a}\,2\min(a,k). \tag{8}$$
Indeed for the fair walk stopped also at $H>\max(a,k)$ the killed Green kernel is $2\min(a,k)(H-\max(a,k))/H$ (176l). Multiply by $k/a$ for the transform and let $H\to\infty$ by monotone convergence of the stopped visit counts. Every finite path has a finite maximum, so the exhaustion is valid without assuming transience. Equation (8) is finite for every level, hence the transformed absolute gap tends to infinity almost surely in the unit-move clock. Holds at every finite visited level are finite a.s., so the same is true in the physical clock. No chronological speed or pathwise limit of the physical clock divided by the move clock is needed.

For the adjacent pair there is also a finite approximation to the transformed path up to the first hit of gap barrier $H$. Let $p_H$ be the fair probability of this hit before absorption, $h_H=H p_H$; write $s_H$ for the stopped exit state on the hit event. The transform hits the barrier almost surely by the preceding paragraph. Its density on fair stopped exit prefixes is $h(s_H)/h(s)$ by (2). This is pointwise at least $H/h(s)$, so the normalized fair law conditioned on exit appears as a positive mixture of weight $h_H/h(s)$, with the remaining measure supplied by $h(s_H)-H\ge0$. Thus
$$ \|Q_s\text{ stopped at }H-P_s(\cdot\mid\text{hit }H)\|_{TV}
\le 1-h_H/h(s). \tag{9}$$
For the adjacent initial state this is at most $F(g_H)/H$ by 176l (with its explicit definitions). Exact finite exit probabilities or a refined enclosure can be used without sampling any actual exceptional component. This concerns the stopped fair-word law; no inference about actual finite integers from barrier simulation alone.

A further invariant of (2) is its binary-prefix relative entropy. Let $U_p$ be uniform on all $2^p$ words. Since the transformed word is supported on live prefixes,
$$ D_{KL}(Q_{s,p}\|U_p)\ge-\ln P(\sigma>p)\ge\tfrac12\ln(1+p)-O_s(1).$$
On the other hand by Jensen and (5),
$$ D_{KL}(Q_{s,p}\|U_p)=E_Q\ln(h(S_p)/h(s))
\le\ln(E_P h(S_p)^2/h(s)^2)\le\tfrac12\ln(1+p)+O_s(1). \tag{10}$$
This entropy statement is for the exact transformed fair law, not an entropy-rate claim for the finite-integer approximation below.

## 3. Sublogarithmic source digits on integer permanent disagreement

Let $X\to\infty$, $B=\log_2 X$, $n$ uniform among positive integers up to $X$. Discard the finitely many starts with a nonpositive form value. The initial adjusted counts are $a,b$. Let $A_X$ be the event that the two actual paths **never** attain counted merger (same shortcut time and same adjusted counts). This event need not mean distinct forward-meeting components. Write $C_1,C_2$ for the true eventual forward-meeting labels, and $\nu$ for their common limiting law, using the countable component labeling of the external pair manuscript ($F=\varnothing$). It is independent of the chosen forms for the pair-law limit. Write $r=n\bmod2^p$, $z=n\bmod3^q$ for any nonnegative integers $p,q$ with $p=o(B)$ and $q=o(B)$ (each may vary with $X$). Assuming the stated uniform integer pair law of Plasma, we prove
$$ \boxed{\big\|\mathcal L(r,z,C_1,C_2\mid A_X)
-Q_{s,p}\otimes U_{3^q}\otimes\nu\otimes\nu\big\|_{TV}\longrightarrow0.} \tag{11}$$
The joint source mantissa $n/X$ can additionally be included with a uniform law **in the weak sense tested on fixed subintervals**; there is no literal TV convergence of a discrete mantissa to a continuous one.

Here is the proof, including the large-gap exception for a growing binary prefix. The initial pair law on the smaller-exponent source progression already gives
$$ P(A_X)\sim c_*h(s)/\sqrt B,\quad c_*=2\sqrt{\gamma/\pi},\quad \gamma=1-\tfrac12\log_2 3. \tag{12}$$
We also recover this by summing below. After the $p$ low bits $r$, the new forms in $u=(n-r)/2^p$ are $3^{a_r}u+c_r,3^{b_r}u+e_r$. All their coefficients, intercepts and relative intercepts have logarithmic size $O_s(p+1)$, by the exact bit recurrence. Order by exponent; the smaller-exponent site $x=3^j u+c'$ runs in the single CRT class
$$ x\equiv c'+3^j2^{-p}(z-r)\pmod{3^{j+q}}, \tag{13}$$
where the inverse of two is taken modulo $3^q$ before multiplying. Its upper endpoint has binary log $B'=B+O_s(p+1)$, uniformly in the prefix and ternary mark; its other site is $3^{|D_p|}x+I'$ with integral $I'$. The integer pair manuscript's `pair_law_fixed_shift` permits a prescribed single class modulo $3^\ell$ with $\ell=o(B')$, gaps $O(\sqrt{B'})$, and $\ln(2+|I'|)=o(B')$. Our $\ell=j+q$ satisfies the condition. Replacing the exact lower/range endpoints of the image progression by those of that theorem costs at most $\exp(O_s(p+q+1))$ integer points summed over *all* source classes, hence $o(X/\sqrt B)$. This follows by bounding intercepts, number of classes and finitely many initial positivity exclusions by those exponential quantities; each CRT cell originally has $X/(2^p3^q)+O(1)$ points.

Let $u_B=(p+1)/B$, $\delta_B=u_B^{1/8}$; remove prefixes with $|D_p|>\delta_B\sqrt B$. From (3),
$$ P_{\rm fair}(\text{bad prefix})\ll_s B^{-1/2}u_B^{1/4}. \tag{14}$$
So even a trivial bound of one on the actual disagreement probability gives $o(B^{-1/2})$ total integer mass on these prefixes, using the CRT rounding bound. From (5) and Cauchy–Schwarz,
$$ E_{\rm fair}[h(S_p);\text{bad prefix}]\ll_s u_B^{3/8}. \tag{15}$$
Thus the removed set has $o(1)$ transformed mass also. This second-moment argument avoids assuming that an ordinary unconditioned binomial exponential tail is negligible relative to the rare disagreement event for every $p=o(B)$.

On every remaining distinct-state prefix, the gap is $o(\sqrt B)$ and the logarithmic-offset bound gives $h(s_r)\le|D_p|+O_s(\sqrt{1+p})=o(\sqrt B)$ uniformly. All the hypotheses of the cited integer pair theorem now hold, with $B'\sim B$. Its survival equivalent is
$$ \operatorname{erf}(h(s_r)\sqrt{\gamma/B'})
=(1+o(1))c_* h(s_r)/\sqrt B.$$
Its joint conditional component limit is $\nu\otimes\nu$ in TV. The errors are uniform over the retained cells: otherwise a sequence of offending cells would contradict the external theorem with its varying gap, intercept and residue-class hypotheses. Identical-state cells have zero disagreement and zero $h$. Swapping order changes neither the scalar probability nor the symmetric product law. Since components are invariant under shortcut steps, the marks at the image are exactly the starting marks.

Multiply these uniform relative errors by $2^{-p}3^{-q} h(s_r)$ and sum, using (1), not a count of cells times an absolute error. With (14)–(15), the resulting unnormalized finite measure on $(r,z,C_1,C_2)$ is within $o(B^{-1/2})$ in total variation norm of
$$ \frac{c_*}{\sqrt B}\,2^{-p}3^{-q}h(s_r)\,\nu\otimes\nu.$$
This proves (12) and, after normalization, (11). The same proof for any fixed $tX$, $0<t\le1$, using the *same* $p,q$ (still sublogarithmic in $tX$), has the same limiting measure after scaling counts by $X$, multiplied by $t$. Subtract to include fixed subintervals of the normalized source height. For a finite partition, the joint approximation on its cell indices is in TV. This reasoning does not assume any relation between the binary and ternary digits in the original integer distribution on disagreement.

## 4. Consequences for different actual components

If the natural label law is nonconstant, set $\eta=1-\sum_c\nu(c)^2>0$. Let $E_X=\{C_1\ne C_2\}$; this is a subset of $A_X$. The conditional product law in (11) gives the probability $P(E_X)\sim c_* h(s)\eta/\sqrt B$, and the same joint source digit approximation with the independent pair law restricted to unequal components and normalized by $\eta$. In particular, **under this failure hypothesis**, for each $p\to\infty$ with $p=o(B)$, the adjusted count gap at date $p$ tends to infinity in magnitude in probability on $E_X$; its sign converges to (7). More precisely for any pair of dates $m\le p=o(B)$ with $m\to\infty$, the probability of a zero launch after $m$ and through $p$, conditioned on $E_X$, is $O_s(m^{-1/2})+o(1)$ by (6) and (11). The $o(1)$ need not be uniform relative to the tail bound. There is no claim for a date of order $B$ or for the whole deterministic future of an unequal-label integer pair.

For the indicator of reaching 1, the analogous statement uses $\eta=2\rho(1-\rho)$ if $\rho$ is its limiting density; the two directions each have independent-product mass $\rho(1-\rho)$. These are conditional necessary laws, not lower bounds on disagreement without a nonconstant-label premise. The transformed binary event has fair probability tending to zero (support is live prefixes), while its prefix entropy differs from full uniform by only half a logarithm, (10). This explains why a single-digit or ordinary unconditioned parity statistic cannot bound the genuine component discontinuity merely from its rarity. The upper bound on timing of launches and their sign law isolate a precisely defined rare-event ensemble for subsequent arithmetic work, but the independent component masses in the external pair law are unknown. No argument here makes $\eta$ zero or identifies a positive integer in a nontrivial component.

## 5. Reproduction and limitations

Run `python capacity-prefix-check.py` in `collatz/checks`. Independently replay actual affine values on two integer representatives for each word; check the finite terminal $|D_N|$-weighted Tanaka/capacity identity at every prefix, selection of the final surviving excursion and its launch index, sign balance, residual future-launch weights, and stopped barrier TV mixture bound. Compare exact rational killed Doob-Green recurrences and CRT source/image classes on a separate family. All checks are finite algebraic controls, not a proof of the external arithmetic pair law, the infinite asymptotic or the conjecture. No independent review or formal-kernel replay of these deductions has been obtained.
