"use strict";
// Run with node collatz/checks/neighbor.js
// For the independent product bound run node collatz/checks/branches.js
const M=1<<20;
function check(test,reason) { if(!test) throw Error(reason); }
// Exact finite comparisons. exp(2/3) <= 41/21 by the series bound.
check(41*129*3**12<21*M*128,"short observation");
check(15*129<16*128,"sign margins");
check(131*129*3<100*128*4,"external cap excludes 4 or 5");
check(131*129*2<100*128*3,"external cap excludes 2");
const tau=new Uint32Array(M), odd=new Uint32Array(M);
function step(x) {
  const a=x%2?3*x+1:x;
  check(Number.isSafeInteger(a),"unsafe integer");
  return a/2;
}
let longest=1;
for(let x=2;x<M;x++){
  let y=x,t=0,j=0;
  while(y>=x){
    check(t<2000,"no descent");
    j+=y%2; y=step(y); t++;
  }
  tau[x]=t+tau[y]; odd[x]=j+odd[y];
  if(tau[x]>tau[longest]) longest=x;
}
console.log("longest",longest,tau[longest],odd[longest]);
const lo=d=>Math.ceil(8*128*3**d/(15*129));
const hi=d=>Math.floor((15*129*3**d-1)/(8*128));
check(longest===837799 && tau[longest]===329,"census delay");
console.log("d low high maximizer bound");
const bounds=[];
for(let d=1;d<=12;d++){
  let z=lo(d);
  check(z>1 && hi(d)<M,"height interval");
  for(let y=z+1;y<=hi(d);y++) if(y%3 && (z%3===0||tau[y]>tau[z]))z=y;
  bounds[d]=tau[z];
  console.log(d,lo(d),hi(d),z,tau[z]);
}

// Test the statements on every oriented neighbor pair in the census.
// Evaluate J_t(L) directly if L arrives later, or by the 1,2 cycle otherwise.
const counts=Array(14).fill(0),maxWait=Array(13).fill(0),witness=[];
for(let x=128;x+1<M;x++) {
  for(let H=x;H<=x+1;H++) {
    const L=x+x+1-H, t=tau[H], wait=tau[L]-t;
    let j=0,y=L;
    if(wait<=0) j=odd[L]+Math.ceil(-wait/2);
    else for(let i=0;i<t;i++){
      j+=y%2; y=step(y);
    }
    const d=j-odd[H];
    check((d>0)===(wait>0),"sign");
    const b=Math.min(13,Math.max(0,d));
    counts[b]++;
    if(b>0 && b<13){
      check(y>=lo(d) && y<=hi(d) && y%3!==0,"height");
      check(wait===tau[y] && wait<=bounds[d],"delay");
      if(wait>maxWait[d]) {
        maxWait[d]=wait;
        witness[d]=[H,L,t,d,y,wait];
      }
    }
  }
}
check(counts.reduce((s,c)=>s+c,0)===2*(M-129),"coverage");
check(counts[1]===0 && counts[13]===15801,"observed counts");
console.log("bins nonpositive,1..12,13+",counts.join(" "));
console.log("max waits 1..12",maxWait.slice(1).join(" "));
console.log("H L t d Y wait");
for(let i=1;i<=12;i++)if(witness[i]) console.log(...witness[i]);