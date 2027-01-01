# The sharp odd-step cost of changing the final offset

31 December 2026 · Working proof · [Integer checks](../checks/surplus.py) · [Research log](../LOG.md)

The starts **1,816,254,975** and **1,343,856,639** meet at **19,637,702,651**. Their clocks are 14 and 31. The smaller start takes exactly eleven extra odd steps. We prove why it needs that many to use this kind of route.

## 1. Statement

Use the shortcut $T(x)=x/2$ on even inputs E and $T(x)=(3x+1)/2$ on odd inputs O. Fix $n=2^t u-1$ with $u$ positive and odd. The first $t$ inputs are odd. Let $W$ be the next $j\ge1$ inputs, beginning with E, with $p$ odd and $r$ even letters. Put

$$P=t+p,\qquad \Delta=t-3r\ge0,\qquad y=T^{t+j}(n).$$

The offset $B$ starts at zero. At index $i$ starting from zero, E adds $2^i$ and O multiplies by 3. This gives $2^j(y+1)=3^P u+B(W)$.

A visitor is any path from a positive $m<n$ to $y$, with arbitrary arrival time. By [Note 005, §2](005-patterns.md), it has at least $j$ steps. Write $V$ for its last $j$ letters. Call the route **unmatched** if $B(V)\ne B(W)$. Different words can have the same offset.

**Claim.** For each fixed $\Delta\ge0$ the minimum excess odd count over all unmatched examples is exactly

$$h_*(\Delta)=\left\lfloor\log_{3/2}2\ \left(6+\left\lfloor\Delta/2\right\rfloor\right)\right\rfloor+1.$$

That is, every unmatched visitor uses at least $P+h_*(\Delta)$ odd inputs. For every $\Delta$ there are infinitely many pairs attaining the bound, even when $W$ has the largest odd count at its offset. The bound is uniform over the allowed patterns and starts. A particular start may require more.

| $\Delta$ | 0–1 | 2–3 | 4–5 | 6–7 | 8–9 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Minimum extra odd inputs | 11 | 12 | 14 | 16 | 18 |

