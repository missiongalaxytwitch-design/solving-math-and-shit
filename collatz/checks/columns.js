"use strict";
// node collatz/checks/columns.js
function check(ok) { if (!ok) throw Error("failed"); }
function run(x, steps) {
  let k = 0;
  for (let j = 0; j < steps; ++j) {
    if (x % 2n) { x = (3n * x + 1n) / 2n; ++k; }
    else x /= 2n;
  }
  return [x, k];
}
let suffixes = 0, lifts = 0, classes = 0, cells = 0, ordered = 0;
for (let k = 1; k <= 8; ++k) {
  const M = 3n ** BigInt(k), block = 2n ** BigInt(6 * k);
  const used = new Set();
  for (let t = 1n; t < M; ++t) {
    if (t % 3n === 0n) continue;
    let y = t, length = 0;
    for (let i = 0; i < k; ++i) {
      let j = 1, z = 2n * y;
      while (z % 9n !== 4n && z % 9n !== 7n) { ++j; z *= 2n; }
      check(j <= 6);
      y = (z - 1n) / 3n;
      check(y > 0n && y % 2n === 1n && y % 3n !== 0n);
      length += j;
    }
    const r = y * 2n ** BigInt(6 * k - length);
    check(r > 0n && r < block && !used.has(r));
    used.add(r);
    ++suffixes;
    for (const n of [0n, 1n, 41n, 2n ** 80n + 123n]) {
      const [out, count] = run(block * n + r, 6 * k);
      check(out === M * n + t && count === k);
      ++lifts;
    }
  }
  check(3n * BigInt(used.size) === 2n * M);
}
for (let k = 1; k <= 4; ++k) {
  const M = 3 ** k;
  const m = Math.ceil(Math.log2(M)) + 2, H = 2 ** m;
  for (let s = 0; s < M; ++s) {
    const ns = [];
    for (let n = 4 * H; n < 8 * H; ++n)
      if ((M * n + s) % H === 0) ns.push(n);
    check(ns.length === 4);
    ++classes;
    for (const n of ns) {
      const u = (M * n + s) / H;
      check((u - (M * ns[0] + s) / H) % M === 0);
      for (let j = -M + 1; j < M; ++j) {
        const v = 3, r = u % 8, U = (u - r) / 8;
        const a = U % M, Z = (U - a) / M;
        const [out, z] = run(BigInt(H * u + j), m + v);
        const [b, low] = run(BigInt(H * r + j), m + v);
        check(z === low && out === 3n ** BigInt(z + k) * BigInt(Z)
          + 3n ** BigInt(z) * BigInt(a) + b);
        ++cells;
      }
    }
  }
}
// Every subset of the gaps gives an ordered partition into survivor blocks.
for (let n = 1; n <= 14; ++n) {
  for (let cuts = 0; cuts < 2 ** (n - 1); ++cuts) {
    let id = 0;
    const blocks = new Set([0]);
    for (let j = 0; j < n - 1; ++j) {
      if (cuts & (1 << j)) ++id;
      blocks.add(id);
    }
    check(blocks.size === 1 + [...cuts.toString(2)].filter(c => c === "1").length);
    ++ordered;
  }
}
console.log(JSON.stringify({suffixes, lifts, classes, cells, ordered}));
