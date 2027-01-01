"use strict";
// node collatz/checks/sinks.js
// Arithmetic in units of 10^-24, with error tracked globally.
// The values printed are graph optima BEFORE the source tail allowance.
const S=10n**24n;
function check(p,msg){if(!p)throw Error(msg);}
function next(x){
  check(Number.isSafeInteger(3*x+1),"unsafe coordinate");
  return x%2?(3*x+1)/2:x/2;
}
function positive(x){return x>0n?x:0n;}
function weights(x){
  const z=BigInt(x), i=x%3===2?3n:0n;
  return [(2n*z*i-2n*z+1n)*S/(2n*z*(2n*z-1n)),(i-1n)*S/(2n*z)];
}
function graph(X,N){
  const edge=new Map(), vertices=new Map();
  function vertex(x){
    if(!vertices.has(x))vertices.set(x,{h:0n,d:0n,deg:0});
    return vertices.get(x);
  }
  for(let i=1;i<=X;i++){
    const [h,d]=weights(i), v=vertex(i);
    v.h=h;v.d=d;
    let x=i;
    for(let t=0;t<N;t++){
      const y=next(x);
      if(!edge.has(x)){edge.set(x,y);vertex(y).deg++;}
      x=y;
    }
  }
  const queue=[], sinks=[];
  for(const [x,v] of vertices)if(!v.deg)queue.push(x);
  let H=0n,D=0n;
  for(let i=0;i<queue.length;i++){
    const x=queue[i],v=vertices.get(x);
    if(!edge.has(x)){
      H+=positive(v.h);D+=positive(v.d);sinks.push(x);
    }else{
      const u=vertices.get(edge.get(x)), z=3n*BigInt(x);
      u.h+=v.h;u.d+=x%2?v.d*z/(z+1n):v.d;
      if(!--u.deg)queue.push(edge.get(x));
    }
  }
  // All cycles seen in this particular experiment must be the known one.
  for(const [x,v] of vertices)if(v.deg)check(x===1 || x===2,"inspect additional cycle");
  check(vertices.get(1).deg && vertices.get(2).deg,"missing cycle");
  const err=BigInt(X+edge.size);
  if(X<=32)brute(X,edge,sinks,H,D,err);
  return {H,D,n:vertices.size,k:sinks.length,err};
}
let assignments=0;
function brute(X,edge,sinks,H,D,err){
  // Independent evaluation of every choice of sink labels.
  check(sinks.length<12,"brute size");
  let bestH=0n,bestD=0n;
  for(let mask=0;mask<2**sinks.length;mask++){
    assignments++;
    let h=0n,d=0n;
    for(let x=1;x<=X;x++){
      let y=x, mult=1n, den=1n;
      while(y!==1 && y!==2 && edge.has(y)){
        if(y%2){const z=3n*BigInt(y);mult*=z;den*=z+1n;}
        y=next(y);
      }
      if(y===1 || y===2)continue;
      const k=sinks.indexOf(y);
      check(k>=0,"destination");
      if((mask>>k)&1){
        const [a,b]=weights(x);h+=a;d+=b*mult/den;
      }
    }
    if(h>bestH)bestH=h;
    if(d>bestD)bestD=d;
  }
  const e=err+2n*BigInt(X);
  check(bestH===H && bestD-e<=D && D<=bestD+e,"brute optima");
}
function fmt(x,e){
  const f=v=>(v*1000000000n+S/2n)/S;
  const n=f(x);
  check(f(x+e)===n && f(x-e)===n,"precision");
  return String(n/1000000000n)+"."+String(n%1000000000n).padStart(9,"0");
}
for(const X of [8,16,24,32,4096,65536]){
  let prev;
  for(const N of [1,2,4,8,16,32]){
    const g=graph(X,N);
    if(prev)for(const k of ["H","D"])
      check(g[k]<=prev[k]+g.err+prev.err,"monotonicity");
    prev=g;
    if(X>=4096)console.log("X, N, vertices, sinks, H, D",
      X,N,g.n,g.k,fmt(g.H,g.err),fmt(g.D,g.err));
  }
}
console.log("small-graph label assignments",assignments);
