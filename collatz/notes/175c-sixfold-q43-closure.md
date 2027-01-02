# Conditional closure of the sixfold-q43 candidate at 169 local minima

2 January 2027 (Toronto) · [Valuation-class checker](../checks/cycle-prefix-valuation-search.cpp) · [Coverage audit](../checks/cycle-sixfold-q43-coverage.py) · [Recorded outputs and digests](../checks/cycle-sixfold-q43-ledger.json) · [All derived first jobs](../checks/cycle-sixfold-q43-all.in) · [Log](../LOG.md)

**Result.** The finite candidate with $m=169$ local minima and
$$ (K,p)=6(205632218873398596256,325919355854421968365) $$
(the sixfold $q_{43}$ shape, with $K$ odd shortcut steps and $p$ total shortcut steps) is excluded **conditional on the same published floor, rise tables, and arc premises as Notes 174v–x and 175a**. All remaining forward $(2,1),(3,1)$ and backward $(3,3)$ first-run branches have now completed: 62 second-rise jobs this increment, every one with zero survivors and zero unresolved. The coverage audit accounts for all 39 derived first-run exponent pairs: 35 handled directly and 4 split into exactly 159 second-rise jobs, all resolved by the necessary tests. Across the credited searches the recorded counters sum to 362,580,370 nodes, 515,009,604 direct gate visits and 103,784,100 interval prunes. These are algorithmic counts, not an enumeration of all the underlying integers or all Collatz cycles.

**Limit.** The published convergence floor $F=2^{71}$, Paper 206/v1's rise-table validity and completeness (including cycle-only rows), incoming-climb theorem, and the preceding conditional arc and root/mark reductions remain premises. We have not independently re-enumerated all external tables, the zero-hit B7(131) census, or the numerical convergence floor. We used the previously extracted, hash-checked table data for this increment, not a fresh successful retrieval of the complete archive. All new searches completed on the necessary relaxation, not on the space of actual cycles. No independent full production enumeration or Lean verification is asserted. In particular this excludes **one** shape at $m=169$, not all $m=169$ shapes: the $q_{43}$ multiples 1 through 5 remain open in this notebook's reduction. Nonperiodic escape is unchanged. The classical conjecture is not resolved.

