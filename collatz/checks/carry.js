"use strict";
// Run with node collatz/checks/carry.js
function check(v,label){if(!v) throw Error(label);}
for(let D=1;D<=5;D++) {
  const m=3**D;
  const vertices=Array.from({length:m},(_,i)=>i).filter(i=>i%3);
  const columns=new Map(vertices.map(x=>[x,0]));
  const out=new Map();
  for(const x of vertices) {
    let row=[];
    for(let u=x;u<3*m;u+=m) {
      const r=[];
      for(let e=1;e<=6;e++) {
        const y=(2**e*u-1)/3;
        if(Number.isInteger(y)&&y%3)r.push(y%m);
      }
      check(r.length===2,"legal choices");
      row.push(...r);
    }
    for(const v of row)columns.set(v,columns.get(v)+1);
    out.set(x,row);
  }
  for(const x of vertices){
    check(columns.get(x)===6,"column sum");
    let reach=new Set([x]);
    for(let i=0;i<D;i++)reach=new Set([...reach].flatMap(y=>out.get(y)));
    check(reach.size===vertices.length,"positive power");
  }
  console.log("D",D,"states",vertices.length,"uniform stationary vector and positive power");
}

// Return mass times the stopping value as an unreduced rational.
function add([a,b],[c,d]) {return [a*d+b*c,b*d];}
function score(w) {
  const m=w.reduce((a,b)=>a+b);
  if(!m) return [0n,1n];
  const parts=[0,1,2].map(i=>w.filter((_,j)=>j%3===i));
  const sums=parts.map(row=>row.reduce((a,b)=>a+b));
  const now=[3n*sums.reduce((a,b)=>a+b*b,0n)-m*m,3n*m];
  if(w.length===3)return now;
  const next=parts.map(score).reduce(add);
  return now[0]*next[1]>=now[1]*next[0]?now:next;
}
function le([a,b],[c,d]){return a*d<=b*c;}
for(let n=1;n<=511;n++){
  const x=Array.from({length:9},(_,i)=>BigInt((n>>i)&1));
  const y=x.map((_,i)=>x[(i+2)%9]);
  const a=score(x), b=score(y);
  check(le(score(x.map((v,i)=>v+y[i])),add(a,b)),"convexity");
  for(const u of [1,2,4,5,7,8])for(let v=0;v<9;v++) {
    const z=score(x.map((_,i)=>x[(u*i+v)%9]));
    check(le(a,z)&&le(z,a),"affine invariance");
  }
}
console.log("511 convexity and 27594 affine comparisons passed");
