// Run with node shifted-blocks.js. No packages required.
"use strict";
const assert = require("node:assert/strict");
const p2 = j => 2n ** BigInt(j);
const p3 = j => 3n ** BigInt(j);
function step(x) { return (x&1n) ? (3n*x+1n)/2n : x/2n; }
function endpoint(x,t) {
  for(let i=0;i<t;i++) x=step(x);
  return x;
}
function signature(b,m) {
  let x=BigInt(b), j=0, first=-1;
  for(let i=0;i<20*m;i++){
    if (x===1n && first===-1) first=i;
    j+=Number(x&1n);
    x=step(x);
  }
  if (x===1n && first===-1) first=20*m;
  if (first===-1) assert(j>11*m);
  return {b,first,j,x,s:p3(j)};
}
function table(m) {
  const width=2**m, height=p2(20*m);
  const groups=[], seen=new Set();
  let record=0;
  const sizes=[2,16,26,27,256,width], clocks=[];
  for(let b=1;b<=width;b++) {
    const r=signature(b,m);
    record=Math.max(record,r.first===-1?Infinity:r.first);
    if(sizes.includes(b)) clocks.push(record);
    const key=r.j+" "+r.x;
    if(!seen.has(key)){groups.push(r); seen.add(key);}
    // Check the reduction on actual inputs, one different u per b.
    const w=BigInt(width+(b*109+13)%width);
    assert.equal(endpoint(height*w+BigInt(b),20*m),r.s*w+r.x);
  }
  const fails=sizes.map(()=>0);
  let best=0,bestU=0;
  for(let i=0;i<width;i++){
    const u=BigInt(width+i), h=height*u;
    const target=endpoint(groups[0].s*u+groups[0].x,m);
    let longest=width;
    for (const {b,j,x,s} of groups.slice(1)) {
      if(Math.abs(j-10*m)>m || endpoint(s*u+x,m)!==target){
        longest=b-1;
        break;
      }
    }
    if(longest>best){best=longest; bestU=Number(u);}
    for(let j=0;j<sizes.length;j++) fails[j]+=Number(longest<sizes[j]);
    if (m===10 || i%97===0) {
      // Compare until the first miss without any grouping.
      let b=1;
      for(;b<=width;b++)
        if(endpoint(h+BigInt(b),21*m)!==target) break;
      assert.equal(b-1,longest);
    }
  }
  const report={m,width,groups:groups.length,sizes,clocks,fails,best,bestU};
  console.log(JSON.stringify(report));
}
assert(16n**22n < p2(37)*5n**22n);
for(const m of [10,12,14,16,18])table(m);
