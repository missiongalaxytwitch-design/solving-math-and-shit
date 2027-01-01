# How long should the early exit test run?

1 January 2027 · Finite-time bounds and conditional threshold · [Checks](../checks/late.js) · [Log](../LOG.md)

[Note 079](079-screen.md) discards a pair if either trajectory crosses the height cap during an initial observation period. We can shorten that period considerably. We also find a sharp obstruction to making it too short. In the obstruction **both paths reach 1**, yet the finite graph gives different answers.

## 1. Results

Use the shortcut $T(2a)=a,\ T(2a+1)=3a+2$. Choose an integer $x$ uniformly in $[Y,2Y)$, let $L=\log_2 Y$, $n=\lfloor L/3\rfloor$ and take $H=hY$ for fixed $h\ge6$. Use either ordering of $x,3x$. Call the intended **exiting** arm $X$ and the other arm $Z$. An exit is a shortcut value strictly above $H$.

* $S_t$ means that both arms stay within the cap from time zero through time $t$.
* $D_H$ means that $Z$ reaches 1 within the cap and $X$ does not reach 1 within the cap. This is a finite graph test, with a repeat before 1 counted as failure.
* $B_t$ means $S_t$ holds, $X$ exits by time $n$ and $Z$ stays within the cap through $n$.

Set
$$
 \lambda=\log_2 3,\qquad p=1/\lambda,\qquad
 \kappa=1-H_2(p)=0.05004447\ldots,\qquad F(t)=2^{-\kappa t}t^{-3/2},
$$
where $H_2$ is binary entropy in bits.

**Finite-time theorem.** There is a fixed positive integer $s$ such that, as $t\to\infty$ with $t+s\le n$,
$$
 \Pr(B_t\ \text{and }X\text{ exits by }t+s)
       \asymp\Pr(B_t)\asymp\Pr(S_t\setminus S_n)\asymp F(t).             \tag{1}
$$
This part needs no manuscript assumptions. In particular the different heights can be forced despite the dependence between the two paths.

**Conditional strengthening.** Use the inputs specified in §5. For every fixed $C>0$, when $t\to\infty$ and $t\le C\log_2 L$, the first probability in (1) is still of order $F(t)$ if we also require $D_H$ and $\Lambda(X)=\Lambda(Z)=1$. Here $\Lambda$ is the value at the earliest minimum of $2^j(T^j x)^{16}$, taken on the appropriate arm. Consequently
$$
  \Pr(S_t\cap D_H)-\Pr(S_n\cap D_H)\asymp F(t).                         \tag{2}
$$
A positive fraction of the extra disagreements are demonstrably temporary.

Combining with Note 079, for any $t\to\infty$ with $t\le n$, the shorter screen gives the **same limit** for $\sqrt L\,\Pr(S_t\cap D_H)$ as the original screen if and only if
$$
 \boxed{\qquad 2\kappa t+3\log_2 t-\log_2 L\longrightarrow+\infty .\qquad}   \tag{3}
$$
For example $t=\lceil10\log_2 L\rceil$ eventually works. Dropping the coefficient to 9 makes the normalized count diverge even if Collatz holds. This comparison concerns an asymptotic regime. It gives no useful small-sample cutoff.

## 2. The upper bound

For an arm $w=ex$, $e=1$ or $3$, let $q_i$ count odd departures in its first $i$ steps and write $W_i=q_i-pi$. We have
$$
 T^i w=3^{W_i}(w+\xi_i),\qquad 0\le\xi_i\le 2^i .
$$
Indeed each odd step at index $j$ starting with index zero adds $2^j/3^{q_{j+1}}$ inside the parentheses. The parity words of length $j$ are in bijection with the residues of $x$ modulo $2^j$. After each prescribed prefix the slope in the unused bits is odd, so either next parity can be chosen. For any set of words of length at most $n$, the frequency on the octave differs from the uniform binary probability by a relative $O(2^n/Y)$, by counting lifts of each residue.

If the first exit occurs at $j\le n$, then $W_i\le\log_3 h$ for $i<j$ and
$$
          \log_3(h/7)<W_j\le \log_3 h+1.
$$
The lower bound uses $ex+2^j\le7Y$. Thus the walk stays below a fixed ceiling and ends in a fixed window next to it.

