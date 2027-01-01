# A limit of tests for small predecessors

1 January 2027 · Rational cycles and genuine integer segments · [Exact checks](../checks/local-barrier.js) · [Log](../LOG.md)

A potential route to stronger cycle bounds is to look backwards from every site. If an already verified positive integer could reach that site, the entire proposed cycle is excluded. How much can this test achieve when the number of odd steps examined is fixed, even if arbitrarily many halvings are allowed?

We give two constructions. The first closes exactly on **fractions** and can accommodate any fixed modulus. The second uses **positive integers** and closes only modulo the prescribed modulus. Both pass all the predecessor tests of the chosen depth. Neither is a counterexample to Collatz.

## 1. What is sharp, and for which hypotheses?

Write $T(v)=v/2$ at an even input and $T(v)=(3v+1)/2$ at an odd input. For a positive rational with reduced denominator coprime to 6, parity is numerator parity. We use only this domain for actual rational orbits and predecessors. Congruence modulo a number coprime to the denominator has its usual meaning by clearing denominators.

A rise consists of $d\ge1$ odd steps from a local minimum $x$ and is followed by $b\ge1$ even steps to the next minimum $y$. For a floor $F\ge12$ write
$$
    y=\frac{3^d(x+1)-2^d}{2^{d+b}},\qquad
    W(x,d)=\frac F x\left(1-(2/3)^d\right).
$$
Take as local hypotheses $x>F$ at every minimum, and $x>2F+1$ whenever $b\ge2$. The second follows in the integer problem from the alternate route in [Note 135 §1](135-minima.md) if everything through $F$ reaches 1. Call a list **protected through depth $D$** if every positive predecessor of any listed site using at most $D$ odd steps is above $F$. This includes zero steps and places no limit on the even steps.

**Results.**

