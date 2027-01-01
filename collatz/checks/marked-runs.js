"use strict";
// node collatz/checks/marked-runs.js
// Work with exact shortcut prefixes and every subset of maximal parity runs.
function check(ok){ if(!ok) throw Error("failed invariant"); }
const gcd=(x,y)=>y?gcd(y,x%y):x;
const abs=x=>x<0n?-x:x;
function part(x,p){
  x=abs(x);check(x!==0n);
  let r=1n;while(x%p===0n){x/=p;r*=p;}return r;
}
const pow=(x,i)=>x**BigInt(i);
let words=0,codes=0,gaps=0,lossy=0,maxDim=0,witness=0;
for(let t=1;t<=10;t++){
  const seen=new Set();
  for(let x=1n;x<pow(2n,t);x+=2n){
    const y=[x],j=[0],runs=[];
    let bits="";
    for(let i=0;i<t;i++){
      const b=Number(y[i]%2n);
      if(i===0 || bits[i-1]!==String(b))runs.push([i,b]);
      bits+=String(b);
      y.push(b?(3n*y[i]+1n)/2n:y[i]/2n);
      j.push(j[i]+b);
    }
    check(!seen.has(bits));seen.add(bits);words++;
    const base=i=>pow(2n,i)*pow(3n,j[t]-j[i]);
    for(let mask=1;mask<2**runs.length;mask++){
      const vec=[pow(3n,j[t])*x];
      let prev=0,L=0,prod=1n,oddProd=1n,rebTop=1n,rebBot=1n;
      function appendGap(a,b){
        if(a===b)return;
        const n=pow(2n,b-a)*y[b]-pow(3n,j[b]-j[a])*y[a];
        const low=y.slice(a,b+1).reduce((u,v)=>u<v?u:v);
        check(n>=0n && n*low<=pow(2n,b-a)*y[b]*BigInt(b-a));
        rebTop*=y[b];rebBot*=low;gaps++;
        if(!n)return;
        const g=pow(2n,a)*pow(3n,j[t]-j[b])*n;
        let expanded=0n;
        for(let i=a;i<b;i++)if(y[i]%2n)expanded+=base(i)-base(i+1);
        check(expanded===g);
        check(n%3n!==0n && n<=pow(2n,b-a-(j[b]-j[a]))*pow(3n,j[b]-j[a]));
        vec.push(g);prod*=n;oddProd*=n/part(n,2n);
      }
      for(let i=0;i<runs.length;i++)if(mask & (1<<i)){
        const [a,odd]=runs[i], b=i+1<runs.length?runs[i+1][0]:t;
        appendGap(prev,a);prev=b;L+=b-a;
        if(odd) vec.push(base(a),-base(b));
      }
      appendGap(prev,t);
      const total=vec.reduce((s,v)=>s+v,0n);
      check(total===pow(2n,t)*y[t]);
      const div=vec.map(abs).reduce(gcd);
      check(x%div===0n && div%3n!==0n);
      if(div>1n)lossy++;
      const w=vec.map(v=>v/div);
      const height=w.map(abs).reduce((a,b)=>a>b?a:b);
      check(height>=pow(3n,j[t]) && height<=x*pow(4n,t));
      let num=1n,den=1n;
      for(let i=0;i<w.length;i++){
        num*=abs(w[i]);
        den*=part(w[i],3n)*part(i?w[i]:total/div,2n);
      }
      check(num*pow(2n,t)<=den*x*oddProd && oddProd<=prod);
      const sums=new Set([0n]);
      for(const v of w){
        for(const a of [...sums]) {check(a+v!==0n);sums.add(a+v);}
      }
      if(pow(2n,8*L)*rebBot**8n>pow(2n,t)*(x*rebTop)**8n)witness++;
      maxDim=Math.max(maxDim,vec.length);codes++;
    }
  }
  check(seen.size===2**(t-1));
}
check(413n*7n<24n*121n && 413n+24n<450n);
check(1330n*7n<78n*121n && 1330n+78n<1600n);
console.log("odd-start words, marked words, nonempty gaps",words,codes,gaps);
console.log("nontrivial gcd, largest dimension, strict excess at delta=1/8",lossy,maxDim,witness);
