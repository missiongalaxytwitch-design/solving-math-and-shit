# How a cycle could get close to the local bound

1 January 2027 · Counting parity words with exceptional rises · [Checks](../checks/weighted-windows.js) · [Log](../LOG.md)

[Note 137](137-local-barrier.md) gives fractions that attain the local cycle bound in the limit, and integer paths of any **fixed** number of rises that come arbitrarily close. For integer cycles we can say more. A cycle approaching that bound would have to combine unusually few local minima with an exceptionally large climb. The counting argument allows arbitrary stretches between the pairs of rises that contribute most to the mean.

## 1. Results

Write $T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$. In one least period of a positive integer cycle let $h$ count steps, $k$ odd steps and $m$ local minima. From minimum $x_i$ take $d_i$ consecutive odd steps followed by $b_i$ even steps to the next minimum.

Fix an integer floor $F\ge2^{16}$. Assume the two local conditions of Note 137,
$$
               x_i>F,\qquad b_i\ge2\ \Longrightarrow\ x_i>2F+1 .
$$
They hold if no start at most $F$ reaches this cycle, by [Note 135 §1](135-minima.md). Write
$$
 M=\lceil\log_2 F\rceil,\quad \theta=\log_2 3,\quad A=97/162,\quad
 W_i=(1-(2/3)^{d_i})F/x_i,\quad
 \varepsilon=A-\frac1m\sum_i W_i .
$$
The exact coefficient $F(h\ln2-k\ln3)/m$ is strictly below $A-\varepsilon$ by the product formula in Note 135.

**Finite count.** With no assumed verification range,
$$
 \boxed{\quad \varepsilon\le 1/40000\quad\Longrightarrow\quad
                m\le 2^{14}(M+1)\,2^{7M/128}.\quad}                 \tag{1}
$$
In this case, for all sufficiently large $F$, some single rise must have more than $F^{1/64}$ consecutive odd steps. This last implication uses an external logarithm bound, stated in §6.

**Tradeoff at any fixed exponent.** For each fixed $0<\alpha\le1$ and all sufficiently large $F$ depending on $\alpha$,
$$
           m\ge F^\alpha\quad\Longrightarrow\quad
                    \varepsilon\ge\alpha^2/500.                     \tag{2}
$$
In particular, along any hypothetical sequence with $F\to\infty$ and $\varepsilon\to0$,
$$
 \begin{aligned}
   m&=F^{o(1)},\\
   \varepsilon m&\ge\left(\frac{A}{\ln\theta}-o(1)\right)\ln k
        \ \ge\left(\frac{A}{13.3\ln\theta}-o(1)\right)\ln F.          \tag{3}
 \end{aligned}
$$
Thus $m/\ln F$ must tend to infinity even though $m$ grows more slowly than any fixed positive power of $F$. The same conclusions about $m$ and the lower bounds on total deficit hold if one uses the larger deficit from the exact coefficient.

The advantage here is the variable floor and the constraint on the shape of a cycle. At the particular verified floor in [Note 138](138-affine-minima.md), the bound $7/15$ on the exact coefficient is much stronger numerically.

## 2. Assigning a cost to each minimum

Use the grouping in [Note 137 §2](137-local-barrier.md), with one modification. For $d=3,b=1$ followed by a descent of length at least two, group this rise with the following one. The first term is below $19/(32-3/F)<3/5$ and the next below $1/2$.

Distinguish pairs whose first rise has $(d,b)=(4,1)$ and starts at $x\le\sqrt2 F$. Call these marked pairs, with the mark placed on their first minimum. Put $t=\log_2(x/F)\in(0,1/2]$. The pair contributes at most $2A\,2^{-t}$, so its deficit from $2A$ is at least $t/2$ by concavity, checking the two endpoints. Charge $t/2$ to the marked minimum and zero to its partner.

Charge $1/32$ to every other minimum, called exceptional. This is paid for on average inside each of the remaining groups. The bounds per minimum are as follows.

| Group | Upper bound on mean |
|---|---:|
| Singleton with $d\le2$ or $b\ge2$ | $5/9$ or $1/2$ |
| Pair with $d\ge5,b=1$ first | $275/486$ |
| Pair with $d=4,b=1$ first, $x>\sqrt2 F$ | $A/\sqrt2$ |
| Modified pair starting with $d=3,b=1$ | $11/20$ |
| Triple starting with $d=3,b=1$ | $137/243$ |

Each entry is below $A-1/32$. Here all references to $d,b$ in a starting condition concern the first rise. In particular there is **no restriction** on the second rise of a marked pair.

