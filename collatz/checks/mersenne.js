"use strict";
// node collatz/checks/mersenne.js
// An upper bound on the fraction of excluded exponent classes in Note 063.
const H = 36, E = 20, N = 2048;
const D = 4n**BigInt(H+E) * 3n**BigInt(H);
function check(ok) { if (!ok) throw Error("invariant failed"); }
function div(x,y) { check(x%y===0n); return x/y; }
function decimal(x,d) { return "0."+String(x*10n**15n/d).padStart(15,"0"); }

// Prefix starts uniform in z mod 9. A compatible word with a odd
// inverses leaves max(2-a,0) fixed ternary digits.
const cache = new Map();
function cost(e,z) {
  const key = 9*e+z;
  if (cache.has(key)) return cache.get(key);
  let total = 0n, layer = new Map([[z,1n]]);
  for (let b=0; b<=H; ++b) {
    const next = new Map();
    function add(k,m) { next.set(k,(next.get(k)||0n)+m); }
    for (const [k,m] of layer) {
      const a = Math.floor(k/9), v = k%9;
      const q = a===0 ? 9 : a===1 ? 3 : 1;
      check(v<q && a<=b);
      const w = div(D,3n**BigInt(Math.max(a-2,0)));
      if (3n**BigInt(a)>2n**BigInt(e+b)) {
        total += m*w; // first strict crossing
      } else if (b===H) {
        // Fewer than two odd inverses may leave fixed ternary digits.
        const factor = 3n**BigInt(Math.max(2-a,0));
        total += m*div(w*factor*9n**BigInt(a),4n**BigInt(e+b));
      } else {
        add(9*a + (2*v)%q, m);
        if (q===1 || v%3===2)
          add(9*(a+1) + (q===9 ? ((2*v-1)/3)%3 : 0), m);
      }
    }
    layer = next;
  }
  cache.set(key,total);
  return total;
}

// For each odd s in the finite list, either it hits 1, cycles away,
// or any first visit to 1 would require at least E even steps.
let sum = 0n, hits = 0, cycles = 0, capped = 0;
for (let s=3; s<=N; s+=2) {
  const seen = new Set();
  let x = s, e = 0;
  while (x!==1 && x*2**e<2**E && !seen.has(x)) {
    seen.add(x);
    if (x%2) x=(3*x-1)/2;
    else { x/=2; ++e; }
  }
  if (x!==1 && seen.has(x)) { ++cycles; continue; }
  if (x*2**e>=2**E) {
    ++capped;
    sum += div(9n*D,4n**BigInt(E));
  } else {
    check(x===1 && e>=2 && e<E);
    ++hits;
    const z = ((7*2**e-s)%9+9)%9;
    sum += cost(e,z);
  }
}
check(hits+cycles+capped===N/2-1);
console.log("hit, cycle, capped",hits,cycles,capped);
console.log("finite upper bound, truncated", decimal(sum,D));
const scale = 32n*BigInt(N);
const num = scale*sum+81n*D, den = scale*D;
check(1000n*sum < 8n*D);
check(10000n*num < 93n*den);
console.log("including tail, truncated",decimal(num,den));
console.log("strictly below 93/10000");
