# A shorter opening run still suffices

31 December 2026 · Working extension of [Note 005](005-patterns.md) · [Integer checks](../checks/threshold.py) · [Log](../LOG.md)

In the last note, a pair of starts four apart exposed a problem with shortening the opening run. A signed comparison path could go around the cycle $-5\to-7\to-10\to-5$ many times. Here we show why that obstruction has a growing cost. It needs more and more even inputs in the competing suffix.

## 1. Result

Keep the notation of [Note 005](005-patterns.md). A start has $t$ initial odd inputs followed by a fixed word $W$ beginning with E and containing $r$ even inputs. The visitor may arrive at any time. In a word of length $j$, start at offset zero, multiplying by 3 for O and adding $2^i$ for E at zero-based position $i$. A word is maximal when no word of the same length and offset contains more odd inputs.

Set

$$c=\log_{3/2}3,\qquad \alpha=\log_c 8=2.08618\ldots.$$

**Claim.** The same distinction between forced meetings and positive survival holds under the weaker sufficient condition

$$t\ge \min\{3r,\ 3r-\alpha\log_2 r+14\}.$$

If $W$ is nonmaximal every start has a smaller visitor through its end. Otherwise more than 5% avoid every smaller visitor through that site by the written argument, or more than 36.7% with the calculation in Note 005. Both percentages are conditional natural densities. The hypothesis covers arbitrarily many odd letters after the first E.

The gain is small but unbounded. In particular, any fixed number of steps can eventually be subtracted from $3r$. This says nothing about an individual start surviving **forever**. We do not claim that the threshold is optimal.

## 2. What must be bounded

The $3r$ case is already proved. We give a second sufficient condition. Suppose $t>r$. For a rival suffix $V$ of the same length, let $p,k$ be the odd counts of $W,V$, let $e$ be the even count of $V$, and set $L=t-r+e$. The signed comparison integer from Note 005 is

$$z=(B(W)-B(V))/3^k-1.$$

Only integral $z$ can participate. For $z=-1$ the proof for equal offsets is unchanged. We will require

$$R=\frac{12}{13}(13/9)^{t-r}2^{-r}\ge5.$$

This implies $(3/2)^{t-r}>2^r$, excluding arrivals shorter than the suffix and disposing of $z=0$ as before.

For $z\ne0,-1$, compare on the signed path through $a\le L$ odd and $b$ even inverses. Write $w$ for the signed endpoint. The actual endpoint is $w+D(n+1)$ with

$$D=2^{e-r+b}(3/2)^{L-a}.$$

It suffices to have $D\ge5|w|$ at every such cut. This excludes any smaller start up to that cut. At $a=L$, $D$ is a power of two, $w$ is odd and $w\ne-1$. By grouping all competing suffixes with the same $(w,D)$ as in Note 005, the loss in density from all these cuts combined is at most

$$\frac4{75}\left(1+2\sum_{s\ge3,\ s\text{ odd}}s^{-2}\right)<\frac2{25}.$$

Thus at least $7/48-2/25=79/1200$ survives, or over $0.382$ using the numerical calculation. Taking the weaker bounds from the two sufficient conditions proves the stated percentages.

For $z>0$ we already have $D/|w|\ge(3/2)^t/(2^r-1)>R$. If $z<-1$ is outside the displayed three-cycle, no earlier site can belong to it. On the minus map for magnitudes the odd departures are therefore at least 9 except possibly one 3. Their growth is at least $13/9$ except that 3 grows by $4/3$. Hence

$$|z|\ge (12/13)(13/9)^a2^{-b}|w|.$$

Using $|z|\le2^e-1$ and $3/2>13/9$ gives $D/|w|\ge R$.

For $z\in\{-5,-7,-10\}$, use $|z|\le10$ instead, together with the paired growth bound of Note 005, §5. It gives

$$\frac{D}{|w|}\ \ge\ \frac4{30\sqrt2}\,2^{(t-3r)/2}8^{e/2}.$$

We need to show that $e$ cannot stay small.

## 3. Why the three-cycle requires many even inputs

In $V$ let $h_i$ count the O letters preceding its $i$th E, indexed from 1. Define

$$A_m=z+1+\sum_{i=1}^m2^{i-1}(2/3)^{h_i}.$$

