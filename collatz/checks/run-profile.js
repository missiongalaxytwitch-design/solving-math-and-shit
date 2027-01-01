"use strict";
// node collatz/checks/run-profile.js
// Each edge contributes on one half-open interval of deadlines.
// Also verify the independent identity under doubling at every deadline.
const th=Math.log2(3),g=1-th/2;
function must(ok,s){if(!ok)throw Error(s)}
function T(x){
  must(Number.isSafeInteger(3*x+1),"unsafe step");
  return x%2?(3*x+1)/2:x/2;
}
function audit(m){
  const X=2**m,center=m/g,sig=th*Math.sqrt(m)/(2*g**1.5);
  const times=[center-sig,center,center+sig].map(x=>{
    must(Math.abs(Math.round(x)-x)>1e-7,"rounding");return Math.floor(x);
  });
  const cap=times[2]+2;
  const size=4*X+4;
  const tab=[new Uint16Array(size),new Uint16Array(size)];
  // Zero means unknown, 1+min(hit,cap) otherwise. A capped value says
  // nothing about the eventual outcome. Never continue the path past cap.
  const targets=[1,5];
  for(const a of tab){a[1]=a===tab[0]?1:1+cap}
  const stack=[];
  function first(x,k){
    const a=tab[k];
    stack.length=0;
    let r=cap;
    for(;;){
      if(x===targets[k]){r=0;break}
      if(x<size&&a[x]!==0){r=a[x]-1;break}
      if(stack.length>=cap)break;
      stack.push(x);x=T(x);
    }
    // If the trace exhausted the budget, only the first start is
    // certified through cap. Do not cache a miss on a shorter suffix.
    if(stack.length===cap&&r>0)return cap;
    while(stack.length){
      r=Math.min(cap,r+1);x=stack.pop();
      if(x<size)a[x]=r+1;
    }
    return r;
  }
  for(let k=0;k<2;k++){
    const series=()=>new Int32Array(cap+2);
    const old=series(),doubled=series(),split=series();
    function add(row,a,b){if(a>b){const tmp=a;a=b;b=tmp}row[a]++;row[b]--}
    let births=0,merges=0,previous=0,isolated=0,bridges=0;
    let left=first(X,k)<=times[0],active=false;
    must(left||first(X,k)>times[2],"fixed left endpoint");
    for(let x=X;x<2*X;x++){
      const a=first(x,k),b=first(x+1,k),c=first(3*x+2,k);
      // A maximal stretch newly successful between the deadlines.
      if(b>times[0]&&b<=times[2])active=true;
      else {
        const right=b<=times[0];
        if(active){
          isolated+=Number(!left&&!right);
          bridges+=Number(left&&right);
        }
        active=false;left=right;
      }
      const da=first(2*x,k),db=first(2*x+2,k),dc=first(2*x+1,k);
      must(da===Math.min(a+1,cap)&&db===Math.min(b+1,cap)&&dc===Math.min(c+1,cap),"recursion");
      add(old,a,b);add(doubled,da,dc);add(doubled,dc,db);
      if(c<Math.min(a,b))add(split,c,Math.min(a,b));
      if(c>Math.max(a,b))add(split,Math.max(a,b),c);
      // Difference across the two deadlines, counted by edge activation.
      const on=Math.min(a,b),off=Math.max(a,b);
      if(on>times[0]&&on<=times[2])births++;
      if(off>times[0]&&off<=times[2])merges++;
      if(a<=times[0]&&b>times[0]||b<=times[0]&&a>times[0])previous++;
    }
    for(const row of [old,doubled,split])for(let i=1;i<=cap;i++)row[i]+=row[i-1];
    for(let i=0;i<cap-1;i++)must(doubled[i+1]===old[i]+2*split[i],"split identity");
    must(previous===old[times[0]],"direct count");
    must(old[times[2]]-old[times[0]]===births-merges,"balance");
    must(!active&&births-merges===2*(isolated-bridges),"stretch identity");
    if(m<=14){
      // Independent direct iteration at the three deadlines, without cache.
      const direct=[0,0,0];
      for(let n=X;n<2*X;n++){
        let a=n,b=n+1,l=false,r=false;
        for(let i=0;i<=times[2];i++){
          l=l||a===targets[k];r=r||b===targets[k];
          for(let j=0;j<3;j++)if(i===times[j])direct[j]+=Number(l!==r);
          a=T(a);b=T(b);
        }
      }
      must(times.every((t,j)=>old[t]===direct[j]),"direct iteration");
    }
    let peak=times[0];
    for(let t=peak;t<=times[2];t++)if(old[t]>old[peak])peak=t;
    console.log(m,targets[k],times.join("/"),times.map(t=>old[t]).join("/"),peak,old[peak],births-merges,isolated,bridges);
  }
}
console.log("height target dates counts firstPeakDate peakCount lateMinusEarly isolated bridges");
for(const m of [10,12,14,16,18])audit(m);