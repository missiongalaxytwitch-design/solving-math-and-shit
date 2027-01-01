"use strict";
// node collatz/checks/window.js
function check(ok,why) { if(!ok)throw Error(why); }
function step(y) {
  if(y%2)y=3*y+1;
  check(Number.isSafeInteger(y),"exact step");
  return y/2;
}
// Smallest unit representative supporting k strict inequalities.
// Solve directly, with no logarithms or numerical approximation.
function first(k,X) {
  for(let z=1;z<=X;z++)if(z%3){
    let y=z,i=0,p=1n;
    for(;i<k;i++){
      if(y%2)p*=3n;
      y=step(y);
      if(p<=(2n<<BigInt(i)))break;
    }
    if(i===k)return z;
  }
  throw Error("unit representative missing");
}

function sample(k) {
  const D=2**k,X=2*D,S=17*(k+1),a=first(k,X);
  const widths=Array.from({length:S+k+1},(_,j)=>(3n**BigInt(j)).toString(2).length);
  const buckets=new Uint32Array(D+1);
  let total=0,peak=0,site=0,largest=0,dup=0;
  for(let x=1;x<=X;x++) {
    let s=0,z=x,y=x,j=0,accepted=0;
    // A direct iteration. Once at 1 the next record is made within
    // two more steps and later records stay exactly two steps apart.
    for(let i=1;i<=S+k;i++){
      j+=y%2;
      y=step(y);
      if(i-s>=widths[j]){
        s=i; z=y; j=0;
        if(s>S || y===1)break;
      } else if(i-s===k) {
        check(s<=S && z<=X+S/3 && (! (z%3) || z>=a),"record range");
        const d=1+(z-1)%D;
        const size=++buckets[d];
        if(size>peak){peak=size;site=d;}
        total++; accepted++; largest=Math.max(largest,z);
      }
    }
    if(accepted>1)dup++;
  }

  let freq=0;
  for(let d=1;d<=D;d++)if(buckets[d]){
    freq++; let y=d,p=1n;
    for(let i=0;i<k;i++){
      if(y%2)p*=3n;
      y=step(y);
      check(p>(2n<<BigInt(i)),"coefficient");
    }
  }
  // Independent slow check for small k, retaining every (x,s).
  if(k<=10) {
    const ref=new Uint32Array(D+1);
    for(let x=1;x<=X;x++){
      let v=x,num=1n,den=1n,best=0n,bd=1n;
      for(let s=0;s<=S;s++){
        if(num*bd>best*den){
          best=num;bd=den;
          let u=v,good=true,p=1n;
          for(let i=0;i<k;i++){
            if(u%2)p*=3n;
            u=step(u);
            if(p<=(2n<<BigInt(i))){good=false;break;}
          }
          if(good)ref[1+(v-1)%D]++;
        }
        if(v%2)den*=3n;
        v=step(v); num*=2n;
      }
    }
    check(ref.every((v,i)=>v===buckets[i]),"direct comparison");
  }
  // Reproducible tie break for the top word.
  site=buckets.indexOf(peak);
  console.log(k,X,a,total,freq,peak,site,dup,largest);
}
console.log("k X firstUnit acceptedPairs words peak leastPeakCode multiStarts maxSite");
for(let k=4;k<=18;k+=2)sample(k);
