"use strict";
// node collatz/checks/branches.js
// Exact upward rounding. Index 0 means the layer failed.
// The last index is an absorbing upper bound of positive infinity.
function check(ok,label) { if (!ok) throw Error(label); }
const r=512, layers=128, top=32*r, H=500;
const odd=new Uint32Array(top+1);
for (let i=1;i<top;i++) {
  const a=Math.floor(i/r), m=r+i%r;
  const w=Math.ceil((3*m+Math.ceil(3*r/2**(a+3)))/2);
  odd[i]=Math.min(top,a*r+(w<2*r ? w-r : Math.ceil(w/2)));
}
const C=[0n];
let paths=Array(top+1).fill(0n);
for(let h=0;h<layers;h++) paths[Math.ceil(11*r*(layers-h)/(16*layers))]++;
for(let k=1;k<=H;k++){
  const next=Array(top+1).fill(0n);
  let mass=paths[top];
  next[top]=2n*paths[top];
  for(let i=1;i<top;i++){
    const n=paths[i];
    if(!n) continue;
    mass+=n;
    if(i>r) next[i-r]+=n;
    next[odd[i]]+=n;
  }
  C[k]=mass; paths=next;
}
check(C[60]===454005047123692156n,"reference row");
const den=5354228880n;
function weight(first) {
  let a=0n;
  for(let t=first;t<24;t++) if ((t-first)%3!==2) {
    check(den%BigInt(t)===0n,"weight division");
    a+=den/BigInt(t);
  }
  return a;
}
const normal=weight(12), cut=weight(16);
const D=BigInt(layers)*den*(1n<<BigInt(H));
const million=1000000n, scale=1000000000000n;
function table(b) {
  let sum=0n;
  for(let k=b-4;k<=H;k++) sum+=C[k]*(k===b-4?cut:normal)*(1n<<BigInt(H-k));
  return sum;
}

// Sparse tail from Note 095. All large sites not covered by the
// 500-bit tests exceed 2^503. Bound 120*(29/30)^504 by 12/10^6.
check(3n**17n<2n**27n && 5n**34n<2n**27n*3n**34n,"word tilt");
check(40n**27n*3n**17n<29n**27n*5n**17n,"word growth");
check(120n*million*29n**504n<12n*30n**504n,"sparse tail");
function logBound(b) {
  const B=1n<<BigInt(b), S=table(b);
  // 8/(3B-8) + 500/(3B) + (11/9)*(3B)/(3B-8)*(S/D+12e-6+1/B).
  const z=3n*B-8n;
  const num=8n*9n*B*D*million + 1500n*z*D*million +
            33n*B*(S*B*million+12n*B*D+D*million);
  const denom=9n*B*z*D*million;
  const up=(num*million+denom-1n)/denom;
  console.log(b,String((S*scale+D-1n)/D),String(up));
  return up;
}
console.log("b ceil(10^12 S) ceil(10^6 logBound)");
const local=logBound(20), high=logBound(64);
check(local<=401000n && high<=39853n,"high path bounds");

// Exact first-hit census below the small floor, using first descent.
const M=1<<20;
const ts=new Uint32Array(M),js=new Uint32Array(M),arm=new Uint8Array(M);
const pow3=[1n];
function power(j) {
  while (j>=pow3.length) pow3.push(3n*pow3[pow3.length-1]);
  return pow3[j];
}
function numerator(x) { return 1n<<BigInt(ts[x]); }
function denominator(x) { return BigInt(x)*power(js[x]); }
function larger(x,y) {
  return numerator(x)*denominator(y)>numerator(y)*denominator(x);
}
let best=1,other=1;
for (let x=2;x<M;x++) {
  let y=x,t=0,j=0,a=0;
  while (y>=x) {
    check(t<2000,"first descent");
    if (y===5 || y===16) a=y;
    if (y%2) { y=3*y+1; j++; }
    check(Number.isSafeInteger(y),"exact arithmetic");
    y/=2; t++;
  }
  ts[x]=t+ts[y]; js[x]=j+js[y]; arm[x]=a||arm[y];
  check(x<=8 || arm[x]!==0,"entry");
  if (larger(x,best)) best=x;
  if (arm[x]!==5 && larger(x,other)) other=x;
}
for (const x of [best,other]) console.log(x,ts[x],js[x],arm[x]);
check(best===993 && other===21,"record positions");
check(1000n*numerator(best)<1254n*denominator(best),"small bound");
check(63n*numerator(other)===64n*denominator(other),"other bound");

// exp(a/b) <= 1+a/b+(a/b)^2/(2(1-a/(3b))).
function expBelow(a,b,p,q) {
  check(a>0n && a<3n*b,"exp range");
  check(q*(2n*(b+a)*(3n*b-a)+3n*a*a)<p*2n*b*(3n*b-a),"exp comparison");
}
expBelow(401000n,million,15n*1000n,8n*1254n);
// The next two bounds use the external delay cap. Its census is not replayed.
const L=3n*BigInt(M);
const A=39853n*L+2456n*million, B=million*L;
expBelow(A,B,131n*1000n,100n*1254n);
expBelow(A,B,16n*128n*63n,15n*129n*64n);
console.log("integer comparisons passed");

// Search consecutive pairs in the local census. Orient by route.
let firstLater,firstEarlier,count=0;
for(let x=128;x+1<M;x++) if(arm[x]!==arm[x+1]) {
  const y=arm[x]===16?x:x+1, z=y===x?x+1:x;
  const d=ts[y]-ts[z];
  count++;
  check(d<=-5 || d>=3,"arrival gap");
  const pair=[z,y,ts[z],ts[y],js[z],js[y]];
  if(d===3 && !firstLater) firstLater=pair;
  if(d===-5 && !firstEarlier) firstEarlier=pair;
}
check(firstLater && firstEarlier,"both endpoints");
console.log("opposite-route pairs",count);
console.log("via5 via16 t5 t16 j5 j16");
console.log(...firstEarlier);
console.log(...firstLater);
