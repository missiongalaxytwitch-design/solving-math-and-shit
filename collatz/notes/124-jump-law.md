# The distribution of one-step changes in the ceiling

1 January 2027 · A limiting law, its mean and a separate moment term · [Checks](../checks/jump-law.js) · [Log](../LOG.md)

[Note 123](123-jumps.md) selected large jumps of a finite success count. Here we use **every** jump. In the limit there are twice as many downward changes as upward ones. That ratio is independent of the success density $p$. The frequency of all changes together is exactly $p$ times a computable constant.

The constant lies between **0.28631539653000 and 0.28631539653001**. Showing that the frequency reaches the full constant would prove Collatz. We do not have that lower bound.

## 1. Statement

For $T(2v)=v$, $T(2v+1)=3v+2$, let $M(x)$ be the peak through the first 1, or infinity on failure. Set $K=\ln(4/3)/2$ and use
$$
 B(N)=\frac1{2K}\sum_{\substack{N/2<x\le N\\M(x)\le N}}\frac1x,
 \qquad j_N=2K(B(N)-B(N-1)),\qquad Z_N=N j_N .
$$
Sample $N$ uniformly from the integers $L\le N<2L$ for $L=2^m\to\infty$. Write $\mathbb E_L$ for the sample mean.

Use two independent random objects.

* Let $S_0=0$ and add either $\ln(3/2)$ or $-\ln 2$ independently with equal probabilities. Put $\rho=\Pr(S_i<0\text{ for all }i\ge1)$. Take $I$ equal to 1 with probability $p\rho$ and 0 otherwise.
* Choose independent uniform ternary digits from the low end. This specifies compatible uniform residues $U$ modulo every $3^j$. In §2 we define a finite random variable $A=A(U)$ by counting inverse paths with reciprocal weights. It is independent of $I$.

Then, with $Z=I(A-2)$,
$$
 \boxed{\displaystyle
 Z_N\ \longrightarrow\ Z\ \text{in distribution},\qquad
 \mathbb E_L|Z_N|\ \longrightarrow\ \mathbb E|Z|=\frac{4p\rho}{3}.} \tag{1}
$$
The limiting probabilities of a negative, zero and positive change are respectively $2p\rho/3$, $1-p\rho$, $p\rho/3$. In particular the score has infinite total variation, although it converges to $p$. Indeed every sufficiently late octave contributes a fixed positive lower bound by (1), since $N<2L$ and $p>0$ by [Note 108](108-slopes.md) at head 1.

Higher moments can retain an extra term. Let $d_N$ be the mass of heads with peak exactly $N$ at tilt $1/9$, as in Note 123. For every $1<q<128/127$,
$$
 \boxed{\displaystyle
 \mathbb E_L |Z_N|^q=
    \mathbb E|Z|^q+(2K)^q\mathbb E_L(Nd_N)^q
             +o\big(1+\mathbb E_L(Nd_N)^q\big).}                    \tag{2}
$$
The additional term may involve very rare ceilings. Its decay is open. For some $q>1$ the empirical moments stay bounded if and only if all successful starts have polynomially bounded peaks.

## 2. What the backward paths count

A reverse word uses doubling or $(v\mapsto (2v-1)/3)$, the latter only on residue 2 modulo 3. Let $k_i$ count moves of the second type through date $i$, and $W_i=2^i/3^{k_i}$. For a word of length $h$ legality is a single class modulo $3^{k_h}$. Indeed the final value from $N$ has the form $(2^h N-c)/3^{k_h}$, and its integrality implies integrality at every earlier stage by reducing modulo the corresponding smaller powers of three.

Let $A_H$ contain the root contribution 1 and, for $1\le h\le H$, one term for each eligible word
$$
 \frac{1}{W_h}\quad\text{for every word legal at }U
 \quad\text{with } W_i<1\ (1\le i\le h),\quad W_h>1/2 .
