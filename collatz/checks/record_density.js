"use strict";
// node collatz/checks/record_density.js
const check=(p,s)=>{if(!p)throw Error(s);};
const step=x=>x%2?(3*x+1)/2:x/2;
let max=0;
for(let x=1;x<=128;x++){
  let y=x,t=0;
  while(y!==1 && t<1000){y=step(y);t++;}
  check(y===1,"small census");
  max=Math.max(max,t);
}
console.log("starts 1..128, maximum shortcut time to 1:",max);
const T=22, H=65536;
const pos=Array.from({length:T+1},(_,i)=>Array.from({length:i+1},(_,j)=>
  2n**BigInt(63*i)>3n**BigInt(64*j)));
const pow3=Array.from({length:T+1},(_,i)=>3**i);
const bounds=[1024,4096,16384,H];
function run(z){
  const strict=[],ordinary=[],den=2**T;
  function reverse(y,t,j,low,lj){
    check(Number.isSafeInteger(y),"integer range");
    ordinary.push([y,t]);
    if(low===0)strict.push([y,t,j]);
    if(t===T)return;
    for(let e=0;e<2;e++){
      if(e && y%3!==2)continue;
      const i=t+1,p=j+e;
      if(2**i<=pow3[p])continue;
      const u=e?(2*y-1)/3:2*y;
      const drop=!pos[i-low][p-lj];
      reverse(u,i,p,drop?i:low,drop?p:lj);
    }
  }
  reverse(z,0,0,0,0);
  // Recompute all accepted dates by forward iteration from small starts.
  const A=new Set(),B=new Set(),key=(x,t)=>x*(T+1)+t;
  const forward=Array.from({length:bounds.length},()=>[0,0]);
  for(let x=1;x<=H;x++){
    let y=x,j=0,s=0,q=0,m=0,l=0;
    for(let i=0;i<=T;i++){
      if(2**(i-s)>pow3[j-q]){s=i;q=j;}
      if(pos[i-m][j-l]){m=i;l=j;}
      if(y===z){
        if(s===i)A.add(key(x,i));
        if(m===i)B.add(key(x,i));
        for(let d=0;d<bounds.length;d++)if(x<=bounds[d]){
          if(s===i)forward[d][0]++;
          if(m===i)forward[d][1]++;
        }
      }
      j+=y%2;y=step(y);
      check(Number.isSafeInteger(y),"forward range");
    }
  }
  for(const [x,t] of ordinary)if(x<=H)check(A.delete(key(x,t)),"ordinary reverse");
  for(const [x,t] of strict)if(x<=H)check(B.delete(key(x,t)),"strict reverse");
  check(!A.size && !B.size,"forward comparison");

  // Exact check of the signed error at each threshold and time.
  const group=Array.from({length:T+1},()=>[]);
  for(const [x,t,j] of strict)group[t].push([x,j]);
  let mass=0n,actual=0;
  for(const [x,j] of group[T]){mass+=BigInt(pow3[j]);actual+=z/x;}
  for(let t=0;t<T;t++)for(const X of [...bounds,1107,4009,16387,65535]){
    let residual=0;
    for(const [x,j] of group[t]){
      if(2*x<=3*X)residual--;
      if(x%3===2 && 2*x<=3*X+1 && pos[t+1][j+1])residual+=3;
    }
    const count=(t,M)=>group[t].filter(([x])=>2*x<=M).length;
    check(residual===3*(count(t+1,2*X)-count(t,X))-count(t,3*X),"real threshold recursion");
  }
  console.log("z",z,"[ordinary,strict] through date",T,JSON.stringify(forward));
  console.log("date",T,"coefficient mass numerator /",den,String(mass),
    "actual mass (approx)",actual.toFixed(8));
}
for(const z of [128,129,281,692])run(z);
