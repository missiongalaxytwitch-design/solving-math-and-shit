"use strict";
// node collatz/checks/marked-budget.js
const ok=(test,msg)=>{if(!test) throw Error(msg);};
const B=10n**32n;
// ln 2 and ln 3 from 2*atanh(1/t), rounded outwards at every term.
function ln(t) {
  let lo=0n,p=t;
  for(let i=1n;i<120n;i+=2n){lo+=2n*B/(p*i);p*=t*t;}
  ok(4n*B<121n*p,"log remainder");
  return [lo,lo+61n];
}
const [a,b]=ln(3n),[c,d]=ln(2n),P=125743n,Q=79335n;
ok(100n*a>69n*B && 100n*c>109n*B && 50n*c>79n*b,"log floors");
ok(2n*Q*Q*c>(2n*Q*P-1n)*b && 2n*Q*Q*d<(2n*Q*P+1n)*a,"grid");
function gcd(x,y){while(y)[x,y]=[y,x%y];return x;}
ok(gcd(P,Q)===1n,"reduced");
// (97/81)*(1 - 2^(-1/r)) >= s/(100*r)
for(const [r,s] of [[2n,70n],[32n,82n]]) {
  const u=9700n*r;
  ok(2n*(u-81n*s)**r>=u**r,"pair charge");
}
// q = 2.01/40000. Check the 24-bit budget per phase block.
const den=4000000n;
const D=8n*15n*70n*69n*den;
const N=25n*10n*100n*100n*201n;
const T=1n<<20n;
ok(Q*N*T+3n*(Q+2n*T)*D<24n*D*T,"block cost");
ok(24n*50n*1000000n < 199n*79n*Q,"count exponent");
ok(265n*201n*10n*100n*100n < 399n*82n*15n*109n*100n,"integral exponent");
console.log("phase approximation",String(P)+"/"+String(Q),"and rational bounds pass");
// Verify the maximal-prefix estimate for every circular charge list
// on {0,1,3,6} of length <=9 with mean below threshold 2.
let circles=0,starts=0,cuts=0;
for(let n=1;n<=9;n++)for(let w=0;w<4**n;w++){
  const v=Array.from({length:n},(_,i)=>[0,1,3,6][(w>>(2*i))&3]);
  const sum=v.reduce((a,b)=>a+b,0);
  if(sum>=2*n) continue;
  const G=[];
  for(let i=0;i<n;i++) {
    let s=0,m=0;
    for(let j=0;j<n;j++) {s+=v[(i+j)%n]-2;m=Math.max(m,s);}
    G.push(m);
  }
  let count=0;
  for(let i=0;i<n;i++) {
    ok(G[i]===Math.max(0,v[i]-2+G[(i+1)%n]),"cyclic recursion");
    if(G[i]>0) ++count;
    else {
      let s=0;
      for(let j=0;j<2*n;j++){
        s+=v[(i+j)%n];
        ok(s<=2*(j+1),"all prefixes");++cuts;
      }
    }
  }
  ok(count*2<=sum,"maximal inequality"); ++circles;starts+=n;
}
console.log("circles",circles,"starts",starts,"prefixes",cuts);
