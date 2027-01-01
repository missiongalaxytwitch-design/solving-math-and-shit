"use strict";
// node collatz/checks/crossings.js
// All variables used in integer comparisons are exact in this range.
function check(ok, msg) {
  if (!ok) throw Error(msg);
}
const v = 8;
let tested = 0, contacts = 0, prefixes = 0, pairs = 0;
let witness = null, maxSeen = 0;
for (let m = 1; m <= 9; ++m) for (let k = 0; k < m; ++k) {
  // The largest R with this k contains all smaller windows at the same barrier.
  const R = 2 ** (k + 1) - 1;
  const a = m - k;
  const states = new Map();
  const lower = [], upper = [];
  for (let u = 1; u <= 2 ** v; ++u) {
    const n = (2 ** m) * u;
    const minima = Array(v + 1).fill(Infinity);
    for (let j = -R; j <= R; ++j) {
      if (j === 0) continue;
      ++tested;
      let x = n + j, z = 0, signed = j, first = true;
      const positions = [];
      for (let s = 1; s <= m + v; ++s) {
        if (x % 2) {
          ++z;
          positions.push(s);
          x = (3 * x + 1) / 2;
        } else x /= 2;
        if (s <= m) {
          signed = signed % 2 ? (3 * signed + 1) / 2 : signed / 2;
          check(signed !== 0 && 2 * z - s >= -k, "signed lower bound");
        }
        if (s < m) continue;
        const t = s - m;
        if (!t) {
          check(x === (3 ** z) * u + signed, "signed translation");
          if (j === 2 ** k) check(z === Math.ceil(a / 2), "witness");
        }
        minima[t] = Math.min(minima[t], 2 * z - t);
        if (!first || 2 * z - t > a) continue;
        first = false;
        ++contacts;
        check(2 * z === t + a && x % 3 !== 0, "contact count or trit");
        const V = (2 ** t) * x - (3 ** z) * u; // scaled by 2^t
        let exp = (3 ** z) * j;
        for (let q = 1; q <= z; ++q) {
          const len = s - positions[z - q] + 1;
          check(len >= 2 * q, "terminal segment");
          exp += (3 ** (q - 1)) * (2 ** (s - len));
        }
        check(exp === (2 ** m) * V, "affine expansion");
        const value = V * 4 ** z;
        maxSeen = Math.max(maxSeen, Math.abs(value), Math.abs(exp));
        check(-(2 ** (t + 1)) * 3 ** z < value &&
              value < (2 ** t) * (4 ** z + 3 ** z), "intercept");
        const key = t + "/" + (u % 2 ** t);
        if (!states.has(key)) states.set(key, new Map());
        const entry = states.get(key);
        entry.set(V, j);
        check(entry.size <= 2, "three different arrivals");
        if (entry.size === 2 && !witness)
          witness = {m, R, u, t, offsets: [...entry.values()]};
      }
    }
    lower.push(a - Math.min(...minima));
    upper.push(Math.max(...minima) - 2 * Math.ceil(a / 2));
  }
  for (const entry of states.values()) {
    ++prefixes;
    if (entry.size === 2) ++pairs;
  }
  for (let w2 = 1; w2 <= v; ++w2) {
    const tail = Math.exp(-w2 * w2 / (2 * v));
    check(lower.filter(x => x >= w2).length <= 2 ** v * 2 * (v + 1) * tail,
          "lower tail");
    check(upper.filter(x => x >= w2).length <= 2 ** v * tail, "upper tail");
  }
}
check(Number.isSafeInteger(maxSeen), "integer precision");
console.log(JSON.stringify({tested, contacts, prefixes, pairs, witness, maxSeen}));
