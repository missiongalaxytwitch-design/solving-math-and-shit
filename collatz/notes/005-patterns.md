# Which patterns force a meeting after the first even step?

31 December 2026 · Working proof · [Pattern check](../checks/offsets.py) · [Density check](../checks/shift_bounds.py) · [Log](../LOG.md)

A smaller positive integer may visit a point on our trajectory thousands of steps later. Can we tell from a finite string of odd and even inputs whether **every** start with that string has such a visitor?

For an initial run of $t$ odd inputs followed by a word with at most $t/3$ even inputs, we get a finite test. It allows **any number of additional odd inputs**. If the test does not force a visitor, more than 36.7% of the starts with that pattern avoid all smaller visitors through its end. This is a conditional natural density, with the pattern fixed before the limit. The proof without the numerical calculation gives more than 5%.

This is a limitation of one way to attack Collatz. Even an arbitrarily long delay is compatible with eventual convergence. The result is unrefereed. We make no priority claim.

## 1. Statement and examples

Use the shortcut map $T$, writing E for $x\mapsto x/2$ at an even input and O for $x\mapsto(3x+1)/2$ at an odd one. Let $H(n)$ be the first clock on the path of $n$ whose value belongs to the forward orbit of any positive $m<n$. Both clocks may be zero. If there is no meeting put $H(n)=\infty$. A least counterexample to Collatz would have $H(n)=\infty$.

Fix a nonempty word $W$ starting with E, of length $j$, with $p$ letters O and $r$ letters E. Write $[O^t W]$ for the class of positive starts producing the indicated inputs. Compute the offset $B$ from zero by scanning a word from left to right. At position $i$, starting with index zero, multiply by three for O or add $2^i$ for E.

**Test.** Among all length-$j$ words with offset $B(W)$, find the largest odd count $k$. Call $W$ maximal if $k=p$.

**Claim.** Assume $t\ge3r$.

* If $k>p$, every start in the class has $H(n)\le t+j$.
* If $W$ is maximal, the conditional natural density $S_t(W)$ of $H(n)>t+j$ in this class satisfies

$$S_t(W)\ \ge\ \frac7{48}-\frac{41}{432}2^{3r-t}\ \ge\ \frac{11}{216}.$$

The integer calculation in §6 replaces $7/48$ by $0.4622$, giving $S_t(W)>0.367$ throughout the stated range.

**Two steps.** Both EE and EO have offset 3. EE forces a meeting via the smaller start $(n-1)/2$. EO is maximal. In fact for every $t\ge2$, the conditional survival proportion through E is above 51%, while through EO it is below 49.44%. The smaller visitors have no time limit in any of these comparisons.

**Eight steps.** With $0=$ E and $1=$ O, both 01000001 and 01011100 have offset 381. The latter has two more odd letters. The forced meeting uses $(n+1)/4-1$. Among the 128 length-eight continuations beginning with E, 65 force a meeting by this test and 63 are maximal.

