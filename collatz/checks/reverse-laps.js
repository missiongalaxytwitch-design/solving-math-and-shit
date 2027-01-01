"use strict";
// node collatz/checks/reverse-laps.js
// c = 1 is the problem. Other odd c are separate positive controls.
function insist(ok, what) {
  if (!ok) throw Error(what);
}
function step(x, c) { return x % 2 ? (3 * x + c) / 2 : x / 2; }
function parents(y, c) {
  const r = [2 * y], v = 2 * y - c;
  if (v > 0 && v % 3 === 0) r.push(v / 3);
  return r;
}
// At these short horizons all values in the forward loop are exact integers.
// The optional extra cutoff exponents exercise paths near the boundary.
function compare(c, z, m, H, e) {
  const cap = BigInt(m) ** BigInt(e), Z = BigInt(z), M = BigInt(m);
  let forward = 0n, reverse = 0n;
  const seen = new Map();
  function grow(y, h, num, den) {
    if (h === H) return;
    for (const w of parents(y, c)) {
      const a = w % 2 ? 3n * num : num, b = 2n * den;
      if (a * M >= b * Z) continue;
      if (w % 2 && a * cap >= b * Z) {
        const key = w + "/" + (h + 1);
        insist(!seen.has(key), "duplicate inverse word");
        seen.set(key, a);
        reverse += a << BigInt(H - h - 1);
      }
      grow(w, h + 1, a, b);
    }
  }
  grow(z, 0, 1n, 1n);
  const count = seen.size;
  // Forward recurrence of the largest nonempty suffix gain.
  for (let x = 1; x <= z * 2 ** H; x += 2) {
    let v = x, g = 1, peak = 0, den = 1;
    for (let h = 1; h <= H; h++) {
      const mul = v % 2 ? 3 : 1;
      peak = mul * Math.max(peak, den);
      g *= mul;
      den *= 2;
      v = step(v, c);
      if (v !== z || peak * m >= den * z ||
          BigInt(g) * cap < BigInt(z * den)) continue;
      const key = x + "/" + h;
      insist(seen.get(key) === BigInt(g), "forward mismatch");
      seen.delete(key);
      forward += BigInt(g) << BigInt(H - h);
    }
  }
  insist(!seen.size && forward === reverse, "total");
  return count;
}
let cases = 0, arrivals = 0;
for (const [c, z, m] of [
  [1, 2, 2], [1, 5, 2], [1, 8, 3], [1, 11, 7], [1, 20, 11],
  [1, 27, 16], [1, 31, 17], [1, 41, 27], [5, 19, 19], [5, 38, 15],
  [7, 11, 4], [11, 31, 12], [17, 59, 23]
]) {
  for (const e of [2, 4, 13]) {
    arrivals += compare(c, z, m, 11, e);
    cases++;
  }
}
console.log("Forward/reverse cases and matched arrivals", cases, arrivals);

// Test one lap, the exact first omitted term at each phase, and
// the off-cycle branching rule. Rational quantities use common powers of two.
let phases = 0, sites = 0, branches = 0, omitted = 0;
function cycle(c, m) {
  const path = [];
  let x = m;
  do {
    path.push(x);
    x = step(x, c);
    insist(path.length <= 100 && x >= m, "wrong control cycle");
  } while (x !== m);
  const n = path.length, k = path.filter(x => x % 2).length;
  const D = 2n ** BigInt(n), Q = 3n ** BigInt(k);
  const M = BigInt(m), C = BigInt(c), L = Math.floor(Math.log2(m));
  insist(Q < D, "gain");
  for (let i = 0; i < n; i++) {
    sites++;
    const z = path[i], Z = BigInt(z);
    let a = 1n, b = 1n, sum = 0n, v = z;
    for (let h = 1; h <= n; h++) {
      const w = path[(i + n - h) % n];
      b *= 2n;
      if (w % 2) a *= 3n;
      insist(a * M < b * Z, "barrier");
      if (w % 2) {
        phases++;
        sum += a * (D / b);
        let num = a, den = b;
        while (num * M ** 13n >= den * Z) {
          num *= Q;
          den *= D;
          omitted++;
        }
        insist(num * BigInt(w) <= den * Z, "omitted geometric tail");
        if (num !== a) insist(num * D * M ** 13n >= den * Q * Z, "first loss");
        const y = 2 * v;
        insist(y === 3 * w + c && !path.includes(y) && y % 3, "other branch");
        // Strict relative continuation gain r_t < 2^(-t/16).
        function more(u, t, r, s) {
          if (t === L) return;
          for (const p of parents(u, c)) {
            const R = r * (p % 2 ? 3n : 1n), S = 2n * s;
            if (R ** 16n * (2n ** BigInt(t + 1)) >= S ** 16n) continue;
            insist(a * R * M < 3n * b * S * Z, "branch barrier");
            if (p % 2 && a * M ** 12n >= 3n * b * Z) {
              insist(a * R * M ** 13n >= 3n * b * S * Z, "branch cutoff");
              branches++;
            }
            more(p, t + 1, R, S);
          }
        }
        more(y, 0, 1n, 1n);
      }
      v = w;
    }
    insist(C * sum === 3n * Z * (D - Q), "lap identity");
  }
}
for (const [c, m] of [[1, 1], [5, 19], [5, 23], [7, 5], [11, 13],
                       [17, 23], [19, 5], [23, 41], [25, 95]]) cycle(c, m);
console.log("Cycle targets, odd phases, pre-cutoff terms, odd branches",
            sites, phases, omitted, branches);
