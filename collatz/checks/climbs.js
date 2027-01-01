"use strict";
// node collatz/checks/climbs.js
const assert=(b,m)=>{if(!b)throw Error(m);};
const Q=10n**20n;
const ceilDiv=(a,b)=>(a+b-1n)/b;
// Outward natural logs for 1 <= n/d <= 4. All powers are integers.
function ln(n,d=1n) {
  assert(n>=d && n<=4n*d,"log range");
  const a=n-d,b=n+d;
  let sum=0n,u=a,v=b;
  for(let i=1n;i<121n;i+=2n) {
    sum+=2n*Q*u/(i*v);
    u*=a*a; v*=b*b;
  }
  const tail=ceilDiv(2n*Q*u*b*b,121n*v*(b*b-a*a));
  return [sum,sum+60n+tail];
}
const [l2,h2]=ln(2n),[l3,h3]=ln(3n);
function deficit(p0,p1) {
  assert(Q/2n<p0 && p0<=p1 && 4n*p1<=3n*Q,"binomial range");
  const H=(p,i)=>p*ln(Q,p)[i]+(Q-p)*ln(Q,Q-p)[i];
  return [Q-ceilDiv(H(p0,1),l2),Q-H(p1,0)/h2];
}
const p0=Q*l2/h3, p1=ceilDiv(Q*h2,l3);
const log2upper=(n,d)=>ceilDiv(Q*ln(n,d)[1],l2);
const E=Q*ln(839n,500n)[0]/h3;  // lower bound log_3 tilt
const G=ceilDiv((log2upper(38207n,10000n)-2n*E)*11n,12n);
assert(1000000n*G<908924n*Q && 11n*E>5n*G,"projection exponent and sign");
assert(1000n*l3>1584n*h2 && 1000n*h3<1585n*l2,"theta");
for (const [width,gain] of [[1001n,75n]]) {
  const low=p0*(width+gain)/width, high=ceilDiv(p1*(width+gain),width);
  const [gap]=deficit(low,high);
  assert(100n*width*(Q-gap)<90724n*Q,"width test");
  console.log("packet",String(width),String(gain),"upper",Number(width*(Q-gap))/1e23);
}
console.log("graph upper",Number(G)/1e20);
assert(49n*1000n < (1001n+1076n)*24n,"length");
assert((1001n-250n)<909n && (1076n-250n+75n)<909n,"padded cost");

// Propose a positive vector numerically. Only the integer test
// below determines whether the proposal is a certificate.
const M=256,P=M/2, rows=P*M;
const A=new Uint32Array(rows),B=new Uint32Array(rows);
const z=839/500, powers=[1];
for (let i=1;i<P;++i) powers.push(3*powers[i-1]%(2*M));
assert(3*powers[P-1]%(2*M)===1,"period");
function child(i,lift,e) {
  const h=Math.floor(i/M), w=(i%M)+M*lift;
  const f=(w+e)%2,g=(h+f-e+P)%P;
  const numerator=(f?3:1)*w+f-e*powers[g];
  assert(numerator%2===0,"parity");
  return g*M+(numerator/2+M)%M;
}
for(let i=0;i<rows;++i){A[i]=child(i,0,0);B[i]=child(i,0,1);}
let x=new Float64Array(rows).fill(1),y=new Float64Array(rows);
function p11(t){const u=t*t,v=u*u;return v*v*u*t;}
for(let round=0;round<500;++round){
  let norm=0;
  for(let i=0;i<rows;++i){
    const a=A[i],b=B[i];
    const r=i%2?z:1, s=i%2?z:z*z;
    const t=p11(r*x[a]+s*x[b])+p11(r*x[a^P]+s*x[b^P]);
    norm=Math.max(norm,y[i]=t**(1/11));
  }
  for(let i=0;i<rows;++i)x[i]=y[i]/norm;
}
const X=Array.from(x,t=>BigInt(Math.round(t*1e11)));
const w=[500n**2n,500n*839n,839n**2n];
for (let i=0;i<rows;++i) {
  assert(X[i]>0n,"positive");
  let lhs=0n;
  for (let l=0;l<=1;++l) {
    const u=w[i%2]*X[child(i,l,0)]+w[2-i%2]*X[child(i,l,1)];
    lhs+=(10000n*u)**11n;
  }
  const rhs=(38207n*500n**2n*X[i])**11n;
  assert(lhs<rhs,"local norm at "+i);
}
console.log("verified integer rows",rows);

// Compare the branch formula to plain parity counts at small depths.
function odds(n,x) {
  let j=0;
  for(let i=0;i<n;++i) {
    j+=x%2;
    x=x%2?(3*x+1)/2:x/2;
  }
  return j;
}
function reducedPower(h,n){
  let a=1,m=2**n;
  const f=h>=0?3:(1+(m%3===2?1:2)*m)/3;
  for(let t=0;t<Math.abs(h);++t) a=(a*f)%m;
  return a;
}
function direct(n,h,w) {
  const m=2**n,p=reducedPower(h,n);
  let s=0n;
  for(let x=0;x<m;++x) {
    const j=odds(n,x)+odds(n,(p*x+w)%m);
    s+=839n**BigInt(j)*500n**BigInt(2*n-j);
  }
  return s;
}
let tests=0;
for(let n=1;n<=7;++n)for(let h=-2;h<=2;++h)for(let w0=0;w0<2**n;++w0){
  let total=0n;
  for(let e=0;e<=1;++e){
    const f=(w0+e)%2,g=h+f-e;
    const v=((3**f*w0+f-reducedPower(g,n)*e)/2+2**n)%(2**(n-1));
    total+=w[e+f]*direct(n-1,g,v);
  }
  assert(total===direct(n,h,w0),"branch formula");
  ++tests;
}
console.log("direct branch comparisons",tests);
