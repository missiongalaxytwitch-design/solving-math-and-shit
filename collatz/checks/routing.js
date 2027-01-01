"use strict";
// node collatz/checks/routing.js
// This also runs the arithmetic and disjointness checks of Note 066.
const {covers} = require("./branching.js");
function check(ok,reason) { if (!ok) throw Error(reason); }
function T(n) { return n%2n ? (3n*n+1n)/2n : n/2n; }
let lowOdd = null;
function inspect([step,first,word]) {
  const M=BigInt(step), r=BigInt(first), tests=[];
  let a=M,b=r;
  function site(A,B) {
    check(17n*A>=M && 17n*B>=r,"below interval");
    check(A<=44000n*M && B<=44000n*r,"above interval");
  }
  function odd() {
    check(a%2n===0n && b%2n===1n && b>=13n,"small odd edge");
    if (lowOdd===null || b<lowOdd) lowOdd=b;
  }
  function trim() {
    site(a,b);
    while (a%2n===0n && b%2n===0n) {
      a/=2n; b/=2n; site(a,b);
    }
  }
  for (const ch of word) {
    if (ch==="o") {
      odd();
      a=3n*a/2n;
      b=(3n*b+1n)/2n;
    } else if (ch==="q") {
      tests.push([a,b]);
      b++;
    } else {
      const j=BigInt(ch.charCodeAt(0)-64);
      const A=2n**(j-1n)*a, B=2n**(j-1n)*b;
      site(A,B); // shortcut image of the odd predecessor
      a=2n*A/3n; b=(2n*B-1n)/3n;
      odd();
    }
    trim();
  }
  // Check the ordinary part on the target side too.
  const end=[a,b];
  a=M; b=r+1n; trim();
  check(a===end[0] && b===end[1],"endpoint");
  return {M,r,tests};
}
const rows=covers.map(p=>p.map(inspect));
console.log("minimum odd edge source",String(lowOdd));

function hit5(n,record=false) {
  let yes=false;
  for (let j=0;j<=5000;j++) {
    if (record) check(n<=2200n && n>=1n,"root bound");
    if (n===1n) return yes;
    if (n===5n) {
      yes=true;
      if (record) return true; // do not traverse the deleted edge
    }
    n=T(n);
  }
  throw Error("unfinished trajectory");
}
check(!hit5(267n,true) && hit5(268n,true),"first root");
check(hit5(339n,true) && !hit5(340n,true),"second root");

function example(Y) {
  const seen=new Set();
  let leaves=0, up=0, down=0;
  function capacity(u) {
    check(!seen.has(u),"reused argument");
    seen.add(u);
    const x=3n*u;
    if (u>Y) {
      ++leaves;
      check(u<=25000n*Y,"overshoot");
      // These labels are obtained by ordinary forward iteration to 1.
      const left=hit5(x), right=hit5(u);
      if (!left && right) ++up;
      if (left && !right) ++down;
      return 1;
    }
    let sum=0;
    for(const list of rows) {
      const {M,r,tests}=list.find(t=>x%t.M===t.r);
      const k=(x-r)/M;
      let least=Infinity; // ordinary-only route may be reused
      for(const [a,b] of tests) least=Math.min(least,capacity((a*k+b)/3n));
      sum+=least;
    }
    return sum;
  }
  const from1=capacity(89n), from5=capacity(113n);
  check(up>=from1 && down>=from5,"packing bound");
  console.log(String(Y),seen.size,leaves,from1,from5,up,down);
}
console.log("Y, nodes, leaves, routes each way, observed counts each way");
for(const Y of [10000n,1000000n,100000000n]) example(Y);
