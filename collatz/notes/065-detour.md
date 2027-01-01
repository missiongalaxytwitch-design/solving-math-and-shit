# The cheapest first test can miss the optimal route

1 January 2027 · Working proof · [Affine path and finite exclusions](../checks/detour.js) · [Log](../LOG.md)

[Note 062](062-anchor.md) found the smallest distinct tripling test accessible on a particular family. How large must the largest test be to replace the original test **all the way to its endpoint**? We can solve this optimization exactly on an infinite subfamily. A three-test route attains the optimum. Every route starting with the smallest possible test costs strictly more.

## 1. The optimization problem

Write $T$ for the shortcut map. For $x\equiv15\bmod18$, start at $x$ and aim for $x+1$. Use any number of the following operations.

* Traverse an ordinary shortcut edge in either direction. Each such traversal costs one ordinary move.
* Use a directed test $m\to m+1$ at $m\equiv15\bmod18$, $m>0$, **excluding $m=x$**. In the notation of [Note 064](064-propagation.md) this tests the implication at $m/3$.

A run of consecutive ordinary moves may have length at most $L$. There is no bound on how many runs or tests are used in a finite route. The quantity to minimize is the **largest test input** $m$, with zero for a route using no tests. Ordinary vertices are unrestricted in size. In particular this differs from a cap on the height of a whole path. Here we allow test inputs smaller than $x$.

**Theorem.** Fix any integer $L\ge64$. Let $x>15$ satisfy
$$
                    2^{L+2}\mid x+1,\qquad 3^{L+2}\mid x-15.
$$
There are infinitely many such $x$ by the Chinese remainder theorem. Put
$$
             c=\frac{2^{24}}{3^{13}},\qquad F=159+c(x-15).
$$
The minimum is exactly $F$. Hence the optimal ratio tends to $c=10.523097\ldots$ along the family. The least possible first test input is $9x+6$, yet using it first forces a later test input strictly above $F$.

## 2. A route attaining the bound

In addition to $F$ define
$$
          P=519+\frac{2^{18}}{3^{11}}(x-15),\qquad
          Q=-57+\frac{2^{16}}{3^{12}}(x-15).
$$
All three are positive, equal to 15 modulo 18 and different from $x$, with $Q<x<P<F$. Use the tests in the order $F,P,Q$. The connecting ordinary paths are the four equalities
$$
\begin{aligned}
 T(x)&=T^{25}(F),\\
 T^{35}(F+1)&=T^{29}(P),\\
 T^{28}(P+1)&=T^{26}(Q),\\
 T^{25}(Q+1)&=T^9(x+1).
\end{aligned}
$$
Their lengths are 26, 64, 54 and 34. In particular the last test is below the original one.

For comparison, a route beginning with the smallest accessible distinct input $U=9x+6$ uses
$$
 V=195+\frac{2^{10}}{3^4}(x-15),\qquad
 W=1905+\frac{2^{18}}{3^7}(x-15).
$$
Here $T^3(x)=T^3(U)$, $T(U+1)=T^{11}(V)$, $T^{10}(V+1)=T^{18}(W)$ and $T^{18}(W+1)=x+1$. Already $V>F$.

The [verifier](../checks/detour.js) checks both sets of equalities on the entire progression given by the weaker requirements $2^{11}\mid x+1$ and $3^{15}\mid x-15$. It uses the least positive simultaneous residue and the common stride $2^{11}3^{15}$. It checks the parity guard at every iteration and matches both affine coefficients. No large-number convergence assumption enters the identities.

## 3. Two possible starting sites for an ordinary search

Set $y=(U+1)/2=(9x+7)/2$. We will examine ordinary walks from either $z=x$ or $z=y$. In the second case we prepend the edge $y\to U+1$ to the ordinary run after the test at $U$. Thus at most $L+1$ moves are needed in either search.

Write $z=A+h(x-15)$ with $(A,h)=(15,1)$ or $(71,9/2)$ respectively. Both $z+1$ are divisible by $2^{L+1}$, and both $z-A$ by $3^{L+2}$. Ordinary walks reduce by cancellation to
$$
                    T^j(m)=T^t(z),\qquad j+t\le L+1.
$$
The endpoint $m=x+1$ cannot occur. The first $L+1$ inputs of $z$ are odd, so its orbit increases, exceeding $x+1$ from the first step. The first $L+1$ inputs of $x+1$ are even and it drops below $x$ after one step. At time zero neither $z$ equals $x+1$.

We seek all possible next test inputs $m\le F$. Use the inverse calculation in [Note 062 §2](062-anchor.md). If $j\le t$ it gives
$$
           m=3^\ell(3/2)^{t-j}(z+1)-d,\qquad 1\le d\le2^\ell,
$$
where $\ell$ counts doublings. With $\ell=0$ the only possible multiple of three is $m=z$ at $j=t$, which is forbidden at $x$ and is outside the test class at $y$. With $\ell=1$ the result is even. With $\ell\ge3$ or with $\ell=2$ and $j<t$, the value exceeds $F$ since $F<11x$. For $\ell=2$ and $j=t$, starting at $y$ already gives more than $F$. Starting at $x$ gives an integer between $9x+5$ and $9x+8$, of which only $U=9x+6$ has the required residue.

## 4. Excluding every other cheap test

Suppose $j>t$. Undo the first $t$ inverse steps, with $\ell$ doublings, and substitute $A$ for $z$ at that point. The resulting cut is
$$
             B=(A+1)3^\ell-d,\qquad 1\le d\le2^\ell.
$$
The actual cut differs from $B$ by $3^\ell(z-A)$. The remaining inverse steps include at most $L$ odd inverses here. Indeed the original bound is $L$ from $x$, while from $y$ the prepended doubling cannot add an odd inverse, even after cancellation. Equivalently, in the latter case one can use the extra two ternary digits in $y-71=9(x-15)/2$.

Thus the remaining inverse word is legal from $B$, giving a positive endpoint $M$ congruent to $m$ modulo 9. Since the remaining word has positive length, $m-M$ is also even, so $M\equiv15\bmod18$. If it contains $b$ odd inverses, put $s=3^\ell 2^{j-t}/3^b$. Then
$$
           T^{j-t}(M)=B,\qquad m=M+sh(x-15),\qquad M<(A+1)s.
$$
The strict inequality follows by the nonpositive constant term of the inverse word and $d>0$.

If $sh\ge c$, then $m\le F$ implies $M\le159$. Otherwise $M<(A+1)c/h=16c<169$. It suffices to check the nine integers from 15 through 159 in steps of 18. For each one, follow its positive-time orbit through arrival at 1 and check for a cut in the displayed range for each anchor. The lower endpoints $(A+1)3^\ell-2^\ell$ strictly increase, so every site requires only a finite comparison. The subsequent cycle at 1 and 2 cannot contribute.

There is exactly one match across both anchors, verified by **node collatz/checks/detour.js**.

| $A$ | $M$ | $j-t$ | $B$ | $\ell$ | $d$ | $b$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 159 | 24 | 46 | 1 | 2 | 14 |

It gives $sh=3\cdot2^{24}/3^{14}=c$, so $m=F$.

Consequently the only first tests at or below $F$ are $U$ and $F$. Following $U$ one can neither finish by ordinary moves alone nor reach **any** next test at or below $F$. This proves the lower bound, and §2 supplies equality.

**What remains open.** The congruence conditions grow with the permitted run length. The proof does not bound routes with arbitrarily long runs for one fixed $x$. A directed test compares two labels whose relationship is unresolved. The result does not prove that the tripling implication holds.
