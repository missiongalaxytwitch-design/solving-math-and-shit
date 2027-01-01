"use strict";
// node collatz/checks/screen.js
const T=x=>x%2?(3*x+1)/2:x/2;
function check(v,s) { if(!v) throw Error(s); }
function test(m) {
  const Y=2**m,H=6*Y,t=Math.floor(m/3);
  // Exact capped decisions by labeling the finite functional graph.
  const color=new Int8Array(H+1).fill(-1);
  color[1]=1;
  for(let x=1;x<=H;x++) {
    if(color[x]>=0) continue;
    let y=x; const path=[];
    while(y<=H && color[y]===-1) {
      path.push(y); color[y]=-2; y=T(y);
    }
    const value=Number(y<=H && color[y]===1);
    for(const a of path) color[a]=value;
  }
  const arrival=x=>{
    for(let j=0;j<=t;j++) {
      if(x>H) return false;
      x=T(x);
    }
    return true;
  };
  // Independent forward replay. This is not needed for the finite test.
  function replay(x) {
    let top=x, exit=Infinity;
    for(let j=1;x!==1;j++) {
      check(Number.isSafeInteger(3*x+1) && j<=10000,"replay limit");
      x=T(x);top=Math.max(top,x);
      if(x>H && exit===Infinity) exit=j;
    }
    return [top<=H,exit>t];
  }
  let keep=0;
  const raw=[0,0], retained=[0,0];
  for(let x=Y;x<2*Y;x++) {
    const a=arrival(x),b=arrival(3*x);
    if(a && b) ++keep;
    const left=replay(x),right=replay(3*x);
    check(left[0]===!!color[x] && right[0]===!!color[3*x],"capped agreement");
    check(left[1]===a && right[1]===b,"screen");
    if(color[x]===color[3*x]) continue;
    const side=color[x]?0:1;
    ++raw[side]; if(a && b) ++retained[side];
  }
  console.log(Y,t,keep,...raw,...retained);
}
console.log("Y t kept rawOriginal rawTriple keptOriginal keptTriple");
for(const m of [9,12,15,18]) test(m);
