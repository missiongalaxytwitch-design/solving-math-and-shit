"use strict";
// Run with node collatz/checks/delay.js
function check(ok,why) {if(!ok) throw Error(why);}
// Bracket theta/(2b-theta) for b=1 and b=15/16.
check(3n**1000000n > (1n<<1584962n) && 3n**1000000n < (1n<<1584963n),"theta");
for(const [a,b,n] of [[2n,1n,38188n],[15n,8n,54646n]]) {
  check(1584962n*(10000n+n)*b>1000000n*a*n,"lower");
  check(1584963n*(10000n+n+2n)*b<1000000n*a*(n+2n),"upper");
}
function run(h,u) {
  const y=(u<<BigInt(h))-1n;
  const cutoff=y**16n;
  const after=3n**BigInt(h)*u-1n;
  let x=after, j=0, maxErr=0, ordinary=0, tilted=0, clock=0;
  const lim=10*h;
  for(let t=1;t<=lim;t++) {
    const odd=x%2n;
    j+=Number(odd);
    x=odd?(3n*x+1n)/2n:x/2n;
    if(t<=5*h)maxErr=Math.max(maxErr,Math.abs(2*j-t));
    if(!ordinary && x<y) {
      ordinary=h+t;
      clock=ordinary+h+j;
    }
    if(!tilted && x<y && (x**16n<<BigInt(h+t))<cutoff) tilted=h+t;
    if(t>=5*h && tilted) break;
  }
  return [ordinary,clock,tilted,maxErr];
}
function middle(a) {
  const v=a.map(x=>x||Infinity).sort((x,y)=>x-y);
  return v[Math.floor(v.length/2)];
}
for(const h of [32,64,128,256,512]) {
  const rows=[];
  for(let u=1025n; u<2048n;u+=2n)rows.push(run(h,u));
  console.log(h,"upper medians",...[0,1,2].map(i=>middle(rows.map(r=>r[i]))),
    "no tilted drop by 11h",rows.filter(r=>r[2]===0).length,
    "post-rise discrepancy over h/8",rows.filter(r=>r[3]>h/4).length);
}
