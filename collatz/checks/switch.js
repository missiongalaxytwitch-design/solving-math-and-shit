"use strict";
// node collatz/checks/switch.js
function check(c,s) {if(!c)throw Error(s);}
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
function test(M) {
  const Y=2**M;
  let N=0;
  while(4n**BigInt(N+1)<=BigInt(Y)*3n**BigInt(N+1))N++;
  const dates=[0,8,12,14,15].map(z=>2*Math.floor(N*z/16));
  let at5=0,at85=0,none=0,both=0,start5=0;
  let allFast=0,longest=0;
  const first=[0,0,0,0],second=[0,0,0,0];
  for(let x=Y;x<2*Y;x++) {
    let z=x,used=0,index=0,last=-1,changes=0;
    const bits=[]; let fast=true;
    for(let j=0;j<=dates.at(-1);j++) {
      const m=mark(z),f=m&1;used|=m;
      if(j===0)start5+=f;
      if(j && f!==last)changes++;
      if(j===dates[index]) {bits.push(f);index++;longest=Math.max(longest,time.get(z));
        if(time.get(z)>32*M)fast=false;}
      const next=T(z,-1);
      if(z%2)check((mark(next+1)|(z===5?1:z===85?2:0))===m,"odd edge");
      else check(mark(next)===m,"even edge");
      last=f;z=next;
    }
    check(bits.length===dates.length,"sampled dates");
    allFast+=Number(fast);
    at5+=Number((used&1)!==0);at85+=Number((used&2)!==0);
    both+=Number(used===3);none+=Number(!changes);
    for(let i=1;i<bits.length;i++) {
      first[i-1]+=bits[0]*(1-bits[i]);
      second[i-1]+=bits[i-1]*(1-bits[i]);
    }
  }
  console.log("M N last start5 ever5 ever85 both noChanges",M,N,dates.at(-1),start5,at5,at85,both,none);
  console.log("five fast answers, longest plus path, budget",allFast,longest,32*M);
  console.log("dates",...dates);
  console.log("from 0",...first);
  console.log("successive",...second);
}
for(const M of [8,12,16])test(M);
