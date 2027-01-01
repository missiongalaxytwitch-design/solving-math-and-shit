# When the two signs climb together

1 January 2027 · Working proof · [Integer checks](../checks/signs.js) · [Log](../LOG.md)

The shortcut with $3x-1$ has the cycle $5\to7\to10\to5$. It is a useful control for the test in [Note 080](080-late.md). The [December census by Ngoc Anh Khoa Doan](https://www.alphaxiv.org/abs/2612.ai-collatz-work-method-limits.pdf) asks which results would also work on other maps with cycles. Here the answer depends on how we couple the paths.

For $\epsilon=\pm1$, let $T_\epsilon$ halve even inputs and send odd inputs to $(3x+\epsilon)/2$. Use the same uniform integer $Y\le x<2Y$ throughout. The arms start at $x,3x$ and each runs under its assigned sign. Put $H=hY$ for fixed $h\ge6$. Let $N$ be any positive integer with $2^N\le Y$. We observe shortcut values through step $N$.

## 1. The distinction

Write $p=1/\log_2 3$, $\kappa=1-H_2(p)=0.05004447\ldots$, $F(t)=2^{-\kappa t}t^{-3/2}$ as in Note 080. A late first exit means the path first exceeds $H$ in $(t,N]$.

* **Same sign on both arms.** For either sign, the probability that both first exits are late is $\asymp_h F(t)$ as $t\to\infty$, provided $t+s_h\le N$ for a fixed $s_h$. The lower bound holds even for simultaneous first exits.
* **Opposite signs.** The probability that both arms exceed $H$ somewhere in $(t,N]$ is $O_h(2^{-(\kappa+\eta)t})$ with $\eta>0.0062$. The two dates can differ and earlier exits are allowed. This also holds if the two arms both start at $x$.

The second estimate is exponentially smaller than the first scale. Both statements are elementary. The distinction is between **sharing a rule and using opposite rules**. The first statement by itself cannot establish convergence for $3x+1$, since it holds equally for $3x-1$.

## 2. Reflection and simultaneous exits

Extend shortcuts to signed integers. Then $T_+(-z)=-T_-(z)$. Thus changing both signs is the same as reflecting the input for the purposes of the two parity strings. For uniform residues modulo $2^N$, every statistic of the two parity strings alone has exactly the same distribution under both common rules.

Let $q_i$ be the number of odd departures on an arm up to time $i$, starting at $w=x$ or $3x$. As in Note 080,
$$
      T_\epsilon^i(w)=3^{q_i-pi}(w+\epsilon\xi_i),\qquad
      0\le\xi_i\le(2^i-1)/3.
$$
The bound follows by summing $2^j/3^{q_{j+1}}$ over the odd departures at indices $0\le j<i$. Hence for $i\le N$ the parenthesis is between $2Y/3$ and $7Y$. Each marginal parity word is uniform for uniform binary input. On our octave the mass of each residue differs from the binary mass by a factor between $1/2$ and 2, since $Y\ge2^N$.

The first-exit upper bound in Note 080 §2 therefore applies to either sign, with changed fixed window constants. For a lower bound observe that under the plus rule
$$
           T_+^5(32u+23)=T_+^5(3(32u+23))=27u+20.
$$
Under the minus rule reflection gives $T_-^5(32u+9)=T_-^5(3(32u+9))=27u+7$. These are identities of the actual states. Prepend a fixed number of common even steps so that during the five-step construction all multipliers of $x$ are below $h/4$. Let $r$ be this total prefix length and $P$ the common multiplier at its end.

For the next $t-r$ steps prescribe a word of the family in Note 080 §3 on the merged arm. Its multiplier stays at most 1 and ends above $1/3$. Its total binary mass is $\asymp_h F(t)$. All absolute additive corrections through $N$ are bounded by $(3/2)^N=o(Y)$, so neither arm crosses through $t$. Now prescribe a fixed $s_h$ odd steps with $P(3/2)^{s_h}>4h$. This forces a simultaneous first crossing by $t+s_h$ for either sign. The prefix and suffix cost only fixed factors.

## 3. Opposite signs must differ frequently

Work first with uniform binary input, meaning that at any depth all low bits are independent and fair. Either arm's next parity is fair given the input bits used so far, since its slope in the unused quotient is odd. The two parities are functions of the same next bit, so they either always agree or always disagree given the prefix.

Count the initial multiplier 3 as an extra odd departure for purposes of comparing slopes. At any time, order the current values by these adjusted counts, writing $U$ for the higher-count arm and $V$ for the other. With gap $g\ge0$,
$$
                     U=3^g V+d
$$
for a prefix-dependent integer $d$. This follows by writing both as affine functions of the unread quotient and canceling the slopes. Ties can be ordered either way.

The next three parities all agree between the arms precisely when $U\equiv -V\bmod 8$. Indeed, after negating the arm with the minus rule the two paths use the plus rule, whose first three parities determine and are determined by the residue modulo 8. Therefore agreement requires
$$
                      (3^g+1)V\equiv-d\pmod8.
$$
Since $3^g$ is 1 or 3 modulo 8, the congruence is either impossible or prescribes at least the first bit of $V$. That bit is a bijective function of the next unread bit. In particular, even if each next bit is chosen with arbitrary history-dependent probabilities between $1-p$ and $p$, the conditional chance of **some mismatch in the next three steps** is at least $1-p$.

## 4. A bound at two arbitrary dates

Set
$$
      s=\sqrt{p/(1-p)},\quad A=(1+s^2)/2,\quad r=s/A,\quad
      \delta=1-(1-p)(1-r).
$$
Here $s>1$, $r<1$, $\delta<1$. Let $Q_i,R_i$ count odd departures on the two arms without initial adjustment. At each step reweight the two equiprobable next-bit choices by $s$ raised to the total number of odd departures on that step and divide by the conditional normalizer.

* With agreeing parities the normalizer is $A$. The odd-odd choice has probability $p$ after reweighting.
* With differing parities the normalizer is $s$ and the choices stay fair.

If $M_i$ counts mismatches in the first $i$ steps, multiplying the transition probabilities gives
$$
          \mathbb E\,s^{Q_i+R_i}
             =A^i\mathbb E_{\rm weighted}r^{M_i}
             \le A^i\delta^{\lfloor i/3\rfloor}.
$$
The bound follows from §3 by taking successive disjoint triples. On a triple with at least one mismatch the extra factor is at most $r$, and on the leftover steps it is at most 1.

For $i\le j$, the increment $R_j-R_i$ given the first $i$ bits has fair binomial law under the original measure. Exceeding the cap on the respective arms at $i,j$ requires $Q_i\ge pi-O_h(1)$ and $R_j\ge pj-O_h(1)$. Markov's inequality gives the joint upper bound
$$
  O_h(1)\left(\frac{A}{s^{2p}}\right)^i
       \delta^{\lfloor i/3\rfloor}
       \left(\frac{1+s}{2s^p}\right)^{j-i}.
$$
The first base is $2^{-\kappa}$ by substitution. The last base is strictly less than one, since $((1+s)/2)^2<A$ and $A/s^{2p}<1$. Summing over $t<i\le j\le N$ and exchanging arms for the other order gives the claimed exponent with
$$
      \eta=-\tfrac13\log_2\delta=0.00623339\ldots .
$$
The count on the actual octave costs at most a factor two by §2.

## 5. Tests with a known cycle

Run **node collatz/checks/signs.js**. The script verifies the three-bit condition in 2,048 cases, the meeting formula on the sampled progression and the reflection of the triple's entire parity word. Here $Y=2^{18}$, $H=6Y$, $N=18$. Each entry counts pairs out of $Y$. The first arm uses the plus rule.

| $t$ | Both first exits late, plus on triple | Both first exits late, minus on triple | Both exceed after $t$, minus on triple, earlier exits allowed |
| ---: | ---: | ---: | ---: |
| 0 | 34,038 | 38,084 | 38,084 |
| 3 | 4,377 | 1,654 | 18,690 |
| 6 | 2,331 | 302 | 9,866 |
| 9 | 1,397 | 38 | 5,558 |
| 12 | 766 | 7 | 3,377 |
| 15 | 300 | 1 | 1,588 |

The last column illustrates the cost of dropping the first-exit restriction at these sizes. The exponent comparison is asymptotic.

For a separate test use a **common** sign on both arms again. Keep pairs inside through six steps, then classify each arm by its first encounter with a checked cycle or an exit from the finite graph. Count the retained pairs with exactly one arm reaching 1 inside the graph, grouped by the other arm's classification.

| Rule | Retained | Other exits | Other reaches cycle of 5 | Other reaches cycle of 17 |
| --- | ---: | ---: | ---: | ---: |
| Plus | 120,553 | 25,454 | 0 | 0 |
| Minus | 120,553 | 8,417 | 11,022 | 12,757 |

Thus the minus control detects **23,779 certified permanent disagreements**. The 8,417 exits in that row remain unclassified beyond the cap by this check. The identical retained totals here are a sample observation. In the plus row [Note 080](080-late.md) verified separately that all 25,454 apparent failures eventually reached 1.

The finite-time contrast with mixed signs does not by itself force a return under either sign. The next question is whether the paired observations at large values determine anything about the final cycle labels.