$$
Set $A=\lim_H A_H$. Each term has expectation $2^{-h}$ before the deterministic ratio tests. Thus the expected contribution at date $h>0$ is the probability that the fair walk remains strictly positive through $h$ and $S_h<\ln2$. Include date zero with probability one. Each of these events followed by a downward step gives exactly the first negative value at $h+1$. A nonempty walk cannot tie zero by unique factorization. Consequently
$$
 \mathbb E A_H=2\Pr\big(\min_{1\le i\le H+1}S_i<0\big),
                  \qquad \mathbb E A=2
$$
by negative drift. In particular $A$ is finite almost surely. Off residue 2 modulo 3 the only possible first reverse step violates the ratio test, so $A=1$. On residue 2 we have $A\ge1+3/2$. This proves $\mathbb E|A-2|=4/3$ from its zero centered mean.

Write $\theta=\log_2 3$ and $\kappa=1-H_2(1/\theta)>0.05$. At date $h$ the expected contribution is $O(2^{-\kappa h})$ by the fair binomial estimate. The pointwise bound $2^{h+1}$ follows by counting words. Thus the $L^q$ norm of this contribution is $O(2^{-(\kappa+1-q)h/q})$ for $1\le q<1+\kappa$. By the triangle inequality the truncations converge in every such norm.

## 3. When a ceiling is itself a successful peak

Write $a_N=\mathbf1_{\{M(N)=N\}}$. For each fixed $j\ge0$ and residue $v$,
$$
 \lim_{L\to\infty}\mathbb E_L[a_N\mathbf1_{\{N\equiv v\bmod3^j\}}]
                             =3^{-j}p\rho.                           \tag{3}
$$
First require success and require $T^i N<N$ for $1\le i\le H$ with $H$ fixed. For large $L$ no such start can yet have hit 1. Each parity word gives the corresponding multiplier tests $S_i<0$, since the affine corrections are bounded for fixed $H$ and no multiplier equals one. Each word specifies a class modulo $2^H$. The success density on each fixed mixed progression is $p$ by [Note 119 §3](119-depth-bias.md). This gives the right side with survival only through $H$.

To pass to all dates use $u(N)$, the earliest minimizing date of $2^{i/9}T^i N$. If a successful path later exceeds $N$ before $u(N)$ and by date $m$, the estimate $T^i N\le3^{J_i}\lceil N/2^i\rceil$, with $J_i$ the odd count, gives a total proportion $O(2^{-\kappa H})$ by summing over dates. Later excesses before $u(N)$ cost $O(L^{-1/128})$ by the late count of [Note 122 §3](122-wall.md) as used in Note 123. After the minimum, an excess requires a successful head $y$ with $M(y)>L$. Its total proportion tends to zero by the uniform empirical bound $O(1/y)$ from Note 108 and summability over heads. We only count finite $M(y)$ here. This proves (3).

By Note 123 (4), the sign is determined exactly by $a_N$ and the residue modulo 3. This proves the sign frequencies separately, without inferring the frequency of zero from weak convergence at an atom.

## 4. Approximation before the large delayed climbs

Put $H_m=\lceil m/5\rceil-1$ and
$$
         V_N=a_N(A_{H_m}(N)-2),
$$
where the argument $N$ supplies the low ternary digits. For fixed $H$, (3) gives convergence of the finite distribution of $a_N(A_H(N)-2)$ to that of $I(A_H-2)$. The norm estimates from §2 hold uniformly up through $H_m$ on this sample, up to a constant. Each single-word progression has empirical probability at most $3^{-k_h}+1/L\le 2\cdot 3^{-k_h}$. Thus truncating $V_N$ at fixed $H$ has an error tending to zero in $L^q$ uniformly as $H$ grows, for $1\le q<1+\kappa$. In particular $V_N$ has the claimed limiting distribution and converging absolute moments in that range.

To compare with the actual jumps use Note 123 (4). On $a_N=1$ the arrivals at $N$ with peak date $h\le H_m$ are exactly the legal inverse words of §2 with the displayed ratio tests. For any prefix the actual site differs from $W_iN$ by at most $2^i$ by the affine formula. The distance from $W_i$ to either 1 or $1/2$ is at least $1/(2\cdot3^i)$ for $i>0$. The comparison is therefore exact for large $m$ since $2\cdot6^{H_m}<L$. All legal words give positive integral sites and no earlier visit to 1 can lead to $N>2$. The difference between $N/x$ and $1/W_h$ at a qualifying endpoint $x$ is $O(2^h/L)$. Summing over all short words gives $O(4^{H_m}/L)$ pointwise.

