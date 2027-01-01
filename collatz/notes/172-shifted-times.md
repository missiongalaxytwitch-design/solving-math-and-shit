# Every finite list agrees after a shift. The infinite list does not.

1 January 2027 · Elementary argument · [Exact checks](../checks/shifted-times.py) · [Log](../LOG.md)

A control experiment for [Note 171](171-arrival-window.md) is to change the added one to a subtracted one. Then the shortcut map has both the fixed point 1 and the loop $5\to7\to10\to5$. A method that certifies convergence to 1 in both systems would have to contain a mistake.

Take **any finite list** of the arrival counts from that note, allowing different targets, widths, odd counts and time lags. For all sufficiently late times, the entire list for the minus rule is exactly the list for the plus rule with **one common time shift**. In particular all joint frequencies agree. Yet no fixed integer shift works for all odd counts. The distinction can be seen with intervals containing just one integer.

## 1. A shift shared by every test in a finite list

For $\sigma\in\{1,-1\}$ write $T_\sigma(x)=x/2$ on evens and $(3x+\sigma)/2$ on odds. Let $A_\sigma(y,j,D;N)$ count positive starts $x$ coprime to three with

$$
  T_\sigma^N x=y,\qquad J_N(x)=j,\qquad
  T_\sigma^t x>y\quad(0\le t<N),\qquad
  0<\sigma(2^N y/3^j-x)<D .
$$

The positive target $y$ is coprime to three, $j\ge1$ counts odd departures, and $D>0$ is fixed. The window lies on the side of the prediction where the sign places its starts. Take $L=\max(0,\lceil\log_2(3^jD)\rceil)$ and $N\ge L+2$.

As in Note 171 §2, the candidate coefficients are

$$
     b=\sum_{i=1}^j3^{i-1}2^{N-l_i}<3^jD,
         \qquad 1\le l_1<\cdots<l_j\le N .
$$

The inverse positions $l_i$ are the locations of the odd steps when read from the destination. Their distances $N-l_i$ are all below $L$. The list of coefficients is independent of $N$ in this range. Each word contributes one start precisely when

$$
           2^N y\equiv \sigma b+u3^j\pmod{3^{j+1}}
                 \quad\text{for some }u\in\{1,2\}.                 \tag{1}
$$

Indeed $3^j x=2^Ny-\sigma b$. The reverse of an odd step takes $v$ to $(2v-\sigma)/3$ and the same prefix congruence test works for both signs. The strict arrival check in Note 171 uses $b/2^N<1/4$. Its lower bound on earlier sites still holds for the minus rule, since the reverse corrections then increase the sites.

For every $J\ge j$,

$$
           2^{3^J}\equiv-1\pmod{3^{j+1}}.
$$

This follows by cubing from $2=-1+3$. Negating (1) interchanges the signs and permutes the two choices of $u$. Consequently

$$
       \boxed{A_-(y,j,D;N)=A_+(y,j,D;N+3^J).}                      \tag{2}
$$

Choose $J$ to be the largest odd count in the list. The same shift works entry by entry even when $N$ is replaced in each entry by $N+h_i$ for its own fixed lag $h_i$, once the dates are large enough. The list is periodic with period $2\cdot3^J$. This is an equality of complete time series up to translation. It is stronger than agreement of individual means.

## 2. Width one forces a particular shift

Put $D=1$, $q=3^j$ and $j\ge2$. The only possible coefficients are

$$
                        q-2^j,\qquad q-2^{j-1}.                    \tag{3}
$$

In fact the exponents of two in $b$ are strictly decreasing nonnegative integers. Taking the smallest possible ones $j-1,\dots,0$ gives $q-2^j$. Raising just the largest exponent by one adds $2^{j-1}$. Raising it by two adds at least $3\cdot2^{j-1}$. Raising any other exponent requires raising both of the first two and adds at least $2^{j-1}+3\cdot2^{j-2}>2^j$. This proves (3).

