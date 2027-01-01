"use strict";
// node collatz/checks/isolation.js
function check(ok) { if (!ok) throw Error("check failed"); }
let binary = 0, affine = 0, edges = 0, nest = 0, merged = 0;
for (let n = 1; n <= 10; ++n) {
  for (let mask = 0; mask < 2 ** (n + 1); ++mask) {
    for (let e = 0; e < 2; ++e) {
      const label = i => (mask >> i) & 1;
      const directed = (i, j) => Number(label(i) === e && label(j) !== e);
      let iso = Number(label(0) === e), changes = 0;
      for (let j = 1; j <= n; ++j) {
        if (label(j) === e) iso = 0;
        if (j < n) changes += directed(j, j + 1);
      }
      check(directed(0, n) - changes <= iso && iso <= directed(0, 1));
      ++binary;
    }
  }
}
function orbit(x, steps) {
  let z = 0;
  for (let s = 0; s < steps; ++s) {
    if (x % 2) { ++z; x = (3 * x + 1) / 2; }
    else x /= 2;
  }
  return {x, z};
}
for (let m = 1; m <= 6; ++m) for (let v = 1; v <= 6; ++v) {
  const H = 2 ** v, R = 2 ** m - 1;
  for (let r = 0; r < H; ++r) {
    const rows = new Map();
    for (let j = -R; j <= R; ++j) {
      const {x: b, z} = orbit((2 ** m) * r + j, m + v);
      const W = H * b - (3 ** z) * r;
      for (const U of [1, 2, 7]) {
        const u = H * U + r;
        const out = orbit((2 ** m) * u + j, m + v);
        check(out.z === z && out.x === (3 ** z) * U + b);
        check(out.x * H === (3 ** z) * u + W);
        ++affine;
      }
      const key = z + "/" + W;
      if (rows.has(key)) ++merged;
      rows.set(key, {z, b, W});
    }
    const list = [...rows.values()].sort((a, b) => a.z - b.z);
    let gap = 0;
    for (let i = 1; i < list.length; ++i) {
      const lo = list[i - 1], hi = list[i], g = hi.z - lo.z;
      const I = hi.b - 3 ** g * lo.b;
      check(H * I === hi.W - 3 ** g * lo.W);
      check(H * Math.abs(I) <= 3 ** g * (Math.abs(hi.W) + Math.abs(lo.W)));
      gap += g;
      ++edges;
    }
    check(gap === list[list.length - 1].z - list[0].z);
  }
}
function oddPart(x) { while (x % 2 === 0) x /= 2; return x; }
// Labels here are artificial. Only f(2x)=f(x) is used for inclusion.
for (let mask = 0; mask < 256; ++mask) for (let n = 2; n <= 35; ++n) {
  const f = x => (mask >> (((oddPart(x) - 1) / 2) % 8)) & 1;
  let prev = Infinity;
  for (let r = 0; r <= 6; ++r) {
    const center = n * 2 ** r;
    let d = 1;
    while (f(center + d) !== f(n) &&
           (center <= d || f(center - d) !== f(n))) ++d;
    check(d <= center && d <= 2 * prev);
    if (r && d > 2 ** r) check(prev > 2 ** (r - 1));
    prev = d;
    ++nest;
  }
}
check(merged > 0);
console.log(JSON.stringify({binary, affine, edges, merged, nest}));
