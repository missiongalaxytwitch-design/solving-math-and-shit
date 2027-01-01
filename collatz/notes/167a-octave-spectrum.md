# An octave spectrum that cannot stay compact

1 January 2027 · Working deductions · [Integer partition and numerical check](../checks/scale-spectrum.py) · [Log](../LOG.md)

The digit-matrix approaches in Notes 162–167 require a way to represent the unknown reach-1 label. Here we instead look directly at its distribution as a measurable function of a real logarithmic coordinate. We obtain a quantitative obstruction to regularity in the event of a counterexample. It is independent of the matrix hypotheses.

The only substantive inputs are the working two-path estimate in [Note 167 §1, (2)](167-scale-ladder.md), which in turn uses Notes 157 and 158, and positive lower predecessor density for fixed targets prime to three. The latter is stated in [Mazur's machine-checked result](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). Alternatively our Note 106 §7 gives the required lower mass directly in each octave. We checked the scope of Mazur's theorem, not its Lean build. All deductions below are separate from the rank argument in Note 167.

Let $f:\mathbb N_{>0}\to\{0,1\}$ satisfy $f(Tn)=f(n)$ for the shortcut $T(2n)=n,\ T(2n+1)=3n+2$. For integer $m$ put $N=2^m$ and define
$$
 F_m(x)=f(\lfloor N2^x\rfloor),\qquad
 \alpha_m=\int_0^1F_m(x)\,dx,
 \qquad x\in\mathbb R/\mathbb Z .
$$
The formula is used on $0\le x<1$ and periodically extended. Set $\theta=\log_2 3$. We prove:

1. The discrepancy of $F_m$ on **every** circular arc $I$ is $o(1)$:
   $$
   \sup_I\left|\int_I F_m(x)\,dx-\alpha_m|I|\right|
   \ll \frac q{\sqrt m}+\frac1q
   \tag{1}
   $$
   for every continued-fraction denominator $q$ of $\theta$ with $q\le m/10$.
2. For $a_k(m)=\int_0^1 F_m(x)e^{-2\pi ikx}\,dx$ and $K=\lfloor(\log_3 m)/8\rfloor$,
   $$
   \sum_{0<|k|\le K}|a_k(m)|^2\ll m^{-1/4}.
   \tag{2}
   $$
3. If $f$ is nonconstant, then no unbounded subsequence of these profiles is compact in the strong $L^1$ topology. More quantitatively, for some $c_f>0$ and all sufficiently large $m$,
   $$
   \sum_{|k|>K}|a_k(m)|^2\ge c_f .
   \tag{3}
   $$
   For any $s>0$ the weighted sum $\sum_{k\ne0}|k|^{2s}|a_k(m)|^2$ is at least $c_{f,s}(\log m)^{2s}$, allowing infinite values.

For the reach-1 label, the existence of even one strongly convergent subsequence of these profiles is therefore equivalent to universal convergence. Likewise proving that an appropriate positive-order Fourier norm is bounded along an unbounded sequence would settle the problem. These are regularity conditions on the unknown label, not bounds established here.

## 1. Rotation without assuming a low-rank table

We show, for integer $0\le g\le m/10$,
$$
 \|F_m(\cdot+g\theta)-F_m\|_1\ll(1+g)/\sqrt m .
 \tag{4}
$$
For $g=0$ the left side is zero. For $g>0$ consider $y=N2^x$, so the logarithmic measure has density $1/(y\log 2)$ on $[N,2N)$. Its density relative to uniform length is bounded by an absolute constant.

Write $j=\lfloor\log_2(3^g y/N)\rfloor$. It assumes at most two consecutive values, with $j\le g\theta+1$. On the interval where $j$ is fixed the two compared integer sites are
$$
 n=\lfloor y\rfloor,\qquad z=\left\lfloor\frac{3^g y}{2^j}\right\rfloor.
$$
Write $n=2^j u+r$ and $y=n+\eta$, with $0\le r<2^j$ and $0\le\eta<1$. By the parity-word expansion, invariance gives
$$
 f(n)=f\big(3^{h}u+T^j r\big),\quad h=J_j(r),
 \qquad
 z=3^g u+\left\lfloor\frac{3^g(r+\eta)}{2^j}\right\rfloor .
$$
In this residue calculation use $T(0)=0$.

Fix $j,r,\eta$. The two slopes in $u$ are odd, and after ordering them their ratio is $3^d$ with $d=|g-h|\le g+j$. Their intercept in the relation $Y=3^dX+B$ has $\log(2+|B|)=O(g+1)$, since $r<2^j$ and $T^j r\le 3^j 2^j+3^j$. Moreover the possible $u$ are consecutive in an interval, possibly empty. Apply (2) of Note 167 with $\lfloor m/3\rfloor$ fair bits. For a complete block of that many bits the probability of disagreement is at most $C(1+g)/\sqrt m$. For any consecutive list of $D$ values of $u$, the number of mismatches is therefore at most
$$
 C D(1+g)/\sqrt m+2^{\lfloor m/3\rfloor}.
$$
This unnormalized error bound remains valid for short intervals.

Integrate over $\eta$ and sum over the at most two choices of $j$ and the $2^j$ residues. The sum of the $D$ integrals is $N$. The error in uniform length divided by $N$ is at most $O(2^{g\theta+2+\lfloor m/3\rfloor-m})$, exponentially small in $m$ in the stated range. Conversion to logarithmic measure proves (4). In particular a shift by $\theta$ is almost invisible at large heights without any rank hypothesis.

## 2. Coarse equidistribution on arcs

For any reduced continued-fraction approximant $p/q$ of $\theta$, $|q\theta-p|<1/q$. The orbit points under $g\theta\pmod1$, $0\le g<q$, are within circular distance $1/q$ of a uniform grid of spacing $1/q$. Thus the fraction lying in an arc $I$ differs from $|I|$ by at most $3/q$, uniformly in the initial point (apply the upper count to the arc and to its complement).

Let $R$ be rotation by $\theta$. Averaging over $g$ and using rotation invariance of Lebesgue measure,
$$
 \begin{aligned}
 \left|\int_I F_m-\alpha_m|I|\right|
 &\le\frac1q\sum_{g<q}
       \|F_m-F_m\circ R^g\|_1+\frac3q\\
 &\ll q/\sqrt m+1/q.
 \end{aligned}
$$
This proves (1). The largest continued-fraction denominator not exceeding $m^{1/4}$ tends to infinity, because $\theta$ is irrational. Selecting it proves the uniform $o(1)$ assertion with no bound on the gaps of the denominators. We do not claim convergence of $\alpha_m$ itself.

In particular for a fixed continuous test function $\phi$ on the circle,
$$
 \int_0^1(F_m-\alpha_m)\phi\to0.
$$
One can first approximate $\phi$ uniformly by a step function on finitely many arcs and then use (1).

## 3. Where the variance is forced to go

Use Parseval's identity for the difference $F_m\circ R-F_m$. It is a difference of binary functions, so its squared $L^2$ norm equals its $L^1$ norm. By (4) at $g=1$,
$$
 \sum_{k\ne0}|e^{2\pi ik\theta}-1|^2|a_k(m)|^2
 \ll m^{-1/2}.                                                   \tag{5}
$$
This estimate says that large spectral energy can only occur near frequencies resonant with $\theta$.

An elementary lower bound on the multiplier suffices here. For $k\ge1$ take $l$ the nearest integer to $k\theta$. The distinct positive integers $3^k,2^l$ differ by at least 1. Put $d=k\theta-l$. Since $|d|\le1/2$, the mean value theorem gives
$$
 1\le|3^k-2^l|=3^k|1-2^{-d}|\le(\sqrt2\log 2)3^k|d|.
$$
Thus $\|k\theta\|\gg3^{-k}$, also for negative $k$ by symmetry. The elementary bound $|\sin(\pi d)|\ge2|d|$ on this range gives
$$
 |e^{2\pi ik\theta}-1|^2\gg3^{-2|k|}.
$$
Equation (5) implies
$$
 \sum_{0<|k|\le K}|a_k(m)|^2\ll 3^{2K}m^{-1/2}\le m^{-1/4}
$$
with the stated $K$. Better Diophantine bounds could enlarge $K$. The elementary logarithmic frequency cutoff is sufficient for the compactness conclusion.

## 4. Why any nonconstant label has variance bounded below

For each color choose a positive representative and follow the orbit through an odd shortcut to get a positive representative coprime to three. Every ordinary predecessor of it has that color, because the ordinary intermediate halving after an odd step does not change the label. By Mazur's theorem each color class has lower natural density at least $c>0$ for some $c$ depending on $f$.

This lower bound in initial intervals implies a lower bound on color mass in every large dyadic octave by an elementary use of doubling. Fix $B$ with $2^{-B}<c/2$. At least $cN/2$ starts of the specified color are in $[N/2^B,N)$ for sufficiently large dyadic $N$. Double each the unique number of times needed to put it in $[N,2N)$; there are at most $B$ preimages of any resulting integer, and exact doubling preserves the color. So at least $cN/(2B)$ starts in the octave have that color. Taking the smaller of the two constants and converting to logarithmic measure shows
$$
 \eta\le \alpha_m\le 1-\eta
$$
for some $\eta>0$ and all large $m$.

Parseval for the centered binary function now gives
$$
 \sum_{k\ne0}|a_k(m)|^2
 =\int_0^1 |F_m-\alpha_m|^2
 =\alpha_m(1-\alpha_m)\ge\eta(1-\eta).
$$
Subtract (2) to obtain (3) and the weighted lower bound. If an unbounded subsequence converged in $L^1$, its limit would still be binary almost everywhere (pass to an almost-everywhere convergent subsequence), but all its nonconstant Fourier coefficients would vanish by (2). Its mean would lie in $[\eta,1-\eta]$. This is impossible. In particular a uniform bound on the number of runs on an unbounded subsequence would settle the conjecture for the reach-1 label, since configurations with bounded numbers of interval endpoints have a strongly convergent subsequence.

**The remaining obstruction is real.** For a rational approximant $p/q$ take the model function $G_q(x)=1_{\{qx\}\in[0,\alpha)}$ with fixed $0<\alpha<1$. Its low frequencies below $q$ vanish, its variance is fixed, and
$$
 \|G_q(\cdot+\theta)-G_q\|_1\le 2\|q\theta\|\le2/q .
$$
It also has arc discrepancy $O(1/q)$. As $q$ tends to infinity these model functions evade any strong compactness. They illustrate why the one-scale spectral and discrepancy estimates alone are compatible with both colors. They are not proposed as actual Collatz-invariant labels on the integers. One must use additional constraints linking the profiles at different heights or otherwise control the high frequencies. The argument does not rule out a counterexample.

## 5. Reproduction on a two-outcome control

Run **python3 collatz/checks/scale-spectrum.py**. We use the exact indicator of ever visiting 5 on the displayed finite range as a control. Classifying by this mark is unaffected by a path merger before either arm first reaches 5. It can change at 5 itself, so it is not an invariant label globally; it tests the rotation and spectrum calculations, not the premise of the theorem.

The code computes the partition for $F_m$ and $F_m\circ R^g$ exactly in a rational integer coordinate $w=3^g N2^x$. On each of the two branches both floors change only at multiples of $3^g$ or a power of two. It then evaluates the logarithmic lengths and Fourier antiderivatives numerically in double precision. For the convergent $19/12$ it checks the arc discrepancy inequality with the actual twelve rotation errors, as well as the telescoping rotation bound and Parseval's inequality restricted to the first eight nonzero positive and negative frequencies.

| $m$ | Mean | Maximum arc discrepancy | One-rotation error | Energy at $1\le \lvert k\rvert\le8$ |
|--:|--:|--:|--:|--:|
|8|0.93514047|0.01489213|0.06889274|0.00645335|
|10|0.93746230|0.00914963|0.05381243|0.00107349|
|12|0.94007608|0.00457691|0.05063541|0.00017121|
|14|0.93819472|0.00343939|0.04948128|0.00003237|
|16|0.93627431|0.00278168|0.04914404|0.00000719|

The finite control illustrates the loss of low-frequency energy and persistence of a nontrivial mean. It gives no evidence of a failure to reach 1. Numerical integrals are not formal verification of the asymptotic deductions.
