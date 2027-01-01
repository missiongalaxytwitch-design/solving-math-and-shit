"use strict";
// node collatz/checks/two-observations.js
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
const [p]=prob(0n,1n);
const lam=p*ln(p,Q-p)[0]/h2;
assert(20n*k0>Q && 8n*k1<lam,"first unit and 0.05");
assert(21n*lam>4n*Q+24n*k1,"last group");
assert(5n*k1*1000n<4n*91n*Q,"pair estimate");
console.log("lambda lower in 1e-20 units",String(lam));

// Test the two observations on actual late exits. Use d=1/64 as a
// finite illustration and one extra bit, not asymptotic constants.
// Count collisions rather than assuming the theorem is effective here.
const next=x=>x%2 ? (3*x+1)/2 : x/2;
function trial(m) {
  const X=2**m;
  let late=0, used=0, skipped=0, collisions=0, longest=0;
  const groups=new Set();
  for(let x=X/2+1;x<=X;x++) {
    const path=[x], J=[0], seen=new Set();
    let v=x,t=0;
    while(v!==1 && v<=X && !seen.has(v)) {
      seen.add(v);
      J.push(J[t]+(v%2));
      path.push(v=next(v)); t++;
    }
    if(t<=m || v<=X) continue;
    late++;
    let min=BigInt(x)**64n,i=0;
    for(let j=1;j<t;j++) {
      const value=(BigInt(path[j])**64n)<<BigInt(j);
      if(value<min) { min=value; i=j; }
    }
    const z=path[i], k=Math.floor(Math.log2(z)), h=t-i;
    if(h>=k || BigInt(z)**5n<=BigInt(X)**4n) continue;
    const u=m+1-h;
    assert(u>0 && u<=i && h>=1,"dates");
    assert(path[u]>=z,"strict prefix");
    const ones=J[u]+J[t]-J[i];
    assert(2n*3n**BigInt(ones)>2n**BigInt(u+h),"combined growth");
    used++;
    if(i>u) skipped++;
    longest=Math.max(longest,i-u);
    const key=[i,h,k,J[i],J[u],J[t]-J[i],x%2**u,z%2**h].join(",");
    if(groups.has(key)) collisions++;
    groups.add(key);
  }
  console.log(m,late,used,skipped,longest,collisions);
}
console.log("m late shortSample withGap maxGap repeatedKey");
for(let m=10;m<=19;m++) trial(m);
