"use strict";
// node collatz/checks/deficit.js
// Bound every reciprocal and K=ln(4/3)/2 on a grid with spacing 10^-30.
const scale=10n**30n;
const U=10n**6n;
function check(ok,s){if(!ok)throw Error(s);}
let K=0n;
for(let j=0n;j<24n;j++)K+=scale/((2n*j+1n)*7n**(2n*j+1n));
// K=atanh(1/7), geometric upper bound for the tail.
check(scale*49n<48n*7n**49n,"series tail");
const K2=K+25n;
const last=48;
const counts=Array.from({length:last},()=>0n);
const mass=counts.slice();
function tree(x,t){
  counts[t]++;
  mass[t]+=scale/x;
  if(t+1===last)return;
  tree(x*2n,t+1);
  if(x%3n===2n && x!==2n)tree((2n*x-1n)/3n,t+1);
}
tree(1n,0);
// Independent check by forward iteration up through date 18.
const A=Array.from({length:19},()=>0n),B=A.slice();
for(let x=1;x<=2**18;x++){
  let y=x,t=0;
  while(t<18 && y!==1){y=y%2?(3*y+1)/2:y/2;t++;}
  if(y===1){A[t]++;B[t]+=scale/BigInt(x);}
}
for(let t=0;t<=18;t++){
  check(A[t]===counts[t] && B[t]===mass[t],"forward layers");
}
function floor(a,b){return a>=0n?a/b:-((-a+b-1n)/b);}
function fmt(v){
  const a=v<0n?-v:v;
  return (v<0n?"-":"")+String(a/U)+"."+String(a%U).padStart(6,"0");
}
function interval(total,lo,upper){
  const low=floor(U*(total*K-upper),K);
  const high=floor(U*(total*K2-lo),K2);
  check(low===high,"rounding not unique");
  return fmt(low);
}
const powers=[1n,2n,3n];
let sum=[0n,0n,0n],err=[0n,0n,0n];
for(let n=0;n<last;n++){
  const t=BigInt(n),N=t+1n;
  for(let j=0;j<3;j++){
    const w=N**powers[j]-t**powers[j];
    sum[j]+=w*mass[n];err[j]+=w*counts[n];
  }
  if([4,8,12,16,20,24,28,32,36,40,44,48].includes(n+1)){
    console.log("N, starts at N-1, last deficit, D1, D2, D3",n+1,String(counts[n]),
      interval(1n,mass[n],mass[n]+counts[n]),
      ...powers.map((a,j)=>interval(N**a,sum[j],sum[j]+err[j])));
  }
}
