"use strict";
// node collatz/checks/transfer.js
function check(b,s){if(!b)throw Error(s);}
const K=Math.log(4/3)/2,Euler=0.5772156649015329;
const C=(Math.log(3)+2+2*Euler)/(2*K);
const limit=1024,top=2**18;
const tau=new Uint16Array(3*top+1);
let longest=0;
for(let x=2;x<tau.length;x++){
  let y=x,j=0;
  while(y>=x && j<limit){
    if(y%2)y=3*y+1;
    check(Number.isSafeInteger(y),"exact shortcut");
    y/=2;j++;
  }
  check(j<limit && j+tau[y]<limit,"range has not finished");
  tau[x]=j+tau[y];longest=Math.max(longest,tau[x]);
}
console.log("starts checked, maximum time",tau.length-1,longest);
// Independent inverse layers for a finite reference.
const mass=new Float64Array(48);
function visit(x,t){
  mass[t]+=1/x;
  if(t===mass.length-1)return;
  visit(2*x,t+1);
  if(x%3===2 && x!==2)visit((2*x-1)/3,t+1);
}
visit(1,0);
const D=[0];for(const v of mass)D.push(D.at(-1)+1-v/K);
// Add with compensation to limit rounding in the comparisons.
function sum(){
  let s=0,e=0;
  return {add(v){const y=v-e,t=s+y;e=(t-s)-y;s=t;},value(){return s;}};
}
for(const X of [2**10,2**14,top]){
  for(const N of [1,8,16,32,48,128,512,1024]){
    const a=sum(),left=sum(),right=sum(),g=sum(),num=sum(),den=sum();
    for(let x=1;x<=3*X;x++){
      const h=(x%3===2?3/(2*x-1):0)-1/(2*x);
      a.add(h*Math.min(tau[x]+1,N));
      if(tau[x]<N)g.add((x<=X?2:1)/x);
      if(x<=X)continue;
      const f=Math.min(tau[x],N);
      (x<=2*X?left:right).add(f/x);
      const w=Math.min(x-X,3*X-x)/(x*x);
      num.add(f*w);den.add(w);
    }
    const signed=(a.value()-Math.min(2,N))/K;
    const shell=(left.value()-right.value()-g.value())/(2*K);
    check(Math.abs(signed-shell)<1e-8,"shell identity");
    if(2**(N-1)<=3*X){
      // Replace the truncated infinite tail of h on the capped class
      // by its exact total using the harmonic identity.
      const used=sum();
      for(let x=1;x<=3*X;x++)used.add((x%3===2?3/(2*x-1):0)-1/(2*x));
      check(Math.abs(signed+N*(1-used.value()/K)-D[N])<1e-8,"exact support");
    }
    const centered=num.value()/den.value()-Math.log(X)/K-C;
    console.log("X, N, backward, signed, triangle",
      X,N,N<=48?D[N].toFixed(6):"uncomputed",signed.toFixed(6),centered.toFixed(6));
  }
}
