"use strict";
// node collatz/checks/positive.js
// No third-party dependencies. Raw graph values have no source error added.
const S=10n**26n;
function check(ok,msg){if(!ok)throw Error(msg);}
function next(x){
  check(Number.isSafeInteger(3*x+1),"trajectory range");
  return x%2?(3*x+1)/2:x/2;
}
function fmt(x,e){
  const f=v=>(v*1000000000n+S/2n)/S,n=f(x);
  check(f(x+e)===n && f(x-e)===n,"precision");
  return String(n/1000000000n)+"."+String(n%1000000000n).padStart(9,"0");
}
function sample(X,N){
  const from=new Set();
  for(let x=1;x<=X;x++){
    let y=x;
    for(let i=0;i<N;i++){from.add(y);y=next(y);}
  }
  const labels=new Map([[1,0n],[2,0n]]);
  let mass=0n, discounted=0n, count=0, forced=0;
  for(let x=Math.floor(X/3)+1;x<X;x++){
    let y=x;
    const path=[];
    while(from.has(y) && !labels.has(y)){
      path.push(y);y=next(y);
      check(path.length<=from.size,"inspect unknown cycle");
    }
    let w=labels.has(y)?labels.get(y):S;
    while(path.length){
      const z=path.pop(), a=3n*BigInt(z);
      if(z%2)w=w*a/(a+1n);
      labels.set(z,w);
    }
    if(4*x>=3*X && 6*x<=5*X && (x+1)%(2**N)===0){
      let v=x;
      for(let i=0;i<N;i++)v=next(v);
      check(!from.has(v) && w>S/2n,"isolated last value");
      forced++;
    }
    if(w>0n){
      const b=BigInt(Math.min(3*x-X,3*X-3*x)), den=6n*BigInt(x)**2n;
      mass+=b*S/den;
      discounted+=b*w/den;count++;
    }
  }
  // One rounded multiplication per edge along a simple path and one per source.
  const err=BigInt(from.size+1)*BigInt(X+1);
  check(discounted<=mass,"discount");
  console.log("X, N, open starts, forced, unweighted, discounted",
    X,N,count,forced,fmt(mass,err),fmt(discounted,err));
  return [mass,discounted,err];
}
for(const X of [4096,65536]){
  let prev;
  for(const N of [1,2,4,8,16,32]){
    const row=sample(X,N);
    if(prev)for(let i=0;i<2;i++)check(row[i]<=prev[i]+prev[2]+row[2],"decrease");
    prev=row;
  }
}
// Exact word count for the height crossing in section 4.
// At date t after j odd moves, likelihood ratio = 3^j/2^t.
for(const N of [1,2,4,8,16,32,64,128]){
  const L=12*N+48;
  let row=[1n], fair=0n, tilted=0n;
  const powers=[1n];
  for(let i=1;i<=L;i++)powers.push(3n*powers[i-1]);
  for(let t=1;t<=L;t++){
    let v=Array(t+1).fill(0n);
    for(let j=0;j<t;j++){v[j]+=row[j];v[j+1]+=row[j];}
    for(let j=0;j<=t;j++)if((powers[j]<<BigInt(N))>=(powers[N]<<BigInt(t+2))){
      fair+=v[j]<<BigInt(L-t);
      tilted+=(v[j]*powers[j])<<BigInt(2*(L-t));
      v[j]=0n;
    }
    row=v;
  }
  check(2n*tilted>=1n<<BigInt(2*L),"tilted crossing probability");
  check(12n*fair*powers[N]>=1n<<BigInt(N+L),"fair lower bound");
  console.log("N, fair crossing probability times (3/2)^N in millionths",
    N,String(1000000n*fair*powers[N]/(1n<<BigInt(L+N))));
}