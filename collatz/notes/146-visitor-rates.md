# How quickly can the chance of a smaller visitor change?

1 January 2027 · Inverse counts and a necessary escape condition · [Integer checks](../checks/visitor-rates.js) · [Log](../LOG.md)

The test in [Note 131](131-offsets.md) holds part of a path fixed and asks whether some smaller start can ever join it. If escape exists, a particular starting value must have summable visitor probabilities as we fix more ternary digits. How fast could those probabilities drop? Can they suddenly surge again?

We obtain a bound over **every** interval of digits. Its lower exponential base is about $0.92424$, improving the unspecified constant above $0.75$ in Note 131. We also give the exact exponential frequency of large inverse masses over ternary residue classes. An average over those classes cannot replace the test at a single specified integer.

## 1. The test and the rate bounds

Use $T(x)=x/2$ on evens, $(3x+1)/2$ on odds. On a hypothetical escaping component of paths that eventually meet, let
$$
 Z(x)=\prod_{w\text{ odd departure from }x}\frac{3w}{3w+1},\qquad W(x)=x/Z(x).
$$
Take $b$ minimizing $(W(x),x)$ in lexicographic order there. At observation time $t$ choose $n$ on the progression $b\bmod 2^t3^R$, by relative natural density. Test if $T^t n$ is visited by any positive start smaller than $n$, at any time. Let $p_R$ be the supremum of these probabilities over $t\ge0$. [Note 131 §§1–2](131-offsets.md) gives $\sum_{R\ge1}p_R<\infty$. In contrast, for any start other than a selected escaping minimum the probabilities are eventually 1.

Use binary logarithms and put
$$
 \theta=\log 3,\quad H(a)=a\log a-(a-1)\log(a-1),\quad H(1)=0,
 \qquad H(\kappa)=\theta,\quad\kappa>1.
$$
Then $\kappa=1.6417941207\ldots$ and $\rho=9\,4^{-\kappa}=0.9242382868\ldots$.

**Result.** At a selected minimum, for all $R,q\ge1$ and each $0<\epsilon<\rho$,
$$
 c_{b,\epsilon}(\rho-\epsilon)^q
       \le \frac{p_{R+q}}{p_R}
       \le \frac{33(W(b)+7)}{2}\,1.001354277\,(9/4)^q.               \tag{1}
$$
The exponent on the left is best possible for the **uniform inverse estimate** used in this argument. Sharpness for the actual probabilities is open. The upper bound is useful only together with $p_{R+q}\le1$.

## 2. The inverse sum

A unit is an integer prime to three. Use positive gap labels $e$ taking $u$ to $(2^e u-1)/3$ whenever integral. We allow a nonunit at the last site. For a word of $n$ labels write $l_i$ for the sum of its first $i$ labels and $G_i=3^i2^{-l_i}$. Put
$$
 F_n(u)=\sum_{\text{legal at }u}G_n^2,\qquad F_0(u)=1.
$$
This is [Note 130 §4](130-arrival-mass.md). Each word is legal on precisely one class modulo $3^n$, namely
$$
                 u\equiv\sum_{i=1}^n3^{i-1}2^{-l_i}\pmod{3^n}.     \tag{2}