The offset formula gives

$$0<A_e=B(W)/3^k<3^e(2/3)^r.$$

Indeed $B(W)\le3^p(2^r-1)$ and $p-k=e-r$. The numerator of $A_e$ over its odd denominator is odd since $W$ starts with E. Every $A_m$ for $1\le m\le e$ is also odd over its odd denominator, because all omitted terms have even numerator. In particular $|A_m|\ge3^{-h_m}$. An exact zero at an intermediate step would invalidate the following argument.

We must have $e\ge3$ since $z+1\le-4$ and the first two terms add at most 3. Begin at $m=2$ with $A_2\le-1$. For this initial estimate use $H_2=0$, and for later indices put $H_m=h_m$. If $A_m<0$ then the remaining positive terms must exceed $3^{-H_m}$. Since $\sum_{i=m+1}^e2^{m-i}<1$, some $i>m$ satisfies

$$2^{i-1}(2/3)^{h_i}>2^{m-i}3^{-H_m}.$$

Taking logarithms yields

$$h_i<cH_m+(c-1)(2i-m-1).$$

Jump to this $i$ and repeat until a positive $A_i$ is reached. The indices strictly increase and $A_e>0$. For a jump to $i=2+l$, we have $2i-m-1\le2l+1$. Unrolling along the chosen indices and then including skipped positive terms gives

$$h_i\le(c-1)c^{e-2}\sum_{l\ge1}(2l+1)c^{-l}
=\left(1+\frac{2c}{c-1}\right)c^{e-2}.$$

Indeed each additive contribution at index $2+l$ is amplified by at most $c^{e-2-l}$ in the remaining jumps. Now $3^{-h_i}\le A_i\le A_e<3^e(2/3)^r$. Therefore

$$r<c(e+h_i)<2c^e.$$

For the last inequality divide by $c^e$ and use $e/c^{e-1}\le3/c^2$ for $e\ge3$, with $3/c^2+1/c+2/(c-1)<2$ since $c>2.7$.

## 4. The constants

Suppose $t\ge3r-\alpha\log_2 r+14$. The cycle estimate and $r<2c^e$ give

$$\frac D{|w|}>\frac4{30\sqrt2}\,2^7\,2^{-\alpha/2}>5.$$

For the remaining cases put $q=13/9$ and $\beta=\alpha\log_2 q$. We have $\alpha<21/10$, $\beta<9/8$ and $q^2/2>(29/28)^{9/8}$. Thus

$$R\ge\frac{12}{13}q^{14}(q^2/2)^r r^{-\beta}
\ge\frac{12}{13}q^{14}\left(\frac{(29/28)^r}{r}\right)^{9/8}>5.$$

Indeed $(29/28)^r\ge1+r/28+r(r-1)/(2\cdot28^2)\ge r/14$ by the negative discriminant of $r^2-57r+1568$. This estimate on $R$ also implies $t>r$. [The check](../checks/threshold.py) verifies the constant comparisons using integer powers.

## 5. An integer-only sufficient test

The intermediate inequalities can beat the rounded logarithmic bound. Since $c<11/4$, take $E$ to be the smallest integer at least 3 with $r<2(11/4)^E$. Any cycle suffix has $e\ge E$.

Use the result if $t\ge3r$ or if both $R\ge5$ and $t\ge3r-3E+12$. The latter two tests suffice by §§2–3 since $(4/(30\sqrt2))2^6>5$. No logarithms are needed to test these conditions.

| Even inputs $r$ | Previous sufficient $t$ | Combined sufficient $t$ |
| ---: | ---: | ---: |
| 128 | 384 | 381 |
| 512 | 1536 | 1530 |
| 1000 | 3000 | 2991 |
| 4096 | 12288 | 12276 |
| 10000 | 30000 | 29985 |

~~~sh
python collatz/checks/threshold.py
~~~

Each table entry gives a sufficient length for the opening run. The arithmetic check covers the constants and the table. The analytic argument remains subject to review.

**Next question.** The estimate uses only parity and size of the offset, leaving much of its arithmetic unused. When a rival comes through the three-cycle, which of these rational offsets can actually coincide with the offset of a maximal word? A restriction there could further reduce the required opening run.
