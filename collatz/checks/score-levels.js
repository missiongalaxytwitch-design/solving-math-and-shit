"use strict";
// node collatz/checks/score-levels.js
// Independent forward enumeration, including all positive unit starts at fixed W.
// No simulated escaping component.
const ok = (condition, where) => { if (!condition) throw Error(where); };
const M = 46, A = 5, step = x => x % 2n ? (3n*x+1n)/2n : x/2n;
const shift = e => 1n << BigInt(e);
const pow = Array.from({length: A+1}, (_,i) => 3n**BigInt(i));
const starts = Array.from({length:A+1}, () => new Set());
let blocks = 0, edges = 0, padding = 0;
function visit(u,d,s,loss) {
  ok(u%3n && (u===4n || u%2n), "unit endpoint");
  const grid = pow[d]*u*shift(M-s);
  ok(grid + loss === 4n*shift(M), "cumulative score loss");
  ok(!starts[d].has(u), "repeated odd start");
  starts[d].add(u);
  let v = u*shift(M-s);
  for (let i=0; i<M-s; ++i) { v=step(v); ++padding; }
  ok(v===u, "initial padding");
  let h = 0, t = 0;
  while(v!==4n && t<=s) { h+=Number(v%2n); ++t; v=step(v); }
  ok(v===4n && h===d && t===s, "first arrival");
  if (d===A) return;
  let count=0;
  for(let e=1; e<=Math.max(6,M-s); ++e) {
    const z = u*shift(e)-1n;
    if(z%3n || z%9n===0n) continue;
    if(e<=6) ++count;
    if(s+e<=M) {
      ++edges;
      visit(z/3n,d+1,s+e,loss+pow[d]*shift(M-s-e));
    }
  }
  ok(count===2, "modulo nine");
  ++blocks;
}
visit(4n,0,0,0n);
console.log("clock",M,"odd levels",starts.map(s=>s.size).join(","));
console.log("six-label blocks",blocks,"inverse edges",edges,"padding steps",padding);
// At clock T, independently enumerate x <= W(x) = 4*2^T/3^a.
// Compare to collecting odd endpoints with cost at most T.
let tested = 0, fibers = 0, hits = 0;
for(let t=0;t<=14;t++) {
  const count = Array(A+1).fill(0);
  for(let x=1;x<=4*2**t;x++) {
    if(x%3===0) continue;
    ++tested;
    let v=BigInt(x),d=0,k=0;
    while(k<t && v!==4n) { d+=Number(v%2n); v=step(v); ++k; }
    if(k===t && v===4n && d<=A) { ++count[d]; ++hits; }
  }
  for (let d=0;d<=A;d++) {
    let n=0;
    for (const u of starts[d]) {
      let v=u,k=0;
      while(k<t && v!==4n) {v=step(v); ++k;}
      if(v===4n) ++n;
    }
    ok(n===count[d], "fiber enumeration");
    ++fibers;
  }
}
console.log("forward tests",tested,"fibers",fibers,"arrivals",hits);
