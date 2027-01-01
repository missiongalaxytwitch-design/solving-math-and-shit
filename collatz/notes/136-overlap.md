# How much can smaller visitors overlap?

1 January 2027 · A uniform estimate for the visitor experiment · [Checks](../checks/overlap.js) · [Log](../LOG.md)

Two different routes into the same Collatz trajectory can both work for the same input. Adding the probabilities then overcounts. [Note 130](130-arrival-mass.md) bounded that loss using the full normalized height of the target. We can use a smaller interval containing just the routes of interest. We can also raise its width to a power below one. This applies to the ordinary positive integer map with no assumption about escape or about a verified range.

## 1. Statement

Use $T(2v)=v,\ T(2v+1)=3v+2$. Take $b,R\ge1,\ t\ge0$ integral. Write
$$
 y=T^t b,\quad J=\#\{0\le i<t:T^i b\text{ odd}\},\quad
 G=3^J/2^t,\quad B=y/G,\quad P=J+R.
$$
Let $p_{R,t}(b)$ be the relative natural density on $n=b+2^t3^R k$, $k\ge1$, for which some positive start below $n$ visits $T^t n=y+3^P k$. We use the existence and bounded-clock passage of Note 130 §1.

An inverse word from $y$ doubles or takes $v\mapsto(2v-1)/3$ when integral. For a word of length $\ell$ with $j$ odd inverses and endpoint $w$ set $D=G2^\ell/3^j$. As in Note 130, if any word with $j\le P$ has $D<1$, or $D=1$ and $w<b$, then $p_{R,t}(b)=1$. In the rest of the note suppose this preliminary test **fails**. Thus all such $D$ are at least 1.

Cut immediately at the $P$th odd inverse. A cut has $D=2^{\ell-t}/3^R>1$. Put
$$
  S(I)=\sum_{\text{cuts with }w/D\in I} D^{-2},\qquad S=S(\mathbb R),
  \qquad \sigma=0.909,\quad \delta=1-\sigma.
$$
Then for every bounded interval $I$ of length $|I|$, including singletons,
$$
 \boxed{\displaystyle
          \frac{S(I)}{(1+|I|)^\sigma}\ll p_{R,t}(b)\le S.}           \tag{1}
$$
The implied constant is absolute but ineffective. Thus a narrow cluster can give a better lower bound than using all cuts together. In particular one cut alone guarantees $p_{R,t}(b)\gg D^{-2}$, independent of $b,t,R$.

For the full sum put $U=1+\sup_{\rm cuts}(B-w/D)$, taking $U=1$ for no cuts. Then
$$
 \begin{aligned}
 S&\ll U^\sigma p_{R,t}(b),\\
 U&\le 1+\min(B,P/3),\\
 U&\ll B^\sigma\quad\text{if }y\text{ is nonperiodic}.
 \end{aligned}                                                       \tag{2}
$$
In the last case $B\le2^{48}b$ by [Note 114 §3](114-precision.md) applied to the distinct departures from $b$ to $y$. This replaces a factor of order $b$ by $b^{0.826281}$ in the lower estimate for a possible escape.

## 2. Counting high paths in a short interval

Here and below logs without a base are binary. We need [Note 126 (1)](126-climbs.md) in a translated interval. Fix its constants $C,\epsilon$ and take $0<d<\min(1/64,\epsilon/C)$. Let $L\ge2/3$, $V\ge1$. Take $n$ arbitrarily large relative to $L,V$ and a horizon $H$ sufficiently large in terms of $L,V$. In any interval of length at most $6LV$ inside $[Ln/2,2Ln]$, the number of positive integers $x$ satisfying
$$
                     T^i x\ge n/3\quad(0\le i\le H)
$$
is at most
$$
                 O\big(L(1+\log^+ L)^2 V^\sigma\big).               \tag{3}
$$
Here $\log^+ L=\max(0,\log L)$. We may choose $H$ first, then $n$.

Take the earliest minimum of $2^{di}T^i x$ through $H$, say at $i$ with $v=T^i x$. Then $2^{di}\le6L$. Write $A=3^{J_i(x)}/2^i$ with the actual odd count on this prefix. We have
$$
    0\le v-Ax\le C_d=\frac{1}{3(2^d-1)},\qquad
                      \frac{1}{12L}\le A\le1 .
$$
Indeed the earlier sites $j$ steps back exceed $2^{dj}v$, so the logarithm of $v/(Ax)$ in natural units is at most $C_d/v$. Use $1-e^{-s}\le s$, $v\ge n/3$, $x\le2Ln$ and sufficiently large $n$.

