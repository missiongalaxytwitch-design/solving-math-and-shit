"use strict";
// node collatz/checks/signatures.js
function check(ok) { if (!ok) throw Error("failed check"); }
function run(x, m) {
  let j = 0;
  while (m--) {
    if (x % 2) { x = 3 * x + 1; ++j; }
    x /= 2;
  }
  return [j, x];
}
// Pack (j,b), 0 <= b < 3^j, in disjoint intervals [3^j,2*3^j).
function key(j, b) { return 3 ** j + b; }
let previous = new Set([0]);
let histories = 0, prefixes = 0, lifts = 0, nonunits = 0;
for (let m = 1; m <= 16; ++m) {
  const N = 2 ** m, first = new Map(), forward = new Map(), reverse = new Map();
  const classes = Array(m + 1).fill(0);
  for (let r = 0; r < N; ++r) {
    const [j, b] = run(r, m), id = key(j, b);
    check(b >= 0 && b < 3 ** j && (j === 0 || b % 3 !== 0));
    forward.set(id, (forward.get(id) || 0) + 1);
    if (!first.has(id)) {
      first.set(id, r);
      check(previous.has(r % (N / 2)));
      ++prefixes;
      ++classes[j];
    }
    for (let n = 1; n <= 4; ++n) {
      const [q, x] = run(N * n + r, m);
      check(q === j && x === (3 ** j) * n + b);
      ++lifts;
    }
  }
  const recovered = new Uint8Array(N);
  for (let word = 0; word < N; ++word) {
    // The parity bits are ordered backwards, beginning at the last step.
    // For each odd at reverse date i, add 3^j / 2^i modulo 3^q.
    let q = 0;
    for (let i = 0; i < m; ++i) q += (word >> i) & 1;
    const mod = 3 ** q;
    let inv = 1, power = 1, b = 0;
    const costs = [];
    let last = 0;
    for (let i = 1; i <= m; ++i) {
      inv = (inv + (inv % 2) * mod) / 2;
      if ((word >> (i - 1)) & 1) {
        b = (b + inv * power) % mod;
        power *= 3;
        costs.push(i - last);
        last = i;
      }
    }
    let r = b;
    for (const e of costs) {
      r = (2 ** e * r - 1) / 3;
      check(Number.isSafeInteger(r) && r > 0 && r % 2 === 1);
    }
    r *= 2 ** (m - last);
    check(r >= 0 && r < N && !recovered[r]);
    recovered[r] = 1;
    if (r && r % 3 === 0) ++nonunits;
    const id = key(q, b);
    reverse.set(id, (reverse.get(id) || 0) + 1);
    const [j, out] = run(r, m);
    check(j === q && out === b);
    ++histories;
  }
  check(forward.size === reverse.size);
  for (const [id, count] of forward) check(count === reverse.get(id));
  previous = new Set(first.values());
  console.log(m, first.size, classes.join(","));
}
let lo = 1.5, hi = 2;
for (let i = 0; i < 50; ++i) {
  const c = (lo + hi) / 2;
  if (c * Math.log(c) - (c - 1) * Math.log(c - 1) < Math.log(3)) lo = c;
  else hi = c;
}
const p = 1 / hi, alpha = Math.log2(3), D = alpha + Math.log2(p / (1 - p));
console.log(JSON.stringify({histories, prefixes, lifts, nonunits,
  kappa: hi, beta: alpha * p, eta: 1.5 * alpha / D}));