In the units of $B$ the total weight of the remaining arrivals on this octave is the sum of two parts.

* Those peaking before $u(x)$ cost $O(L^{-\eta})$, $\eta=1/128$. The last two ranges of the proof of Note 123 (6) apply to **all** ceilings, without the sparsity restriction.
* Those peaking at or after $u(x)$ give $G_N$ of Note 123 at each ceiling, less the overlap with short words. In the overlap $Y(x)\ge x2^{-h}\ge L^{4/5}/2$, so the total overlap is $O(L^{-4\delta_b/5})$ by the head tail and uniqueness of each head's peak, with $b=1/9$ and $\delta_b=1-H_2((1-b)/\theta)$.

The comparison of $G_N$ to $d_N$ in Note 123 gives $G_N=(1+e_N)d_N+r_N$ with $\sup|e_N|=o(1)$ on the octave and $\sum|r_N|\ll L^{-\eta}$. Indeed keep the relative comparison on unit heads through $L^{3/4}$ and put the other terms in the additive error. Combining the bounds gives
$$
 Z_N=V_N+2K(1+e_N)Nd_N+N b_N,\qquad
             \sum_{L\le N<2L}|b_N|\ll L^{-\eta}.                     \tag{4}
$$
Here $b_N$ is an error term, separate from the fixed tilt.

## 5. What survives in a moment

We have $\mathbb E_L Nd_N\le2\sum_{N\ge L}d_N=o(1)$. Also
$$
 \mathbb E_L|Nb_N|^q\ll L^{q-1}\left(\sum |b_N|\right)^q
                \ll L^{q-1-q\eta}=o(1)\qquad(1\le q<128/127).
$$
This proves (1) using (4) at $q=1$.

For $1<q<128/127$ put $D_N=2K Nd_N$. Replacing $Z_N$ by $V_N+D_N$ in the $q$th absolute moment costs $o(1+\mathbb E_L D_N^q)$ by the norm triangle inequality and (4). For a fixed truncation $V_N^{(H)}=a_N(A_H(N)-2)$ use
$$
 \big||v+d|^q-|v|^q-d^q\big|
      \ll_q |v|^{q-1}d+|v|d^{q-1}\qquad(d\ge0).
$$
The right side has mean $o(1)$ for $v=V_N^{(H)}$, $d=D_N$, since $v$ is bounded and $q-1<1$. Removing the truncation costs at most a quantity tending to zero with $H$ times $1+\mathbb E_L D_N^q$, by the uniform norm estimate and the mean value inequality for the $q$th power. This proves (2).

If a moment with $q>1$ stays bounded, then $\max_{L\le N<2L}|j_N|\ll L^{-1+1/q}$. This implies a polynomial peak bound on successful starts by Note 123 §4. Conversely such a bound gives $\sum_N N^s d_N<\infty$ for some $s>0$ there. Choose $1<q<128/127$ with $q-1<s$. Then $\mathbb E_L (Nd_N)^q\ll L^{q-1}\sum_{N\ge L}d_N=o(1)$ and (2) gives convergence of that moment.

## 6. Computation and the remaining gap

Run **node collatz/checks/jump-law.js**. At $H=15$ it lists the inverse words by progression and checks each of the 59,049 residues independently by lifting to a large integer and walking backward. There are 39,366 negative and 19,683 positive centered values. The mean of $A_{15}$ is exactly $1.93548583984375$, also checked against the first negative passage through date 16.

For the interval on $\rho$ the script counts 1,024 fair steps with exact integers. The upper bound is the surviving probability. Subtract the expected $e^{S_n}$ on surviving paths for a lower bound, since the future probability of rising above zero from there is at most $e^{S_n}$ by the nonnegative martingale maximal inequality. The upper and lower endpoints are rounded outward.

The checks concern the walk and the inverse calculation. Neither checks the unknown success density by extrapolation. All three sign frequencies allow $p<1$. The open question is whether enough ceilings are themselves successful peaks to attain the full frequency $\rho$.
