# One enormous climb would not be enough

1 January 2027 · Consecutive odd steps, long descents and the intervening path · [Integer checks](../checks/marked-runs.js) · [Log](../LOG.md)

[Note 140](140-weighted-windows.md) left open whether a hypothetical integer cycle could get close to the upper bound $97/162$ by packing most of its odd steps into one huge climb. We show it would need **many different huge climbs**. They could still be concentrated in one long stretch of the cycle.

We use an interval theorem of Evertse and Ferretti. The approach is closely related to the November 2026 manuscript [lyapunov_weaver, *How rising steps are distributed in odd Collatz trajectories*](https://rstation.ai/problems/collatz/papers/174/v1), especially Theorems 1, 3–5, and the earlier [discussion of fixed descents and height intervals](https://rstation.ai/r/collatz/posts/23). That manuscript already gives the order $\ln k\ln\ln k$ for a lower bound on the number of rising groups. We give a direct proof with shortcut parity words. It allows marking odd and even runs together and charging the gaps by their actual affine numerators. We apply it to the **deficit** in Note 140. No priority claim is intended.

## 1. Cycle conclusions

Use $T(x)=x/2$ on even inputs, $T(x)=(3x+1)/2$ on odd ones. In one least period write $h$ for the length, $k$ for the number of odd departures and $m$ for the number of local minima. At each minimum $x_i$ there are $d_i$ odd steps followed by $b_i$ even steps. Use the hypotheses and notation
$$
 F\ge2^{16},\qquad x_i>F,\qquad b_i\ge2\ \Longrightarrow\ x_i>2F+1,
$$
$$
 A=\frac{97}{162},\qquad W_i=\frac F{x_i}\big(1-(2/3)^{d_i}\big),
 \qquad \varepsilon=A-\frac1m\sum_i W_i .
$$
The floor $F$ is an integer. These hypotheses hold in particular if no start at most $F$ reaches the cycle.

**For all sufficiently large $k$, uniformly in such floors,**
$$
 \boxed{\quad
      A m-F(h\ln2-k\ln3)>\varepsilon m\gg\ln k\,\ln\ln k .
       \quad}                                                       \tag{1}
$$
The first strict inequality is the rise product of [Note 135 §1](135-minima.md). For the lower estimate we give two choices of external logarithm bound.

* With the published bound of Simons and de Weger used in Note 140, if $\varepsilon\le1/40000$, at least $c\ln k\ln\ln k$ distinct rises have $d_i\ge k^{1/5}>F^{1/80}$.
* With the stated theorem of Bondareva, Luchin and Salikhov, the same conclusion holds with $d_i\ge k^{3/4}>F^{1/6}$. The source issue and exact dependence are in §6.

Here and below $c>0$ denotes an absolute constant which may change. In either case $x_i\ge2^{d_i}-1$ for each of these rises. If $\varepsilon\to0$ along a sequence with $k\to\infty$, then for **every fixed** $0<\eta<1$, at least $c_\eta\ln k\ln\ln k$ distinct rises have $d_i\ge k^{1-\eta}$, using just the older bound.

These statements are asymptotic. They do not give numerical improvements on the 52 cutoffs in [Note 138](138-affine-minima.md).

## 2. A count for arbitrary parity words from positive starts

In §§2–5 put $\log=\log_2$ and $\theta=\log 3$. Begin at any odd positive $x$. Write $y_i=T^i x$ and let $J_i$ count odd departures before step $i$. Consider the word of its first $T_0$ departures, using 1 on odd inputs and 0 on even ones. Put $D=J_{T_0}$. A run is a maximal constant substring in this finite word. Mark up to $r$ runs of either type, of total length $L$. The stretches between the marked runs, including the two ends, are gaps. Ignore empty gaps.

For a gap starting at step $a$ of length $g$, set $p=J_{a+g}-J_a$ and
$$
             n_g=2^g y_{a+g}-3^p y_a\ge0.
$$
The index $g$ labels that gap locally. Different gaps of the same length are counted separately. If $n_g>0$ write $n_g^*=n_g/2^{\nu_2(n_g)}$. Define
$$
   Q=T_0-\sum_{n_g>0}\log n_g^*,\qquad
   B=\sum_{\rm gaps}\log\frac{y_{a+g}}{\min_{a\le i\le a+g}y_i}.
$$

**Length estimate.** For fixed $0<\delta<1$ and any $r\ge1$, at most $\exp(C_\delta(r+1))$ dyadic bins $[2^j,2^{j+1})$, $j\ge0$, contain a length $T_0$ for which **some** start and marking satisfy
$$
                       Q>\log x+\delta T_0.                         \tag{2}
$$
The same bound, with a different constant, holds for
$$
                       L>\log x+B+\delta T_0 .                      \tag{3}
$$
In particular the exceptional bins are shared across all starts. We do not know their locations.

Two elementary estimates explain the choices. First,
$$
        n_g\le 2^{g-p}(3^p-2^p).
$$
Indeed the affine numerator contributes $2^i3^{p-1-j}$ at the $(j+1)$st odd step at local position $i$, and $i\le g-p+j$. Consequently, if $U$ odd bits are unmarked and $V$ even bits are marked,
$$
                         Q\ge D+V-\theta U.                          \tag{4}
$$
Second, multiplying the correction factors along a gap gives
$$
       \frac{n_g}{2^g y_{a+g}}
         =1-\prod_{a\le i<a+g,\ y_i\ {\rm odd}}
                       \frac{3y_i}{3y_i+1}
         \le \frac{g}{3\min_{a\le i\le a+g}y_i}.
$$
Thus $Q\ge L-B-\sum_{\rm gaps}\log g$. The last sum is at most $(r+1)\log(1+T_0/(r+1))$ by concavity. For $T_0\ge C'_\delta(r+1)$ it costs at most $\delta T_0/2$. Shorter lengths occupy only $O_\delta(1+\log(r+1))$ bins. So (2) with $\delta/2$ implies (3).

## 3. A vector of integers

Build a vector $\mathbf z$ with first coordinate $3^D x$. In chronological order append the following entries.

* For a marked odd run from $a$ to $a+d$, append $2^a3^{D-J_a}$ and $-2^{a+d}3^{D-J_{a+d}}$.
* For a marked even run append nothing.
* For a gap with $n_g>0$ append $2^a3^{D-J_{a+g}} n_g$.

The dimension $s$ satisfies $2\le s\le3r+2$. The coordinates sum to $2^{T_0}y_{T_0}$ by telescoping the successive differences of $2^i3^{D-J_i}y_i$.

**No nonempty subset sums to zero.** Expand every gap back into a signed pair per odd run. Among entries after the first coordinate, the binary valuations strictly increase, since consecutive odd runs are separated by at least one even bit. Every nonempty subset of these entries has a unique least valuation, hence nonzero sum. A subset containing the first coordinate could sum to zero only if its complement summed to the positive multiple $2^{T_0}y_{T_0}$ of $2^{T_0}$. Every such nonempty complement has valuation below $T_0$ unless it consists solely of the final negative entry of valuation $T_0$. That entry has the wrong sign. Grouping the entries back into gaps preserves the claim.

**Primitive height.** Each positive $n_g$ is prime to 3, since its last odd step supplies the only term surviving modulo 3. The last nonzero offset coordinate is prime to 3. Thus the common divisor $c$ of all coordinates divides $x$. Put $\mathbf w=\mathbf z/c$ and $H=\max |w_i|$. Under (2), $\log x<(1-\delta)T_0$. Since $2^{T_0}y_{T_0}\le 4^D x$, we have $2D>\delta T_0$. Therefore
$$
         \tfrac12\delta T_0<\theta D\le\log H\le 4T_0.              \tag{5}
$$
The upper bound follows from the displayed coordinates and $n_g\le2^{g-p}3^p$.

**Linear forms.** At the real place and at 3 take all coordinate forms. At 2 replace just the first by the sum of all coordinates. Use $|p|_p=1/p$ and the ordinary maximum norm at each place. The forms at each place are independent. The product of absolute values of the forms on $\mathbf z$ over the three places is at most
$$
                  x\,2^{-T_0}\prod_{n_g>0} n_g^*=x\,2^{-Q}.
$$
Indeed the first entry contributes at most $x$ from the real place and 3, and the sum contributes at most $2^{-T_0}$ at 2. The signed powers have product one. Dividing by $c$ only decreases or preserves this total since $c|c|_2|c|_3\ge1$. After normalizing each form by $\|\mathbf w\|_v$ we get
$$
       \prod_{v=\infty,2,3}\prod_{i=1}^s
       \frac{|L_{i,v}(\mathbf w)|_v}{\|\mathbf w\|_v}
               < H^{-s}2^{-\delta T_0}\le H^{-s-\delta/4}.           \tag{6}
$$
Primitivity gives norm 1 at the finite places.

## 4. Counting the exceptional lengths

We use [Evertse and Ferretti, Corollary 1.3, (1.2), (1.6) and (1.7)](https://arxiv.org/pdf/1008.2340#page=5), [published version](https://doi.org/10.4007/annals.2013.177.2.4). In the rational case with the forms above, suppose each normalized value in (6) is bounded by $H^{-u_{i,v}}$ for **fixed** nonnegative exponents of sum $s+\epsilon$, $0<\epsilon\le1$. Outside an exceptional proper subspace, $H$ is below $s^{s/\epsilon}$ or in one of at most
$$
      O\big(4^s s^{12}\epsilon^{-2}\ln(6s/\epsilon)\big)
$$
intervals $[A,A^\omega)$ with $\omega=2s\epsilon^{-1}\ln(6s)$. The description immediately after the corollary makes the exceptional subspace a system of vanishing coordinate subsums. Section 3 excludes it. A bare assertion of containment in unspecified proper subspaces would not suffice here.

We need few choices of exponents. Let $u'_{i,v}$ be the actual negative base-$H$ logarithms of the normalized values. They are nonnegative. At each place the first value and the total variation in the given coordinate order are $O_\delta(1)$.

To verify this, use unscaled $\mathbf z$ before taking ratios. At 2 the initial sum has valuation at most $T_0+\log y_{T_0}\le 3T_0$, and the offset valuations increase, each gap retaining its first valuation. At 3 the initial value is $D+\nu_3(x)$ and offset valuations are nonincreasing, each gap retaining its last valuation. At infinity the base-two logarithms of the absolute offsets are an increasing position plus a nonincreasing remaining odd count times $\theta$, plus $\log n_g$ for each gap. The two monotone parts have variation $O(T_0)$ and the added terms have total at most $2\sum g\le2T_0$. The first coordinate adds $O(T_0)$. Normalizing subtracts a common constant at each place. Divide by $\log H$ and use (5).

Round down on the mesh $1/b$, $b=\lceil24s/\delta\rceil$. The loss is at most $\delta/8$ over $3s$ entries. The integer sequences $\lfloor b u'_{i,v}\rfloor$ have initial entries and sums of absolute successive differences $O_\delta(s)$. There are at most $\exp(O_\delta(s))$ possibilities by counting weak compositions of these bounds into $s$ parts and choosing signs of differences. Reduce entries deterministically if needed to make the sum $s+\delta/8$, which is possible by (6). Apply the corollary separately for each resulting array with $\epsilon=\delta/8$.

By (5), the lower range costs $O_\delta(1+\log s)$ dyadic length bins, and each interval costs $O_\delta(1+\log\omega)$ bins, regardless of its location. Summing over arrays and $2\le s\le3r+2$ proves (2).

## 5. Many long rises from the length estimate

Here is a useful consequence. Suppose a word starts at a minimum $x$ with $\log x=O(\log k)$, contains $k$ odd steps and is a full least period with $m$ odd runs. Fix $a,b>0$ with $a+b<1$. Then
$$
     m\le k^a\quad\Longrightarrow\quad
       \#\{i:d_i\ge k^b\}\gg_{a,b}\ln k\,\ln\ln k.                    \tag{7}
$$
The same proof works for the corresponding noncyclic word with the given start and run bounds.

Choose $\sigma=(1+a+b)/2$. For $j=\lceil k^\sigma\rceil\,8^l$ with $l\ge0$ integral and $8j\le k$, take the segment from the source of odd step $j+1$ through odd step $8j$, ending immediately after that step. These windows are disjoint. Each starts at an odd site $x'$ with $\log x'\le\log x+j\le2j$, since each odd step at most doubles its input. It has $D=7j$ odd steps and length $7j\le T_0\le16j$ by $T_0\le\log x'+2D$.

Mark each odd run in the window of length at least $k^b$. The unmarked odd count is at most $m k^b\le k^{a+b}=o(j)$ uniformly. Hence (4) yields
$$
               Q\ge7j-o(j)>\log x'+T_0/4.
$$
If at most $r$ runs were marked, its length lies in an exceptional bin in (2) at $\delta=1/4$. Different windows lie in different bins since $8\cdot7>2\cdot16$. There are $\gg_{a,b}\ln k$ windows. Set $r=\lfloor c\ln\ln k\rfloor$ for a sufficiently small absolute $c>0$. Then at most $O(\sqrt{\ln k})$ of their length bins are exceptional. Every remaining window has more than $r$ marked runs. Ignore the first and last run of each window to prevent double counting at the ends. The rest are distinct full rises in the original word. This proves (7).

## 6. From long rises to a deficit

For the older route use $\mu=13.3$ and [Simons and de Weger, Corollary 13](https://math.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf#page=11). We need only
$$
                  F<\min_i x_i\ll m k^\mu.                         \tag{8}
$$
In particular the least minimum has logarithm $O(\log k)$, as required in §5. For the stronger route (8) holds with $\mu=4.13$ using [Bondareva, Luchin and Salikhov, Theorem 1, printed p. 18](https://m.mathnet.ru/php/getFT.phtml?jrnid=cheb&option_lang=rus&paperid=619&what=fullt). The stated lower bound is $H^{-4.116201}$ for $|h_1\ln2+h_2\ln3+h_0|$ at sufficiently large $H=\max(|h_1|,|h_2|)$. Use $h_1=h,h_2=-k,h_0=0$, with $k\le h\le2k$ by the step bounds. Also $0<h\ln2-k\ln3< m/\min_i x_i$ by summing the log correction on each rise. These give (8). We use the weaker exponent 4.13 to leave slack.

**Source distinction.** On printed p. 23 the final intermediate display for the transformed logarithms appears to omit the minus sign on the exponent. Theorem 1 explicitly has the negative sign, as needed for a lower bound of this kind. We are invoking its statement and have not reverified the numerical approximations in its proof. The route with $\mu=13.3$ is independent of that input.

If $\varepsilon\le1/40000$, Note 140 (1) gives $m\ll(1+\log F)F^{7/128}$. Substitute (8) and use $\log F=O(\log k)$ to obtain
$$
             m\ll(1+\log k)^{128/121} k^{7\mu/121}.
$$
For $\mu=13.3$ use $a=0.78,b=1/5$ in (7), since $7\mu/121<0.78$. For $\mu=4.13$ take $a=0.24,b=3/4$, since $7\mu/121<0.24$. Inequality (8) gives $F\ll k^{\mu+a}$ in each case, yielding the comparisons to powers of $F$ in §1.

Each of the long rises in (7) begins at $x_i\ge2^{d_i}-1>4F$ for large $k$, since $2^{d_i}$ divides $x_i+1$. Such a minimum cannot belong to a marked pair of **Note 140**. That pair starts at $w\le\sqrt2 F$ and its second minimum is $(81w+65)/32<4F$. Hence each of our distinct large minima incurs a cost of $1/32$ in the partition of Note 140 §2. Its total cost per period averaged over the cyclic partition is at most $\varepsilon m$, which proves (1) in the small-deficit case.

If $\varepsilon>1/40000$, either $m>k^{0.78}$ or (7) with $a=0.78,b=1/5$ gives $m\gg\ln k\ln\ln k$ directly. Both imply (1). Finally, along a sequence with $\varepsilon\to0$, (7) first implies $m\to\infty$ in the small-deficit case. The finite bound from Note 140 then forces $F\to\infty$. Its variable-exponent bound gives $m=F^{o(1)}=k^{o(1)}$ using (8). Apply (7) with $a=\eta/2,b=1-\eta$.

## 7. Reproduction and limits

Run **node collatz/checks/marked-runs.js**. Through length 10, take every odd-start parity word with its least positive representative and every nonempty marking of maximal runs. The code checks the grouped affine identity, the gap bounds, every coordinate subsum, the common divisor, primitive height and the three-place product, using integer arithmetic.

| Quantity | Count |
|---|---:|
| Words | 1,023 |
| Markings | 58,025 |
| Nonempty gaps | 112,154 |
| Markings with a nontrivial common divisor | 64 |
| Strict excess in (3) at $\delta=1/8$ | 3,712 |

Short examples of excess are allowed. The interval theorem bounds the number of exceptional size ranges and does not identify them. The checks do not prove that theorem or assess its sharpness.

Many distinct climbs can still fit into one excursion. Also $\varepsilon m\gg\ln k\ln\ln k$ does not force $\varepsilon$ away from zero when $m$ is sufficiently large. The next quantitative issue is whether different rises within one high excursion can impose stronger simultaneous restrictions on the affine numerators of the intervening gaps.