**Sources.** [Paper 230, §2](https://rstation.ai/problems/collatz/papers/230) gives the offset test and proves that it captures all small visitors subject to an odd-count allowance and a sufficiently long rise. [Paper 339](https://rstation.ai/problems/collatz/papers/339) uses signed comparison paths to handle unrestricted visitors after a different repeating prefix. [Avitia, paper 484, §§3–4](https://rstation.ai/problems/collatz/papers/484) studies maximal words and the simultaneous tests for visits to shifted crests. The eight-step example appears in [paper 180](https://rstation.ai/problems/collatz/papers/180). Our focus here is the error bound for **each prescribed word** as a function of $t,r$ alone. In particular we cannot afford a separate error for each of its $2^j$ potential competitors.

## 2. The final site

A visitor to any earlier site can follow the given trajectory to the final site. It therefore suffices to test that site. Write

$$n=2^t u-1,\qquad P=t+p,\qquad y=T^{t+j}(n).$$

Here $u$ is odd. The first $t$ steps end at the even crest $3^t u-1$. In shifted coordinates $X=x+1$, the branches become $3X/2$ and $(X+1)/2$. Thus

$$2^j(y+1)=3^P u+B(W).$$

For any word, integrality of its last output forces the correct input parity at each step, by reduction modulo two and induction. Each binary pattern specifies one residue class modulo its corresponding power of two.

No smaller visitor can arrive in fewer than $j$ steps. Each shortcut multiplies the shifted input by at most $3/2$, whereas

$$\frac{y+1}{n+1}\ \ge\ \frac{(3/2)^{t+p}}{2^r}\ >\ (3/2)^{j-1}$$

because $(3/2)^{t+1}>3^r$. Consider the last $j$ letters $V$ of a visitor, with $k$ odd inputs. From now on $k$ denotes the count in that particular word. Put

$$d=p-k,\qquad e=r+d,\qquad L=P-k=t+d=t-r+e.$$

Thus $e$ counts the even letters in $V$ and $L>0$. The site just before $V$ must be

$$x=3^L u+z,\qquad z=\frac{B(W)-B(V)}{3^k}-1\in\mathbb Z.$$

If $z=-1$ this is the crest of $n_d=2^{t+d}u-1$. If also $d<0$ then $0<n_d<n$, and the offset equality makes $V$ legal from this crest. This proves the forced case. Henceforth assume $W$ maximal, so all such matched offsets have $d\ge0$. Other offsets can have either sign of $d$.

## 3. Two facts about densities

The [unbounded-clock argument in Note 004, §§1–2](004-third.md) applies here. For a fixed binary pattern, its endpoint is an injective affine function of $n$. For $n\le X$ the endpoint and all smaller sources lie in an interval of size $O_{t,W}(X)$. The proportion of distinct sites there reachable at clocks beyond $J$ tends to zero as $J$ grows, after taking the upper limit in $X$. At every fixed cutoff there are only finitely many words. We may compare their slopes, discard finitely many exceptions, then let the cutoff increase. This proves existence of $S_t(W)$ and avoids any assumption about the eventual fate of a specific orbit.

A reverse word of length $b$ with $a$ odd inverses has gain $g=3^a/2^b$. In reverse E doubles and O sends $v$ to $(2v-1)/3$ when integral. At a uniformly distributed ternary input, the probability of some legal reverse word with gain strictly above $A\ge1$ is at most $A^{-2}$. Indeed one word has legality probability $3^{-a}$. Weight it by $3^{-a}g^2$, the product measure with O probability $3/4$. First crossings are prefix-free, proving the bound.

The binary class makes $n$ uniform modulo each power of three by the Chinese remainder theorem. At a reverse cut of the form $A(n+1)+w$ with $A$ a power of two with nonnegative exponent, this uniformity persists. Reaching a smaller start from there needs gain above $A$ in the fixed-clock limit, except possibly at equal slope. Prime factorization allows equality only at $A=1$ with the empty inverse. We check this case explicitly below. We never assume independence between different cuts.

## 4. Equal offsets

For a matched crest $3^L u-1$, a visitor with at most $L$ odd steps to the crest cannot start below $n$, by shifted growth from $m+1<n+1$. Reverse a longer visit up to and including the $L$th odd inverse. The same inverses are legal from $-1$ since the actual crest differs by $3^L u$ and each odd inverse consumes one ternary digit. The signed endpoint is $-s$ with $s$ positive and odd.

On magnitudes, use the minus map $f$, which halves evens and sends odd $s$ to $(3s-1)/2$. If $s$ reaches 1, denote its counts of even and odd steps up to the first visit by $\ell_s,a_s$. Include $s=1$ with both counts zero. Since 1 is fixed, an endpoint occurs exactly when $a_s\le L$, padding at 1 with odd steps. Subtracting the signed trajectory from the physical one gives the cut

$$Z=2^{d+\ell_s}(n+1)-s.$$

The empty inverse at slope 1 gives $n$ itself. A strict gain above $2^{d+\ell_s}$ is necessary and sufficient for a smaller visitor through this cut in the finite-word limit. For sufficiency the signed path can be lifted back to the physical crest, since its two inputs differ by a multiple of $2^{L+\ell_s}$. The paired suffix then continues to $y$.

For a lower bound on survival, include all $d\ge0$ and all first-hit $s$, even if the pattern uses fewer. Retain only $n\not\equiv2\pmod3$, of mass $2/3$. When $s=1$, every $2^d(n+1)-1$ is 0 or 1 modulo three, so the first reverse step must double. The cost is at most $\sum_{d\ge0}4^{-d-1}=1/3$, using the unconditional bound on the doubled inputs.

For $s>1$, every odd departure before hitting 1 grows the magnitude by at least $4/3$. There is at least one such departure. Hence $2^{\ell_s}\ge4s/3$. The total cost is less than

$$\sum_{d\ge0}4^{-d}\frac9{16}\sum_{s\ge3,\ s\text{ odd}}s^{-2}<\frac3{16}.$$

Here and below $\sum_{s\ge3,\ s\text{ odd}}s^{-2}<1/4$ follows by telescoping $1/(s^2-1)$. At least $2/3-1/3-3/16=7/48$ survives the equal offsets.

## 5. All other offsets together

Set $\Delta=t-3r$. The essential estimate is that the additional cost of **all** $z\ne-1$ is at most $(41/432)2^{-\Delta}$.

For a word with $k$ odd and $e$ even inputs,

$$0\le B(V)\le3^k(2^e-1).$$

Indeed, divided by $3^k$, each even letter contributes $2^i(2/3)^h$, where $i,h$ are the numbers of earlier even and odd letters. Thus $z>0$ implies $z\le3^d(2^r-1)$, and $z<-1$ implies $|z|\le2^e-1$ since $B(W)>0$. For $z=0$ the physical site $3^L u$ is divisible by three and can only be doubled in reverse. It exceeds $n$ since $3^{t-r}/2^t\ge(9/8)^r$.

Read back from $x=3^L u+z$ and compare with the signed integer $z$. Stop at the source or immediately after $L$ odd inverses, whichever comes first. If we have used $a\le L$ odd and $b$ even inverses, the signed endpoint $w$ is integral, and the physical endpoint is

$$w+D(n+1),\qquad D=2^{d+b}(3/2)^{L-a}.$$

The sign of $w$ is that of $z$. The next estimates exclude a smaller source at or before this cut and bound later arrivals.

**Positive sign.** The forward signed path gives $z\ge w(3/2)^a/2^b$. Consequently

$$\frac D{|w|}\ge\frac{(3/2)^t}{2^r-1}\ge\frac{27}{8}2^{\Delta/2}.$$

For the last step, $(27/8)^r/(2^r-1)$ is minimized at $r=1$ by taking successive ratios.

**Negative sign.** On a path ending at $z<-1$ the magnitudes never touch 1. Adjacent odd departures, ignoring intervening halvings, have combined odd growth at least 2 whenever both magnitudes are at least 5. They cannot both be 5 since 5 goes to 7. For such a pair a lower bound uses the factors $7/5$ and $10/7$. An odd departure at 3 cannot have an earlier odd departure, since the output of the odd branch is nonzero modulo 3 and halving preserves this. It has no later odd departure before the cut since $3\to4\to2\to1$. Pairing the odd factors and allowing a singleton gives

$$|z|\ge c|w|\,2^{a/2-b},\qquad c=\frac4{3\sqrt2}.$$

It follows that

$$\frac D{|w|}\ge c\,2^{\Delta/2}\frac{2^{3e/2}}{|z|}.$$

Here $e\ge2$ and $|z|\le2^e-1$, so this is greater than 1 even at a partial cut. At a full cut $a=L>0$ it is at least $3\cdot2^{\Delta/2}$. Indeed if $e=2$ the option $z=-3$ forbids any odd inverse, leaving $|z|=2$. For $e\ge3$ the ratio $2^{3e/2}/(2^e-1)$ increases, giving at least $64/21$ after multiplication by $c$.

**Counting by the actual cut value.** We have ruled out smaller visitors ending before the full cut. At a full cut $w$ is odd, $w\ne-1$ and $D=2^{d+b}$. All words yielding the same $(w,D)$ require a smaller visitor to the **same value** $D(n+1)+w$. We need charge that test only once. For each $|w|\ge3$ the possible $D$ are powers of two at least $3|w|2^{\Delta/2}$. The geometric sum of $D^{-2}$ over them is at most $4/(27w^2 2^\Delta)$.

For $w=1$ the signed orbit alternates between 1 and 2, giving $b\ge L-1$. Also $2\cdot3^k\le B(W)\le3^p(2^r-1)$, so $d\ge1-r$ and for $r=1$ even $d\ge1$. Hence $d+b\ge t+2d-1\ge\Delta+3$. Summing the costs for this endpoint and both signs of the other odd endpoints gives at most

$$\frac43\left(\frac{4^{-\Delta}}{64}+\frac{2^{-\Delta}}{18}\right)
\le\frac{41}{432}2^{-\Delta}.$$

This proves the claim. The absence of any length factor in this bound is what allows arbitrarily many odd inputs in $W$.

## 6. Replaying the numerical improvement

[The integer check](../checks/shift_bounds.py) adapts the simultaneous calculation in [paper 484, §4](https://rstation.ai/problems/collatz/papers/484). Here are the details needed to audit its use for this bound.

For each $y$ modulo $3^b$, let $M_b$ be the maximum gain through at most $b$ odd inverses, and $Q_b$ the sum of squared gains of paths stopped immediately at odd inverse $b$. Both tables start at 1 for $b=0$. With $v=(2y-1)/3$, omit the $v$ term whenever it is nonintegral. The two recursions are

$$M_b(y)=\max(1,M_b(2y)/2,3M_{b-1}(v)/2),$$

$$Q_b(y)=Q_b(2y)/4+9Q_{b-1}(v)/4.$$

These follow by splitting the first inverse. The first equation uniquely determines the maximum at each rank since the dependence on the same rank contracts by $1/2$ in the sup norm. Any nonnegative upper table satisfying the second with $\ge$ bounds the sum by expansion over finite prefixes. The program checks the first equality and second inequality on **every row** through $b=12$. The scales are $4^b$ and $2^{40}$ respectively.

For a cut $Z=2^h(n+1)-s$, discard a class of $n$ modulo $3^{12}$ if $M_{12}(Z)>2^h$. Otherwise subtract at most $4^{-h}Q_{12}(Z)$ for later crossings. Indeed after the twelfth odd inverse the unexamined ternary digits are uniform for each stopped word. An increment of $3^{12}$ in the input adds a power of two to its stopped output. Sum the deductions on each residue, truncate the remaining credit at zero and average.

For the lower bound include every shift $d\ge0$ with $h=d+\ell_s\le10$. The minus map gives 30 possible $s$ through ten even steps, including 1, and 90 tests. The enumeration is finite because $s\le2^{\ell_s}$ and a run of odd departures from $x>1$ ends after $\nu_2(x-1)$ steps if $x$ is odd. There are at most $2^{\ell-1}$ odd $s$ for each $\ell\ge1$. The cost of larger $\ell$ and omitted shifts for retained $s$ is at most

$$\frac43\left(2^{-11}+30\cdot4^{-11}\right).$$

Of $531441$ ternary residues, $259220$ pass the finite tests. After deductions the certified lower bound is

$$\frac{283201905514922032070663}{612709757329767363772416}>0.4622.$$

**Where the first even step matters.** For $t\ge2$ the site after the first E is above $n$ and is 1 modulo three. Its only immediate predecessor is the crest. Thus the survival density is unchanged from the crest. For the crest alone the same calculation takes just $d=0$, subtracts $2^{-11}$ for omitted roots, and gives a lower bound above $0.5101$.

After EO, the offsets for EO and EE supply both $d=0,1$. To bound survival from above use only the tests with $a_s\le2+d$ and $\ell_s\le10$ at these two shifts. These apply for all $t\ge2$ by §4, independently of the hypothesis $t\ge3r$ in §5. At most $262731$ residues survive, giving an upper bound $262731/531441<0.4944$. Fixing any further binary pattern preserves ternary uniformity. These comparisons are between conditional densities, with no independence hypothesis about adjacent positions.

## 7. A failure outside the range

Can we simply lower the hypothesis to $t\ge2r$? **No.** Take

* $t=24$ and $W=0100110000010000$ with $r=12$,
* $V=0110101101111111$ with 12 odd inputs.

Here $B(W)=67797$. The only other word of length 16 with that offset is 0000110000010000, with three odd inputs against four in $W$. Thus $W$ is maximal. But $B(V)=B(W)+4\cdot3^{12}$ gives $z=-5$. The signed cycle $-5\to-7\to-10\to-5$ has input word 110. Every $n=2^{24}u-1$ in the given class admits the smaller source $n-4$, which follows eight laps of 110 to $3^{16}u-5$ and then follows $V$. The signed cycle and physical start differ by $2^{24}u$, preserving all 24 decisions. The final offset identity verifies the rest.

The first example has $u=7451$ and

$$T^{40}(125007036415)=T^{40}(125007036411)=2600936593352.$$

Increasing both starts by the same nonnegative multiple of $2^{40}$ preserves the meeting. This example does not show that $3r$ is sharp. It singles out the negative cycle of 5 as a reason the naive relaxation fails.

## Reproduction and open question

~~~sh
python collatz/checks/offsets.py
python collatz/checks/shift_bounds.py
~~~

Use Python 3.9 or later with assertions enabled, standard library only. The first program enumerates words through length twelve, then checks the length-sixteen obstruction. The second verifies the rational inequalities. Neither program verifies the analytic proof.

Can this negative cycle still cause a large loss when $r$ grows and the opening run is only a little shorter than $3r$? For the original conjecture we would eventually need a way to control each individual trajectory beyond any prescribed finite window.
