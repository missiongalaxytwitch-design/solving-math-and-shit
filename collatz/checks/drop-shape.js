"use strict";
// Finite checks for the proof of pattern concentration.
// node collatz/checks/drop-shape.js
const ok=(v,name)=>{if(!v)throw Error(name);};
const pow=(b,n)=>BigInt(b)**BigInt(n);
const len=17;
let words=0,pieces=0,sum=0,windows=0;
let A=Array.from({length:len+1},(_,i)=>pow(2,i));
let B=Array.from({length:len+1},(_,i)=>pow(3,i));
for(let mask=0;mask<2**len;mask++){
  const bits=mask.toString(2).padStart(len,"0");
  const s=[0];let legal=true;
  for(let i=1;i<=len;i++){
    s.push(s[i-1]+Number(bits[i-1]));
    if(B[s[i]]>=A[i]){legal=false;break;}
  }
  if(!legal)continue;
  words++;
  // Mark strict maxima among all later dates with exact arithmetic.
  const cuts=[len];
  for(let i=len-1;i>=0;i--){
    const j=cuts[cuts.length-1];
    if(B[s[j]-s[i]]<A[j-i])cuts.push(i);
  }
  cuts.reverse();ok(cuts[0]===0,"initial cut");
  for(let r=1;r<cuts.length;r++){
    const i=cuts[r-1],j=cuts[r],k=s[j]-s[i],l=j-i;
    ok(B[k]<A[l] && 2n*B[k]>=A[l],"piece endpoints");
    // A one at t subtracts 2^(j-t)/3^(1+s[j]-s[t]) at output.
    for(let t=i+1;t<=j;t++)if(bits[t-1]==="1"){
      ok(A[j-t]<=B[s[j]-s[t]],"correction");sum++;
    }
    pieces++;
  }
  // Check that omitting starts crossing cuts loses at most w-1 per cut.
  for(const w of ["0","11","010","0011","11100"]){
    const count=(a,b)=>{let c=0;
      for(let j=a;j+w.length<=b;j++)c+=Number(bits.startsWith(w,j));
      return c;
    };
    let inside=0;
    for(let i=1;i<cuts.length;i++)inside+=count(cuts[i-1],cuts[i]);
    ok(count(0,len)-inside<=(w.length-1)*(cuts.length-2),"boundary");
    windows++;
  }
}
console.log({words,pieces,correctionChecks:sum,patternChecks:windows});

// Check stop time, parity orientation, gain and the shape error exactly.
let hits=0,sites=0;
for(let n=3n;n<30000n;n+=2n){
  let x=n,k=0,t=0;
  const gaps=[],a=[x];
  while(x>1n){
    ok(k<2000,"path budget");
    x=3n*x+1n;
    let e=0;
    while(x%2n===0n){x/=2n;++e;}
    ++k;t+=e;gaps.push(e);a.push(x);
    if(n**5n<x**5n*pow(2,10+k))continue;
    ++hits;
    const word=gaps.map(e=>"1"+"0".repeat(e-1)).join("");
    let l=t;
    for(let j=0;j<=k;j++){
      ok(word.slice(t-l).split("1").length-1===k-j,"ones");
      const v=a[j]*pow(3,k-j),z=x*pow(2,l);
      ok(v<=z && z<10n*v,"suffix correction");
      if(j<k)l-=gaps[j];
      sites++;
    }
    break;
  }
}
console.log({hits,sites});
