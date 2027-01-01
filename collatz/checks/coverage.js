"use strict";
// node collatz/checks/coverage.js
function check(flag,message) { if(!flag) throw Error(message); }
function eligible(R) {
  let L=[];
  for(let i=Math.floor(R/2)+1;i<=R;i++) if(i%3) L.push(i);
  return L;
}
// Exact inclusion-exclusion vs. a dynamic program with a "none" cell.
// The positive cells have unequal integer weights. Count ordered lists.
function occupancy() {
  const w=[1n,2n,2n,3n,4n], D=13n, stop=1<<w.length;
  let hist=Array(stop).fill(0n);hist[0]=1n;
  for(let k=0;k<=60;k++) {
    let inc=0n;
    for(let mask=0;mask<stop;mask++) {
      let rem=D, sign=1n;
      for(let i=0;i<w.length;i++) if(mask&(1<<i)) {rem-=w[i];sign=-sign;}
      inc+=sign*rem**BigInt(k);
    }
    check(hist[stop-1]===inc,"incorrect coverage");
    check(hist.reduce((a,b)=>a+b)===D**BigInt(k),"total weight");
    const next=hist.slice(); // one way to draw none
    for(let mask=0;mask<stop;mask++)
      for(let i=0;i<w.length;i++)next[mask|(1<<i)]+=w[i]*hist[mask];
    hist=next;
  }
  console.log("occupancy DP = inclusion-exclusion for 0..60 draws");
}
function step(x,sign) {
  check(Number.isSafeInteger(3*x+1),"precision");
  return x%2 ? (3*x+sign)/2 : x/2;
}
function test(M,R) {
  const Y=2**M;
  let N=0;
  while(4n**BigInt(N+1)<=BigInt(Y)*3n**BigInt(N+1))N++;
  const dates=new Set(Array.from({length:9},(_,i)=>2*Math.floor((1-2**-i)*N)));
  const list=eligible(R), full=(1<<list.length)-1;
  check(list.length<31,"mask too wide");
  const bits=Array(R+1).fill(0);
  list.forEach((r,i)=>{bits[r]=1<<i;});
  const cache=new Map();
  function entry(x) {
    let y=x;
    const a=[];
    while(y>R&&!cache.has(y)) {
      check(a.length<5000,"trace limit");
      a.push(y);y=step(y,1);
    }
    let [r,t]=y<=R?[y,0]:cache.get(y);
    while(a.length)cache.set(a.pop(),[r,++t]);
    if(x>R) {
      check(2*r>R,"outside entrance band");
      if(r%3===0)check(r*2**t===x,"multiple of three on an odd image");
    }
    if(x%127===0) {
      let v=x,j=0;
      while(v>R){v=step(v,1);j++;check(j<=t,"direct time");}
      check(v===r&&j===t,"direct entry");
    }
    return t<=32*M?bits[r]:0;
  }
  let all=0,scheduled=0,atMost=0,summed=0,delayed=0;
  for(let x=Y;x<2*Y;x++) {
    let y=x,m=0,a=0;
    for(let j=0;j<=2*N;j++) {
      const v=entry(y);
      a|=v;if(dates.has(j))m|=v;
      if(y>R&&cache.get(y)[1]>32*M)delayed++;
      y=step(y,-1);
    }
    check((a&m)===m,"subset");
    if(a===full)all++;
    if(m===full)scheduled++;
    const size=m.toString(2).split("1").length-1;
    atMost=Math.max(atMost,size);summed+=size;
  }
  check(atMost<=dates.size&&all>=scheduled,"coverage");
  console.log(M,R,list.join(","),dates.size,scheduled,all,atMost,(summed/Y).toFixed(4),delayed);
}
occupancy();
console.log("M R targets dates scheduledFull anyDateFull scheduledMax scheduledMean late");
for(const M of [10,14,17])for(const R of [8,12,16,24])test(M,R);
