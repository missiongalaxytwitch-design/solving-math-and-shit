"use strict";
// node collatz/checks/components.js
// Finite horizons only. Positive residual here is not evidence of escape.
const scale=10n**25n, X=16384;
const caps=[8,32,64,128,256,512];
const sums=caps.map(()=>({repeat:0,loss:0n,rem:0n,collapsed:0n,err:0n}));
const q=[1n], threshold=[0], max=caps[caps.length-1];
function check(ok,msg){if(!ok)throw Error(msg);}
for(let t=1;t<=max;t++){
  q.push(3n*q[t-1]);
  let j=threshold[t-1];
  while(q[j+1]**16n<(1n<<BigInt(t*15)))j++;
  threshold.push(j);
}
for(let x=1;x<=X;x++){
  let y=x, j=0, last=0, oldJ=0, hits=0;
  let used=0n, closed=0n, previous=scale, k=0;
  const start=BigInt(x);
  for(let i=0;i<=max;i++){
    if(y===1)hits++;
    if(i>last && j-oldJ<=threshold[i-last]){
      const now=scale*start*q[j]/(BigInt(y)<<BigInt(i));
      check(now<=previous,"record weight increased");
      closed+=previous-now;
      previous=now;last=i;oldJ=j;
    }
    if(i===caps[k]){
      const rem=scale*start*q[j]/(BigInt(y)<<BigInt(i));
      check(used+rem<=scale && used+rem+BigInt(j+1)>=scale,"odd telescope");
      check(closed+previous===scale && previous>=rem,"record telescope");
      check(closed<=used+BigInt(j+1) && used<=closed+previous-rem+1n,"block split");
      const s=sums[k++];
      s.loss+=used;s.rem+=rem;s.collapsed+=previous;s.err+=BigInt(j+1);
      if(hits>=2)s.repeat++;
    }
    if(i===max)break;
    if(y%2){
      used+=scale*start*q[j]/((BigInt(y)*BigInt(3*y+1))<<BigInt(i));
      y=(3*y+1)/2;j++;
    }else y/=2;
    check(Number.isSafeInteger(y) && 3*y+1<=Number.MAX_SAFE_INTEGER,"integer range");
  }
}
for(let i=0;i<caps.length;i++){
  const s=sums[i];
  function fmt(v){
    const m=1000000000n, den=scale*BigInt(X);
    const n=(v*m+den/2n)/den;
    check(n===((v+s.err)*m+den/2n)/den,"rounding");
    return String(n/m)+"."+String(n%m).padStart(9,"0");
  }
  console.log("horizon, starts with two hits of 1, odd losses, remainder, last record",
    caps[i],s.repeat,fmt(s.loss),fmt(s.rem),fmt(s.collapsed));
}