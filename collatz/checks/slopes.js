"use strict";
// node collatz/checks/slopes.js
// All thresholds and comparisons use integers. The sample is precisely
// the starts with first arrival at the given date and critical slope
// at most 1/8. The faster part is omitted.
function check(ok,msg){if(!ok)throw Error(msg);}
const B=8n, pow=t=>1n<<BigInt(t);
function step(y){return y%2n?(3n*y+1n)/2n:y/2n;}
function less(z,h,w,q){return z**BigInt(q)<w**BigInt(h);}
function candidates(T){
  const out=[];
  for(let y=2n;y**B<=pow(T);y++){
    const a=[y],m=y**B;
    while(a.length<=T && a.at(-1)>1n)a.push(step(a.at(-1)));
    if(a.at(-1)!==1n)continue;
    const h=a.length-1;
    if(a.some((x,i)=>pow(i)*x**B<m))continue;
    let i=0;
    for(let j=1;j<h;j++)if(less(a[j],h-j,a[i],h-i))i=j;
    check(a[i]**B<=pow(h-i),"slow label");
    out.push({y,h,z:a[i],q:h-i});
  }
  return out;
}
// Require v_i^q > y^q * base^i at all positive reverse dates i.
function arrivals(y,t,base,q,take){
  const powers=[y**BigInt(q)];
  for(let i=1;i<=t;i++)powers.push(powers[i-1]*base);
  function visit(x,i){
    if(i===t){take(x);return;}
    function go(v){
      if(v**BigInt(q)>powers[i+1])visit(v,i+1);
    }
    go(2n*x);
    if(x%3n===2n)go((2n*x-1n)/3n);
  }
  visit(y,0);
}
function test(T){
  const C=candidates(T),starts=new Map();
  let n=0,n27=0,n31=0,low=0n,middle=0n,labels=0;
  const scale=10n**18n;
  // First cut. A fixed tilt of 1/8.
  for(const row of C){
    const {y,h,z,q}=row;
    arrivals(y,T-h,2n,B,x=>{
      check(!starts.has(x),"fixed cut duplicate");
      starts.set(x,row);
      n++;
      if(z===27n)n27++;
      if(z===31n)n31++;
      if(z**14n<=pow(q))low+=scale/x;
      if(z**13n<=pow(q))middle+=scale/x;
    });
  }
  // Second cut. Use each possible slope itself. Tied minima go
  // to the earliest forward date, enforced by strict arrivals.
  for(const {y,h,z} of C){
    if(z!==y)continue;
    labels++;
    arrivals(y,T-h,y,h,x=>{
      const row=starts.get(x);
      check(row && row.z===y && row.q===h,"critical cut disagrees");
      starts.delete(x);
    });
  }
  check(!starts.size,"missed starts");
  check(n27===1 && low===scale/(27n*pow(T-70)),"27 term");
  check(C.filter(r=>r.z**13n<=pow(r.q)).every(r=>r.z===27n || r.z===31n),"two slopes");
  console.log("date, fixed heads, critical heads, slow starts, via 27, via 31",
              T,C.length,labels,n,n27,n31);
  console.log("reciprocal sums floored per start, units 10^-18, <=1/14 and <=1/13",
              low.toString(),middle.toString());
}
for(const t of [80,88,96])test(t);
