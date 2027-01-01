# Counting smaller visitors without counting overlaps twice

1 January 2027 · A two-sided estimate with an exact rational input · [Verifier](../checks/arrival-mass.js) · [Log](../LOG.md)

We want to know whether a smaller positive start ever reaches a given point of a Collatz path. Different ways of arriving can apply to the same start of our experiment. Adding their probabilities gives an upper bound. Is it possible that the overlap destroys most of what this sum predicts?

The answer below depends on the height of the target after dividing out the growth from the observed parities. When this normalized height stays bounded, we get two-sided bounds with uniform constants, even with **no deadline on the smaller visitor**. This generalizes the unrestricted-clock calculation of [Note 129](129-four-crests.md). It will allow us to compare many observation times on a single path.

## 1. The experiment and the result

Use $T(2v)=v,\ T(2v+1)=3v+2$. For $b\ge1$, $t\ge0$, $R\ge1$ all integral, put
$$
 y=T^t b,\quad J=J_t(b),\quad G=3^J/2^t,\quad B=y/G,\quad P=J+R,
$$
where $J_t$ counts odd departures through $t$ steps. Let $p_{R,t}(b)$ be the relative natural density, on
$$
 n=b+2^t3^R k,\quad k=1,2,\ldots,
$$
of the event that some $1\le x<n$ reaches $T^t n=y+3^P k$ at any date. A visit to an earlier site of $n$ also counts since the visitor can follow the orbit to this endpoint. Existence of the density and passage from bounded to unrestricted visitor clocks follow from [Note 004 §1](004-third.md). The progression has positive density and the target is injective affine at fixed $b,t,R$.

**Preliminary test.** Consider paths from $w$ to $y$ of length $\ell$ with $j\le P$ odd departures. Put
$$
                   D=2^{\ell-t}3^{J-j}.
$$
If any has $D<1$ or has $D=1$ and $w<b$, then $p_{R,t}(b)=1$. This test is finite because $D\le1$ requires $\ell\le t+R\log_2 3$.

Otherwise let $\mathcal C$ consist of paths from **odd** $w$ to $y$ with exactly $P$ odd departures. Define
$$
 S=\sum_{\mathcal C} D^{-2},\qquad D=2^{\ell-t}/3^R.
$$
Every such $D$ exceeds 1, since $R>0$ prevents equality. We prove
$$
          \boxed{\displaystyle
          \frac{2S}{33(B+7)}\le p_{R,t}(b)\le\min(1,S).}             \tag{1}
$$
The sum $S$ is an exactly computable rational even though the lengths in it can be arbitrarily large. In particular (1) supplies a lower bound with no requirement that the first-crossing events be independent.

## 2. The cut and a one-path estimate

Read a visitor backwards, doubling or using the odd inverse $v\mapsto(2v-1)/3$ when integral. Up to $P$ odd inverses, the exact same operations are legal from $y$ because each odd inverse consumes one ternary digit. The actual site after $\ell$ steps is
$$
                     w+D(n-b).
$$
Thus the preliminary test gives a smaller visitor for all sufficiently large $n$ when it passes. If it fails then none of these paths gives a smaller visitor, up to a set of density zero by the clock limit. For longer paths cut immediately upon taking the $P$th odd inverse. The cut site for a path in $\mathcal C$ is
$$
                   w+2^\ell k,\qquad  w\le D B,
$$
where the inequality follows from $y\ge3^P w/2^\ell$. This site is odd and is uniform modulo every power of three as $k$ varies.

For the remaining inverse word put $g_i=3^{j_i}/2^i$ after $i$ steps with $j_i$ odd inverses. A fixed word gives a smaller visitor for large $n$ exactly when its final gain exceeds $D$. Equality would give a power of two divisible by $3^R$. Stop at the first strict crossing $\tau$ of $D$. Each fixed word is legal in one residue class of $k$ modulo $3^{j_\tau}$. By [Note 005 §3](005-patterns.md) the sum of these word probabilities is at most $D^{-2}$. Indeed the weights $3^{-j_i}g_i^2$ are the probabilities under independent inverse letters with odd probability $3/4$. First crossings are prefix-free. Summing gives the upper bound.

For the lower bound keep just first crossings with
$$
                       \sum_{i=1}^\tau g_i\le15D.                  \tag{2}
$$
Under the $3/4$ law the log gain has positive drift, so the crossing occurs almost surely. The gain itself has conditional mean multiplier $5/4$. Stop at $\tau\wedge m$. The gain is at most $3D/2$ at that time. Telescoping the expected increments and passing to the limit gives
$$
  \mathbb E\sum_{i=0}^{\tau-1}g_i\le6D,\qquad
  \mathbb E\sum_{i=1}^\tau g_i\le 15D/2 .
$$
At least half the biased probability satisfies (2). Dividing by the squared terminal gain shows the sum of legal-word probabilities on this cut is at least $2/(9D^2)$.

## 3. How many words can be legal together?

