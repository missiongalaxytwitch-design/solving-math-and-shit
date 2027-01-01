"use strict";
// node collatz/checks/sieve.js
// Certificate and selection rule from Note 060. The count below is by input n.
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

const certificates = [];
let assigned = 0;
for (let r = 1; r < M; r += 2) if (r % 3) {
  const i = rules.findIndex(w => certify(r, w));
  check(i >= 0, "uncovered residue");
  certificates[r] = certify(r, rules[i]);
  ++assigned;
}
check(assigned === 1296, "cover");
function T(x) { return x % 2n ? (3n*x+1n)/2n : x/2n; }
function prefix(x,h) {
  const out = new Set([x]);
  while (h--) { x = T(x); out.add(x); }
  return out;
}
function testRow(n, h, row, stats, retained, cases) {
  const k = Math.floor(n / M);
  const lift = ([A,b]) => BigInt(A*k+b);
  const N = BigInt(n), end = lift([row.A, row.b]);
  const high = new Set();
  function include(x) {
    for (const y of prefix(x,h)) {
      if (y < N) return false;
      high.add(y);
    }
    return true;
  }
  ++stats.rows;
  stats.edges += row.queries.length;
  if (!row.queries.length || !include(N)) return;
  ++stats.highStart;
  const low = prefix(end,h);
  function disjoint(list) {
    for (const x of list) if (high.has(x)) return false;
    return true;
  }
  for (const pair of row.queries) {
    const u = lift(pair);
    check(u % 6n === 5n && 5n*u >= N && u <= 17n*N, "input bounds");
    if (!include(T(3n*u))) return;
    ++stats.highBoth;
    if (disjoint(low) && disjoint(prefix(u,h))) {
      ++stats.kept;
      if (cases) cases.set(n, row);
      retained.add(Number(u));
      if (stats.examples.length < 4) stats.examples.push([n,Number(u)]);
    }
    if (!include(u)) return;
  }
}
const cases = new Map();
function test(extended) {
  const retained = new Set();
  const stats = {extended, rows:0, edges:0, highStart:0, highBoth:0, kept:0, examples:[]};
  for (let n=5; n<2**20; n+=2) if (n%3) {
    const b = n.toString(2).length;
    const h = extended ? b + Math.floor(b*b/8) : b;
    testRow(n,h,certificates[n%M],stats,retained,extended ? cases : null);
  }
  stats.distinct = retained.size;
  console.log(JSON.stringify(stats));
  return retained;
}
const shorter = test(false), longer = test(true);
for (const u of longer) check(shorter.has(u), "nested sets");

function stillPresent(n,h,row) {
  const answers = new Set();
  testRow(n,h,row,{rows:0,edges:0,highStart:0,highBoth:0,kept:0,examples:[]},answers);
  return [...answers];
}
let maxClearanceStep = 0, last = [];
for (const [n,row] of cases) {
  let lo = 0, hi = 1;
  while (stillPresent(n,hi,row).length) {
    check(hi < 1024, "unresolved case in this sample");
    lo = hi;
    hi *= 2;
  }
  while (hi - lo > 1) {
    const mid = Math.floor((lo+hi)/2);
    if (stillPresent(n,mid,row).length) lo = mid;
    else hi = mid;
  }
  if (hi > maxClearanceStep) { maxClearanceStep = hi; last = []; }
  if (hi === maxClearanceStep) last.push([n,stillPresent(n,lo,row)]);
}
console.log(JSON.stringify({rowsLeft:cases.size,maxClearanceStep,last}));
