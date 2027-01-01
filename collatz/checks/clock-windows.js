"use strict";
// node collatz/checks/clock-windows.js
// Exact integer steps and records. Floating point only for normalized
// clocks and the illustrative choice of thresholds in the short table.
const theta=Math.log2(3), gamma=1-theta/2;
const check=(x,why)=>{if(!x)throw Error(why)};
function T(x){
  check(Number.isSafeInteger(3*x+1),"precision");
  return x%2?(3*x+1)/2:x/2;
}
function clocks(B,t,j){
  const d=Math.sqrt(B)/(2*Math.sqrt(gamma));
  return [(gamma*t-B)/(theta*d),(gamma*j-B/2)/d];
}
function affine(a,b,s,u){
  for(let k=0;k<2;k++)check(Math.abs(a[k]-s*b[k]-u)<1e-10,"clock transform");
}
function auditGrid(){
  let total=0;
  for(const n of [0,18])for(const H of [2,5,8]){
    // n=0 is the lower grid. For n>0 the source has fractional part 1/7.
    const M=24,B=M-gamma*n-theta*H,g=n/2-H;
    const power=(x,b)=>x**BigInt(b);
    for(let x=2**24;x<2**24+500;x++){
      const den=power(2n,n)*(n?7n:1n)*power(3n,Math.max(0,-g));
      const num=power(3n,Math.max(0,g))*(n?7n*BigInt(x)+1n:BigInt(x));
      const v=num/den,rem=num%den;
      for(let k=-H;k<=H;k++){
        const j=k+H,z=power(3n,j);
        const y=z*v+z*rem/den;
        check(y===z*num/den,"grid floor");
        check(j+g===n/2+k,"count correction");
        let a=Number(y),t=0,b=0;
        check(BigInt(a)===y,"integer conversion");
        while(a!==1){b+=a%2;a=T(a);check(++t<2000,"grid guard")}
        affine(clocks(M,t+n,b+j+g),clocks(B,t,b+j),Math.sqrt(B/M),-2*H*Math.sqrt(gamma/M));
        total++;
      }
    }
  }
  console.log("grid records",total);
}
function sample(m,h,q,c){
  let e=0,Q=q,a=0,b=c;
  while(Q%2===0){
    Q=(Q/2)*(b%2?3:1);a+=b%2;b=T(b);e++;
  }
  const M=m+Math.log2(Q),X=2**m,D=2**h;
  const cutoff=D*Math.exp(-m/(2*h));
  const threshold=Math.ceil(cutoff);
  check(Math.abs(cutoff-Math.round(cutoff))>1e-7,"threshold rounding");
  let pass=0,both=0,diag=0,probes=0;
  for(let t0=X;t0<2*X;t0+=D){
    let early=0,late=0;
    for(let t=t0;t<t0+D;t++){
      let x=q*t+c,j=0,s=0;
      while(s<e){j+=x%2;x=T(x);s++}
      check(x===Q*t+b&&j===a,"stripping");
      const y=x;let k=0;
      // Split at a real T-orbit site. This is an algebra audit,
      // with no claim about how common the T4 arrivals are.
      const H=Math.floor(m/2);
      for(let i=0;i<H;i++){check(x!==1,"premature hit");k+=x%2;x=T(x)}
      let z=x,r=0,i=0;
      while(z!==1){r+=z%2;z=T(z);check(++i<2000,"path guard")}
      let u=y,nt=0,nj=0;
      while(u!==1){nj+=u%2;u=T(u);check(++nt<2000,"direct guard")}
      check(nt===H+i&&nj===k+r,"first record");
      const C=clocks(M,nt,nj),B=M-(H-theta*k);
      affine(C,clocks(B,i,r),Math.sqrt(B/M),(k-H/2)*2*Math.sqrt(gamma/M));
      if(q===1){
        const exact=(nt===m&&nj===0);
        check((Math.abs(C[0]-C[1])<1e-10)===exact,"diagonal");
        diag+=Number(exact);
      }
      check(Math.abs(C[0]+1)>1e-8&&Math.abs(C[1]-1)>1e-8,"table rounding");
      early+=Number(C[0]<=-1);late+=Number(C[1]>=1);probes++;
    }
    pass+=Number(early>=threshold);
    both+=Number(early>=threshold&&late>=threshold);
  }
  if(q===1)check(diag===1,"unique exact diagonal");
  console.log(m,h,q,c,X/D,threshold,pass,both);
  return probes;
}
auditGrid();
console.log("m h q c blocks threshold early earlyAndLate");
let probes=0;
for(const h of [4,8])for(const [q,c] of [[1,0],[3,1],[4,3],[64,11]])probes+=sample(16,h,q,c);
console.log("block records",probes);