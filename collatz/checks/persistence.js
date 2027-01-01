"use strict";
// node collatz/checks/persistence.js
function check(ok,s){if(!ok)throw Error(s);}
// r=1/8. E Z <= sqrt(3) < 7/4. pi>3.
check(3*4**2<7**2,"supremum norm");
check(12**2<63*3,"normal density");
check(3+14<=18,"constant term in units of 1/36");
check(3+1===4,"linear term in units of 1/36");

// A discrete analogue, with one simple random walk for the source.
// Each step all live classes and the source move +/-1 independently.
// Record the set of half-differences from the source. Duplicate sites
// coalesce, even at birth. Pad each step to exactly b+1 fair bits.
function exact(T,births) {
  const b=births.length;
  let dp=new Map([["",1n]]);
  for(let t=0;t<T;t++) {
    const fresh=new Map();
    for(const [k,mass] of dp) {
      const pos=k===""?[]:k.split(",").map(Number);
      if(births.includes(t)&&!pos.includes(0))pos.push(0);
      const h=pos.length;
      for(let i=0;i<2**(1+h);i++) {
        const z=pos.map((v,j)=>v+((i>>(j+1))&1)-(i&1));
        const key=[...new Set(z)].sort((a,b)=>a-b).join(",");
        fresh.set(key,(fresh.get(key)||0n)+(mass<<BigInt(b-h)));
      }
    }
    dp=fresh;
  }
  const p=new Array(b+1).fill(0n);
  for(const [key,v] of dp)p[key.split(",").length]+=v;
  const d=1n<<BigInt(T*(b+1));
  check(p.reduce((a,b)=>a+b,0n)===d,"total");
  return {p,d};
}
function test(r) {
  const T=2**r,B=Array.from({length:r+1},(_,j)=>T-T/2**j);
  const full=exact(T,B);
  for(let i=1;i<B.length;i++) {
    const a=exact(T,B.slice(0,i)),b=exact(T,B.slice(i));
    const sum=new Array(B.length+1).fill(0n);
    a.p.forEach((x,j)=>b.p.forEach((y,k)=>sum[j+k]+=x*y));
    // Stochastic domination at every threshold, hence for every p.
    let f=0n,g=0n;
    for(let k=0;k<=B.length;k++) {
      f+=full.p[k]; g+=sum[k];
      check(f*a.d*b.d>=g*full.d,"split "+i+" threshold "+k);
    }
  }
  const num=full.p.reduce((a,z,j)=>a+(z<<BigInt(B.length-j)),0n);
  const den=full.d<<BigInt(B.length);
  console.log(T,B.length,full.p.slice(1).map(x=>String(x)).join(","),String(full.d),(Number(num)/Number(den)).toFixed(8));
}
console.log("steps births survivorHistogram denominator acceptanceAtHalf");
for(const r of [1,2,3,4])test(r);

function T(x,s) {
  check(Number.isSafeInteger(3*x+1),"unsafe integer");
  return x%2?(3*x+s)/2:x/2;
}
// Memoize a two-bit record for each plus orbit, with an abort on any
// long undecided trace. 5 and 85 cannot both occur on a single plus orbit.
const seen=new Map([[1,0]]), time=new Map([[1,0]]);
function mark(x) {
  const a=[];
  while(!seen.has(x)) {
    check(a.length<5000,"plus trace");
    a.push(x);x=T(x,1);
  }
  let m=seen.get(x), t=time.get(x);
  while(a.length) {
    x=a.pop();m|=x===5?1:x===85?2:0;
    check(m!==3,"both targets on one path");
    seen.set(x,m);time.set(x,++t);
  }
  return m;
}

// Original switch test plus two nonconstant visit controls.
function trials(M) {
  const Y=2**M;
  let N=0;
  while(4n**BigInt(N+1)<=BigInt(Y)*3n**BigInt(N+1))N++;
  const dates=[];
  for(let i=0;i<9;i++) dates.push(2*Math.floor((1-2**-i)*N));
  const good=dates.map(()=>0),five=dates.map(()=>0),avoid=dates.map(()=>0);
  for(let x=Y;x<2*Y;x++) {
    let z=x,clock=0,ok=true,f=true,g=true;
    for(let i=0;i<dates.length;i++) {
      while(clock<dates[i]) {z=T(z,-1);clock++;}
      const m=mark(z);
      ok=ok&&time.get(z)<=32*M;
      f=f&&!!(m&1);g=g&&!(m&1);
      good[i]+=Number(ok);five[i]+=Number(f);avoid[i]+=Number(g);
    }
  }
  for(const a of [good,five,avoid])for(let i=1;i<a.length;i++){
    check(a[i]<=a[i-1],"not nested");
    if(dates[i]===dates[i-1])check(a[i]===a[i-1],"repeated date");
  }
  console.log("M",M,"dates",...dates);
  console.log("accepted",...good);
  console.log("all visit 5",...five);
  console.log("none visit 5",...avoid);
}
for(const M of [8,12,16,18])trials(M);
