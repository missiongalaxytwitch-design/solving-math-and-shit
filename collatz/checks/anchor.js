"use strict";
// node collatz/checks/anchor.js
// Check the two finite orbit claims and the applications to Notes 060 and 061.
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

function T(x) { return x % 2n ? (3n*x+1n)/2n : x/2n; }
function orbit(m, bound) {
  let x = BigInt(m), hi = 0n;
  for (let j=1; j<=10000; j++) {
    x = T(x);
    if (x>hi) hi=x;
    check(x!==15n && x!==46n && x<bound &&
      (x<140n || x>143n), "possible meeting from " + m);
    if (x===1n) return Number(hi); // The rest is 2, 1, ...
  }
  throw Error("orbit check incomplete");
}
const small = [], large = [];
for (let m=1; m<=15; m++) small.push(orbit(m,140n));
for (let m=15; m<144; m+=18) large.push(orbit(m,424n));
console.log("maxima after at least one step, through 1", small, large);
const K = 166n, n = 2n**K-1n, u = n/3n, y = T(n);
check(n % 243n === 15n && T(u) === 2n**(K-1n), "Mersenne");
const v = 9n*u + 2n;
check(v%6n===5n && T(T(T(3n*v)))===T(T(T(n))), "attainment");
const mod864 = new Set(), hits = [];
let count = 0;
for (let r=1; r<M; r+=2) if (r%3) {
  const w = rules.find(w=>certify(r,w));
  for (const [C,D] of certify(r,w).queries) {
    ++count;
    if (C===864 && D%96===53) mod864.add(D%864);
    if (u<BigInt(D) || (u-BigInt(D))%BigInt(C)) continue;
    const k = (u-BigInt(D))/BigInt(C);
    const N = BigInt(M)*k+BigInt(r);
    const b = N.toString(2).length, h = b+Math.floor(b*b/8);
    let drop = 0, z = y;
    while (drop<=h && z>=N) { z=T(z); ++drop; }
    check(drop<=h, "no exclusion by common drop");
    hits.push({r,h,drop});
  }
}
check(count===575 && mod864.size===9 && hits.length===4, "coverage");
console.log("residues", [...mod864].sort((a,b)=>a-b));
console.log("possible sources at K=166", JSON.stringify(hits));
