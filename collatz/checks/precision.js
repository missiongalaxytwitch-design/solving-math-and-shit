"use strict";
// node collatz/checks/precision.js
// Exact checks of finite decompositions and constants in Note 114.
function check(condition,msg){if(!condition)throw Error(msg);}
function errorBound(n,r){
  check(n>=1024n && r>=3n,"certificate parameters");
  return [1n<<(64n*r*r+7n*r+11n), n**(r-2n)];
}
const [num,den]=errorBound(1n<<534n,4n);
check(num*32n===den,"power certificate");
// Numerical inequalities used for the distinct segment estimate.
// (1+sqrt(3))/(2 sqrt(2)) < 31/32, sqrt(2) < 3/2.
check(3n*256n**2n<449n**2n && 2n*4n<9n,"parity factors");
// ln 2 >= 2*(1/3+1/81) > 33/48.
check(48n*56n>33n*81n,"correction exponent");
console.log("at N=2^534 and r=4 the uniform error is at most 1/32");

const D=30;
const row=n=>Array(n+1).fill(0n);
const q=[1n];
for(let j=1;j<=D;j++)q.push(q[j-1]*3n);
const positive=Array.from({length:D+1},(_,i)=>q.map(a=>a**16n<(1n<<BigInt(15*i))));
function inverse(x,callback){
  callback(x*2n,0);
  if(x%3n===2n)callback((2n*x-1n)/3n,1);
}
function strict(y,n){
  const v=row(n);
  function walk(x,t,j){
    if(t && !positive[t][j])return;
    v[t]+=q[j];
    if(t<n)inverse(x,(w,k)=>walk(w,t+1,j+k));
  }
  walk(y,0,0);
  return v;
}
function admissible(y,h){
  let j=0;
  for(let i=1;i<=h;i++){
    if(y%2n){j++;y=(3n*y+1n)/2n;}else y/=2n;
    if(i<=D ? positive[i][j] : (1n<<BigInt(15*i))>3n**BigInt(16*j))return false;
  }
  return true;
}
for(const z of [1n,2n,3n,5n,7n,17n,27n,31n]){
  const direct=row(D), split=row(D);
  let cuts=0;
  function visit(y,h,j){
    direct[h]+=q[j];
    if(admissible(y,h)){
      cuts++;
      const v=strict(y,D-h);
      for(let t=0;t<v.length;t++)split[h+t]+=q[j]*v[t];
    }
    if(h<D)inverse(y,(w,k)=>visit(w,h+1,j+k));
  }
  visit(z,0,0);
  for(let t=0;t<=D;t++){
    check(direct[t]===split[t],"coefficient split");
    if(z%3n===0n)check(direct[t]===1n,"nonunit target");
  }
  console.log("target, cuts, numerator over 2^30",String(z),cuts,String(direct[D]));
}
// Check the first-hit witness at 1 and at the largest visited height.
// The latter can give a long suffix even in very small samples.
let tested=0;
const largest=[-1,-1], example=[];
for(let x=1n;x<=65536n;x++){
  if(x%3n===0n)continue;
  let y=x,t=0,j=0,peak=0,oddAtPeak=0,site=x,high=x;
  let record=[x,0,0,0,0,x];
  while(y!==1n && t<500){
    if(y%2n){j++;y=(3n*y+1n)/2n;}else y/=2n;
    t++;
    if((1n<<BigInt(15*(t-peak)))>3n**BigInt(16*(j-oddAtPeak))){
      peak=t;oddAtPeak=j;site=y;
    }
    if(y>high){high=y;record=[y,t,j,peak,oddAtPeak,site];}
  }
  check(y===1n,"sample horizon");
  [[1n,t,j,peak,oddAtPeak,site],record].forEach(([z,d,k,m,l,u],i)=>{
    const h=d-m;
    check(u%3n!==0n && admissible(u,h),"cut before first hit");
    check((1n<<BigInt(m))<((x<<48n)**16n),"date bound");
    check((z<<BigInt(h))<(x<<48n)*3n**BigInt(k-l),"term bound");
    if(h>largest[i]){
      largest[i]=h;example[i]=[String(x),String(z),d,m,String(u)];
    }
  });
  tested++;
}
console.log("units tested",tested);
for(let i=0;i<2;i++)console.log("maximum suffix, [start,target,date,peak,site]",
  largest[i],JSON.stringify(example[i]));
// An incorrect digit prediction can change a residue discrepancy by three.
{
  const n=16n, width=1n<<n, start=32769n, x=start+width-1n;
  let y=x, mult=1n;
  for(let i=0n;i<n;i++){
    if(y%2n){y=(3n*y+1n)/2n;mult*=3n;}else y/=2n;
  }
  const offset=y*width-mult*x, predicted=y-mult;
  check(predicted*width>=mult*start && predicted*width<mult*(start+width),"prediction interval");
  const guess=(width*predicted-offset)/mult;
  check((width*predicted-offset)%mult===0n && guess===32768n && y===5n,"predicted source");
  const score=a=>a%3n===0n?2:-1;
  check(score(x)-score(guess)===3,"residue discrepancy");
  console.log("exception [source, predicted source, change]",String(x),String(guess),3);
}
