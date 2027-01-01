"use strict";
// node collatz/checks/clock_mean.js
// Shortcut first visits, capped at the largest deadline needed.
function check(ok,s){if(!ok)throw Error(s);}
const top=22, cap=7*top;
const wait=new Uint16Array(2**top+1);
const gamma=1-Math.log2(3)/2,K=gamma*Math.LN2;
const C=-1+(0.5772156649015329-1)/K+(1+(1-Math.log2(3))**2)/(4*gamma**2);
function step(y){
  if(y%2)y=3*y+1;
  check(Number.isSafeInteger(y),"exact step");
  return y/2;
}
function direct(x,N){
  let t=0;while(x!==1 && t<N){x=step(x);t++;}
  return t;
}
// D_1(l) at the small residual horizons in this experiment.
// Floating-point only for the final mean comparisons.
const need=Math.floor((7-1/gamma)*top);
const row=new Float64Array(need);
function backward(x,t){
  row[t]+=1/x;
  if(t+1===need)return;
  backward(2*x,t+1);
  if(x!==2 && x%3===2)backward((2*x-1)/3,t+1);
}
backward(1,0);
const D=[0];for(const R of row)D.push(D.at(-1)+1-R/K);
console.log("clock, offset",1/gamma,C);
let upto=1;
for(const m of [8,12,16,18,20,22]){
  const X=2**m;
  for(let x=upto+1;x<=X;x++){
    let t=0,y=x;
    while(y>=x && t<cap){y=step(y);t++;}
    wait[x]=t===cap?cap:Math.min(cap,t+wait[y]);
    if(x<=65536 || x%257===0)check(wait[x]===direct(x,cap),"fresh comparison");
  }
  upto=X;
  for(const N of [5*m,7*m]){
    let total=0,atCap=0;
    for(let x=1;x<=X;x++){
      total+=Math.min(wait[x],N);
      if(wait[x]>=N)atCap++;
    }
    check(Number.isSafeInteger(total),"total");
    const l=Math.floor(N-m/gamma);
    // In these examples l can be checked by integer powers: k*gamma
    // is below m exactly when 4^k < 2^(2m) 3^k.
    const below=k=>4n**BigInt(k)<(2n**BigInt(2*m))*3n**BigInt(k);
    check(below(N-l-1) && !below(N-l),"residual clock");
    const centered=total/X-m/gamma;
    console.log("m, cap, total, at cap, residual length, centered mean, C+D, difference",
      m,N,total,atCap,l,centered.toFixed(6),(C+D[l]).toFixed(6),
      (centered-C-D[l]).toFixed(6));
  }
}
