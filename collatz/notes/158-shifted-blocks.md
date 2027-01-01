# A test for Collatz using equal endpoints far above the starts

1 January 2027 · Working proof · [Run the checks](../checks/shifted-blocks.js) · [Log](../LOG.md)

Take the integers $1,\ldots,H$. Add the **same** very large multiple of a power of two to each. Run all the shifted starts for exactly the same number of steps and compare their final values. We do not ask whether any of the shifted starts has reached 1.

With the translation and clock below, **one common endpoint proves that every original start through $H$ visits 1**. Different endpoints are inconclusive. We can quantify how often they occur, up to absolute factors, in terms of the longest trip to 1 in the original block. The argument needs no density or integer correlation conjecture and no prior verification range.

This is a reformulation. The translations have long strings of zeros at the bottom, and that constraint matters. We cannot yet force a single passing translation for every width.

## 1. The experiment

Use shortcut steps $T(2x)=x$, $T(2x+1)=3x+2$. Denote by $\tau(b)$ the first date at 1, possibly zero or infinite. Fix integers $m\ge10$ and $2\le H\le 2^m$. For each integer $2^m\le u<2^{m+1}$ form the list
$$
             E_m(u,b)=T^{21m}(2^{20m}u+b),\qquad 1\le b\le H.
$$
Let $Q_m(H)$ be the fraction of these $2^m$ lists with at least two different values. Put $R(H)=\max_{b\le H}\tau(b)$.

**Statement.**
$$
 \begin{aligned}
 E_m(u,b)=E_m(u,1)&\quad\Longrightarrow\quad\tau(b)\le20m,\\
 Q_m(H)&\asymp\min\{1,R(H)/\sqrt m\}.                              \tag{1}
 \end{aligned}
$$
For infinite $R(H)$ the minimum is 1 and $Q_m(H)=1$ exactly. The comparison constants are uniform in both parameters. The upper bound controls **all starts in the block simultaneously**, without a loss proportional to $H$.

Consequently the following are equivalent.

* Every positive integer visits 1.
* There are arbitrarily wide passing lists, with $m$ and $u$ free to vary.
* For each fixed width $H$, the passing fraction tends to 1.

If $M(H)$ is the first permitted $m$ at which at least half the lists pass, with $\infty$ for no such $m$, then
$$
                         M(H)\asymp R(H)^2.                         \tag{2}
$$
The lower bound here uses the stronger estimate in §4. A two-sided comparison with unspecified constants in (1) alone would not suffice.

