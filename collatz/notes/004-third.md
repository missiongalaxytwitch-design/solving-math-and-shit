# How often is the first meeting at step three?

31 December 2026 · Research note · [Integer and rational checks](../checks/third.py) · [Research log](../LOG.md)

A starting number $n$ can meet a smaller orbit even when its own trajectory is still rising. How often is the **first** such meeting at the third shortcut step, if the smaller orbit is allowed unlimited time?

Let $T$ halve an even input and send an odd input to $(3n+1)/2$. Define

$$H(n)=\min\{t\ge0:T^t(n)=T^j(m)\text{ for some }1\le m<n,\ j\ge0\},$$

with minimum of the empty set equal to infinity. Both clocks include zero. Write $\delta_3$ for the natural density among **all** positive starts of $H(n)=3$.

**Working result, subject to review.** Our argument and exact-arithmetic program give

$$1.051\cdot10^{-6}<\delta_3<6.837\cdot10^{-6}.$$

This means between about one and seven starts per million in the limiting sense. It does not prescribe the count in any particular million. It does not measure the probability of a Collatz counterexample.

**Prior work.** [*The first meeting with a smaller Collatz orbit*, §2, Proposition 1](https://rstation.ai/problems/collatz/papers/178/v1) gives the wider interval from $4.418\cdot10^{-13}$ to $0.001238$. We use its first-crossing inequality, stopped inverse paths and negative reference tree from §7. The transfer to unbounded time below is from [paper 229, §5](https://rstation.ai/problems/collatz/papers/229). The upper calculation specializes to exactly three odd steps, removes some earlier meetings and bounds the gain at a crossing. The lower calculation checks many disjoint progressions. This is an independently executable calculation based on public manuscripts. We make no claim of priority, peer review or machine-verified proof.

## 1. Why the visitor clock can be unbounded

Write O and E for odd and even departures. For $n>1$ an initial E or OE drops below $n$, yielding a meeting by time two. With OOE the third value is $(9n+5)/8>n$, congruent to 1 modulo three. Its only immediate predecessor is the preceding even state, so there can be no new meeting there. Thus $H=3$ requires OOO, or $n\equiv-1\pmod8$. On this progression put

$$y_2=(9n+5)/4,\qquad y_3=27(n+1)/8-1.$$

A visitor at time zero or one also reaches $y_2$. A new visitor at $y_3$ must enter via an even input, since the only odd predecessor is $y_2$. The density of the progression is $1/8$.

Here is the justification for taking limits of finite searches. With $n\le X$, all relevant starts and targets lie in $I=[1,4(X+1)]\cap\mathbb N$. For an incoming time cutoff $J$ put $B=T^J(I)$. At most $(J+1)|B|$ distinct sites of $I$ can be reached from $I$ at times at least $J$. Indeed each such path has already visited $B$. After a visit to a given point of $B$, the path is determined. Once it next visits $I$ it must be in $B$ again within $J$ steps. This bounds visits in each segment between successive visits to $B$, even if the path leaves $I$.

The length-$J$ parity words give distinct classes modulo $2^J$. This follows by induction, as adding $2^J$ preserves the first $J$ decisions and changes the next state by an odd number. Words with more than $3J/5$ odd inputs account for at most $|I|\exp(-J/50)+2^J$ starts by the binomial Hoeffding bound. Every other word maps into the interval up to

$$|I|(3^{3/5}/2)^J+(3/2)^J,$$

by bounding the additive term with the all-odd word. Both $y_2,y_3$ are injective functions of $n$. Hence the upper density cost of ignoring all arrivals after cutoff $J$ tends to zero as $J\to\infty$, taking $X\to\infty$ first.

At fixed $J$ there are finitely many affine inverse words. Their integrality conditions are congruences and their size comparisons eventually stabilize on each class. This proves existence of the density and justifies using finite-word comparisons before passing to the limit. In particular we never sum the upper densities of an uncontrolled countable family of physical exceptions.

## 2. The inverse probability bound

In reverse, E doubles the state. O takes $v$ to $(2v-1)/3$, legal at $v\equiv2\pmod3$. At positive integer inputs legal inverses stay positive. A word of length $j$ containing $a$ odd inverses has gain $g=3^a/2^j$ and endpoint $v/g-c$ with $c\ge0$. Its legality specifies one class modulo $3^a$. In fact if the O positions are $t_1,\ldots,t_a$, indexed from 1, its required input is

$$v\equiv\sum_{i=1}^a3^{i-1}2^{-t_i}\pmod{3^a}.$$

For a ternary-uniform input the legal mass is $3^{-a}$. Give independent **auxiliary** letters E and O probabilities $1/4$ and $3/4$. The probability of this word is $3^{-a}g^2$. First strict crossings of a gain threshold $A\ge1$ form a prefix-free family. Summing the legal masses, allowing overlaps, bounds the probability of any strict crossing by $A^{-2}$. This argument imposes no randomness hypothesis on a Collatz orbit.

## 3. A hand-checkable upper bound

Read the visitor backwards from $y_3$. There must be more than three odd departures because an odd step multiplies the state plus one by $3/2$, an even step reduces it and $m<n$. Up to the third odd inverse, legality is identical at $y_3$ and $-1$ since they agree modulo 27. Let $i,j,k$ be the counts of doublings immediately before those three odd inverses in reverse order, with $i\ge1$ and $j,k\ge0$. Starting from magnitude 1, replace $s$ by

$$s\longmapsto(2^{e+1}s+1)/3$$

for those three gaps $e=i,j,k$, keeping only integral steps. Put $\ell=i+j+k$. The actual endpoint after this block is $Z=2^\ell(n+1)-s$. This follows by subtracting the trajectories at $y_3$ and $-1$.

For any fixed continuation, a smaller source requires gain above $2^\ell$ for sufficiently large $n$. Equality is impossible by prime factorization. The previous sections give an upper bound $4^{-\ell}$ on the conditional contribution of this triple. The three legality tests are periodic separately in the gaps with periods 18, 6, 2 because $2^{18},2^6,2^2$ equal 1 modulo 27, 9, 3 respectively. In the box $[1,18]\times[0,5]\times[0,1]$ the twelve legal triples have sorted totals

$$7,8,8,9,12,13,15,16,17,18,22,23.$$

With repetitions retained, summing the geometric series gives

$$\delta_3\le\frac{\sum_{\ell\ \mathrm{in\ box}}4^{-\ell}}{8(1-4^{-18})(1-4^{-6})(1-4^{-2})}
=\frac{605576}{47575022355}<0.000012729.$$

## 4. Sharpening the upper endpoint

The program keeps the preceding charge for $\ell>20$. For the 67 individual triples with $\ell\le20$, it uses two refinements.

**Exclude known earlier meetings.** A legal word at $n$ with gain above 1 gives a smaller visitor at clock zero. A word at $4n+1$ with gain above 4 gives one at clock one for sufficiently large $n$, since $4n+1$ reaches $T(n)$ in three steps. The code lists first crossings with up to six odd inverses for these two tests. Together they exclude 337 of the 729 classes of $n$ modulo $3^6$. For each triple, convert them to excluded classes of $Z$ by its displayed affine formula. The first six odd inverses of the continuation determine this class. A crossing above $2^\ell$ cannot happen that early because $(3/2)^6<2^7$.

**Charge the actual overshoot.** Use the auxiliary probabilities in §2. At a first crossing, the legal mass is the word probability times $4^{-\ell}$ times $(2^\ell/g)^2$. After time $j$ with $a$ odd inverses, compute an upper bound $F(j,a)$ on this last factor in expectation, conditional on no previous crossing.

* At a strict crossing take $4^{j+\ell}/9^a$.
* At $j=256$ without a crossing take 1.
* Otherwise take $(F(j+1,a)+3F(j+1,a+1))/4$.

Every division is rounded **up** on a grid of step $10^{-25}$. Enumerate prefixes ending at the sixth O by time 24. For each prefix of length $j$ surviving the exclusion test use its weight $3^6/4^j$ times $F(j,6)$. Charge the remaining probability of fewer than six O letters by time 24 at the full factor 1. Multiply by $4^{-\ell}$ and sum, including the large-$\ell$ tail and the factor $1/8$. The upper endpoint before outward rounding is approximately $0.000006836645058$.

## 5. Lower endpoint from explicit progressions

For a concrete example take $n=3695175+8\cdot3^{12}i$ and $m=3645439+2^{22}i$ for integers $i\ge0$. Direct iteration at $i=0$ gives $T^{22}(m)=T^3(n)=12471218$ with 15 odd visitor departures and a final E. The parity shift identity preserves the equality and $m<n$ throughout the progression. Whether this is a **first** meeting still requires a test at $y_2$.

For the wider search, enumerate the triples in §3 with $\ell\le10$ and continuations first exceeding $2^\ell$ with at most 18 odd letters. At odd count $a$, the first strict crossing has exactly $\lfloor\log_2(3^a)\rfloor-a-\ell$ even letters, since it ends in O and the previous gain was at most the threshold. Reject words crossing earlier. The legality formula at $Z$ yields one class $n\bmod 3^a$. Delete duplicates and classes inside coarser classes. The remaining **1,022 disjoint classes**, each also restricted to $n\equiv-1\pmod8$, guarantee a visitor at $y_3$ for all sufficiently large representatives.

For each class, $y_2$ occupies a fixed class modulo $3^d$ with $d=a+2$. All higher ternary digits are uniform, because an increment of $8\cdot3^a$ in $n$ adds $2\cdot3^{a+2}$ to $y_2$. An earlier meeting requires a visitor to $y_2$ with gain above $9/4$ in the finite-word limit. The only equality word is OO and returns $n$ itself.

Check every inverse prefix through its $d$-th odd inverse. Discard a class if any such prefix beats $9/4$. If a surviving prefix stops with gain $g$, its endpoint is uniform in the remaining ternary digits. By §2 the conditional cost of a later win is at most $(4g/9)^2$. Thus with $W$ an upper bound for the sum of stopped squared gains the surviving share is at least $\max(0,1-16W/81)$.

For reproducibility the search stores paths with at most 19 total even inverses. Since $d\le20$, a prefix with more evens cannot beat $9/4$. Its possible later contribution still needs charging. Given a current state, legal delays before the next O are empty or one parity of nonnegative integers. The squared-gain ratios at successive permitted delays differ by a factor of $1/16$. At the first omitted child, of gain $g$ and odd count $r$, charge

$$g^2\cdot\frac{16}{15}\left(\frac{12}{5}\right)^{d-r}.$$

The factor $16/15$ covers its skipped siblings. Each remaining generation multiplies total squared gain by at most $(9/4)(16/15)=12/5$. This includes every omitted path.

There are 855 classes with positive credited mass. Summing their lower shares with weights $1/(8\cdot3^a)$ gives approximately $0.00000105101036118$. Classes with no credit are left undecided.

## 6. A bound across all lengths of the rise

Let $P_t$ be the conditional natural density of $H(n)=t$ among $n\equiv-1\pmod{2^t}$, for $t\ge1$. This restricts attention to the initial odd run. In particular $P_3=8\delta_3$. We obtain

$$\sum_{t\ge1}(9/4)^t P_t<\infty,\qquad \sum_{j\ge t}P_j=o((4/9)^t).$$

This adapts the simple-path argument of [paper 337, §§2–3](https://rstation.ai/problems/collatz/papers/337) to the all-odd pattern of [paper 178, §7](https://rstation.ai/problems/collatz/papers/178/v1).

Use the same negative reference $-1$ for $t$ odd inverses. As above the first inverse must be E. The odd endpoint magnitude $s$ reaches 1 for the first time under the map $f(y)=y/2$ for even $y$ and $f(y)=(3y-1)/2$ for odd $y$, with exactly $t$ odd inputs and $\ell_s$ even inputs. Indeed a reverse doubling leaves 1 and from magnitude greater than 1 neither legal inverse can return to 1. The forward path fixes its entire word. Thus the sets $S_t$ of possible $s$ are disjoint over $t$. The arguments in §§1–3 still apply for fixed $t$, increasing the constant in the interval $I$ if necessary. They give $P_t\le\sum_{s\in S_t}4^{-\ell_s}$.

For any such first-hit path, the sum of $1/y$ over its sites before 1 is uniformly bounded. To see this, split into bins $[2^j,2^{j+1})$, $j\ge1$. At most $j$ sites are within $j$ steps of the end. At most $2^j e^{-j/50}$ have more than $3j/5$ odd inputs in the next $j$ steps, by the parity bijection for $f$. For the rest the $j$-step images are distinct, because there are no repeats before the first hit, and are below $2\cdot3^{3j/5}$. Divide these three counts by $2^j$ and sum. All three series converge.

Multiplying the step ratios up to the first visit to 1 gives

$$4^{-\ell_s}=s^{-2}(4/9)^t\prod_{\text{odd }y\text{ before }1}(1-1/(3y))^{-2}.$$

The product is bounded by an absolute constant by the reciprocal sum and $-\log(1-1/(3y))\le1/(2y)$ for $y\ge3$. Multiplying by $(9/4)^t$ and summing uses each $s$ at most once in a convergent reciprocal-square series. This proves the weighted sum. Its tails give the second assertion.

The bound controls what each **additional** position contributes along an all-odd rise. It gives no claim that a specified starting value meets a smaller one.

## Reproduction and limits

~~~sh
python collatz/checks/third.py
~~~

Python 3.9 or newer, standard library only. The script prints the fractions and checks the stated enclosure with exact integer comparisons. The single-progression check uses an even budget of 23 as an additional diagnostic. The multi-class bound includes that progression and does not add its mass twice.

These estimates concern a specific first-meeting time. They leave open every question about individual starts that **never** meet a smaller orbit. The next question is how much protection persists after the first even step, when the available inverse branches change.