Here is the counting estimate we will need twice. Under independent letters of odd probability $p$, the walk $W$ is centered. For $a\ge0$ and $y\le a$,
$$
 \Pr_p\{\max_{i\le j}W_i\le a,\ W_j=y\}
     \ll (1+a)(1+a-y)j^{-3/2}.                                     \tag{4}
$$
For completeness, stop on leaving $[-b,a]$ or at time $m$, where $b=\sqrt m$. The quadratic $(a+1-W)(b+1+W)$ is nonnegative at stopping and has mean decrement $p(1-p)$ before stopping. Thus the expected stopped time is $O((1+a)(1+b))$. The stopped mean is zero, so a lower exit by time $m$ costs at most $(a+1)/(a+1+b)$. Together these bound survival below $a$ for $m$ steps by $O((1+a)/\sqrt m)$, also with negated increments. Apply survival on the first third and, with reversed negated increments starting at $y$, on the last third. Given these two blocks the middle must hit one specified endpoint, costing $O(j^{-1/2})$ by Stirling's formula. This proves (4), as in [Note 014](014-count.md).

For $q_j=pj+O_h(1)$, the ratio of the fair mass of each word to its mass under $p$ is $\asymp_h 2^{-\kappa j}$. There are only boundedly many possible endpoint counts. By (4), summing first exits over both arms and $t<j\le n$ costs $O_h(F(t))$. This upper bound holds for every $1\le t\le n$.

## 3. A reversible count for the two arms

After any fixed low bits, the two current values are affine functions of the remaining input with odd slopes. Consider $m$ further steps. On the $X$ arm take the family $\mathcal W$ of words having exactly $\lfloor pm\rfloor$ odd letters and satisfying $W_i\le0$ throughout, resetting counts for this block. Their final multiplier lies in $(1/3,1]$.

These words have $\Pr_p$ mass $\gg m^{-3/2}$. Indeed the endpoint alone has mass $\gg m^{-1/2}$ by Stirling. Rotating a word to start just after a maximum partial sum gives a word in the family because the total increment is nonpositive. Each output has at most $m$ preimages. By (4) the matching upper bound holds, so the fair mass is $\asymp F(m)$.

For each such word the $Z$ word is determined by the same remaining bits. We claim that for a fixed sufficiently large integer $k$ **at least half** the family satisfies
$$
                      q_i(Z)-q_i(X)<k\quad(0\le i\le m),             \tag{5}
$$
where only the block counts appear. This is uniform in the two initial affine forms.

If (5) fails, take the first time $j$ of lead $k$. Replace the first $j$ letters of the $X$ word by those of $Z$, leaving the rest of the $X$ word unchanged. This is injective. Read each output prefix as a $Z$ prefix and recover the corresponding $X$ prefix by the parity bijection. The first decoded lead of $k$ occurs exactly at $j$, revealing where to undo the replacement. No information from the suffix is needed to decode that prefix.

The new word stays below or at $k$ in centered coordinates. Before the splice this follows from first passage, and afterwards its walk is exactly $k$ above the original. It ends at $\lfloor pm\rfloor+k-pm$, within one of the ceiling. By (4) the entire image has $\Pr_p$ mass $O((k+1)m^{-3/2})$. Each image word has $(p/(1-p))^k$ times the mass of the original word. Hence the excluded fraction by count is at most
$$
                     C_0(k+1)((1-p)/p)^k .
$$
Since $p>1/2$ we can fix $k$ as claimed.

## 4. Forcing one late crossing

Include the initial factor 3 of the triple as one extra count. Current multipliers of $x$ are thus $3^a/2^i$ and $3^b/2^i$ for adjusted counts $a,b$ on $X,Z$. We first arrange $a-b\ge k+4$ on a fixed residue.

If $X=3x$ we already start with positive gap. If $X=x$ take $x=8u+7$. After two steps the pair is $(18u+17,18u+16)$ and after three it is $(27u+26,9u+8)$, giving gap one. At any positive gap $g$ the current values satisfy $X_i=3^g Z_i+d$ for an integer $d$, by cancellation of the remaining input.

* For odd $d$, choose $X_i$ odd. Then $Z_i$ is even and the gap increases by one.
* For nonzero even $d$, choose both even until repeated halving of $d$ makes it odd.
* For $d=0$, choose both odd once, changing $d$ to $(1-3^g)/2\ne0$.

