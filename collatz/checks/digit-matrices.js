// node collatz/checks/digit-matrices.js
// Exact tests over F_7. Reads low digits first.
"use strict";
const assert = require("node:assert/strict");
const P=7, mod=x=>((x%P)+P)%P;
const zeros=n=>Array(n).fill(0);
function dot(x,y){return mod(x.reduce((s,a,i)=>s+a*y[i],0));}
function step(M,x,i) {
  return M.A[i][0].map((_,j)=>mod(x.reduce((s,a,k)=>s+a*M.A[i][k][j],0)));
}
function read(M,n,row=M.u){
  while(n>0) {
    row=step(M,row,n%M.q);
    n=Math.floor(n/M.q);
  }
  return dot(row,M.v);
}
// State blocks for f(a*n+b), one per carry. Last column processes
// the remaining carry, including the possibility of no digits left.
function affine(M,a,b) {
  const {q,u,v}=M,d=u.length,D=a*d;
  assert(0<=b && b<a);
  // For a equal to the base, b is just an extra low digit.
  if(a===q)return {init:step(M,u,b),transition:(row,i)=>step(M,row,i),end:v};
  const init=zeros(D);
  init.splice(b*d,d,...u);
  function transition(row,i) {
    const out=zeros(D);
    for(let c=0;c<a;c++) {
      const z=a*i+c, k=d*Math.floor(z/q);
      const r=step(M,row.slice(c*d,(c+1)*d),z%q);
      for(let j=0;j<d;j++)out[k+j]=mod(out[k+j]+r[j]);
    }
    return out;
  }
  const end=Array.from({length:D},(_,k)=>{
    const e=zeros(d);
    e[k%d]=1;
    return read(M,Math.floor(k/d),e);
  });
  return {init,transition,end};
}
function composeRead(q,F,n) {
  let r=F.init;
  while(n>0){r=F.transition(r,n%q); n=Math.floor(n/q);}
  return dot(r,F.end);
}
// Grow a row basis by transitions from the original word rows.
// Store reduced copies for elimination and keep actual words as witnesses.
function compare(M,F,G) {
  const q=M.q,r=F.init.length,fin=F.end.concat(G.end.map(x=>mod(-x)));
  const advance=(x,i)=>F.transition(x.slice(0,r),i).concat(G.transition(x.slice(r),i));
  const D=fin.length,basis=Array(D),queue=[];
  function offer(row,n,power,len) {
    const x=row.slice();
    for(let j=0;j<D;j++) {
      if(!x[j])continue;
      if(!basis[j]) {
        const inv=[0,1,4,5,2,3,6][x[j]];
        basis[j]=x.map(a=>mod(inv*a));
        queue.push({row,n,power,len});
        return;
      }
      const a=x[j];
      for(let k=j;k<D;k++)x[k]=mod(x[k]-a*basis[j][k]);
    }
  }
  offer(F.init.concat(G.init),0n,1n,0);
  for(const {row,n,power,len} of queue) {
    assert(len<D);
    for(let i=0;i<q;i++) {
      const y=advance(row,i),m=n+BigInt(i)*power;
      if(i && dot(y,fin))return {n:m,len:len+1};
      offer(y,m,BigInt(q)*power,len+1);
    }
  }
  return null;
}
function exactRead(M,n){
  // Replay the canonical digits directly, with no carry representation.
  let r=M.u;
  for(const c of n.toString(M.q).split("").reverse())r=step(M,r,Number(c));
  return dot(r,M.v);
}
// Independently exhaust the reachable automaton, without linear elimination.
function constant(M) {
  const Q=[M.u], seen=new Set([M.u.join()]), val=read(M,1);
  for(const x of Q)for(let i=0;i<M.q;i++) {
    const y=step(M,x,i),key=y.join();
    if(i && dot(y,M.v)!==val)return false;
    if(!seen.has(key)){seen.add(key);Q.push(y);}
  }
  return true;
}
function check(M) {
  const forms=[[1,0],[2,0],[2,1],[3,2]];
  const lifted=forms.map(([a,b])=>affine(M,a,b));
  for(let n=1;n<=64;n++)for(let i=0;i<4;i++){
    const [a,b]=forms[i];
    assert.equal(composeRead(M.q,lifted[i],n),read(M,a*n+b));
  }
  const A=compare(M,lifted[0],lifted[1]),B=compare(M,lifted[2],lifted[3]);
  if(A) {
    assert(A.len<=3*M.u.length);
    assert.notEqual(exactRead(M,A.n),exactRead(M,2n*A.n));
  }
  if(B) {
    assert(B.len<=(M.q===2?4:M.q===3?3:5)*M.u.length);
    assert.notEqual(exactRead(M,2n*B.n+1n),exactRead(M,3n*B.n+2n));
  }
  assert.equal(!A && !B,constant(M));
  return Math.min(A?.len??Infinity,B?.len??Infinity);
}
let state=161;
function digit(){
  state=(Math.imul(state,1664525)+1013904223)>>>0;
  return state%P;
}
for(const q of [2,3,4,6,10]) {
  let tests=0,constants=0,latest=0;
  function record(M){
    const len=check(M);
    tests++;
    if(len===Infinity)constants++;
    else latest=Math.max(latest,len);
  }
  if(q<=4)for(let i=0;i<P**q;i++) {
    const A=Array.from({length:q},(_,j)=>[[Math.floor(i/P**j)%P]]);
    record({q,A,u:[1],v:[1]});
  }
  for(let d=2;d<=4;d++)for(let i=0;i<32;i++){
    const row=()=>Array.from({length:d},digit);
    record({q,A:Array.from({length:q},()=>Array.from({length:d},row)),u:row(),v:row()});
  }
  // Delayed change. The first nine lengths give the same answer.
  const D=11;
  const shift=Array.from({length:D},(_,i)=>zeros(D).map((_,j)=>Number(j===Math.min(i+1,D-1))));
  const delayed={q,A:Array(q).fill(shift),u:[1,...zeros(D-1)],v:[...zeros(D-1),1]};
  const first=check(delayed);
  assert(first>=8 && first<=9);
  console.log({q,tests,constants,latest,delayed:first});
}
