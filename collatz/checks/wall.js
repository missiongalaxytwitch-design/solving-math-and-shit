"use strict";
// node collatz/checks/wall.js
// Exact b = 1/9. Only the final display uses floating point.
const caps = [4096, 8192, 16384, 32768, 65536, 100000, 131072, 262144];
const top = Math.max(...caps);
const T = x => x % 2 ? (3 * x + 1) / 2 : x / 2;
const S = 10n ** 24n;
const frac = (n, d) => S * BigInt(n) / BigInt(d);
const assert = (ok, where) => { if (!ok) throw Error(String(where)); };

// The samples terminate. Fail explicitly on an unfinished orbit.
// Store the earliest minimizer of 2^i (T^i x)^9 and both peaks.
const paths = new Map([[1,{date:0,min:1n, head:1, prefix:1, peak:1}]]);
function path(x) {
  const stack = [];
  while (!paths.has(x)) {
    assert(stack.length < 5000 && Number.isSafeInteger(3*x+1), x);
    stack.push(x);
    x = T(x);
  }
  let p = paths.get(x);
  while (stack.length) {
    x = stack.pop();
    const here = BigInt(x) ** 9n;
    const later = p.min * 2n;
    const peak = Math.max(x,p.peak);
    p = here <= later ? {date:0,min:here,head:x,prefix:x,peak}
        : {date:p.date+1,min:later,head:p.head,prefix:Math.max(x,p.prefix),peak};
    paths.set(x,p);
  }
  return p;
}
for (let x=1; x<=top; ++x) path(x);

// Rational comparisons for log bounds and exponents.
assert(3n**200n < 2n**317n && 3n**50n > 2n**79n, "theta");
let log=0n;
for (let i=1n; i<25n; i+=2n) log+=frac(2n,i*3n**i);
assert(log+12n+frac(9n,100n*3n**25n)+1n<frac(69315,100000),"ln 2");
function exponent(den,num,w,v) {
  // 2[((1-num/den)/1.585)-1/2]^2 / 0.69315 times w/v > 1/128.
  const c=400n*(den-num)-317n*den;
  assert(c>0n && 128n*w*2n*c*c*100000n > v*69315n*(634n*den)**2n, den);
}
exponent(1n,0n,1n,4n);
exponent(9n,1n,3n,4n);
exponent(2048n,1n,200n,1253n);

// Count both log coefficients of the random walk maximum exactly.
let prev2=0,prev3=0,wall2=1,wall3=0;
for (let n=1;n<=16;++n) {
  let sum2=0,sum3=0,s2=0,s3=0;
  for (let word=0;word<(1<<n);++word) {
    let k=0, iBest=0,kBest=0;
    for (let i=1;i<=n;++i) {
      k+=(word>>(i-1))&1;
      if (3**k * 2**iBest > 3**kBest * 2**i) { iBest=i; kBest=k; }
    }
    sum2-=iBest;
    sum3+=kBest;
    if (3**kBest<2**(iBest+1)) {s2+=1+iBest; s3-=kBest;}
  }
  assert(wall2===(1<<n)+sum2-2*prev2 && wall3===-(1<<(n-1))+sum3-2*prev3,n);
  prev2=sum2; prev3=sum3; wall2=s2; wall3=s3;
}

const bigpow = new Map();
function power(x) {
  if (!bigpow.has(x)) bigpow.set(x,BigInt(x)**2048n);
  return bigpow.get(x);
}
function oddCount(z,d) {
  let count=0;
  for (let j=0;j<d;++j) {count+=z%2; z=T(z);}
  return count;
}
const pow2=n=>2n**BigInt(n), pow3=n=>3n**BigInt(n);
function split(x,t,m,X) {
  let z=x,i=0;
  for (let j=1,v=T(x);j<=t;++j,v=T(v)) {
    if (v<z && power(v)*pow2(j-i)<power(z)) {z=v; i=j;}
  }
  const h=t-i,k=31-Math.clz32(z);
  assert(z<=X && BigInt(z)**9n>pow2(h) && BigInt(z+1)*pow3(h)>BigInt(X)*pow2(h),x);
  if (pow3(9*h)>=pow2(m+8*h)) {
    const l=Math.min(k,h),j=oddCount(z,l);
    assert((pow3(j)*2n)**2048n>=pow2(2047*l), "z bits");
    return 1;
  }
  let c=0;
  while (pow3(9*c)<pow2(m+8*c)) ++c;
  const d=m-c;
  assert(i>d && pow3(oddCount(x,d))*pow2(h+2)>=pow2(d)*pow3(h),"x bits");
  return 0;
}

console.log("X short prefix B gap_count middle late_long late_short");
for (const X of caps) {
  const m=31-Math.clz32(X), J=Math.floor(m/4);
  let short=0n,prefix=0n,B=0n,gap=0n,count=0,mid=0,long=0,small=0;
  for (let x=Math.floor(X/2)+1;x<=X;++x) {
    const p=paths.get(x),q=frac(1,2*x);
    let t=0,z=x;
    while (t<Math.max(J,p.date) && z<=X) { z=T(z); ++t; }
    if (z<=X || t>J) short+=q;
    assert((p.prefix<=X)===(z<=X || t>p.date),"prefix");
    if (p.prefix<=X) {
      prefix+=q;
      if (paths.get(p.head).peak>X) {gap+=q; ++count;}
    } else if (t>J) {
      if (t<=m) ++mid;
      else if (split(x,t,m,X)) ++long;
      else ++small;
    }
    if (p.peak<=X) B+=q;
  }
  assert(B+gap===prefix,X);
  const show=v=>(Number(v)/Number(S)/(Math.log(4/3)/2)).toFixed(6);
  console.log(X,show(short),show(prefix),show(B),count,mid,long,small);
}
