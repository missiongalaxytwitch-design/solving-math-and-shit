"use strict";
// node collatz/checks/transitions.js
// Every normalized start lies in (1,25000]. Use open unit bins,
// ignoring their endpoints, which have zero measure in the limit law.
function check(v,s) { if(!v) throw Error(s); }
const T=x=>x%2?(3*x+1)/2:x/2;
function certificate(L) {
  const D=2**L, H=132000*D, B=2*H;
  check(Number.isSafeInteger(25000*3**(L+1)),"precision");
  const mass=[0n,0n];
  function profile(x,scale) {
    let a=scale*D,p=a;
    for(let j=1;j<=L;j++) {
      a=a*(x%2?3:1)/2;
      if(a>p) p=a;
      x=T(x);
    }
    return [p,a];
  }
  function sum(k,[p,a],[other]) {
    // On each retained open bin (i,i+1), p*u>H, p*u<B,
    // other*u>B. The chance of a later crossing by the winner
    // is at most a*(i+1)/B.
    const lo=Math.max(1,Math.ceil(H/p),Math.ceil(B/other));
    const hi=Math.min(25000,Math.floor(B/p));
    if(hi<=lo) return;
    check(p*lo>=H && other*lo>=B && p*hi<=B,"bin");
    const n=BigInt(hi-lo);
    mass[k]+=n*BigInt(B)-BigInt(a)*(BigInt(lo+1+hi)*n/2n);
  }
  for(let v=1;v<D;v+=2) {
    const a=profile(v,1), b=profile(3*v,3);
    sum(0,a,b);
    sum(1,b,a);
  }
  const den=BigInt(D/2)*24999n*BigInt(B);
  console.log(L,String(den),...mass.map(String),...mass.map(x=>String(1000000n*x/den)));
}
for(const L of [8,12,16,20]) certificate(L);
