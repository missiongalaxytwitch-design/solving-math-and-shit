// This certificate starts from the translated integers, without
// precomputing stopping times, offsets of successful paths or parity gaps.
"use strict";
const assert = require("node:assert/strict");
const m=1024, width=262144;
const u=(1n<<BigInt(m))+3599n;
const block=16n, mask=(1n<<block)-1n;
const lookup=Array.from({length:65536},(_,a)=>{
  let v=BigInt(a), slope=1n;
  for(let j=0;j<16;j++) {
    if(v&1n){v=(3n*v+1n)>>1n;slope*=3n;}
    else v>>=1n;
  }
  return [slope,v];
});
// Every entry means 2^16 w + a -> slope*w + v.
const h=u<<BigInt(20*m);
function* starts(){for(let i=1;i<=width;i++) yield h+BigInt(i);}
let now=starts();
const counts=[[0,width]];
for(let t=16;t<=21*m;t+=16){
  const next=new Set();
  for(const x of now) {
    const [a,b]=lookup[Number(x&mask)];
    next.add(a*(x>>block)+b);
  }
  now=next;
  if(t<=64 || t===20*m || now.size===1) counts.push([t,now.size]);
  if(now.size===1) break; // all further sites coincide
}
assert.equal(now.size,1);
console.log(JSON.stringify({m,width,counts}));