For fixed $i,J_i(x)$, the possible $v$ lie in an interval of length $O_d(ALV)$. Cover them by an interval of $2^s\asymp_d ALV$ consecutive integers, above $2^s$, enlarging the constants for small widths. The future from $v$ satisfies $T^j v\ge 2^{-dj}v$ through $H-i$. Choose $H$ to cover $i+Cs$ for all these possibilities, which only needs a sufficiently large multiple of $1+\log^+ L+\log V$. Note 126 bounds the number of such $v$ by $O((ALV)^\sigma)$. For each $v$ the affine bound allows $O_d(1/A)$ inputs. The product is $O(LV^\sigma)$ by $A\ge1/(12L)$. There are $O_d((1+\log^+ L)^2)$ pairs of indices, proving (3).

## 3. Choosing a representative for the overlap count

We give the change to the second moment in [Note 130 §§2–3](130-arrival-mass.md). At a cut the lifted site for input $n$ is $w+D(n-b)$. Continue inversely and write $g_i=3^{j_i}/2^i$ for the gain **since the cut**, with $j_i$ further odd inverses. Stop at the first $g_\tau>D$ and retain only crossings with $\sum_{i=1}^\tau g_i\le15D$.

With uniform base-three digits of $k$, let $N$ count legal retained crossings from cuts in $I$. For each cut the sum of legal-word probabilities lies between $2/(9D^2)$ and $D^{-2}$, as in Note 130 §2. Briefly, for any continuation word its legality costs $3^{-j_\tau}$, and multiplying this by $g_\tau^2$ gives the word probability with independent odd moves of probability $3/4$. For this biased walk at least half the crossing probability passes the sum condition, and the overshoot is at most $3D/2$. Thus $\mathbb E N\ge 2S(I)/9$. The upper bound in (1) uses all cuts and unrestricted first crossings.

Condition on a legal retained word with $j$ odd steps after its cut. It fixes a class $k\bmod 3^j$. For any second retained word with at least $j$ new odd steps use primes for its cut parameters. Consider the prefix through the $j$th new odd inverse, reached after $r$ steps beyond its cut. Put
$$
             h=\ell'-t+r,\qquad L=2^h/3^{R+j}=D'/g_r .