For a cyclic partition, follow the deterministic next-group rule on indices modulo $m$ until an index repeats. The repeated part covers an integral number of periods. Write $L$ for its length in minima, a multiple of $m$. Total assigned cost is at most $\varepsilon L$. There are at least $(1-32\varepsilon)L/2$ marks.

For a real $q>0$ count marks at which the next $M$ minima, including the current one, have total cost at most $qM$, wrapping as needed. Each cost is counted $M$ times when summing over **all** $L$ possible starting positions. At least
$$
                  \left(\frac{1-32\varepsilon}{2}
                               -\frac{\varepsilon}{q}\right)m        \tag{4}
$$
distinct marked starting integers pass. Indeed no integer occurs more than $L/m$ times, by least period. The next $M$ shortcut steps can begin at most $M$ minima, so all the costs used below are covered.

## 3. Encoding the next $M$ parity bits

Fix one passing start $x_0$. Bin its initial $t_0=\log_2(x_0/F)$ in an interval $[s,s+\omega]$. At a marked position before step $M$, let $K,E$ count preceding odd and even steps. Since every visited integer exceeds $F$, its logarithmic height satisfies
$$
 t=t_0+(\theta-1)K-E+e,\qquad 0\le e\le M/(3F\ln2).                  \tag{5}
$$
This follows by summing $\log_2(1+1/(3x))$ at odd departures. No bound on intermediate peaks is used. Also $\theta K\le K+E+1/2<M$, so $0\le K<2M/3$.

Set $\tau=\omega+M/(3F\ln2)$. A candidate $K$ must have an integer $E$ with
$$
                u_K=s+(\theta-1)K-E\in[-\tau,1/2].
$$
For $\tau<1/2$ it is unique. A candidate used as a mark costs at least $\max(0,u_K)/2$. Knowing the subset of candidates used gives both clock counts at every mark, and therefore their positions. Record the total number of odd bits as well, giving both counts at the end.

**Extra information between marks.** Split just before each mark and at the end. Each piece starts with the four runs of a marked pair, possibly truncated in the last piece. Their form is
$$
                       1111\,0\,1^{d'}0^{b'}
$$
where 1 means an odd step and 0 an even one. Record in a second subset the bit positions of every run start **after the fourth run** of each piece. This uses at most two positions per exceptional minimum, so charge $1/64$ per position.

The second subset determines the suffix of each piece from run five onward, since it begins with 1 and alternates by runs. Subtract the suffix's two counts from the piece totals. They recover the first four runs uniquely. With at most five bits take that prefix of $11110$. Otherwise the remaining odd count after four initial ones gives the length of the second odd run, and any remaining bits are even. This also handles truncation inside that odd run. Thus the data determine the whole word.

A length-$M$ word fixes the start modulo $2^M$. Indeed changing a start by $2^i$ preserves the first $i$ bits and changes the next site by an odd number $3^{J_i}$, so the bits lift one at a time. The interval $(F,\sqrt2 F]$ has length less than $2^M$. Consequently the word identifies at most one such start.

**Counting codes.** For any $\lambda>0$, the number per bin is bounded by
$$
 (M+1)\,2^{\lambda q M}
 (1+2^{-\lambda/64})^M
 \prod_{K\ {\rm candidate}}\left(1+2^{-\lambda\max(0,u_K)/2}\right).
                                                                        \tag{6}
$$
Indeed each allowed choice has total recorded cost at most $qM$, so its weight $2^{-\lambda\,{\rm cost}}$ is at least $2^{-\lambda qM}$. Summing over all subsets independently can only overcount. The first factor gives the final odd count.

## 4. Explicit constants

Take $\omega=1/1024$, using 512 bins, $q=1/16000$ and $\lambda=512$. Then $\tau\le1/512$ for $F\ge2^{16}$, using $\ln2>2/3$. If $\varepsilon\le1/40000$, (4) exceeds $m/11$.

Within any block of 53 consecutive $K$ the candidate $u_K$ have spacing greater than $1/64$. This follows from the 52 integer comparisons
$$
           \operatorname{dist}(j\log_2 3,\mathbb Z)>1/64
                  \qquad(1\le j\le52).
$$
For $2^p<3^j<2^{p+1}$ the checker raises to the 64th power and compares with $2^{64p+1}$ and $2^{64(p+1)-1}$.

Order the candidates in that block by increasing $u_K$. In the binary logarithm of the product in (6) the first costs at most 1. The remainder contributes at most
$$
       \frac{2^{-7/2}}{(1-2^{-4})\ln2}<1/4
$$
by spacing and $u_K\ge-1/512$. There are at most $1+2M/159$ blocks. Thus the exponent per bit, apart from the prefactor $(M+1)2^{5/4}$, is at most
$$
       \frac{512}{16000}+\frac3{512}+\frac5{318}<\frac7{128}.
