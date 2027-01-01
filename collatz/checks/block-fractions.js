"use strict";
// node collatz/checks/block-fractions.js
// Exact finite audit. No large-scale density estimates enter these checks.
function check(ok,m){if(!ok)throw Error(m);}
function T(x){
  check(Number.isSafeInteger(3*x+1),"precision");
  return x%2?(3*x+1)/2:x/2;
}
// Store first hit of 1 and whether the segment includes a visit to 5.
const memo=new Map([[1,[0,false]]]);
function path(x) {
  let stack=[];
  while(!memo.has(x)){
    check(stack.length<4000,"trace");
    stack.push(x);x=T(x);
  }
  let [n,f]=memo.get(x);
  while(stack.length){
    x=stack.pop();n++;f=f||x===5;memo.set(x,[n,f]);
  }
  return [n,f];
}
// Enumerate the words over 3(2^l u + a)+1. Check affine dependence
// on the high part u and binomial multiplicities.
function audit(l) {
  const d=2**l,seen=new Set(),count=Array(l+1).fill(0);
  for(let a=0;a<d;a++){
    let lo=3*a+1,hi=3*(d*123+a)+1,j=0,word=0;
    for(let i=0;i<l;i++){
      check(lo%2===hi%2,"prefix");
      j+=lo%2;word=word*2+lo%2;
      lo=T(lo);hi=T(hi);
    }
    check(hi===lo+123*3**(j+1),"affine endpoint");
    check(lo<=4*3**j,"offset");
    seen.add(word);count[j]++;
  }
  check(seen.size===d,"bijection");
  for(let j=1;j<=l;j++)check(count[j]*j===count[j-1]*(l-j+1),"multiplicity");
}
function grid(m,h,q,c) {
  const X=2**m,D=2**h,b=X/D;
  let e=0,d=q;while(d%2===0){e++;d/=2;}
  let offset=c,Q=d;
  for(let i=0;i<e;i++){
    if(offset%2)Q*=3;
    offset=T(offset);
  }
  let empty5=0,low5=0,emptyShort=0,lowShort=0,all=0;
  for(let s=X;s<2*X;s+=D){
    let fives=0,short=0,standard=0;
    for(let t=s;t<s+D;t++) {
      let x=q*t+c,w=x;for(let i=0;i<e;i++)w=T(w);
      check(w===Q*t+offset,"odd-stride reduction");
      let [n,f]=path(x);
      if(n<=32*m)standard++;
      if(n<=4*m)short++;
      if(f)fives++;
    }
    all+=Number(standard===D);
    empty5+=Number(!fives);
    low5+=Number(4*fives<D);
    emptyShort+=Number(!short);
    lowShort+=Number(4*short<D);
  }
  console.log(m,h,q,c,b,all,empty5,low5,emptyShort,lowShort);
}
// Verify the no-double-counting step used in the optional transfer.
// Scan strict records in a narrow multiplicative interval after
// stripping the common binary prefix. Compare ratios by integer powers.
function stripAudit(){
  let hits=0,inside=0;
  for(let q=1;q<=9;q++)for(let c=0;c<q;c++){
    let Q=q,b=c;
    while(Q%2===0){Q=(Q/2)*(b%2?3:1);b=T(b);}
    const X=4096,D=64;
    for(let t=X;t<2*X;t++){
      const a=Math.floor(t/D)*D;
      // Use 65/64 as the variation in the scale.
      const top=BigInt(65*(Q*(a+D)+b)),bot=BigInt(64*(Q*a+b));
      check(top**16n<2n*bot**16n,"window ratio");
      const lo=64*(Q*a+b),hi=65*(Q*(a+D)+b);
      let y=Q*t+b,clock=1n,best=null,n=0;
      for(let s=0;s<=500;s++){
        const val=clock*BigInt(y)**16n;
        if(best===null||val<best) {
          if(512*y>=lo&&512*y<=hi){n++;hits++;}
          best=val;
        }
        if(y===1)break;
        y=T(y);clock*=2n;
      }
      check(y===1,"audit guard");
      check(n<=1,"repeated strict record in thin window");
      inside++;
    }
  }
  console.log("thin-window audit",inside,hits);
}
for(let l=1;l<=12;l++)audit(l);
console.log("m h q c blocks allPass32 empty5 belowQuarter5 empty4 belowQuarter4");
for(const m of [12,16])for(const h of [4,8])for(const [q,c] of [[1,0],[3,1],[4,3]])grid(m,h,q,c);
stripAudit();
