// node visit-five.js. Exact enumeration for k=3,4. The larger rows
// are deterministic examples, NOT estimates with error bars.
"use strict";
const assert=require("node:assert/strict");
const pow2=j=>2n**BigInt(j);
const step=x=>(x&1n)?(3n*x+1n)/2n:x/2n;
function walk(x,t) {
  let j=0;
  for(let i=0;i<t;i++){
    j+=Number(x&1n);
    x=step(x);
  }
  return [3n**BigInt(j),x];
}
const lookup=Array.from({length:65536},(_,x)=>walk(BigInt(x),16));
function visit(x,t) {
  while(t>=16 && x>5n*65536n){
    // Each step retains at least half. The next 16 sites all exceed 5.
    const [s,c]=lookup[Number(x&65535n)];
    x=(x>>16n)*s+c;
    t-=16;
  }
  while(t>=0 && x>1n){
    if(x===5n)return true;
    x=step(x);
    t--;
  }
  return false;
}
function direct(x,t){
  for(let j=0;j<=t;j++){
    if(x===5n)return true;
    if(x===1n)return false;
    x=step(x);
  }
  return false;
}
for (const k of [3,4,6,10,16,24,40,64]){
  const Y=pow2(k*k),t=20*k,limit=32*(k*k+t+1);
  const full=k<=4,N=full?Number(Y):1024;
  const bs=full?[-1,1,...Array.from({length:2**k-1},(_,i)=>i+2)]:[-1,1,2,3,5,27];
  const pairs=bs.map(b=>walk(BigInt(b),t));
  const different=bs.map(()=>0);
  for(let i=0;i<N;i++){
    const u=Y+BigInt(i)*(full?1n:Y/BigInt(N)+1n);
    assert(Y<=u && u<2n*Y);
    const values=pairs.map(([s,c],j)=>{
      const v=s*u+c;
      const a=visit(v,limit-t);
      if(i<4)assert.equal(a,direct((u<<BigInt(t))+BigInt(bs[j]),limit));
      return a;
    });
    for(let j=0;j<bs.length;j++)different[j]+=Number(values[j]!==values[1]);
  }
  assert.equal(different[1],0);
  console.log(JSON.stringify({k,N,full,bs,different}));
}