1. The mean of $W$ on a cycle satisfying the two local hypotheses is at most $97/162$. This is the coefficient of [Hercher's Corollary 17](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf) in the normalization of Note 135.
2. For any fixed positive modulus $N$ and depth $D$, protected rational cycles satisfying both local hypotheses, with denominators coprime to $6N$, can approach this coefficient as $F$ grows. Their least periods can contain arbitrarily many local minima. Even the exact coefficient $F(h\ln2-k\ln3)/m$ approaches the same limit, where $h,k,m$ count shortcut steps, odd steps and minima.
3. For any prescribed number of consecutive pairs of rises, there are protected positive **integer** segments with mean arbitrarily close to $97/162$, satisfying the local hypotheses and ending in the starting class modulo $N$. This works at all sufficiently large floors depending on the accuracy, depth, number of pairs and modulus. The integer endpoints differ.

Thus a uniform improvement requires information beyond the hypotheses in the corresponding construction. In particular, [Note 135](135-minima.md) uses a **specific** floor and integral congruence representatives of controlled size. An integer rise has $2^d\le x+1$. The rational construction below allows very long rises at a comparatively small $x$, and fails this simple integer check. For the classical rational-cycle setting see [Halbeisen and Hungerbühler](https://user.math.uzh.ch/halbeisen/publications/pdf/collatz.pdf). No priority claim is made.

## 2. The upper coefficient

Write $r=F/x$ and $a=(2/3)^d$. Then $W=(1-a)r$ and the next reciprocal is $F/y=2^b ar/(1+W/F)$. Partition a repeated period from the left as follows.

* If $d\le2$ or $b\ge2$, use one term, bounded by $5/9$ or $1/2$ respectively.
* If $d\ge4,\ b=1$, use two terms. Their sum is less than $(1+a)r\le97/81$.
* If $d=3,\ b=1$ and the next descent has length at least two, then $y=(27x+19)/16>2F+1$. Use one term, with $W<19/(32-3/F)\le97/162$.
* In the remaining case $d=3,\ b=1$ and the next descent also has length one. Use three terms. Bound the last two together by $(1+2/3)F/y$. The total is below $19/27+(16/27)(1+2/3)=137/81<3(97/162)$.

An incomplete last block costs at most two terms, negligible on repeating the list. The exact logarithmic coefficient is smaller than the mean by the product formula in Note 135. The difference is at most $1/(2F)$ since $0<W<1$ and $0\le z-\ln(1+z)\le z^2/2$ for $z\ge0$.

## 3. Pairs of rises that approach the upper bound

Use the two successive patterns $(4,1)$ and $(d,b)$, where each pair records odd and then even steps. Here $d>4$, $b$ is odd, and $k=d+4$ is the odd count **of this pair of rises**. The minima are related by
$$
 y=\frac{81x+65}{32},\qquad
 x'=f(x)=\frac{3^k x+97\cdot3^d-32\cdot2^d}{2^{k+b+1}}.
$$
Put $\beta=\log_2(3/2)$ and $u=b+1-\beta k$. If $u>0$, this map is a contraction with slope $\rho=2^{-u}$ and fixed point
$$
            x_*=\frac{97-32(2/3)^d}{81(2^u-1)}.                      \tag{1}
$$
Choose an integer $F\ge12$. We will put the fixed points of several different pairs strictly between $F+4$ and $F+5$. Both local hypotheses then hold on a cycle of such pairs since $y>2F+1$. For $F,d$ tending to infinity and $x$ in this interval,
$$
      \tfrac12(W(x,4)+W(y,d))\ \longrightarrow\
                \tfrac12(65/81+32/81)=97/162.                        \tag{2}
$$

### Choosing exponents

Let $L$ be a common multiple of 4 and of $p-1$ for all primes $p\ge5$ dividing $N$. Let $A$ be an odd multiple of the odd part of $L$ with $A\equiv1\bmod4$. Choose
$$
 D=2n+1,\quad b=3^{2n}A(4j+1),\qquad k\equiv0\bmod L .              \tag{3}
$$
Here $n,j$ are nonnegative integers. Then $b\equiv1\bmod4$ and $2^b\equiv-1\bmod3^D$. For the last identity start with $2\equiv-1\bmod3$ and repeatedly cube, gaining a ternary digit each time, then take an odd power.

Fix any positive number of pairs $r\equiv1\bmod L$. Choose $r$ disjoint open intervals with closures inside
$$
  \left\{u\in(0,\beta L):\quad F+4<\frac{97}{81(2^u-1)}<F+5\right\}.
$$
This open set is nonempty by continuity. We claim that for arbitrarily large **common** $n$ each interval contains a $u$ as in (3), with $j$ bounded in terms of the intervals and $L,A$. Consequently (1) is in the required range for large $n$, $d\ge D$ and all $d$ are comparable to $3^{2n}$. Distinct intervals give distinct $j$, hence distinct $k$ for large $n$ by the spacing of $b$.

Here is the elementary rotation argument. Divide the intervals by $\beta L$ and work modulo one. The possible fractional parts are
$$
         \left\{\frac{3^{2n}A+1}{\beta L}+j\theta_n\right\},\quad
         \theta_n=\left\{\frac{4A\,3^{2n}}{\beta L}\right\}.
$$
Braces mean fractional part. To see this, choose $k/L$ to be the integer part of $(b+1)/(\beta L)$. The numbers $\theta_n$ are irrational by unique factorization and satisfy $\theta_{n+1}=\{9\theta_n\}$.

Choose an integer $Q$ with $1/Q$ smaller than every scaled interval length and set $\eta=1/(20Q^2)$. Infinitely many $\theta_n$ have circle distance at least $\eta$ from every rational of denominator at most $Q$. Otherwise for every large $n$ there is a unique rational $a_n$ of this kind within $\eta$. As distinct such rationals have distance at least $1/Q^2$, the inequality $10\eta<1/Q^2$ forces $a_{n+1}=9a_n$ modulo one. The nonzero distances would then multiply by nine forever, a contradiction.

At an avoiding index the pigeonhole principle gives $1\le q\le Q$ with $\eta\le\|q\theta_n\|\le1/Q$, where the norm is distance to the nearest integer. The upper estimate uses $Q+1$ multiples in $Q$ equal intervals. The lower follows by considering the nearest integer divided by $q$. Taking multiples of this small step through one turn leaves gaps at most $1/Q$ in either orientation. Thus $j\le Q\lceil1/\eta\rceil$ suffices for every interval with any starting translation, as claimed. In particular the depth can satisfy $D=\log_3(\max d_i)+O_{F,N,r}(1)$ with the choices fixed for each $F,N,r$.

### Closing the rational cycle

Each $f_i$ sends the closed interval $[F+4,F+5]$ strictly inside itself since it contracts towards an interior fixed point. The composition has a unique fixed point, and all cyclic starting values $x_i$ lie in the open interval. In particular they are nonintegers.

Put $K=\sum k_i$, $h=\sum(k_i+b_i+1)$. Clearing the affine formulas shows every $x_i$ has denominator dividing
$$
                         H=2^h-3^K>0 .
$$
This is coprime to 6 and to $N$. Indeed for $p\ge5$ dividing $N$ we have $3^K\equiv2^K\equiv1\bmod p$. If $p$ divided $H$, the multiplicative order of 2 modulo $p$ would divide both $L$ and $\sum_i(b_i+1)$. Their gcd is 2, since the sum is 2 modulo 4 and is $r\equiv1$ modulo the odd part of $L$. This would give $p\mid 2^2-1$, impossible.

Every $x_i$ is odd by the numerator of the composed formula, or by reducing the single relation $2^{k_i+b_i+1}x_{i+1}=3^{k_i}x_i+97\cdot3^{d_i}-32\cdot2^{d_i}$ modulo 2. In a single pair the two formulas
$$
      y+1=\frac{2^d(2^b x'+1)}{3^d},\qquad
      x+1=\frac{16(2y+1)}{81}
$$
show that $y$ is odd and the rises have exactly $d$ and 4 odd steps respectively. For $y$ the first relation excludes a factor of 2 in its reduced denominator, and $y=(81x+65)/32$ excludes every denominator factor outside $H$ except possibly 2. The peak heights are $2y$ and $2^b x'$, verifying the descents as well. Since the longest odd run occurs exactly once, the period is primitive and has $2r$ minima.

Finally $2^b x'+1\equiv0\bmod3^D$ since $d\ge D$. By (3) every next $x'$ is congruent to 1 modulo $3^D$. We prove below that this protects every site. The constructed depth can be taken above any requested value. Taking successively larger $F$, with the runs sufficiently long at each stage, proves the coefficient limit by (2).

## 4. Why all short odd-step predecessor tests pass

Consider any one of the constructed pairs, or a genuine integer pair of the same form with $x>F+4$ and $x\equiv1\bmod3^D$. It is enough to treat odd sites $w$. From any even site continue forwards to the next odd site, using no additional odd step. For an incoming path we may discard initial halvings, which only lowers the starting value.

To reach $w$ from the pair start $x$, let $s$ count the odd steps and $l$ the total steps in this prefix. Put $c=3^s/2^l$. Apply its prescribed affine formulas formally to 1 and call the resulting dyadic rational $R$. This is a substitution in the word, with no requirement that 1 has the prescribed parities. We have
$$
 w\equiv R\bmod3^D,\qquad w-R=c(x-1),\qquad
 R+1>(3/2)^s,\qquad R/c<3 .
$$
Indeed on the first rise $l=s$ and $R+1=2(3/2)^s$. On the second $l=s+1$ and $R+1=(89/81)(3/2)^s$, since the first four odd formulas and the halving send 1 formally to $73/16$.

Between odd sites every reverse step is $R_e(v)=(2^e v-1)/3$ for an integer $e\ge1$. Take any legal sequence from $w$ with $j\le D$ such steps. Apply the same formulas to $R$. Each division consumes at most one common ternary digit, so the formal endpoints $n_j$ remain dyadic. Write $S_j=e_1+\cdots+e_j$ and $\lambda_j=2^{S_j}/3^j$. We claim
$$
                     n_j>0,\qquad \lambda_j c\ge1 .                  \tag{4}
$$

* Through $j\le s$ the natural reverse suffix consists of ones with at most one two. At the first deviation the alternative exponent has the same parity as the natural one, by divisibility of $2^e v-1$ by 3 at the common site. Thus it is at least two larger. All later positions together can save at most one. Hence the alternative exponent sum is at least the natural sum. Multiplying the natural inverse slope by $c$ gives the forward slope of the remaining prefix, at least 1. Also $n_j+1\ge(2/3)^j(R+1)>1$ by induction.
* If we reach $j=s>0$, then $S_s\ge l$. The denominator of $R$ divides $2^{l-1}$ since the first formal odd step sends 1 to 2. In $3^s n_s=2^{S_s}R-C$ the integer $C$ is odd by the last subtraction. Hence the dyadic $n_s$ is an odd positive integer. For $s=0$ the initial value is already 1.
* Later legal inverses preserve odd integrality. Starting from 1 the exponent 2 returns to 1 and increases the slope. Every other legal choice reaches at least 5. Starting from an odd integer at least 3, a legal inverse cannot return to 1, since $2^e v=4$ would be required. The new positive odd integer is therefore at least 3. Whenever $n_j\ge3$ we have $3\le n_j<\lambda_j R<3\lambda_j c$ by the affine subtractions.

This proves (4). The actual predecessor is $n_j+\lambda_j(w-R)=n_j+\lambda_j c(x-1)>F$. There is no cap on any individual exponent $e$.

## 5. Closing only modulo $N$ on positive integers

Fix a number $J$ of pairs, a modulus $N$ and a desired depth $D$. Choose a small $0<\eta<1$. Use a **single** rational pair above, with its own auxiliary floor chosen sufficiently large that
$$
                      \rho^J(1+\eta/2)>1 ,
$$
and choose $d$ large enough that $(2/3)^d<\eta$. Its fixed point $x_*$ has denominator coprime to $6N$ and $x_*\equiv1\bmod3^D$. Fix this pair before varying the integer construction's floor $F'$.

Let $n=J(k+b+1)$. For each sufficiently large $F'$ take the least integer $x_0\ge(1+\eta/2)F'$ congruent to $x_*$ modulo $N3^D 2^{n+1}$. The rounding error is bounded independently of $F'$. Each shortcut step uses up at most one power of two in the congruence. Thus all parities through the segment are correct and each pair starts at an integer
$$
           x_i=x_*+\rho^i(x_0-x_*)\equiv x_0\pmod{N3^D}.
$$
For $0\le i\le J$ these values exceed $F'+4$ and are at most $(1+\eta)F'$ once $F'$ is large. In particular $x_J<x_0$ and $x_J\equiv x_0\bmod N$. Apply §4 to all rises and its empty-prefix case to the last site. The local hypotheses hold with $F'$ and each pair's mean approaches $97/162$ as the accuracy is tightened by taking $\eta$ small, the auxiliary floor and $d$ large, then $F'$ large. This makes no assumption that all integers through these artificial floors actually reach 1.

## 6. What was checked

Run **node collatz/checks/local-barrier.js**. The program uses integer numerators over a common denominator and checks run lengths by exact powers of two. It checks inverse trees directly, cutting off a branch only when even the smallest further exponents cannot lower the site to the floor. Indeed $r$ further inverse steps from $v$ give a value at least $(2/3)^r(v+1)-1$. The same bound discards the remainder of a rising run once its current site is high enough. The finite samples check the formulas independently of the rotation proof.

* Six individual rational pairs passed, with inverse depths from 1 through 7 in the sample. At $k=94936,\ b=55533,\ F=54778$ the mean is at least $0.598708$.
* A rational cycle made from five distinct pairs has 256,650 shortcut steps and ten local minima. Its denominator is coprime to 30. Its smallest pair mean exceeds $0.536740$.
* Two genuine integer segments have 3,880 and 105,064 shortcut steps, with floors $2^{4000}$ and $2^{105184}$. The latter returns to its starting residue modulo 455 and passes every predecessor test through three odd steps. Both have pair means of at least $0.592837$. Neither closes as an integer cycle.
* A first trial extending the shorter segment to five pairs with the same 1% initial margin dropped below its floor, ending between 0.999727 and 0.999728 times the floor. This is why the margin condition on $\rho^J$ is needed.

The remaining question is how to combine exact integer closure and size across a full period. A test of the specified bounded depth, even at every site of a modularly closed integer segment, does not impose that global condition.