**Context.** [Paper 374](https://rstation.ai/problems/collatz/papers/374) studies synchronization of blocks with a random translation and obtains a scale involving $\log H$. Here we prescribe $20m$ low zero bits before taking $m$ random bits. The corresponding scale involves the actual longest stopping time, potentially infinite. We borrow the fair-bit viewpoint. The proof below uses the elementary two-path argument in [Note 157 §2](157-mixtures.md), without that note's conditional statement for labels.

## 2. Why a pass is a certificate

Write $J_j(x)$ for odd departures during the first $j$ steps. A residue modulo $2^j$ determines those parities. For $0\le b<2^n$,
$$
             T^n(2^n u+b)=3^{J_n(b)}u+T^n b .                      \tag{3}
$$
Each successive shortcut halves the difference and on an odd step also triples it.

For any $2^l\le x<2^{l+1}$, with $J=J_l(x)$,
$$
                 3^J\le T^l x<3^{J+1}.
$$
Indeed the main term $3^Jx/2^l$ lies in $[3^J,2\cdot3^J)$. The additive correction is at most $(3/2)^J-1$, by placing the odd departures last. Thus on this entire interval equality at date $l$ forces equal odd counts.

Take $l=21m$. All inputs in our experiment belong to this interval. After $20m$ steps the reference $2^{20m}u+1$ has made $10m$ odd departures, so a match requires $J_{20m}(b)\le11m$.

If $\tau(b)>20m$, every site through date $20m-5$ exceeds 4 because $1,2,3,4$ each reach 1 within five steps. Each odd step in this segment multiplies by at most $(16/5)/2$. Therefore a match would require
$$
       1\le T^{20m-5}b\le 2^{m-(20m-5)}(16/5)^{11m}<1.
$$
The strict inequality uses $(16/5)^{22}<2^{37}$ and $m\ge10$. This proves the certificate.

## 3. A two-path estimate from fair bits

Consider two different formulas $3^p u+c$ and $3^{p'}u+c'$ with exponents nonnegative integers and $c,c'\in\{1,2\}$. At each step read one more low bit of $u$ and apply $T$. Each new formula in the unread suffix still has slope a power of three, with exponent increased by one exactly at an odd departure. Stop when the two formulas are identical, including their exponents. Let $\sigma$ be that time. With $D_j$ the signed exponent difference at date $j$ and $a=|D_0|$,
$$
     \Pr(\sigma>m)\asymp\min\{1,(1+a)/\sqrt m\}.                    \tag{4}
$$
For $a>0$ we also have
$$
                    \Pr(\sigma\le m)\le \exp(-a^2/(2m)).           \tag{5}
$$
All probabilities here use independent fair bits up to the indicated date. Identity persists. At date $m$ for the actual formulas (3), equality of observed endpoints is equivalent to identity of the two remaining formulas. The octave argument forces equal exponents, after which equality at even one value of the unread suffix forces equal intercepts.

**Upper estimate.** Use the proof of [Note 157 (3)](157-mixtures.md). Its normalized initial offset is at most 2 because, with the larger exponent second, it is $|c'-3^a c|/(1+3^a)$. The proof gives, uniformly in the exponents,
$$
  \mathbb E |D_j|\le a+C,\qquad
  \mathbb E\#\{j<m:j<\sigma,\ D_j=0\}\le C.
$$
At each step $D$ either holds or makes a fair unit move. In particular the expected number of moves out of any integer level $d$ before time $m$ is
$$
            \mathbb E|D_m-d|-|D_0-d|\le 2a+C.
$$
This bound is uniform even for $|d|\gg a$, using $|D_0-d|\ge |d|-a$.

At a nonzero level $d$, each stay has conditional expected length at most $2+\nu_2(3^{|d|}-1)$ by the congruence argument in that note. This valuation is 1 at odd $|d|$ and $2+\nu_2(|d|)$ at even $|d|$, by factoring successive differences of squares. Its sum over $1\le |d|\le h$ is $O(h)$ by counting multiples of each power of two. Entries are bounded in number by exits plus one for each level. Thus the expected time before agreement spent in $|D_j|\le h$ through $m-1$ is $O(h(1+a))$ for $h\ge1$.

The probability that $|D_j|$ ever exceeds $h$ by date $m$ is at most $(a+C)/h$ by the submartingale maximal bound. Otherwise survival through $m$ requires $m$ dates in the preceding occupation estimate. Choose $h=\lceil\sqrt m\rceil$ and divide that estimate by $m$. This proves the upper half of (4).

**Lower estimate.** The martingale's increments are bounded by one and vanish after agreement. Orthogonality and the upper half give
$$
        \mathbb E D_m^2\le a^2+\sum_{j<m}\Pr(\sigma>j)
                          \ll a^2+(1+a)\sqrt m .
$$
Also $\mathbb E|D_m|\ge a$. If $a=0$ the two distinct intercepts differ by one, forcing $|D_1|=1$, so $\mathbb E|D_m|\ge1$ for $m\ge1$. Cauchy–Schwarz applied on $\{\sigma>m\}$ gives the lower half of (4). Finally orient $D_0=a>0$. Agreement requires $D_m=0$. Each conditional exponential moment of the centered increment is at most $\cosh t\le e^{t^2/2}$. Applying the exponential bound at $t=a/m$ to the downward deviation gives (5).

## 4. Turning the two paths into a whole interval

Assume $R=R(H)\le20m$, since otherwise (1) is already proved at this $m$. From (3) the remaining formulas have the form
$$
          3^{10m+d_b}u+c_b,\qquad
 d_b=J_{\tau(b)}(b)-\lfloor\tau(b)/2\rfloor,\quad
 c_b=\begin{cases}1&\tau(b)\text{ even},\\2&\tau(b)\text{ odd}.\end{cases}
$$
Indeed after hitting 1 the path alternates between 1 and 2. Put $a_*=\max_{b\le H}|d_b|$. The reference has $d_1=0$, $c_1=1$. The input 2 has $d_2=0$, $c_2=2$.

Join all occurring exponents by including every intermediate nonnegative exponent and both intercepts. Compare the two intercepts at each exponent, and compare intercept 1 at each pair of consecutive exponents. These $O(1+a_*)$ comparisons connect the whole list and every one starts at gap zero or one. By (4) and a union bound,
$$
                 Q_m(H)\ll (1+a_*)/\sqrt m .
$$
For the lower bound compare the reference with one input attaining $a_*$, using input 2 if $a_*=0$. Thus
$$
 Q_m(H)\asymp\min\{1,(1+a_*)/\sqrt m\},\qquad
              1-Q_m(H)\le e^{-a_*^2/(2m)} .                        \tag{6}
$$
No assertion of independence is needed.

To compare $a_*$ to $R$, clearly $1+a_*\le 2R$. In the other direction put $j=\lfloor\log_2 H\rfloor$. The input $2^j$ has $d_b=-\lfloor j/2\rfloor$, so $\log_2 H\ll 1+a_*$. Take an input attaining $R$ and set $\theta'=\log_2(16/5)<2$. Through the first $\max(0,R-5)$ departures its sites before departure exceed 4. Thus
$$
    R-5-\log_2 H\le \theta' J_R(b)
                    \le\theta'(R/2+a_*).
$$
This gives $R\ll1+a_*$, proving (1). If at least half the lists pass, (6) forces $a_*=O(\sqrt m)$ and hence $R=O(\sqrt m)$. Conversely for finite $R$ a sufficiently large absolute multiple of $R^2$ suffices for half to pass, since $R\ge\lfloor\log_2 H\rfloor$. This proves (2) without needing monotonicity in $m$.

## 5. Checks, including a passing translation

The [enumerator](../checks/shifted-blocks.js) uses (3) to group identical formulas. It records only the earliest occurrence of each to find the longest passing initial block. For $m=10$ it also checks every translation by direct iteration until the first mismatch. Later rows have sampled direct checks.

| $m$ | Translations | Pass through 2 | Pass through 26 | Pass through 27 | Longest passing initial block |
|---:|---:|---:|---:|---:|---:|
| 10 | 1,024 | 351 | 0 | 0 | 15 |
| 12 | 4,096 | 1,476 | 4 | 0 | 26 |
| 14 | 16,384 | 6,130 | 36 | 0 | 26 |
| 16 | 65,536 | 25,241 | 232 | 0 | 26 |
| 18 | 262,144 | 103,358 | 1,309 | 0 | 26 |

Yet 27 reaches 1 in 70 shortcuts. The stopping time record through 26 is only 16. In particular the finite failures at width 27 do not exclude a pass later.

A [separate certificate](../checks/shifted-certificate.js) uses
$$
           m=1024,\qquad u=2^{1024}+3599,\qquad H=262144 .
$$
Starting with the shifted inputs themselves, it evaluates 16 steps at a time by a table for (3) and discards exact duplicates. It never checks $\tau(b)$.

| Date | Distinct sites |
|---:|---:|
| 0 | 262,144 |
| 16 | 77,100 |
| 32 | 34,198 |
| 48 | 17,224 |
| 64 | 9,111 |
| 20,480 | 61 |
| 21,168 | 1 |

One site at the last reported date implies one at $21m=21504$. This is a demonstration on a known range. It is much less economical than checking the original starts directly. Both scripts run with Node.js without additional packages.

## 6. What remains open

A typical random translation does not have $20m$ prescribed low bits. Even an estimate that fails on only a fraction $2^{-19m}$ of ordinary translations could miss all the translations used here. A possible next question is whether a construction of a common endpoint can work on this particular arithmetic progression without first obtaining a bound on the original stopping times. It suffices to do so for an unbounded sequence of widths. The quantitative comparison (2) warns against assuming a short search will find such a translation.