$$
Then $L\ge2/3$. For fixed $j,h$ the prefixes under consideration are legal on the whole class. At a common representative the site there is
$$
 x'=L\left(n-b+\frac{w'}{D'}
          -\frac1{3D'}\sum_{i\le r,\ {\rm odd\ inverse}}g_i\right).
$$
This lies in an interval of length $L(|I|+5)$ inside $[Ln/2,2Ln]$ for large $n$. Distinct prefixes give distinct sites. They all have $t+h$ forward steps to the target, and the $(j+1)$st odd departure in those steps recovers the cut site. The forward path fixes all the letters.

**The choice of $k$ matters.** In that same class take $k$ arbitrarily large with
$$
                         y+3^P k\equiv-1\pmod{2^H}.
$$
This is possible by coprimality. We can choose $H$ and the representative separately for every $j,h$. We use this choice only to count prefixes. It does not change their legality or impose a density cost.

* From the cut to the target every lifted site is at least $n-b$. This follows by applying $D\ge1$ to each shorter reverse word, including the empty word.
* Before the cut in forward order the same formula for $x'$ applies with the appropriate partial gain $g_i$. Since $g_i\le3D'/2$, these sites are at least $2(n-b-5)/3$.
* After the common target there are at least $H$ consecutive odd steps by the congruence. Each increases the site.

Thus (3) applies with $V=1+|I|$ to **all** these prefixes, even if they reach the target quickly. The count is $O(L(1+\log^+ L)^2 V^\sigma)$.

For a continuing prefix the conditional expected number of completions is at most $L^{-2}$. Indeed the remaining ternary digits are uniform since increasing $k$ by $3^j$ changes $x'$ by $2^{\ell'+r}$. Apply the first-crossing upper bound with barrier $L$. For a finished prefix use 1. At fixed $j$ all terminal values of $L$ equal the unique $\lambda\in[2/3,1)$ supplied by the conditioning word, and larger possibilities are $2^s\lambda$ for $s\ge1$. The total conditional bound is $O(V^\sigma)$ by summability of $(1+s)^2/2^s$. Count unequal odd counts in both orders to obtain
$$
           \mathbb E N^2\ll V^\sigma\mathbb E N.
$$
Cauchy–Schwarz gives (1). One can first do the pair count on finite lists, then increase them, using the bounded-clock density limit as in Note 130.

## 4. The width of all cuts

On the reverse path to $w$ write $w_i$ for the site, $a_i$ for the gain from $y$ and $D_i=G/a_i$. Across an odd inverse the product $a_i w_i$ drops by $a_i/3$. It is unchanged on doubling. Thus
$$
               B-w/D=\frac13\sum_{\rm odd\ inverse} 1/D_i.           \tag{4}
$$
Each summand before division by 3 is at most 1 by the preliminary test and at most $B/w_i$ by the same product identity. This proves the first two claims of (2).

**Packing a simple segment.** In a finite forward segment with distinct departures, the number of departures through height $X$ is $O(X^\sigma)$ uniformly in its length. Here is the endpoint detail extending [Note 134 §2](134-reverse-laps.md). For $X\ge2$ ignore the last $\lceil(1/d+C+2)\log X\rceil$ departures. For every earlier site at most $X$, its global minimum of tilted height occurs within $(\log X)/d$ steps. The minimizing site $v$ qualifies for the full-duration test of Note 126 at $s=\lfloor\log v\rfloor$. The date attaining it is still among the listed departures and the site appears at most once. For each $v$ there are $O(1+\log(X/v))$ possible starting dates. Sum over octaves exactly as in Note 134. The ignored tail costs $O(\log X)$.

If $y$ is nonperiodic then all departures on a cut path are distinct. Sum $\min(1,B/w_i)$ through $B$, then on successive doubling intervals, using the packing bound. This gives $O(B^\sigma)$ and completes (2).

If $y$ is periodic, let its odd count be $k_0$ and its gain per lap be $q<1$. Strip the complete reverse laps from the beginning of a cut. There are at most $\lfloor P/k_0\rfloor$ such laps. After stripping there are distinct departures, since any earlier repetition would force another full lap at the target. The product identity and the same packing bound give
$$
 U\ll B(1-q^{\lfloor P/k_0\rfloor})+ B^\sigma .
$$

## 5. An estimate shared by all possible escapes

Use the selected start $b$ and limiting normalized height $W$ of [Note 131](131-offsets.md) for each escaping component $E$. Put
$$
 A_E=\sup_{x\in E}\sum_{i\ge0,\ T^i x\ {\rm odd}}1/T^i x,\qquad
 Z_E=\sup_{R,t:\,p_{R,t}(b)>0}\frac{S_{R,t}}{p_{R,t}(b)}
$$
with $S_{R,t}=S$ as above and empty supremum zero. Then
$$
       Z_E\ll (1+W(b)A_E)^\sigma,\qquad
       \sum_{E:\,b\ge m}\frac{Z_E^{1/\sigma}}b\ll m^{-\delta}.        \tag{5}
$$
In particular $Z_E\ll b^{\sigma^2}$. All individual bounds persist on letting $t$ increase to infinity at fixed $R$.

Indeed $D=W(w)/W(b)$ on a cut, $B\le W(b)$, and $W(w)/w\le e^{A_E/3}$. Consequently $B-w/D\le W(b)A_E/3$. Use (1) for the first claim. The selected start is odd, since halving an even start reduces $W$. Hence $A_E\ge1/b$ and $W(b)\le2^{48}b$.

Choose a single forward path in each of finitely many such components. All its sites are at least $m/2^{48}$ by minimality of $W(b)$ and Note 114. The paths are mutually disjoint and $T$ is injective on their union. The periodic-site counting argument of Note 134 §2 uses only forward invariance and injectivity, so it bounds the number of sites through $X$ on this entire union by $O(X^\sigma)$. Summing reciprocals from $m/2^{48}$ upwards gives $O(m^{-\delta})$. Taking suprema on the finite selection and then increasing the selection proves (5).

## 6. Exact checks

The width in (4) has a finite computation. Let $M_r(s)$ maximize the sum of full gains divided by 3 at odd inverses, up to and including odd inverse $r$. Start with $M_0=0$. At a positive input $s$,
$$
   M_r(s)=\max_\ell
       \frac{1+3M_{r-1}((2^\ell s-1)/3)}{2^\ell}.
$$
Use $1\le\ell\le2\cdot3^{r-1}$, require integrality and omit nonexistent continuations. Absence of all choices means no cut. By induction the value depends only on $s\bmod3^r$. Adding a whole doubling period keeps the same residue for the next level and lowers the score, proving sufficiency of the finite range. Thus $U=1+M_P(y)/G$ when there are cuts.

Run **node collatz/checks/overlap.js**. The script checks this recurrence against the alternative first-step identities on 1,092 states through six ternary digits. It also checks ten short experiments through $t+14$ steps, with at most six additional odd inverses. It tests prefixes that can still cross by that deadline under the all-odd upper bound and meet the partial gain budget. For each group it constructs representatives with 24 extra odd steps after the meeting, checks the predicted interval and replays the forward route. All 2,277 prefixes in 2,160 groups passed. There were 171 terminal crossings. The largest group had four distinct prefixes.

The checks cover the arithmetic and examples. The translated high-path input makes the asymptotic constants ineffective, and these estimates still permit the summable visitor probabilities required for an escape. No solution or formal verification is claimed.