Since the prediction is nonintegral, the sole candidate is its floor for the plus sign and its ceiling for the minus sign. In one period $2q$ there are exactly **four** successful dates for each sign. The two coefficients have different residues modulo $q$ and each supplies two lifts in (1). Moreover the signs have **disjoint** successful dates. Modulo $q$, their two sets for $2^N y$ are

$$
                    \{-2^j,-2^{j-1}\},\qquad \{2^j,2^{j-1}\}.
$$

An overlap would require $q$ to divide a power of two or three times a power of two. This cannot happen for $j\ge2$.

The least period is $2q$. If a nonzero translation modulo $2q$ preserved a four-element support, its order would divide both four and $2q$. The only possibility is order two, the shift by $q$, which instead gives the disjoint support of the other sign by (2).

Therefore every matching shift at this depth must be $3^j\bmod 2\cdot3^j$. For the list of width-one tests from $j=2$ through $J$, the smallest absolute shift is exactly $3^J$. A single shift working at all depths would be divisible by every power of three, but zero fails already at depth two.

## 3. The first date at 1

For $j\ge3$ and $y=1$ the first successful $N\ge\lceil\log_2 q\rceil+2$ is

$$
 \begin{aligned}
  N_+ &= j+3^{j-1}-\mathbf{1}_{j\ \mathrm{even}},\\
  N_- &= j+2\cdot3^{j-1}-\mathbf{1}_{j\ \mathrm{odd}} .
 \end{aligned}
$$

Write $b=q-2^{j-d}$ with $d=0,1$ and $k=N-j+d$. Then

$$
                x=2^{j-d}\frac{2^k+\sigma}{q}-\sigma .
$$

The least positive $k$ giving integrality is $3^{j-1}$ for plus and $2\cdot3^{j-1}$ for minus, by the order of 2 modulo $q$. The proposed dates are above the stated cutoff for $j\ge3$, and the cutoff forces $k>0$. At these least exponents the quotient is 1 modulo three in both cases. Indeed $2^{3^{j-1}}\equiv-1+q\bmod 3q$ by induction under cubing, and squaring gives $1-2q\bmod3q$. Thus the unit test requires $j-d$ odd for plus and even for minus. This proves the formulas.

| Odd steps | First plus date | First minus date | Smallest absolute matching shift |
|---:|---:|---:|---:|
| 3 | 12 | 20 | 27 |
| 4 | 30 | 58 | 81 |
| 5 | 86 | 166 | 243 |
| 8 | 2,194 | 4,382 | 6,561 |

## 4. Two targets on one clock

For positive units $y,z$ fix one sign. There are simultaneous width-one arrivals at a common late date for arbitrarily large $j$ **if and only if**
$$
                       y=z,\qquad y=2z,\qquad\text{or}\qquad z=2y.
$$

Indeed (3) requires $2^N y\equiv-\sigma2^{j-d}$ and $2^N z\equiv-\sigma2^{j-e}$ modulo $q$ for $d,e\in\{0,1\}$. Hence $q$ divides $2^d y-2^e z$. When $q>2\max(y,z)$ this forces equality. Conversely for any indicated relation choose $d,e$ giving equality. Choose $N$ arbitrarily late so $2^N y\equiv-\sigma2^{j-d}\bmod 3q$, possible because 2 generates the units. The same congruence holds for $z$ with $e$. The start formula then gives $x\equiv-\sigma\bmod 3$ in both cases, as required.

For two odd targets this recovers equality alone. In particular testing a target against a later odd site of its own path this way would detect an exact return. It still takes an argument about the actual forward path to force a return or a visit to 1.

## 5. Checks and limit of the control

Run **python collatz/checks/shifted-times.py**. The program checks 177,120 shift comparisons at three widths through $j=9$, including width one. It also checks 7,200 dates directly by forward iteration on the single candidate, and 8,978 ordered pairs of targets for the simultaneous test at $j=6$.

The obstruction applies to statistics invariant under translating the clock in this family of counts. It says nothing against a finite argument with a proved implication for every integer. The absolute phases distinguish the signs, but the phases alone have not determined the futures of the targets.
