"use strict";
// node collatz/checks/octave.js
// Exact b = 1/8. Only the final display uses floating point.
const caps = [1024, 2048, 4096, 8192, 10000, 16384, 20000, 32768,
              50000, 65536, 100000, 131072, 262144];
const top = Math.max(...caps);
const T = x => x % 2 ? (3 * x + 1) / 2 : x / 2;
const S = 10n ** 24n;
const frac = (n, d) => S * BigInt(n) / BigInt(d);
const assert = (ok, where) => { if (!ok) throw Error(String(where)); };
const abs = a => a < 0n ? -a : a;

// The samples terminate. Fail explicitly on an unfinished orbit.
// Store the earliest minimizer of 2^i (T^i x)^8 and both peaks.
const paths = new Map([[1,{date:0,min:1n, head:1, prefix:1, peak:1}]]);
function path(x) {
  const stack = [];
  while (!paths.has(x)) {
    assert(stack.length < 5000 && Number.isSafeInteger(3*x+1), x);
    stack.push(x);
    x = T(x);
  }
  let p = paths.get(x);
  while (stack.length) {
    x = stack.pop();
    const here = BigInt(x) ** 8n;
    const later = p.min * 2n;
    const peak = Math.max(x,p.peak);
    p = here <= later ? {date:0,min:here,head:x,prefix:x,peak}
        : {date:p.date+1,min:later,head:p.head,prefix:Math.max(x,p.prefix),peak};
    paths.set(x,p);
  }
  return p;
}
for (let x=1; x<=top; ++x) path(x);
let sampled = 0;
for (let x=1; x<=top; ++x) {
  const p = paths.get(x);
  assert(p.peak === Math.max(p.prefix,paths.get(p.head).peak), x);
  if (x % 101 && x>300) continue;
  let date=0,min=null, y=0, prefix=0, peak=0;
  for (let t=0,v=x; ; ++t,v=T(v)) {
    peak=Math.max(peak,v);
    const a = (BigInt(v)**8n) << BigInt(t);
    if (min===null || a<min) { date=t; min=a; y=v; prefix=peak; }
    if (v===1) break;
  }
  assert(date===p.date && min===p.min && y===p.head && prefix===p.prefix && peak===p.peak,x);
  ++sampled;
}

// K = atanh(1/7). Lost floors plus tail < 25 grid units.
let K=0n;
for (let i=1n; i<48n; i+=2n) K+=frac(1n,i*7n**i);
assert(S*49n < 48n*49n*7n**49n, "K tail");
function show(q) {
  const scale=1000000n;
  const lo=q*scale/(K+25n), hi=(q+BigInt(top))*scale/K;
  assert(hi-lo<=1n,"precision");
  return (Number(lo)/1e6).toFixed(6);
}
function test(X) {
  const errors = new Map(), layers = new Map();
  const cell = (y,t,a) => {
    const id = y*8192+t;
    layers.set(id,(layers.get(id)||0n)+a);
  };
  function credit(y,amount) {
    if (y) errors.set(y,(errors.get(y)||0n)+amount);
  }
  const label = x => x<=X && paths.get(x).prefix<=X ? paths.get(x).head : 0;
  let shell=0n, success=0n, split=0n, count=0;
  for (let x=1; x<=X; ++x) {
    const p=paths.get(x), y=label(x), next=label(T(x));
    const q=frac(1,2*x);
    credit(y,(x%3===2 ? frac(3,2*x-1) : 0n)-q);
    // Check L_{t+1}^X against the surviving inverse children at (y,t).
    if (y) {
      const t=p.date;
      assert(t<8192,"date");
      if (t) cell(y,t-1,frac(1,x));
      if (2*x<=X) cell(y,t,-q);
      if (x%3===2) {
        const z=(2*x-1)/3;
        if ((BigInt(z)**8n) > ((BigInt(y)**8n)<<BigInt(t+1))) {
          cell(y,t,-frac(1,z));
        }
      }
    }
    if (p.head===x) {
      credit(next,-frac(1,x));
      credit(y,frac(1,x));
    } else {
      assert(next===y,x);
    }
    if (2*x<=X) continue;
    credit(y,-q);
    if (y) {
      shell+=q;
      if (paths.get(y).peak<=X) split+=q;
      else ++count;
    }
    if (p.peak<=X) success+=q;
  }
  for (const v of layers.values()) assert(v===0n,"layer");
  let err=0n;
  for (const a of errors.values()) err+=abs(a);
  assert(err<=5n*BigInt(X) && split===success,X);
  console.log(X,errors.size,layers.size,show(shell),show(success),count,err.toString());
}
console.log("direct paths",sampled);
console.log("X heads layers prefix B delayed_starts L1_grid_error");
for (const X of caps) test(X);
