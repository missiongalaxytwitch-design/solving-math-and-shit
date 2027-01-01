"use strict";
// node collatz/checks/prediction.js
const T=(x,s)=>x%2?(3*x+s)/2:x/2;
function check(c,s) {if(!c)throw Error(s);}
const rings=[[1],[5,7,10],[17,25,37,55,82,41,61,91,136,68,34]];
const ring=new Map();
for(const cycle of rings) for(let i=0;i<cycle.length;i++) {
  check(T(cycle[i],-1)===cycle[(i+1)%cycle.length],"cycle");
  ring.set(cycle[i],cycle[0]);
}
// Each recorded path is certified to a known terminal event.
// A guard fails the test instead of treating a timeout as a missing visit.
function path(x,s) {
  const a=[x];
  while(s===1?x!==1:!ring.has(x)) {
    check(Number.isSafeInteger(3*x+1)&&a.length<10000,"trace");
    x=T(x,s);a.push(x);
  }
  if(s===-1) {
    const end=x;
    do {x=T(x,-1);a.push(x);}while(x!==end);
  }
  return a;
}
function record(map,key,y) {
  if(!map.has(key))map.set(key,[0,0]);
  const t=map.get(key);
  t[0]++;t[1]+=y;
}
function between(map,N,p) {
  let sum=0;
  for(const [n,k] of map.values())sum+=n*(k/n-p)**2;
  return sum/N;
}
function sample(m) {
  const Y=2**m,rows=[0,m/4,m/2,3*m/4].map(j=>({
    j,pref:new Map(),minus:new Map(),timed:new Map(),plus:new Map()
  }));
  let visits=0;
  for(let x=Y;x<2*Y;x++) {
    const plus=path(x,1),minus=path(x,-1);
    const y=Number(plus.includes(5));visits+=y;
    for(const {j,pref,minus:g,timed:c,plus:h} of rows) {
      const B=2**j,R=j?B:17,idx=Math.floor((x-Y)*B/Y);
      const J=minus.find(a=>a<=R)??0,K=plus.find(a=>a<=R)??0;
      check((J!==0 || ring.get(minus.at(-1))>R) && K!==0,"first entrance");
      record(pref,idx,y);
      const t=minus.findIndex(a=>a<=R);
      let q=0;
      for(let i=0;i<t;i++) q+=minus[i]%2;
      record(c,[idx,J,t,q].join("/"),y);
      record(g,idx*(R+1)+J,y); record(h,idx*(R+1)+K,y);
    }
  }
  const p=visits/Y,V=p*(1-p);
  for(const {j,pref,minus:g,timed:c,plus:h} of rows) {
    const v=between(pref,Y,p),a=between(g,Y,p),b=between(h,Y,p),d=between(c,Y,p);
    check(d+1e-12>=a&&d<=V+1e-12,"timed");
    check(a+1e-12>=v&&a<=V+1e-12,"nested minus");
    check(b+1e-12>=v&&b<=V+1e-12,"nested plus");
    if(j===0 || 2**j>=5)check(Math.abs(b-V)<1e-10,"plus entrance");
    const f=z=>z.toFixed(6);
    console.log(m,visits,j,j?2**j:17,g.size,f(v/V),f((a-v)/V),c.size,f((d-v)/V),f(b/V));
  }
}
console.log("M visits5 j threshold groups highFraction extraMinusFraction timedGroups extraTimedFraction fullPlusFraction");
for(const m of [8,12,16])sample(m);