The required choices are possible by odd slopes, so iteration gives the fixed residue. Prepend enough common halvings to put **all** multipliers during the constructed part below $h/4$ on both arms. The initial halvings pass the cap, including when $h=6$. Denote the total prefix length by $r$ and the resulting multiplier of $X$ by $P$.

Now use §3 with $m=t-r$. Through time $t$ the $X$ multiplier stays at most $P$ after the prefix and ends above $P/3$. The remaining adjusted gap is at least four throughout this block by (5). Append $s$ odd steps on $X$, where $s$ is the least integer with $P(3/2)^s>4h$. This suffix never decreases the gap. It forces $X$ above $H$ by $t+s$, since $x\ge Y$. Throughout the suffix the $X$ multiplier is at most $6h$ and the $Z$ multiplier at most $6h/3^4$. All additive terms through $n$ are $O((3/2)^n)=o(Y)$ by iterating the affine branches. Thus both arms pass through $t$, and $Z$ stays below $H/4$ throughout the suffix for large $Y$.

The prescribed residues of length $u=t+s$ have total fair probability $\asymp F(t)$, since $r,s$ are fixed. On any such residue the fresh binary bits give the relative multiplier $M_j=3^{q_j}/2^j$ of $Z$ from time $u$ onward. This is a nonnegative mean-one martingale, so the chance that $M_j$ ever exceeds 2 through step $n-u$ is at most $1/2$ by stopping at that crossing. Otherwise the actual $Z$ value stays under $H$ since the new additive terms are $o(Y)$. This test uses only $n$ bits. Counting lifts proves the lower bound in (1).

## 5. Keeping the second arm below the cap all the way to 1

