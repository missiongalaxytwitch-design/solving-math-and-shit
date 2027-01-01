"use strict";
// node collatz/checks/heads-and-records.js
// a=3/16, b=1/8. The cutoff at height 64 suffices for this pair.
const D=28, scale=10n**28n;
function check(ok,msg){if(!ok)throw Error(msg);}
check(113n**16n<8n*100n**16n && 2n*958n**16n>1000n**16n,"tilt bounds");
check(3*13*42*64>100*1000,"height cutoff");
function next(x){return x%2n ? (3n*x+1n)/2n : x/2n;}
const q=[1n], cap=[0];
for(let t=1;t<=D;t++){
  q.push(3n*q[t-1]);
  let j=cap[t-1];
  while(q[j+1]**16n < 1n<<BigInt(13*t))j++;
  cap.push(j);
}
const row=n=>Array(n+1).fill(0n);
function inverse(y,visit){
  visit(2n*y,0);
  if(y%3n===2n)visit((2n*y-1n)/3n,1);
}
function strict(y,n){
  const v=row(n);
  function step(x,t,j){
    if(j>cap[t])return;
    v[t]+=q[j];
    if(t<n)inverse(x,(z,k)=>step(z,t+1,j+k));
  }
  step(y,0,0);
  return v;
}
function charge(y,h){
  let x=y,j=0;
  for(let t=1;t<=h;t++){
    if(x%2n)j++;
    x=next(x);
    if(j<=cap[t]){
      const den=x<<BigInt(t);
      return [den-y*q[j],den*y];
    }
  }
  return [1n,y];
}
let cells=0;
for(const u of [31n,47n,55n,71n,91n,95n,103n,107n]){
  let z=u,d=0;
  while(z!==1n && d<300){
    z=next(z); d++;
    check((z**8n<<BigInt(d))>=u**8n,"head");
  }
  check(z===1n,"hit");
  let M=0;
  while((u**8n<<BigInt(M))<64n**8n)M++;
  const direct=row(D), split=row(D), count=row(D), terms=row(D), final=row(D);
  function visit(y,h){
    if(h && y**8n<=(u**8n<<BigInt(h)))return;
    direct[h]+=scale/y;
    count[h]++;
    if(h>=M){
      const [a,b]=charge(y,h-M),v=strict(y,D-h);
      check(a>=0n,"positive charges");
      for(let t=0;t<v.length;t++){
        const value=scale*a*v[t]/(b<<BigInt(t));
        split[t+h]+=value;terms[t+h]++;
        if(t+h===D)final[h]+=value;
      }
    }
    if(h<D)inverse(y,x=>visit(x,h+1));
  }
  visit(u,0);
  for(let t=M;t<=D;t++){
    check(split[t]<=direct[t]+count[t] && direct[t]<=split[t]+terms[t],"split");
    cells++;
  }
  // Fraction assigned to h=M at date D, rounded down to six decimals.
  const low=1000000n*final[M]/(direct[D]+count[D]);
  const high=1000000n*(final[M]+count[M])/direct[D];
  check(low===high,"rounding");
  console.log("head, first hit, M, starts at 28, share in millionths",
    String(u),d,M,String(count[D]),String(low));
}
console.log("cells compared",cells);