// node collatz/checks/separated-columns.js
// Finite controls for Note 166. All observed labels here are visits to 5.
"use strict";
const assert=require("node:assert/strict");
function T(x) {
  const y=x%2?(3*x+1)/2:x/2;
  assert(Number.isSafeInteger(y));
  return y;
}
const cache=new Map([[5,1],[1,0]]);
function mark(x){
  const path=[];
  while(!cache.has(x)){
    path.push(x);
    assert(path.length<=10000);
    x=T(x);
  }
  for(const y of path)cache.set(y,cache.get(x));
  return cache.get(x);
}
function run(q,L,k){
  let a=0,Q=q;
  while(Q%2===0){a++;Q/=2;}
  const N=q**(L-k-1),M=q**k;
  assert(N>5);
  let fib=1,next=2;
  for(let i=0;i<a*k;i++)[fib,next]=[next,fib+next];
  const counts=new Map(),groups=new Map();
  for(let r=0;r<M;r++){
    let j=0,c=r;
    for(let i=0;i<a*k;i++){j+=c%2;c=T(c);}
    counts.set(c,1+(counts.get(c)||0));
    assert(counts.get(c)<=fib);
    if(counts.get(c)>1)continue;
    if(!groups.has(j))groups.set(j,[]);
    groups.get(j).push({j,c,r});
  }
  const group=[...groups.values()].sort((x,y)=>y.length-x.length)[0];
  const R=Q**k*3**group[0].j;
  assert(R%2);
  for(const g of group){
    g.labels=[];
    for(let n=N;n<2*N;n++) {
      const start=M*n+g.r;
      let x=start;
      for(let i=0;i<a*k;i++)x=T(x);
      assert.equal(x,R*n+g.c);
      assert.equal(mark(start),mark(x));
      g.labels.push(mark(x));
    }
  }
  let min=N,pairs=0;
  for(const g of group)for(const h of group)if(g.r<h.r){
    const dist=g.labels.reduce((sum,z,i)=>sum+(z!==h.labels[i]),0);
    min=Math.min(min,dist);
    pairs++;
  }
  assert(pairs>0);
  console.log({q,L,k,N,offsets:counts.size,columns:group.length,pairs,min});
}
for(const example of [[2,16,5],[3,10,3],[5,7,2],[6,7,2],[10,5,2]])run(...example);

// Full Hamming count over all shifts, including zero.
// For each base x there are exactly 1+t+C(t,2) words within radius two.
for(const t of [6,8,10,12]){
  const m=2**t,W=Array(m),bits=[0];
  for(let x=0;x<m;x++) {
    let z=x,w=0;
    for(let i=0;i<t;i++){w+=2**i*(z%2);z=T(z);}
    W[x]=w;
    if(x)bits.push(bits[x>>1]+(x&1));
  }
  assert.equal(new Set(W).size,m);
  let total=0;
  for(let x=0;x<m;x++)for(let i=0;i<m;i++)
    total+=Number(bits[W[x]^W[(x+i)%m]]<=2);
  assert.equal(total,m*(1+t+t*(t-1)/2));
  console.log({t,total});
}
