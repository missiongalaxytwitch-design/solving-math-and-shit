"use strict";
// node collatz/checks/first-drop.js
// Odd-to-odd dynamics. All trajectory inequalities are integer tests.
const ok=(v,label)=>{if(!v) throw Error(label);};
const two=n=>1n<<BigInt(n), three=n=>3n**BigInt(n);
let trials=0,hits=0,strict=0,backward=0,firstAtOne=0;
for(let x=1n;x<=40001n;x+=2n){
  const a=[x], t=[0], powers=[x**5n];
  for(let n=0;a[n]!==1n;n++){
    ok(n<2000,"trajectory budget");
    let y=3n*a[n]+1n,e=0;
    while(y%2n===0n){y/=2n;e++;}
    a.push(y);t.push(t[n]+e);powers.push(y**5n);
  }
  // H=h/5 and d=1/5. Vary the threshold on each path.
  for(const h of [1,5,10,20,35,50,65]){
    ++trials;
    let k=1;
    while(k<a.length && powers[0]<two(h+k)*powers[k])k++;
    if(k===a.length)continue;
    hits++;if(a[k]===1n)firstAtOne++;
    const u=a[k];
    let z=u;
    for(let j=k-1;j>=0;j--){
      const m=k-j,n=t[k]-t[j];
      ok(powers[j]>two(m)*powers[k],"first-crossing suffix");
      ok(three(5*m)*two(m)<two(5*n),"strict inverse");
      ok(three(m)*a[j]<two(n)*u,"correction direction");
      const prev=two(t[j+1]-t[j])*z-1n;
      ok(prev%3n===0n && prev/3n===a[j],"inverse recovery");
      z=prev/3n;strict++;
    }
    ok(three(5*k)*two(h+k)<two(5*t[k]),"threshold on gain");
    // For d=1/5, exp(1/(3*(2^d-1))) < 10.
    ok(two(t[k])*u<10n*three(k)*x,"uniform correction");
  }
}
console.log({trials,hits,strict,firstAtOne});

// Disjoint inverse families at length 4, including roots with intersecting paths.
const seen=new Set();
for(let u=1n;u<500n;u+=2n)if(u%3n){
  function grow(y,k,t){
    if(!k){
      ok(!seen.has(y),"two k-step parents");seen.add(y);backward++;
      ok(three(4)*y<two(t)*u,"inverse multiplier");return;
    }
    for(let e=1;e<=12;e++){
      const a=two(e)*y-1n;
      if(a%3n===0n && a%9n!==0n)grow(a/3n,k-1,t+e);
    }
  }
  grow(u,4,0);
}
console.log({backward});

// Numerical tests of pressure and entropy, independent of the integer tests.
const log=Math.log2,th=log(3);
const P=s=>th*(s-1)-log(Math.expm1(s*Math.LN2));
const entropy=q=>log(q)+(q-1)*log(1+1/(q-1));
function value(p,d,chi=0){
  const f=s=>P(s)+chi-(p-s)*d;
  ok(f(1)<0,"admissible");
  let a=0,b=1;
  for(let t=0;t<70;t++){
    const s=(a+b)/2;
    if(f(s)>0)a=s;else b=s;
  }
  const s=(a+b)/2,q=1/(-Math.expm1(-s*Math.LN2)),D=q-th-d;
  ok(D>0 && q>=2-1e-11 && Math.abs(f(s))<1e-10,"root");
  ok(Math.abs((entropy(q)-th-p*(q-th)+chi)/D+p-s)<1e-9,"matching exponents");
  const step=Math.min(1-s,s)/10000;
  for(const r of [0.5,0.95,1.05,2]){
    const v=s+(r<1?-step:step);
    ok(v-p+r*f(v)/D<s-p,"slope gap");
  }
  return {rate:p-s,depth:1/D,mean:q};
}
let lo=1,hi=2;
for(let j=0;j<60;j++){
  const m=(lo+hi)/2;
  if(entropy(m)<th)lo=m;else hi=m;
}
const chi=2*(hi-th);
console.log({maxChi:chi,global:value(2,.2),upperChi:value(2,.2,chi)});
let cases=0;
for(const p of [1.1,1.5,2,3,4])
  for(const d of [.01,.05,.125,.2,.4,.7,1,2,3])
    for(const r of [0,.1,.5,.9]){value(p,d,(p-1)*d*r);cases++;}
console.log({cases});