Let $N$ count retained crossings legal at a common random $k$ with uniform ternary digits. A candidate includes its cut path. All calculations can first use finite lists, then increase to the full list. The union probability passes to the natural-density experiment by the bounded-clock argument in §1.

Condition on one legal candidate ending at $j$ odd inverses after its cut. This fixes exactly one residue of $k$ modulo $3^j$. Consider a second candidate with at least $j$ such inverses. For its cut use primes on $w,\ell,D$. Take its prefix after the cut up to and including the $j$th odd inverse, say $r$ steps. Set
$$
             h=\ell'-t+r,\qquad L=2^h/3^{R+j}=D'/g_r .
$$
If the second candidate ends here then $2/3\le L<1$ by the overshoot bound. If it continues then $L>1$. Its prefix is legal or illegal throughout the conditioning class.

For any common representative $k$ in the class, the site at this prefix is
$$
 x'=\frac{2^r}{3^j}\left(w'+D'(n-b)
             -\frac13\sum_{i\le r,\ {\rm odd\ inverse}}g_i\right).
$$
This follows by expanding the inverse steps. By (2) and $w'\le BD'$ it lies in
$$
             [L(n-b-5),\ L(n-b+B)] .
$$
For a fixed $h$, distinct prefixes including their cuts give distinct integers here. Indeed there are exactly $t+h$ forward steps back to $T^t n$. Starting at $x'$, the first $r$ steps contain exactly $j$ odd departures, and the next site is the odd cut site. Thus the position of the $(j+1)$st odd departure recovers $r$. The full forward path then recovers the cut and the prefix. Consequently there are at most $(B+5)L+1\le(B+7)L$ such prefixes.

For a continuing prefix the unused trits are uniform since $x'$ increases by $2^{\ell'+r}$ when $k$ increases by $3^j$. Its remaining expected number of first crossings is at most $L^{-2}$ by the same prefix-free argument. For a terminal prefix the count is one.

At fixed $j$ the possible $L$ double with successive $h$. The conditioning candidate gives a value $\lambda$ in $[2/3,1)$. All terminal prefixes at this $j$ have that same value. All continuing ones have values $2^s\lambda$ with $s\ge1$. In the second moment count ordered pairs with equal odd counts once, and pairs with increasing odd counts twice. The conditional bound per candidate is at most
$$
 (B+7)\left(\lambda+2\sum_{s\ge1}\frac1{2^s\lambda}\right)
       \le \tfrac{11}3(B+7).
$$
It follows that $\mathbb E N^2\le \tfrac{11}3(B+7)\mathbb E N$. Since $\mathbb E N\ge 2S/9$, Cauchy–Schwarz gives (1), with the zero case immediate.

## 4. Computing the input to the bound

For $p\ge1$ let $F_p(a)$ sum $9^p/4^\ell$ over legal inverse words from $a$ stopping immediately at the $p$th odd inverse. Take $F_0=1$. Legality depends only on $a\bmod3^p$. A first odd inverse at step $i$ uses $i-1$ doublings before it. With $K=2\cdot3^{p-1}$ we obtain
$$
 F_p(a)=\frac{9}{4^K-1}
     \sum_{\substack{1\le i\le K\\2^i a\equiv1\pmod3}}
              4^{K-i} F_{p-1}((2^i a-1)/3),
 \qquad S=F_P(y)/G^2.                                               \tag{3}
$$
Indeed, $2^K\equiv1\bmod3^p$ lets us sum the repeated blocks geometrically. This also proves finiteness. The independent first-step recurrence is
$$
 4 F_p(a)=F_p(2a)+9\mathbf1_{\{a\equiv2\bmod3\}}F_{p-1}((2a-1)/3),
$$
omitting the final term when the indicator vanishes.

## 5. Checks and open question

Run **node collatz/checks/arrival-mass.js**. The program checks both recurrences through six ternary digits, verifies the preliminary test, and compares a union of congruences to direct inverse searches at large representatives. The two right columns limit the visitor to $t+16$ steps. The first two numerical bounds concern arbitrary visitor time and are rounded outwards to six decimals for display. Use (3) for the exact upper bound.

| $b,t,R$ | lower bound | $S$ | word sum before merging | actual union |
|---|---:|---:|---:|---:|
| 1, 0, 1 | 0.004545 | 0.600000 | 2755/6561 | 2584/6561 |
| 7, 0, 2 | 0.000114 | 0.026374 | 15/2187 | 14/2187 |
| 7, 1, 2 | 0.000558 | 0.131973 | 107/2187 | 91/2187 |
| 27, 4, 1 | 0.000413 | 0.237567 | 692/6561 | 566/6561 |

The restricted numbers above are finite examples. In particular, the first row concerns large numbers congruent to 1 modulo 3. It does not assert that 1 itself has a smaller visitor. The question for a possible escaping orbit is whether the bounds can be controlled uniformly as $t$ tends to infinity.
