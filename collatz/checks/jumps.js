"use strict";
// node collatz/checks/jumps.js
// Exact b = 1/9. Only the final display uses floating point.
const top = 2**18-1;
const T = x => x % 2 ? (3 * x + 1) / 2 : x / 2;
const S = 10n ** 24n;
const frac = (n, d) => S * BigInt(n) / BigInt(d);
const assert = (ok, where) => { if (!ok) throw Error(String(where)); };

// The samples terminate. Fail explicitly on an unfinished orbit.
// Store the earliest minimizer of 2^i (T^i x)^9 and both peaks.
const paths = new Map([[1,{date:0,min:1n, head:1, prefix:1, peak:1, h:0}]]);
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
    const here = BigInt(x) ** 9n;
    const later = p.min * 2n;
    const peak = Math.max(x,p.peak);
    const h = x>=p.peak ? 0 : p.h+1;
    p = here <= later ? {h,date:0,min:here,head:x,prefix:x,peak}
        : {h,date:p.date+1,min:later,head:p.head,prefix:Math.max(x,p.prefix),peak};
    paths.set(x,p);
  }
  return p;
}
for (let x=1; x<=top; ++x) path(x);

// Independent shell sweep. x enters at M(x) and leaves at 2x.
const events=Array(top+1).fill(0n), packets=Array(top+1).fill(0n);
const after=Array(top+1).fill(0n), terms=new Uint32Array(top+1);
const layers=new Map();
for (let x=1;x<=top;++x) {
  const p=paths.get(x),n=p.peak;
  if (n>top || n>=2*x) continue;
  const q=frac(1,x);
  events[n]+=q;
  if (2*x<=top) events[2*x]-=q;
  packets[n]+=q;
  terms[n]++;
  assert((p.h>=p.date)===(paths.get(p.head).peak===n),x);
  if (p.h>=p.date) after[n]+=q;
  else if (n>2) {
    const m=31-Math.clz32(n),h=p.h;
    const key=h*5<m ? "short" : h<=m ? "middle" : "late";
    layers.set(key,1+(layers.get(key)||0));
  }
}
let cum=0n, rows=[],win,seen=0;
const show=q=>(Number(q)/Number(S)/Math.log(4/3)).toFixed(6);
for (let n=1;n<=top;++n) {
  cum+=events[n];
  if (n<3) continue;
  const good=paths.get(n).peak===n;
  const j=packets[n]-(good?frac(2,n):0n);
  assert(j===events[n],"sweep "+n);
  assert((j===0n)===!good && (!good || (j>0n)===(n%3===2)),"sign "+n);
  if (good && n%3!==2) assert(packets[n]===frac(1,n),"single");
  // Bound every lost grid unit before taking the fourth power.
  const a=j-1n,b=j+BigInt(terms[n]);
  const above=q=>q>0n && q**4n*BigInt(n)**3n>S**4n;
  assert(above(a)===above(b),"threshold "+n);
  if ((n&(n-1))===0 || n===3) {
    win={lo:n,num:0,pos:0,neg:0,ret:0n,g:0n,err:0n,peak:0n,at:0};
    rows.push(win);
    let check=0n;
    for (let x=Math.floor(n/2)+1;x<=n;++x)
      if (paths.get(x).peak<=n) check+=frac(1,x);
    assert(check===cum,"shell "+n);
    ++seen;
  }
  if(j>0n) ++win.pos;
  if(j<0n) ++win.neg;
  const f=above(a) ? j : 0n;
  if (f) { ++win.num; win.ret+=f; }
  win.g+=after[n];
  win.err+=f>=after[n]?f-after[n]:after[n]-f;
  if(j>win.peak){win.peak=j;win.at=n;}
}
console.log("ceilings",top-2,"direct shells",seen,"prefix peaks",JSON.stringify([...layers]));
console.log("from positive negative kept kept_sum G L1 largest_at largest");
for(const w of rows) if(w.lo>=256)
  console.log(w.lo,w.pos,w.neg,w.num,show(w.ret),show(w.g),show(w.err),w.at,show(w.peak));

for (const n of [4616,125252,172772]) {
  let first=0,late=0;
  for (let x=1;x<=n;++x) {
    const p=paths.get(x);
    if (p.peak!==n) continue;
    if (!first) first=x;
    if (2*x>n && p.h>=p.date) ++late;
  }
  console.log("peak",n,"first",first,"new",terms[n],"after",late);
}