$$
Multiply by 512 bins and by 11 from (4). Since $11\cdot512\cdot2^{5/4}<2^{14}$ this proves (1).

## 5. Letting the target exponent vary

Fix $\alpha$, take $\omega=1/M$ with $O(M)$ bins, and put
$$
                  \lambda=128/\alpha,\qquad q=\alpha^2/225.
$$
Now $\tau=o(1)$. Extend the product in (6) to all candidate $K$ in $[0,M)$, which only increases it. The phases $s+(\theta-1)K$ are uniformly distributed modulo 1, uniformly in the initial phase $s$. Indeed $\theta$ is irrational by prime factorization. For each fixed nonzero integer frequency the geometric sum divided by $M$ tends uniformly to zero. Approximation by trigonometric polynomials gives the continuous case and upper and lower continuous approximations give the interval case.

Consequently, for fixed $\lambda$, the binary logarithm of that product divided by $M$ has upper bound
$$
 \int_0^{1/2}\log_2(1+2^{-\lambda u/2})\,du+o(1)
       \le\frac{2}{\lambda(\ln2)^2}+o(1)<\frac5\lambda+o(1).
$$
The shrinking negative strip costs $o(1)$ by first enclosing it in a fixed arbitrarily short interval. For the second subset in (6),
$$
 \log_2(1+2^{-2/\alpha})\le \frac{2^{-2/\alpha}}{\ln2}
                      \le\frac{3\alpha}{8},
$$
since $2^{-2/\alpha}/\alpha$ is increasing up to $\alpha=1$. Thus the number of passing starts, even summed over bins, is at most
$$
  2^{[(128/225+5/128+3/8)\alpha+o(1)]M}
                     =o(F^\alpha).
$$
The coefficient in parentheses is strictly below 1. For $m\ge F^\alpha$, (4) implies
$$
         \varepsilon\ge\frac{q}{2+32q}-o(1)
                     \ge\frac{\alpha^2}{482}-o(1),
$$
which proves (2).

## 6. The large climb and what it costs

The external input here is [Simons and de Weger, version 1.44, Corollary 13](https://math.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf#page=11), using their logarithm bound from Rhin. Their $K$ is our total odd count $k$, and their $m$ counts the same local minima. In particular for our asymptotic use,
$$
                 F<\min_i x_i\ll m k^{13.3}.                        \tag{7}
$$
By (1) the hypothesis $\varepsilon\le1/40000$ gives $m\le F^{7/128+o(1)}$. Thus
$$
        \max_i d_i\ge k/m\gg F^{(1-7/128)/13.3-7/128-o(1)}.
$$
The limiting exponent exceeds $1/64$. That many consecutive odd steps from $x_i$ require $2^{d_i}\mid x_i+1$. Even the **starting minimum** of this rise must exceed $2^{F^{1/64}}-1$ for all sufficiently large $F$.

Now suppose $\varepsilon\to0$. By (2), $\ln m=o(\ln F)$, so (7) gives $\ln k\ge(1/13.3-o(1))\ln F$. There is at least one minimum at most $FM$, since otherwise every $W_i<1/M$. Let $X$ be the largest **minimum**. If $X>FM$, take the consecutive block of minima above $FM$ ending at $X$, starting immediately after the last minimum at most $FM$, and let its length be $B$. Otherwise put $B=0$.

Each step between minima satisfies
$$
       x_{i+1}+1\le(3/2)^{d_i}(x_i+1)\le(x_i+1)^\theta,
$$
by the affine rise formula and the divisibility above. Hence
$$
 k/m\le\log_2(X+1)\le\theta^B\log_2(FM+1).
$$
It follows that $B\ge(1-o(1))\ln k/\ln\theta$. Throughout this block $W_i<1/M$. Partition its complement from the left as in §2, allowing at most two ungrouped terms at the end. Each complete group's mean is at most $A$ and each leftover term is below 1. Thus
$$
             \varepsilon m\ge (A-1/M)B-2,
$$
proving (3).

## 7. Checks and remaining obstruction

Run **node collatz/checks/weighted-windows.js**. It verifies the short spacing comparisons and rational bounds, then tests the decoder on **206,869 marked words** through 22 bits, including **75,793** with multiple marks. The nearest spacing in a block of 53 occurs at difference 41. The decoder test allows all tails after the required initial pattern and all compatible markings on disjoint rise pairs, including a truncated final pair. These are tests of word reconstruction. No integer cycle is inferred from a word.

The count allows exceptional minima to cluster. A block of order $\ln k$ such minima is consistent with (3) and the growth inequality used here. To obtain a uniform improvement from this route we would need more control on the size or internal structure of that excursion, or a different lower bound on $m$. Even a uniform improvement would still leave the full cycle problem open.