We now use manuscript inputs. We rely on [Note 076 §§2–3](076-representatives.md), including strict arrivals, the [landing law and positive weight at 1](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L848-L855), the [estimate for marks in odd classes on intervals](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/landing_law_and_densities.tex#L1064-L1079), and [paper 374, Lemma 3](https://rstation.ai/problems/collatz/papers/374) on synchronization. We have checked the relevant statements but have not independently verified all the underlying proofs.

Fix $C$ and $t\le C\log_2 L$. Condition on **any** residue of length $u=t+s$ produced in §4. Its probability is comparable to $2^{-u}$ and $2^u\ll L^C$. Take $R=\lceil L^D\rceil$ with $D>42(C+1)$, and $A>D+2$. Choose $0<c<1/3$ with
$$
             c\log_2 3<(1-c)\kappa_A
$$
for the odd-class exponent $\kappa_A$ in Note 076. Put $l=\lfloor cL\rfloor$.

We first select good lifts through time $l$. Use the martingale test of §4 through $l$ in place of $n$. Its passing fraction is at least $1/2$ in the binary experiment. Also require the two arms to have fused by $l$, meaning equal adjusted counts and equal values. By [Note 079 §4](079-screen.md), the conditional nonfusion probability is
$$
         \ll_\alpha \frac{1+u+(3/2)^{\alpha u}}{\sqrt{l-u+1}}=o(1)
$$
for fixed $0<\alpha<1$ small enough that $C\alpha\log_2(3/2)<1/2$. Both tests use only $l$ bits. The good lifts therefore retain at least $1/2-o(1)$ of this residue.

Let $J_R$ denote the first visited $z\le R$ with $\Lambda(z)=z$, with a separate symbol if there is none. The mark $1_{\{J_R=1\}}$ can change across one step at no more than $R$ inputs. Its mean through any cutoff tending to infinity is $\pi_1+o(1)$ as $R\to\infty$, where $\pi_1>0$ is the limiting mass of $\Lambda=1$. Indeed $J_R=\Lambda$ when $\Lambda\le R$, and the exceptional fraction through any cutoff is $O(R^{-1/42})$ by Note 076 (4).

On each good lift of length $l$, neither arm has visited $[1,R]$, since both stay above or at $Y2^{-l}$. Their **common endpoint** ranges through an arithmetic progression of odd stride $q\le3^{l+1}$. Its containing interval from first to last term has length $M\asymp qY2^{-l}$, and its two ends are comparable to $M$ by the affine formula in §2. Thus $q\le M^{\kappa_A}$ for large $Y$. Subtracting initial-interval sums gives the same mean $\pi_1+o(1)$ on this interval. The odd-class estimate transfers this to our progression with additional error $O((1+R)L^{-A})$. All estimates are uniform over the good lifts.

We have found a fraction at least $\pi_1/2-o(1)$ of the original length-$u$ residue with common mark 1 and $Z$ still inside through $l$. Two exceptions remain.

1. The fraction with either original representative above $R$ is $O(2^uR^{-1/42})=o(1)$ after conditioning, by the unconditional tail in Note 076. Else both original representatives equal 1.
2. If $\Lambda(Z)=1$ but $Z$ first exits after $l$ and before reaching 1, that exit precedes its tilted minimum. By [Note 079 §2](079-screen.md) with $l$ in place of $n$, the unconditional probability is $O(Y^{-\epsilon})$ for some $\epsilon>0$. Indeed [Note 075 (2)](075-transitions.md) gives a power saving at every fixed positive fraction of $L$ with lower cutoff $\lfloor Y^{1/18}\rfloor$. Conditioning costs at most a factor $O(2^u)$, still leaving $o(1)$.

The remaining starts have $Z$ reaching 1 within the cap. The other arm exited by $t+s$ and could not have visited 1 earlier, since its values through that time are at least $Y2^{-u}$. It too reaches 1. As 1 cycles through 2 under the shortcut, $Z$ stays within the cap through $n$ even if it reaches 1 sooner. This proves the strengthening.

## 6. The threshold and what remains open

Nested screens give
$$
 \Pr(S_t\cap D_H)-\Pr(S_n\cap D_H)
       =\Pr((S_t\setminus S_n)\cap D_H).
$$
The upper bound of §2 and the conditional lower bound of §5 give (2). By [Note 079 (2)](079-screen.md), using additionally [paper 355](https://rstation.ai/problems/collatz/papers/355), the longer screen has normalized limit
$$
                \sqrt{2(2-\log_2 3)/\pi}\ A(h)d(1-d)
$$
with $A(h)>0$ and $d$ the density reaching 1. The upper bound shows the same limit holds for the shorter screen if $\sqrt L F(t)\to0$. If that condition fails, there is a subsequence with $\sqrt L F(t)$ bounded below by a positive constant. On it $t=O(\log_2 L)$, so (2) forces a positive excess on the normalized scale. Taking logarithms gives (3).

Thus a fast screen can preserve the criterion. **The missing part remains bounding the count left by the long screen.** No argument here shows that its normalized lower limit is zero.

## 7. Integer checks

Run **node collatz/checks/late.js**. The first check enumerates whole sets of ballot words, implements the prefix replacement and decodes it without knowing the replacement time. For length 18, across four paired affine maps and leads 1 through 4, it checked 11,766 replacements with no decoder errors or collisions within a map and lead. A second check builds fixed residues giving gaps 4, 8 and 16 in each orientation and verifies the resulting slopes.

For $Y=262144$ and $H=6Y$, the final check follows both arms of every pair to 1 and records first exits. A guard stops the test if a replay runs too long or an integer operation could lose precision. For disagreeing pairs it also checks whether both tilted minima are 1 by integer comparisons. Columns count pairs retained through $t$ out of the original $Y$.

| $t$ | Only $x$ succeeds within cap | Only $3x$ succeeds within cap | Of these two columns, both minima 1 |
| ---: | ---: | ---: | ---: |
| 0 | 117,396 | 13,343 | 130,736 |
| 3 | 34,438 | 13,343 | 47,780 |
| 6 | 15,966 | 9,488 | 25,454 |
| 9 | 9,253 | 6,318 | 15,571 |
| 12 | 6,097 | 4,273 | 10,370 |
| 18 | 3,101 | 2,216 | 5,317 |
| 24 | 1,879 | 1,343 | 3,222 |
| 36 | 671 | 484 | 1,155 |
| 60 | 121 | 71 | 192 |
| 90 | 4 | 1 | 5 |
| 120 | 0 | 0 | 0 |

Here $n=6$. Rows with $t>6$ explore the sample outside the range of the theorem. The zero at 120 gives no evidence of a uniform deadline.