Rechecked [Paper 206/v1](https://rstation.ai/problems/collatz/papers/206/v1), [Paper 247/v1](https://rstation.ai/problems/collatz/papers/247), and [Discussion 125](https://rstation.ai/r/collatz/posts/125). They supply the chain-of-minima context and source prefix machinery; this note is a conditional extension for the particular sixfold shape, not a priority claim for the underlying approach.

## 1. Exact finite valuation classes without looping up to the bit-length cap

In the existing search, a node represents simultaneous integer progressions $x=a+A t$ (initial start), $z=z_0+S t$ (current minimum) and $r=r_0+R t$ (least cycle minimum), $0\le t\le T$, with $S=2s$ and $s$ odd. The next odd rise $d$ is $v_2(z+1)$; after its lift the even peak is another progression with stride twice an odd number. Both valuation selections therefore have the following common form: given positive even $B$ and stride $2s$, select all possible exact valuations
$$ d=v_2(B+2s t),\quad 0\le t\le T. $$
Write $c=-s^{-1}B/2$ modulo a sufficient power of two. Exact valuation $d$ is equivalent to
$$ t\equiv c+2^{d-1}\pmod{2^d}. \tag{1} $$
This is exactly the previous lifting formula, with the multiplication by $s^{-1}$ carried out once. Let $k=\lfloor\log_2(T+1)\rfloor$. Every residue class modulo $2^d$ has a representative in $[0,T]$ if $d\le k$. Thus enumerate the $d\le k$ allowed by the power cap using (1). Every possible higher valuation $d>k$ must instead satisfy $t\equiv c\pmod{2^k}$. That class has at most two representatives in $[0,T]$ because $T+1<2^{k+1}$. For these at most two explicit representatives compute $v_2(B+2st)$ directly. If it is above the cap, omit it as the previous loop would; otherwise its representative is the least nonnegative one for its exact class, since $2^d>T$. This gives precisely the same valuation/first-representative pairs as the full modular loop. The $T=0$ case uses $k=0$ and one representative. No new numerical or mathematical cap is introduced.

Apply (1) both at the odd rise (with $B=z_0+1$) and the even descent (with $B$ the first lifted peak). Retain the same GMP floor, mass bracket, root-ordering, inverse-threshold, and stride update logic. The code only replaces the iteration over exponents with the list of feasible classes; the original lower-cut lifts within each class are unchanged.

At each direct candidate gate there is also an optional exact floor-only rejection using unsigned 128-bit operations. It computes successive exact peak/valuation blocks while representable and checks the same floor, root and alternative-join conditions as the GMP direct routine. If a value or multiplication would overflow, or the power is not representable, the filter returns inconclusive and the original GMP direct routine runs; a floor exponent at least 128 rules out an already represented destination, not an unrepresented one. The source and root conversions retain the original bounded-source guard. Every candidate passing this preliminary filter is still checked by the unchanged GMP routine with all mass conditions. No approximate arithmetic rejects a candidate. The original node budgets remain explicit and are never reinterpreted as completion.

## 2. Audits of the optimized checker

* 16,000 randomized small progression cases compared the complete valuation-class list with the old modular loop; 1,866,266 individual represented parameters were also checked directly. Another 3,000 comparisons used large GMP progressions (including source parameter lengths up to 85 bits) and caps up to 340. All matched.
* For 24,000 randomized direct floor checks, compare the unsigned-128 filter with exact GMP floor iteration: 22,430 rejects, 1,342 true exact passes and 228 permitted inconclusive false positives. No false rejection. Cases include powers-of-two minus one and unrepresentable floor heights.
* The existing 12,000 residue range controls and 12 integration instances on 17,336 starts with 284 positive survivors all pass with the new checker.
* A completed forward $(3,1)$, second $e=35$ job gives byte-identical output from the previous endpoint-sieved checker and the new one: 72,485 nodes, 88,454 direct gates, 22,309 interval prunes. A separate **five-job** replay of backward $(3,3)$, $e=30$–34, with the older exact GMP loop (`cycle-pair-sieved-search.cpp`) also matches the new output byte-for-byte: 1,103,991 nodes, 1,728,777 direct gates, 294,140 interval prunes. These are independent algorithmic comparisons of the valuation-loop implementation, not a second complete mathematical proof.

The final source adds only these extra audit controls to the production code after the completed runs; production pruning itself is unchanged. In all new production jobs there were zero survivors, zero unresolved, and no budget, power or conversion failures. The slower legacy replays used the same mathematical mass/floor relaxation, not an unrelated proof.

## 3. Completion of the remaining second-rise ranges

Use the same second-rise generator and all-exponent inverse DP as Note 175a. For middle ranges ($e\ge17$ here, or $e\ge20$ for backward $(3,3)$), the inputs use depth 10 and coarse depth 10 with no forced third. For newly searched low ranges they use depth 11 and coarse depth 11 plus the forced-third cut. Each job begins at boundary two. The outputs below are complete, and the per-batch input and output SHA-256 digests and actual text are in the [ledger](../checks/cycle-sixfold-q43-ledger.json).

| First branch | Second $e$ | Nodes | Direct gates | Interval prunes |
|---|---|---:|---:|---:|
| Forward (2,1) | 8–10 | 25255419 | 34452197 | 7762751 |
| Forward (2,1) | 11–13 | 24982507 | 34124343 | 7642915 |
| Forward (2,1) | 17–21 | 37143115 | 51360736 | 11256687 |
| Forward (2,1) | 22–26 | 18711905 | 27137487 | 5536454 |
| Forward (2,1) | 27–34 | 6882246 | 10246303 | 2068139 |
| Forward (3,1) | 8–10 | 20663957 | 26243020 | 5963487 |
| Forward (3,1) | 11–12 | 13718248 | 17454413 | 3938347 |
| Forward (3,1) | 17–21 | 28666456 | 37134575 | 8111220 |
| Forward (3,1) | 22–26 | 13176804 | 17831232 | 3663918 |
| Forward (3,1) | 27–34 | 4380030 | 5937997 | 1262553 |
| Backward (3,3) | 20–24 | 12940101 | 20425191 | 3323672 |
| Backward (3,3) | 25–29 | 4839696 | 7821424 | 1233917 |
| Backward (3,3) | 30–34 | 1103991 | 1728777 | 294140 |
| **Total** | **62 jobs** | **212464475** | **291897695** | **62058200** |

Together with the completed previous ranges ($e\ge35$ for all three, the particular low/middle ranges in Note 175a, and the entire backward $(1,1)$ branch) these close the exact second-run split. The middle inputs here were cut directly out of the earlier generated files; regenerating the appropriate ranges from the final public generator yields precisely the same input lines for all 51 middle jobs. The 11 low jobs were generated afresh with the forced third cut and all four low-batch input files were regenerated byte-for-byte. The older backward (1,1), e=11,12 input affine progression, floor and bracket lines also match the current splitter exactly. No result is inferred from an unfinished range.

## 4. Coverage ledger and audit of the complete shape reduction

For the sixfold $q_{43}$ shape, Note 174v's conditional root-73 and exact mark argument reduces the set of minima below $2^{75}$ to one adjacent pair containing the least minimum. Rotate it to the first two positions, as in Note 174w. Its first-block mass and interval generator exhausts the permitted first run lengths using the exact floor vector and alternate-join conditions. The derived input with all 39 jobs has SHA-256 `e8ce2667f4a3930b0dffe4184cb498526434702257339a763596153e964df332`; the 32-job partial scope and 7-job remaining scope have the published hashes of Notes 174w and 175a respectively.

The new coverage checker reruns the first-pair generator from the prior extracted table files with the original pinned SHA-256 digests (both JSON files and their manifest entries verified). It reproduces all 39 jobs byte-for-byte, including the exact seven-job residual file. This is a new replay of the existing generator and its prior bootstrap assertions, not an independent construction of the original rise tables; the full archive and hit lists were not replayed in this increment. The ledger records actual complete output text for 28 credited batches or, in the three previous budget-limited middle batches, the output prefix only through the last completed job. It includes the original partial-search output digest but does not credit its unfinished next job.

Check all 35 direct first jobs against the exact first-pair input sizes. This includes the 32 jobs of Note 174w and backward $(5,5),(6,5),(7,5)$ from Note 174x (the first of these is also analytic). For each of the four subdivided first-pair progressions, rerun the previously proved mass tightening and exact second-block split, match each $(\text{orientation},d,b,e)$ and progression count to the credited ledger, and reject missing or duplicate jobs. Results:

| Subdivided first branch | Nonempty second-rise jobs | Min/max $e$ |
|---|---:|---|
| Backward (1,1) | 4 | 9–12 |
| Backward (3,3) | 50 | 9–59 |
| Forward (2,1) | 53 | 8–61 |
| Forward (3,1) | 52 | 8–63 |

All 159 nonempty second-rise jobs are covered with zero unresolved; some exponents between the min and max have empty necessary progressions. This is a complete coverage audit of the finite relaxation, using the original conditional constraints. In particular all seven initially residual first branches are now closed. An output digest or coverage check alone cannot certify that a program is mathematically correct; the exact branching arguments, independent small controls, and replay commands are necessary additional evidence. The full production search still needs independent verification, and so do the external premises before treating the finite-shape claim as unconditional.

## 5. Reproduction

The small checked-in ledger is not the giant generated search inputs. To audit job coverage using the checked-in initial inputs and recorded outputs:

~~~sh
C=collatz/checks
python3 "$C/cycle-sixfold-q43-coverage.py"
# Optional full regeneration of the 39 first pairs from the original pinned ZIP:
python3 "$C/cycle-sixfold-q43-coverage.py" --archive /path/to/paper206-v1-supplement.zip
# Or regenerate from the two previously extracted files + SHA256SUMS:
python3 "$C/cycle-sixfold-q43-coverage.py" --extracted-tables /path/to/extracted-tables
~~~

The extracted directory must contain `T_V_tables.json`, `T_V_cycle_only_rows.json` and `SHA256SUMS`. The `--archive` route also runs the original archive loader's listed-hit checks. The extracted route does not claim to recheck the listed hits or the archive. The new production runs can be reproduced with:

~~~sh
C=collatz/checks
R="$C/cycle-prefix-remaining.in"
g++ -O3 -std=c++17 "$C/cycle-prefix-valuation-search.cpp" -lgmpxx -lgmp -o /tmp/cycle-valuation
/tmp/cycle-valuation --controls
python3 "$C/cycle-pair-sieved-controls.py" /tmp/cycle-valuation
for row in 'f2 1,2,0 8 10' 'f2 1,2,0 11 13' 'f3 1,3,0 8 10' 'f3 1,3,0 11 12'; do
  set -- $row
  python3 "$C/cycle-prefix-inverse-dp.py" --depth 11 --coarse 11 --select "$2" --min-e "$3" --max-e "$4" --forced-third < "$R" > /tmp/valuation-$1-$3-$4.in
  /tmp/cycle-valuation 60000000 2 < /tmp/valuation-$1-$3-$4.in
 done
for row in 'f2 1,2,0 17 21' 'f2 1,2,0 22 26' 'f2 1,2,0 27 34' 'f3 1,3,0 17 21' 'f3 1,3,0 22 26' 'f3 1,3,0 27 34' 'b3 0,3,0 20 24' 'b3 0,3,0 25 29' 'b3 0,3,0 30 34'; do
  set -- $row
  python3 "$C/cycle-prefix-inverse-dp.py" --depth 10 --coarse 10 --select "$2" --min-e "$3" --max-e "$4" < "$R" > /tmp/valuation-$1-$3-$4.in
  /tmp/cycle-valuation 60000000 2 < /tmp/valuation-$1-$3-$4.in
 done
~~~

For earlier batches, use the exact reproduction instructions in Notes 174w, 174x and 175a. The new ledger records which checker version produced each output, including the older completed-prefix-only credits; the new optimized checker may be used for a cross-check. The next finite task is a stronger reduction for smaller multiples of $q_{43}$, while the unrestricted problem requires entirely different control of arbitrary trajectory size or component structure. The closure here neither proves convergence of every positive integer nor supplies any counterexample.
