"use strict";
// node collatz/checks/adjacent.js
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

function add(map,x,ok) {
  const row=map.get(x)??[0,0];row[0]++;row[1]+=Number(ok);
  map.set(x,row);
}
function tv(map,N,k) {
  let n=0;
  for(const [a,b] of map.values()) n+=Math.abs(a*k-b*N);
  return (n/(2*k*N)).toFixed(6);
}
function test(r) {
  const Y=2**r,basins=new Map(),timed=new Map();
  let pos=0,neg=0,both5=0,all5=0,cap5=0;
  const K=12*Y;
  for(let t=Y;t<2*Y;t++) {
    const m=3*t+1,v=2*t+1;
    check(T(v,-1)===m&&T(v,1)===m+1,"edge");
    const lo=path(m,1),hi=path(m+1,1),minus=path(m,-1);
    const f=lo.includes(5),g=hi.includes(5),C=f&&!g;
    const cycle=ring.get(minus.at(-1));
    pos+=Number(C);neg+=Number(!f&&g);
    if(cycle===5) {
      all5++;both5+=Number(C);
      if(lo.every(x=>x<=K)&&hi.some(x=>x>K))cap5++;
    }
    const j=minus.findIndex(x=>x<=17);
    check(j>=0,"no hit");
    let q=0;
    for(let i=0;i<j;i++)q+=minus[i]%2;
    add(basins,cycle,C);
    add(timed,[minus[j],j,q].join("/"),C);
  }
  console.log(Y,pos,neg,all5,both5,tv(basins,Y,pos),tv(timed,Y,pos),cap5);
}
console.log("Y forward reverse basin5 forwardIn5 TVcycles TVtimed17 cappedIn5");
for(const r of [8,12,14,16])test(r);

// Telescoping on all paths selected by the minus cap.
function flux(r) {
  const Y=2**r,H=6*Y,K=H+1;
  const F=new Int8Array(K+1).fill(-1);
  for(let i=1;i<=K;i++) {
    if(F[i]>=0) continue;
    let n=i;
    const a=[];
    while(n<=K && F[n]===-1 && n!==1) {
      F[n]=-2; a.push(n); n=T(n,1);
    }
    const v=Number(n===1 || (n<=K&&F[n]===1));
    if(i===1)F[i]=1;
    for(const z of a)F[z]=v;
  }
  const uses=new Map();
  let selected=0,fails=0;
  for(let x=Y;x<2*Y;x++) {
    const a=path(x,-1),end=a.indexOf(5);
    if(end<0||a.slice(0,end+1).some(z=>z>H))continue;
    selected++; fails+=1-F[x];
    let sum=0;
    for(let i=0;i<end;i++) {
      const v=a[i],m=a[i+1];
      if(v%2===0) {check(F[v]===F[m],"even");continue;}
      check(F[v]===F[m+1],"odd");
      sum+=F[m]-F[m+1];
      uses.set(m,1+(uses.get(m)||0));
    }
    check(sum===1-F[x],"path flux");
  }
  let pos=0,neg=0,up=0,down=0;
  for(const [m,n] of uses) {
    if(F[m]>F[m+1]) {pos++;up+=n;}
    if(F[m]<F[m+1]) {neg++;down+=n;}
  }
  check(up-down===fails,"aggregate flux");
  console.log(Y,selected,fails,pos,neg,up,down);
}
console.log("Y selected failed distinctUp distinctDown weightedUp weightedDown");
for(const r of [8,12,14,16])flux(r);
