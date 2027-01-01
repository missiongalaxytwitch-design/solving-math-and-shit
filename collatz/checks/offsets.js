"use strict";
// node collatz/checks/offsets.js
// Test the finite identities before any repetition.
// These examples all reach 1. No escape is assumed in the checks.
const assert=(v,msg)=>{if(!v) throw Error(msg);};
function trace(x,steps) {
  const sites=[x],odds=[0];
  for(let i=0;i<steps;i++) {
    odds.push(odds[i]+x%2);
    x=x%2 ? (3*x+1)/2 : x/2;
    assert(Number.isSafeInteger(x),"trace"); sites.push(x);
  }
  return {sites,odds};
}
function trial(b,H) {
  const N=8192, K=16, Rmax=6;
  const base=trace(b,H), where=new Map();
  base.sites.forEach((v,i)=>where.set(v,i));
  assert(where.size===H+1 && !where.has(1),"pre-repetition");
  const offsets=new Map(), counts=Array(Rmax+1).fill(0);
  let aligned=0;
  for(let w=1;w<N;w+=2) {
    const path=trace(w,H+K);
    for(let l=0;l<=H+K;l++) {
      const t=where.get(path.sites[l]);
      if(t===undefined) continue;
      const R=path.odds[l]-base.odds[t], s=l-t;
      if(s>K || !(R>=1 && R<=Rmax)) continue;
      assert(s>=0 && 2**s>3**R,"no direct crossing at a cut");
      if(!offsets.has(w)) {
        offsets.set(w,{R,s,t}); counts[R]++;
      }
      const u=offsets.get(w);
      assert(R===u.R && s===u.s,"offsets"); aligned++;
      const n=b+2**t*3**R*7, x=w+2**l*7;
      assert(trace(x,l).sites[l]===trace(n,t).sites[t],"affine lift");
    }
  }
  // At the last observation, reconstruct the same cuts in reverse.
  const back=new Map(), P=base.odds[H];
  function search(x,l,j) {
    if(x%2 && j>P && j<=P+Rmax && x<N) {
      const u=offsets.get(x);
      assert(u && u.R===j-P && u.s===l-H && !back.has(x),"reverse agreement");
      back.set(x,j-P);
    }
    if(l===H+K || j>=P+Rmax) return;
    search(2*x,l+1,j);
    if(x%3===2) search((2*x-1)/3,l+1,j+1);
  }
  search(base.sites[H],0,0);
  assert(back.size===offsets.size,"missing cuts");
  let num=0n;
  for(const {R,s} of offsets.values()) num+=9n**BigInt(R)*4n**BigInt(K-s);
  const den=4n**BigInt(K);
  console.log("b",b,"date",H,"alignments",aligned,"unique",offsets.size,
     "R=1..6",counts.slice(1).join(","),"sum",String(num)+"/"+String(den));
}
trial(27,13);
trial(511,13);
trial(127,9);
