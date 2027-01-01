"use strict";
// node collatz/checks/strict-blocks.js
// For z in {1,5}, compare a strict-record scan against a backward
// first-visit test, then compare sliding and aligned counts.
function check(ok,msg){if(!ok)throw Error(msg);}
function T(x){
  check(Number.isSafeInteger(x*3+1),"precision");
  return x%2?(3*x+1)/2:x/2;
}
function all(x){
  const path=[];
  let J=0, best=null, a=1n;
  const hit=new Map();
  for(let i=0;i<5000;i++){
    path.push(x);
    const s=a*BigInt(x)**16n;
    if(best===null||s<best) {
      best=s;
      if(x===1||x===5)hit.set(x,i+","+J);
    }
    if(x===1)return [path,hit];
    J+=x%2;x=T(x);a*=2n;
  }
  throw Error("sample guard");
}
function reverse(path,z){
  const h=path.indexOf(z);
  if(h<0)return;
  let j=0;
  for(let i=h-1;i>=0;i--){
    j+=path[i]%2;
    if(BigInt(path[i])**16n<=((BigInt(z)**16n)<<BigInt(h-i)))return;
  }
  return h+","+j;
}
// Phase range 1/2 <= H - log2(3) J - log2(qX/z) <= 3/4.
function inPhase(row,q,X,z){
  const [h,j]=row.split(",").map(Number);
  const u=BigInt(z)<<BigInt(h),v=BigInt(q*X)*3n**BigInt(j);
  return 4n*v**4n<=u**4n&&u**4n<=8n*v**4n;
}
function census(m,q,c){
  const X=2**m;
  const visits=[[],[]];
  let short=0,full=0;
  for(let t=X;t<2*X;t++){
    const x=q*t+c,[path,hit]=all(x);
    if(path.length<=4*m+1)short++;
    if(path.length<=32*m+1)full++;
    for(const [i,z] of [1,5].entries()){
      const a=hit.get(z);visits[i].push(a);
      if(m<=9||t%61===0)check(a===reverse(path,z),"reverse");
    }
  }
  for(const D of [2,2**Math.floor(Math.sqrt(m))]){
    const line=[m,q,c,D,X/D,full,short];
    for(const [idx,z] of [1,5].entries()){
      const list=visits[idx];
      let run=0,prev,count=0,phase=0,slide=0,distinct=0;
      const freq=new Map();
      for(let a=0;a<X;a++){
        const code=list[a];
        run=code===undefined?0:code===prev?run+1:1;
        prev=code;
        if(run>=2*D)slide++;
        if((a+1)%D===0){
          const direct=code!==undefined&&list.slice(a+1-D,a+1).every(u=>u===code);
          check(direct===(run>=D),"aligned");
          if(direct){
            count++;
            if(inPhase(code,q,X,z))phase++;
            freq.set(code,(freq.get(code)||0)+1);
          }
        }
      }
      check(slide<=(D+1)*count,"sliding cover");
      distinct=freq.size;
      line.push(count,phase,distinct);
    }
    console.log(...line);
  }
}
console.log("m q c D blocks reach1by32m reach1by4m joint1 phase1 rows1 joint5 phase5 rows5");
for(const m of [9,12,15])for(const [q,c] of [[1,0],[3,1],[4,3],[5,2]])census(m,q,c);
