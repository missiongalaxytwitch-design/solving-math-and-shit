"use strict";
// node collatz/checks/first-wall.js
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
function prob(num,den) {
  return [Q*(den-num)*l2/(den*h3),ceilDiv(Q*(den-num)*h2,den*l3)];
}
function deficit(p0,p1) {
  assert(Q/2n<p0 && p0<=p1 && 4n*p1<=3n*Q,"binomial range");
  const H=(p,i)=>p*ln(Q,p)[i]+(Q-p)*ln(Q,Q-p)[i];
  return [Q-ceilDiv(H(p0,1),l2),Q-H(p1,0)/h2];
}
function delta(num,den) {
  const [lo,hi]=deficit(...prob(num,den));
  console.log("delta("+num+"/"+den+") in 1e-20 units",String(lo),String(hi));
  return [lo,hi];
}
const [k0,k1]=delta(0n,1n);
const [d0]=delta(1n,100000n),[d1]=delta(3461n,100000n);
const [b0,b1]=delta(1n,9n);
assert(12n*k1<Q && k0>Q*173n/5000n,"small-start exponent");
assert(4n*d0*5000n>5n*173n*Q && 5000n*d1>173n*Q,"upper exponents");
assert(4827n*d1>5000n*b1 && 2n*b1<Q,"head exponents");
const [,pb]=prob(1n,9n);
assert(100000n*Q+pb*73206n<141421n*Q,"half moment");
assert(173206n**2n>3n*10n**10n && 141421n**2n<2n*10n**10n,"roots");

// Prefix tree. A node represents all x = r (mod step).
// Its current iterate is (A*x+P)/step. U and V are the surviving
// upper endpoints in the integer and homogeneous models respectively.
function byWords(X,m) {
  const counts=Array(m+1).fill(0), eligible=counts.slice();
  let continuous=0;
  function branch(i,r,step,A,P,U,V) {
    if(i===m) return;
    const s=2*step;
    for(const t of [r,r+step]) {
      const val=(A*t+P)/step;
      assert(Number.isSafeInteger(val),"word representative");
      const a=val%2 ? 3*A : A, p=val%2 ? 3*P+step : P;
      assert(Number.isSafeInteger(s*X-p),"upper endpoint");
      const u=Math.floor((s*X-p)/a), v=s*X/a;
      const lo=Math.max(Math.floor(X/2),u);
      const got=U>lo ? Math.floor((U-t)/s)-Math.floor((lo-t)/s) : 0;
      counts[i+1]+=got;
      const L=Math.max(X/2,v);
      if(V>L) continuous+=Math.log(V/L)/s;
      if(got || V>L) {
        assert(s<=2*a && a<=3*s,"first-exit window");
        eligible[i+1]++;
      }
      branch(i+1,t,s,a,p,Math.min(U,u),Math.min(V,v));
    }
  }
  branch(0,0,1,1,0,X,X);
  return {counts,eligible,model:(Math.LN2-continuous)/Math.log(4/3)};
}
function check(X) {
  const m=Math.floor(Math.log2(X));
  const words=byWords(X,m), counts=Array(m+1).fill(0);
  let first=X+1, P=0, B=0, gap=0, late=0;
  for(let x=1;x<=X;x++) {
    let v=x,j=0;
    const seen=new Set();
    while(v!==1 && v<=X && !seen.has(v)) {
      seen.add(v);
      v=v%2 ? (3*v+1)/2 : v/2;
      j++;
    }
    if(v!==1) first=Math.min(first,x);
    if(2*x<=X) continue;
    if(v>X && j<=m) counts[j]++;
    else {
      P+=1/x;
      if(v===1) B+=1/x;
      else { gap+=1/x; late++; }
    }
  }
  assert(counts.every((c,i)=>c===words.counts[i]),"exit histogram");
  assert(Math.abs(P-B-gap)<1e-11,"mass identity");
  const f=u=>(u/Math.log(4/3)).toFixed(8);
  console.log(X,m,first,counts.reduce((x,y)=>x+y),late,
    words.eligible.reduce((x,y)=>x+y),f(P),words.model.toFixed(8),f(B));
}
console.log("X m n_X early late eligibleWords P_m walk B");
for(const X of [1024,4096,4615,4616,8192,16384,32768,50000,65536,131072,262144]) check(X);
