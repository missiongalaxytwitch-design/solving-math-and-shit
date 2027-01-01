"use strict";
// node collatz/checks/triangular.js
function check(ok) { if (!ok) throw Error("failed check"); }
function T(x) { return x % 2 ? (3 * x + 1) / 2 : x / 2; }
function walk(x, h) {
  let count = 0;
  while (h--) { count += x % 2 !== 0; x = T(x); }
  return [x, count];
}
for (let n = 1; n <= 4096; ++n)
  check(T(3 * n + 1) === T(n % 2 ? n : 9 * n + 4));

let offsets = 0, multiples = 0, hits = 0, maxStates = 0, lifts = 0, shared = 0;
const v = 9;
for (let k = 2; k <= 4; ++k) for (let s = k + 1; s <= k + 3; ++s) {
  const H = 2 * s + 1;
  const d2 = s - k;
  let w = 1;
  while ((3 * w + 1) % 2 ** (s + 1)) w += 2;
  const residue = w * 2 ** s;
  check(residue < 2 ** H && walk(residue, H)[1] === 1);
  const groups = new Map();
  for (let u = 1; u <= 2 ** v; ++u) {
    const x = residue + u * 2 ** H;
    const counts = Array(v + 1).fill(0);
    for (let a = 0; a <= 3 && 3 ** a < 2 ** (k + 1); ++a) {
      for (let I = 1 - 2 ** k; I < 2 ** k; ++I) {
        if (a === 0 && I === 0) continue;
        if (I) ++offsets; else ++multiples;
        const start = 3 ** a * x + I;
        let y = start, z = a, first = true;
        const odd = [];
        for (let i = 1; i <= H + v; ++i) {
          if (y % 2) { ++z; odd.push(i); }
          y = T(y);
          check(Number.isSafeInteger(y));
          if (i <= H) check(2 * z - i >= d2 - H);
          if (i < H) continue;
          if (i === H) check(2 * z >= d2);
          const t = i - H;
          if (!first || 2 * z - t > d2) continue;
          ++hits;
          if (++counts[t] === 2) ++shared;
          first = false;
          check(2 * z - t === d2);
          for (let j = 1; j <= odd.length; ++j)
            check(i + 1 - odd[odd.length - j] >= 2 * j);
          const center = 3 ** z * x;
          const scaled = y * 2 ** i;
          check(Number.isSafeInteger(center) && Number.isSafeInteger(scaled));
          const F = scaled - center - 3 ** (z - a) * I;
          check(0 <= F && F < 2 ** i);
          const numerator = (scaled - center) * 4 ** z;
          const error = 3 ** z * 2 ** (s + t);
          const cap = (4 ** z - 3 ** z) * 2 ** i;
          check(Number.isSafeInteger(numerator) && Number.isSafeInteger(cap + error));
          check(-error <= numerator && numerator <= cap + error);
          check(cap + 2 * error < 4 ** z * 2 ** i);
          check(2 * (scaled - center) > -(2 ** i) &&
                2 * (scaled - center) < 3 * 2 ** i);
          const key = t + "/" + (u % 2 ** t);
          if (!groups.has(key)) groups.set(key, new Set());
          const group = groups.get(key);
          group.add(scaled - center);
          maxStates = Math.max(maxStates, group.size);
          check(group.size === 1);
        }
        const shifted = walk(start + 3 ** a * 2 ** (H + v), H + v);
        check(shifted[0] === y + 3 ** z && shifted[1] === z - a);
        ++lifts;
      }
    }
  }
}
check(hits > 0);
console.log(JSON.stringify({offsets, multiples, hits, maxStates, lifts, shared}));