$$
In particular $F_n$ vanishes on nonunits for $n\ge1$. Another description is $3^n$ times the probability of this class when the labels are independent with probabilities $3/4^e$. This is the singular case of the [Plasma tilted gap law](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/prescribed_histories.tex#L6477-L6499) at success probability $3/4$.

The minimum and typical exponential rates below follow from [Skryl's inverse cost and pressure results](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md#L5-L52). We give a derivation to account for the last nonunit, the polynomial correction and the connection to the visitor test. The uniform cost input is also developed in [Notes 053](053-carry.md) and [054](054-reserve.md). We use the counting arguments as working mathematics and have not formally verified the entire deduction.

**Minimum.** With extrema over units,
$$
 \lim_{n\to\infty}(\min F_n)^{1/n}=\rho,\qquad
           \min F_n\ll \rho^n n^{-1/H'(\kappa)}.                    \tag{3}
$$
In particular a uniform lower bound by a fixed positive multiple of $\rho^n$ is impossible. For a root with independent uniform ternary digits, conditioned to be a unit, $F_n^{1/n}\to\rho$ almost surely.

Indeed the uniform cost theorem gives a word of cost at most $(\kappa+\eta)n$ at every unit for sufficiently large $n$, for each $\eta>0$. One can insist on a unit endpoint. Its single contribution gives the lower exponential rate.

For the other direction let $\mathbb E$ use all $3^n$ classes equally. At any $s>0$,
$$
 \mathbb E\sum_{\text{legal words}}G_n^{2s}
      =\left(\frac{3^{2s-1}}{4^s-1}\right)^n=:A(s)^n.              \tag{4}
$$
This follows by summing the geometric series label by label. Put $s_0=H'(\kappa)/2=\tfrac12\log(\kappa/(\kappa-1))<1$. Then $A(s_0)=\rho^{s_0}$. Subadditivity of the $s_0$ power gives $\mathbb E F_n^{s_0}\le\rho^{ns_0}$. Markov's inequality gives exponentially small probability of exceeding $(\rho+\eta)^n$. Summing the probabilities proves the almost sure assertion and the required upper exponential rate.

**Quantiles.** In fact uniformly for $z>0$,
$$
        \Pr\{F_n\ge z\rho^n n^{-1/(2s_0)}\}\ll z^{-s_0}.            \tag{5}
$$
To see the polynomial factor, the expected number of legal words at total cost $l\ge n$ is
$$
 3^{-n}\binom{l-1}{n-1}\ll n^{-1/2}\,2^{2s_0(l-\kappa n)} .
$$
Multiply the binomial coefficient by $\kappa^{-n}(1-1/\kappa)^{l-n}$. This gives the probability that the sum of $n$ independent geometric labels of mean $\kappa$ equals $l$. Its maximum is $O(n^{-1/2})$ by the successive ratio and Stirling's formula. Rearranging gives the display. For any threshold $T>0$, the event $F_n\ge T$ forces $\sum\min(1,G_n^2/T)\ge1$. Take expectations and split the cost sum at $l=\kappa n+\tfrac12\log(\rho^n/T)$. Both geometric tails together cost $O(n^{-1/2}(\rho^n/T)^{s_0})$ since $0<s_0<1$. This proves (5) and then (3) by taking $z$ a sufficiently large constant. Restricting to units changes probability bounds by at most $3/2$.

## 3. The unique maximizing class

Let $V_n=(4/9)^n F_n$. At excess $d=l_n-n$ each word contributes $4^{-d}$ to $V_n$. At a positive representative $u$ the endpoint is
$$
         \frac{2^{n+d}}{3^n}u-\sum_{i=1}^n\frac{2^{n+d-l_i}}{3^{n-i+1}} .
$$
The sum is bounded by $2^d(1-(2/3)^n)$ since $l_i\ge i$. The endpoints are distinct odd integers by forward determinism. There are at most $2^{d-1}$ for $d\ge1$. The excess-zero word occurs only at $-1\bmod3^n$, by (2). Thus all other classes have $V_n\le1/2$, and the unique maximum is $V_n(-1)\ge1$.

We can evaluate the limit of this maximum. Take the negative integer representative $-1$ and use positive magnitudes. The inverse rule becomes $w\mapsto(2^e w+1)/3$. Strip initial labels 1 that leave 1 fixed. All other words are recovered uniquely from their endpoint by taking the odd part of $3w-1$ back to the first 1. After leaving 1 the inverse path cannot return there, since the only inverse move with output 1 is from 1 itself. Each stripped word can be padded to every larger length.

At excess $d$ each endpoint satisfies $w-1\le(2/3)(2^d-1)$ by induction, using
$$
       w'-1=2^e(w-1)/3+(2^e-2)/3.
$$
If $c_d$ counts the nontrivial stripped words of excess $d$, odd spacing gives $c_d\le\lfloor(2^d-1)/3\rfloor$. Consequently
$$
        V_n(-1)\uparrow C_*=1+\sum_{d\ge1}c_d4^{-d}\le17/15 .
$$
The last bound sums the floors separately for even and odd $d$. The checker enumerates through excess 23. The partial sum is $75161643015828/70368744177664$ and the remaining tail is less than $2^{-23}/3$. In particular
$$
              1.0681111890<C_*<1.0681112288 .                        \tag{6}
$$

## 4. Transfer to successive observations

For any odd $w$ in the component choose a meeting $T^\ell w=T^t b$ and write
$$
 r(w)=J_\ell(w)-J_t(b),\qquad D(w)=W(w)/W(b),\qquad
                    S_R=\sum_{r(w)=R}D(w)^{-2}
$$
with $J$ counting odd departures. These relative counts are independent of the meeting, as in Note 131. Write $c_b=2/[33(W(b)+7)]$. That note gives $c_b S_R\le p_R\le S_R$. The sums $S_R$ are positive, since there is a unit in the component at level zero and unit predecessors can be taken indefinitely. For example, from the first odd successor of $b$ choose a unit predecessor to get level zero.

Cut the inverse count one layer earlier. For odd units $u$ at $r(u)=R-1$, the exact identities are
$$
       S_{R+q}=\sum_u D(u)^{-2}F_{q+1}(u),\qquad
       S_R=\sum_u D(u)^{-2}F_1(u).                                  \tag{7}
$$
Every odd endpoint in the first sum reaches a unique such $u$ after $q+1$ odd steps. Its weight is multiplied by the squared gain. This way a last nonunit needs no further predecessor.

The two values of $F_1(u)$ are $12/5$ for $u\equiv2\bmod3$ and $3/5$ for $u\equiv1\bmod3$. In the latter class $F_n(u)=F_n(2u)/4$ for every $n\ge1$ since the first reverse shortcut must be a doubling. The ratio $F_{q+1}/F_1$ therefore attains its maximum at $-1$ by §3. Taking weighted averages in (7) gives
$$
 \frac5{12}\min_{3\nmid u}F_{q+1}(u)
 \le \frac{S_{R+q}}{S_R}
 \le\frac{15}{16}V_{q+1}(-1)(9/4)^q .
$$
Equations (3) and (6) now prove (1), with the finitely many small $q$ absorbed into the positive lower constant.

## 5. How exceptional are large values?

Here is a distributional complement. Take probability and expectation over all $3^n$ residues. For each $1\le a\le\kappa$,
$$
 \boxed{\displaystyle
   \lim_{n\to\infty}\frac1n\log\Pr\{F_n\ge 9^n4^{-an}\}
                                     =H(a)-\theta .}                \tag{8}
$$
For every fixed real $s>0$ the positive moments satisfy
$$
 \lim_{n\to\infty}(\mathbb E F_n^s)^{1/n}
   =\begin{cases}
       \rho^s & 0<s\le s_0,\\
       A(s) & s\ge s_0 .
     \end{cases}                                                     \tag{9}
$$

**Moment upper bounds.** For $s_0\le s\le1$ use (4) and subadditivity. For $s<s_0$ use monotonicity of probability-space norms. For $s>1$ take $M_n(u)$ to be the largest gain of any legal prefix with at most $n$ odd inverses, including gain 1 at the empty prefix. At fixed total cost $l$ let $G=3^n2^{-l}$. The endpoint formula in §3 takes the form
$$
             G^{-1}\left(u-\tfrac13\sum_{i=1}^n G_i\right).
$$
Thus there are at most $1+nM_n/(3G)$ integer endpoints at this cost. Summing $G^2$ times this count over the geometric sequence of gains at most $M_n$ gives
$$
                        F_n\le(4+2n)M_n^2/3 .
$$
Bound $M_n^{2s}$ by the sum over all prefixes of their gains to power $2s$. Its expectation is at most $\sum_{i=0}^n A(s)^i$ by (4). Since $A(1)=1$ and $A(s)$ increases for $s\ge1$, this proves the required upper rate. This spacing argument is related to the fair record method discussed in [Critical weights, Part VI](https://www.principia-math.com/api/ws/files/5ae7c2eb03b09d19853b8519022c7d73#page=18).

For $1<a\le\kappa$, Markov with $s=H'(a)/2\ge s_0$ gives (8) from above, using
$$
              \log A(s)-2s(\theta-a)=H(a)-\theta .
$$
At $a=1$ use the unique maximizing class from §3. For the lower bound in (9) at $s\le s_0$ use (3). For $s>s_0$ take $a=4^s/(4^s-1)$ in the lower bound of (8), proved next.

## 6. Many different residues from short words

The point left in (8) is that many words might require the same residue. We prove a block fact by using the stopping lemma of [Note 053 §1](053-carry.md). An alternative external input for this fact is the maximum-mass estimate [Plasma L14301](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index.md), applied to repeated equal alphabets with at most $3^L$ choices.

Fix a label count $L$, total cost $A$, and any alphabet of $N$ distinct compositions of $A$ into $L$ positive parts with $1\le N\le Q=3^L$. Concatenate $m$ independent uniform blocks and evaluate (2). **The entropy of the residue modulo $Q^m$ is $m\log N-o(m)$.** In particular there are at least $2^{m\log N-o(m)}$ distinct residues.

To prove this let $B_i$ be the sum in (2) for block $i$ on its own. Put
$$
                   F=\sum_{i=0}^{m-1} Q^i2^{-Ai}B_i.
$$
Write $h_m$ for the entropy of $F\bmod Q^m$. It is superadditive. In $m+n$ blocks the low $m$ digits have entropy $h_m$. Given even the full first $m$ blocks, the next $n$ digits have entropy $h_n$ since they are a known translate of a unit multiple of a fresh sum. Thus $h_m/m$ tends to its supremum, at most $\log N$. If the assertion fails, $h_m\le m(\log N-\delta)$ for **all** $m$ and some $\delta>0$.

Use the process in [Note 054 §§2–3](054-reserve.md) with the mode always zero, without any corrections. In base $Q$ the hidden state is $Z$, unrelated here to the real score, and the public sees just the digits $C_i$. At each step
$$
     C_i=(Z_i+B_i)\bmod Q,\qquad Z_{i+1}=2^A(Z_i+B_i-C_i)/Q.
$$
The state of the observer is the conditional law $\Lambda_i$ of $Z_i$ given the public history. Its transition is continuous on the compact space of probability measures on the ternary integers, by the finite clopen tests and posterior formula of Note 054 §3. Consider any stationary law of this process and sample the hidden state accordingly.

Apply Note 053 with no summary and no initial delay. The noise $F$ is independent of the initial state. Given its first $m$ digits and the initial state's first $m$ digits we can recover the $C_i$ successively, hence also the final posterior given the initial posterior. Iteration gives
$$
   Z_m=Q^{-m}2^{Am}\left(Z_0+F-\sum_{i<m}Q^i2^{-Ai}C_i\right).
$$
The high-digit entropy requirement of that lemma holds because $F$ determines the whole word. Indeed the reduced denominator recovers the last cumulative gap by parity, and subtraction recovers the earlier gaps successively. Already $F\bmod Q^{cm}$ suffices for a fixed integer $c$ with $Q^{c-1}>2^A$, since $0<2^{Am}F<Q^m 2^{Am}$. Thus after the first $m$ digits there are at least $m\log N-h_m\ge m\delta$ bits of entropy left through position $cm-1$. This remains true conditional on any initial posterior and the low digits of the hidden state by independence. Changing the entropy units to nats only multiplies this bound by $\ln 2$.

The stopping lemma forces every stationary posterior to be uniform almost surely. Start now from the point mass at zero. Every weak limit of the time-averaged laws of $\Lambda_i$ is stationary by telescoping. The entropy of the next observation given the posterior is a continuous function of that posterior and equals $\log Q$ at the uniform measure. Hence the average conditional entropy tends to $\log Q$. But at initial state zero the list of $m$ public digits and $F\bmod Q^m$ determine one another by the displayed evolution. The chain rule gives $h_m/m\to\log Q$, contradicting the deficit since $N\le Q$. This proves the block fact.

For $1<a\le\kappa$ choose $1<b<a$, fix a large $L$, take $A=\lfloor bL\rfloor$ and all $N=\binom{A-1}{L-1}$ compositions. For large $L$, $N<Q$ because $H(b)<\theta$. Use $\lfloor n/L\rfloor$ blocks and fill the remaining positions with ones. The original low digits are preserved, the cost is at most $an$, and every resulting residue has at least one legal word contributing $9^n4^{-an}$ or more. For fixed $L$ the lower log probability per label is at least $(\log N)/L-\theta-o(1)$. Let $L$ increase and then $b\uparrow a$ to obtain (8). The case $a=1$ uses the all-ones word. This completes (8) and (9).

## 7. Checks and the gap at a specified root

Run **node collatz/checks/visitor-rates.js**. It computes the infinite sums as rational numbers using the periodic-gap and first-step recursions in Note 130. It checks 6,560 unit classes across depths 1 through 8, with 295 direct period comparisons. The mean, second moment bounds, peak packing, row comparison and maximizing class use integer comparisons. A separate enumeration of 5,612 nontrivial negative endpoints supplies (6). The latter search is finite because each move except a label 1 consumes excess, and a label 1 strictly decreases every magnitude above 1.

The distributional conclusion cannot be applied to any prescribed integer just because it holds almost surely. For example, $F_n(1)\le\rho^{n+o(n)}$ would force the total length of every inverse word of $n$ labels there to be at least $\kappa n-o(n)$, by keeping one summand. This is a strong constraint on long first visits, and we have no such estimate. Also, summability in Note 131 is still compatible with (1). The open issue is how a positive forward path could repeatedly select exceptional residue classes at successive depths.