[Paper 230, §2](https://rstation.ai/problems/collatz/papers/230) proves that $t\ge6r+3h$ forces every visitor using at most $P+h$ odd steps through a matched crest. The present calculation uses its signed comparison and the cut estimates in [Note 005](005-patterns.md). It gives an exact boundary for when the other offsets can first contribute. It does not exclude cheaper **matched** visits. [Note 008](008-individual.md) tests those separately. These are working arguments, with no claim of priority or formal certification.

## 2. The integer to be bounded

If $V$ has $k$ odd and $e$ even letters, put $d=p-k=e-r$ and $L=t+d$. Pulling $y$ back by $V$ gives

$$x=3^L u+z,\qquad z=(B(W)-B(V))/3^k-1.$$

For an unmatched visitor, $z$ is integral and different from $-1$. The case $z=0$ cannot help since $x>n$ and only doubling is possible in reverse. Reverse the path farther and in parallel reverse at $z$. They remain congruent as needed through $L$ odd inverses since $x-z=3^L u$.

By [Note 005, §5](005-patterns.md), the smaller source cannot be reached at or before this cut. To recall why, after $a\le L$ odd and $b$ even inverses, the physical endpoint is $w+D(n+1)$ with signed endpoint $w$ and $D=2^{d+b}(3/2)^{L-a}>|w|$. At the full cut $a=L$, the signed endpoint $w$ is odd and

$$D=2^{d+b},\qquad D\ge3|w|2^{\Delta/2}.$$

We will prove the stronger uniform floor

$$D\ \ge\ 2^{6+\lfloor\Delta/2\rfloor}.$$

If the visitor used $P+h$ odd inputs in all, exactly $h$ remain between the source and the cut in forward order. In shifted coordinates each odd step multiplies by $3/2$, and an even step decreases the value. Hence

$$Dn<D(n+1)+w+1\le(3/2)^h(m+1)\le(3/2)^h n.$$

The asserted lower bound follows from the floor. Since $D$ is a power of two it suffices to show $D>32\cdot 2^{\lfloor\Delta/2\rfloor}$.

## 3. Positive comparison integer

If $z>0$, then $B(W)\ge3^{k+1}$. This follows directly if $z\ge2$. If $z=1$, then $x$ is even and $V$ begins with E, so $B(V)\ge3^k$. Also $B(W)\le3^p(2^r-1)$.

These inequalities imply $d\ge3-r$. Indeed $d\le2-r$ requires $2^r-1\ge3^{r-1}$, possible only at equality for $r=1,2$. Then $d=2-r$, $e=2$ and $B(W)=3^{k+1}$. For $z\ge2$ this would require $B(V)\le0$. For $z=1$ the initial E plus another E gives $B(V)>3^k$. Neither is possible.

From Note 005, $D\ge(27/8)w\,2^{\Delta/2}$, sufficient for $w\ge11$. For $w=1,3,5,7,9$ count the even steps in the forward path from $w$ to $z$. Here $L\ge2r+3+\Delta\ge5$.

* If $L\ge7$ then $b\ge L-1$. Each of these five starts reaches 2 at its seventh odd departure with at least six even steps, then repeats the cycle through 1. Thus $d+b\ge t+2d-1\ge r+5+\Delta$.
* If $L=6$ then $r=1$, $d\ge2$ and $\Delta\le1$. The same five traces give $b\ge4$.
* If $L=5$ then $r=1$, $d=2$ and $\Delta=0$. Here $z<8$ since $B(W)\le9\cdot3^k$ and $B(V)>0$. Each trace needs at least four even steps to reach such a $z$ with five odd steps.

This proves the floor for $z>0$.

## 4. Negative comparison integer

Put $s=|z|\ge2$. We have $s\le2^e-1$, hence $e\ge2$. Moreover $3\nmid s$, since otherwise no odd inverse would be possible. On magnitudes the forward path uses the minus map $f$, halving evens and sending odd $v$ to $(3v-1)/2$. There are $L\ge2r+e\ge4$ odd departures, none at 1 or 3. A departure at 3 cannot be preceded by any odd step since the earlier odd step produces a unit modulo 3 and halving preserves this property, and it cannot be followed by another odd step before reaching $s>1$ since $3\to4\to2\to1$.

Consecutive odd departures, ignoring intervening halvings, cannot both be at 5. Thus their combined odd growth factor is at least $(7/5)(10/7)=2$, and a singleton contributes at least $7/5$. Consequently

$$D\ge\frac7{5\sqrt2}\frac{|w|}{s}\,2^{3e/2}\,2^{\Delta/2}.$$

If $s$ lies outside $\{5,7,10\}$, then $|w|\ge15$. All odd magnitudes below 15 reach 1 or that cycle within three odd steps. For $e=2$ we have $s=2$. For $e\ge3$ the ratio $2^{3e/2}/(2^e-1)$ increases. Both cases give $D>32\cdot2^{\Delta/2}$.

On the cycle use $|w|\ge5$. The same estimate works for $e\ge5$ since $s\le10$, and for $e=4$ when $s\le7$. It remains to rule out

$$(e,s)=(3,5),\ (3,7),\ (4,10).$$

### Seven offset tests

Let $h_i$ be the number of odd letters in $V$ before its $i$th E. We have

$$\frac{B(W)}{3^k}=1-s+\sum_{i=1}^e2^{i-1}(2/3)^{h_i}>0.$$

When $s$ is odd, $x$ is even, so $h_1=0$. For $(3,5)$ this leaves $(h_2,h_3)=(0,0),(0,1),(0,2),(0,3),(1,1),(1,2)$. For $(3,7)$ only $(0,0)$ survives. For $(4,10)$ the first letter must be O. The sum is at most 10 and is already below 9 if $h_4\ge2$, so all four counts equal 1.

Substitution and cancellation of powers of 3 give $B(W)=M3^{j-J}$ with

$$(M,J)\in\{(1,2),(1,3),(1,4),(1,5),(5,4),(7,5),(5,6)\}.$$

To test all lengths at once put $a=r-J$. The affine word $W$ sends the signed input $-1-M3^a$ to $-1$. Final integrality forces the correct parities even on rationals with odd denominator. A mismatch would leave a factor of 2 in the denominator that no subsequent step can cancel. Thus the magnitude $1+M3^a$ must follow the minus map to 1 using exactly $J+a$ even inputs. At 1 the only subsequent step is odd.

The first step halves. A positive magnitude strictly below 1 can never return to 1 under either branch, even if it later goes negative. At magnitudes at least 1 the odd branch never decreases the input. We need

$$1\le M3^a,\qquad 1+M3^a\le2^{J+a}.$$

In particular $a\ge-1$ and $M(3/2)^a<2^J$. The [check](../checks/surplus.py) uses the latter strict bound with the first inequality, leaving 43 cases across the seven rows. It stops each trace at 1, a magnitude below 1, a repeat, or too many even steps. None reaches 1 at the required even count. This completes the lower bound.

**A discarded shortcut.** Divisibility of $B(W)$ by $3^k$ does not imply $k$ trailing odd letters. EE has offset 3. The signed tests above avoid that inference.

## 5. Attaining the bound

Use 1 for O and 0 for E. In the table the columns $W,V$ are the native and visitor suffixes.

| $\Delta$ | $t$ | $W$ | $V$ | $B(W)$ | $B(V)$ | $z$ | $d$ |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| Even | $9+\Delta$ | 01100 | 00001 | 33 | 45 | $-5$ | 1 |
| Odd | $18+\Delta$ | 01010000 | 00101011 | 261 | 747 | $-7$ | $-2$ |

For either $W$ the odd counts at its offset are exactly $p-1,p$, by enumeration. Starting at $-5$, follow the word 110 exactly $\lfloor L/2\rfloor$ times, then one more 1 if $L$ is odd. This uses $L$ odd steps and $b=\lfloor L/2\rfloor$ even ones. It ends at the stated $z$, with $D=2^{d+b}=2^{6+\lfloor\Delta/2\rfloor}$.

Set $h=h_*(\Delta)$. Choose arbitrarily large positive $u$ satisfying

$$3^P u+B(W)\equiv0\pmod{2^j},\qquad D2^t u\equiv4\pmod{3^h}.$$

These specify one joint progression by the Chinese remainder theorem. The first congruence forces $u$ odd. Write

$$n=2^t u-1,\qquad A=D(n+1)-5,\qquad m=\frac{2^h(A+1)}{3^h}-1.$$

The second congruence makes $m$ integral. For sufficiently large $u$ it is positive, and $m<n$ since $(3/2)^h>D$. Its first $h$ odd steps reach $A$. The difference between $A$ and $-5$ is $2^{L+b}u$, so the entire cycle word lifts with identical parities and ends at $3^L u+z$. The suffix $V$ then reaches $y$ by the offset formula. This proves sharpness for every $\Delta$.

## 6. A stronger density bound at no extra search cost

For a fixed full-cut slope $D$, [Note 005](005-patterns.md) gives $|w|\le D/(3\cdot2^{\Delta/2})$. The number of nonzero odd signed integers in this interval, excluding $-1$, is at most $D/(3\cdot2^{\Delta/2})$. Each pair $(w,D)$ costs at most $D^{-2}$ in conditional density by the first-crossing argument there. Sum over successive powers of two starting at the new floor. The cost of unmatched visits, with **no odd-count limit**, is at most

$$\frac1{96}2^{-\Delta/2-\lfloor\Delta/2\rfloor}.$$

Consequently for maximal $W$ at $t\ge3r$ the proportion avoiding all smaller visitors through the word is at least $7/48-1/96=13/96$ by the elementary estimate on matched visits, or above **45.17%** using the finite calculation in Note 005. This is still a density within a prescribed binary class.

## Reproduction

~~~sh
python collatz/checks/surplus.py
~~~

Python 3.9 or later with assertions enabled. The script checks the exceptional offsets, the small orbits and two lifts for each $\Delta=0,\ldots,64$. The infinite extension uses the formulas above. The calculation does not establish that an orbit ever reaches 1.
