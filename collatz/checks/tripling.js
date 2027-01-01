"use strict";
// node collatz/checks/tripling.js
// Each letter acts on the current positive integer, from left to right.
const rules = [
  "oe",
  "i",
  "ooee",
  "dii",
  "oooddiQiQ",
  "iQ",
  "oddiiQ",
  "ooeoddiiiQ",
  "oooddiQoddiQiQ",
  "dddddiQoooeoeeeei",
  "ooeoddddiQooddiQiQoeee",
  "oooddiQooddiQddiiQoeoeee",
  "oooddiQoooddiQoddiQoddiQiQoeee",
  "ooeoddiddiQiQ",
  "ooeoddddiQddiiQoeoeee",
  "ooeoddddiQooddiQoddiQiQoeee",
  "dddiiQoe",
  "oooddiQoooddiQoddiQiQiQ",
  "didddiiQoeoe",
  "oooddiQddddiiiiQoeee",
  "dididddddiQoooeoeeoeeee"
];
const M = 3888; // 16 * 243
function check(test, what) { if (!test) throw Error(what); }

// The current value is A*k + b on the whole progression M*k+r (k>=0).
// This routine has no dependence on the original search.
function certify(r, word) {
  let A = M, b = r;
  const queries = [];
  for (const c of word) {
    switch (c) {
      case "e":
        if (A % 2 || b % 2) return;
        A /= 2; b /= 2; break;
      case "o":
        if (A % 2 || !(b % 2)) return;
        A = 3 * A / 2; b = (3 * b + 1) / 2; break;
      case "d":
        A *= 2; b *= 2; break;
      case "i":
        if (A % 3 || b % 3 !== 2) return;
        A = 2 * A / 3; b = (2 * b - 1) / 3; break;
      case "Q":
        if (A % 18 || b % 18 !== 15) return;
        A /= 3; b /= 3;
        check(A % 6 === 0 && b % 6 === 5, "query outside 6k+5");
        queries.push([A, b]); break;
      default: throw Error("bad letter");
    }
    check(Number.isSafeInteger(A) && Number.isSafeInteger(b) &&
          A > 0 && b > 0 && A < 10 ** 8 && b < 10 ** 8, "integer range");
  }
  if (A % 3 || b % 3 === 0 || 10 * A > 9 * M) return;
  if (r === 1) {
    if (b !== 1 || 10 * (A + b) > 9 * (M + r)) return;
  } else if (10 * b > 9 * r) return;
  for (const [C, D] of queries)
    if (5 * C < M || 5 * D < r || C > 17 * M || D > 17 * r) return;
  if (queries.length > 5 || word.length > 30) return;
  return {A, b, queries};
}

// Independent direct replay at boundary points and a large lift.
function replay(n, word) {
  let x = n;
  const queries = [];
  for (const c of word) {
    const old = x;
    if (c === "Q") {
      check(x % 18n === 15n, "direct query");
      x /= 3n;
      queries.push(x);
    } else if (c === "d" || c === "i") {
      x = c === "d" ? 2n * old : (2n * old - 1n) / 3n;
      check((x % 2n ? (3n * x + 1n) / 2n : x / 2n) === old, "inverse");
    } else {
      check(c === (x % 2n ? "o" : "e"), "parity");
      x = x % 2n ? (3n * x + 1n) / 2n : x / 2n;
    }
  }
  check(x % 3n !== 0n && 10n * x <= 9n * n, "descent");
  return {x, queries};
}
let total = 0, ordinary = 0, checks = 0;
const uses = rules.map(() => 0), all = [];
for (let r = 1; r < M; r += 2) {
  if (r % 3 === 0) continue;
  const i = rules.findIndex(w => certify(r, w) !== undefined);
  check(i !== -1, "uncovered " + r);
  const word = rules[i], row = certify(r, word);
  ++total;
  ++uses[i];
  if (!row.queries.length) ++ordinary;
  all.push(...row.queries);
  for (const k of [r === 1 ? 1n : 0n, 2n, 2n ** 96n + 7n]) {
    const n = BigInt(M) * k + BigInt(r);
    const {x, queries} = replay(n, word);
    check(x === BigInt(row.A) * k + BigInt(row.b), "affine output");
    check(queries.length === row.queries.length, "query count");
    row.queries.forEach(([A, b], j) =>
      check(queries[j] === BigInt(A) * k + BigInt(b), "query formula"));
    ++checks;
  }
}
check(total === 1296 && uses.every(Boolean), "cover");
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
const period = all.reduce((m, [A]) => m / gcd(m, A) * A, 1);
check(Number.isSafeInteger(period) && period % 6 === 0 && period < 100000000,
      "period");
const occupied = new Uint8Array(period / 6);
let size = 0;
for (const [A, b] of all) {
  check(period % A === 0, "modulus");
  for (let x = b % A; x < period; x += A) {
    const j = (x - 5) / 6;
    if (!occupied[j]) { occupied[j] = 1; ++size; }
  }
}
console.log(JSON.stringify({total, ordinary, checks, uses, queries: all.length,
  period, size, density: size / period}));
