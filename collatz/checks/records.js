"use strict";
// node collatz/checks/records.js
// a=1/16 and 3/16. No floating point comparison is used for the tilt.
for(const k of [1,3]){
console.log('tilt',k+'/16');
const N=36, L=10n**28n;
function check(p,msg){if(!p)throw Error(msg);}
const zeros=()=>Array(N+1).fill(0n);
const pow3=[1n], cap=[0];
for(let t=1;t<=12*80+4;t++){
  pow3.push(3n*pow3[t-1]);
  let j=cap[t-1];
  while(pow3[j+1]**16n < (1n<<BigInt((16-k)*t)))j++;
  cap.push(j);
}
function record(y){
  let z=y,j=0;
  for(let s=1;s<cap.length;s++){
    if(z%2n){z=(3n*z+1n)/2n;j++;}else z/=2n;
    if(j<=cap[s])return [s,z,pow3[j]];
  }
  throw Error("first record beyond bound");
}
function strict(y,h){
  const weights=Array(h+1).fill(0n);
  function walk(x,t,j){
    if(j>cap[t])return;
    weights[t]+=pow3[j];
    if(t<h){
      walk(2n*x,t+1,j);
      if(x%3n===2n)walk((2n*x-1n)/3n,t+1,j+1);
    }
  }
  walk(y,0,0);
  return weights;
}
if(k===3){
  // These paths first reach 1 much later than the inverse enumeration.
  for(const start of [27n,31n,47n,55n]){
    const [s,z,q]=record(start);
    let t=0,w=start,odds=0,at=0;
    while(t<=s+2){
      if(w===1n && !at)at=t;
      if(t>=1){
        // Direct power comparison independent of the precomputed caps.
        const good=(1n<<BigInt(13*t))>3n**BigInt(16*odds);
        check(good===(t===s || t===s+2),"first positive and next lap");
      }
      if(t===s)check(w===z && w===1n && 3n**BigInt(odds)===q,"terminal weight");
      if(w%2n){w=(3n*w+1n)/2n;odds++;}else w/=2n;
      t++;
    }
    check(at>36 && s>at && (s-at)%2===0,"nontrivial delay");
    console.log("start, tau, sigma",String(start),at,s);
  }
}
const sites=new Map(), total=zeros(), main=zeros(), delta=zeros(), err=zeros();
let delayed=0, maxLag=0, first=null;
function add(y,d){
  sites.set(y,{d,actual:strict(y,N-d),incoming:Array(N-d+1).fill(0n)});
  if(d<N){
    add(2n*y,d+1);
    if(y%3n===2n && y!==2n)add((2n*y-1n)/3n,d+1);
  }
}
add(1n,0);
for(const [y,{d,actual}] of sites){
  total[d]+=L/y;
  err[d]++;
  const [s,z,q]=record(y), dest=sites.get(z);
  check(dest && dest.d===Math.max(0,d-s),"record endpoint");
  if(s>d){
    check(z===1n && (s-d)%2===0,"delayed return");
    if(d>0){delayed++;if(!first || y<first.y)first={y,d,s};}
    maxLag=Math.max(maxLag,s-d);
  }
  const den=z<<BigInt(s);
  check(den>=y*q,"negative charge");
  for(let t=0;t<actual.length;t++){
    const v=actual[t], n=d+t, scale=1n<<BigInt(t);
    main[n]+=L*v*(den-y*q)/(scale*y*den);
    err[n]++;
    if(t+s<dest.incoming.length)dest.incoming[t+s]+=v*q;
    if(s>d){
      const shift=L*v*q/(scale*den);
      delta[n]+=shift;
      err[n]++;
      if(t+s<=N){delta[t+s]-=shift;err[t+s]++;}
    }
  }
}
let cells=0;
for(const {actual,incoming} of sites.values()){
  for(let t=1;t<actual.length;t++){
    check(actual[t]===incoming[t],"last two records");
    cells++;
  }
}
function fmt(m){
  const a=m<0n?-m:m, u=(a*100000000n+L/2n)/L;
  return (m<0n && u?"-":"")+String(u/100000000n)+"."+String(u%100000000n).padStart(8,"0");
}
for(let n=0;n<=N;n++){
  const residual=total[n]-main[n]-delta[n];
  check(-err[n]<=residual && residual<=err[n],"arrival identity");
  if(n%4===0)console.log("date, raw, charges, signed correction",n,
    ...[total[n],main[n],delta[n]].map(m=>{
      check(fmt(m-err[n])===fmt(m+err[n]),"precision");return fmt(m);
    }));
}
console.log("sites, recurrence cells, delayed nonroot sites, maximum lag",
  sites.size,cells,delayed,maxLag);
if(first)console.log("least delayed nonroot, tau, sigma",String(first.y),first.d,first.s);
}
