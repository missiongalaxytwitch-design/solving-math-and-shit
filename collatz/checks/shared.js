"use strict";
// node collatz/checks/shared.js
function check(v,s) { if(!v) throw Error(s); }
const T=x=>x%2?(3*x+1)/2:x/2;
// t steps, q odds, T^t(x)=(3^q*x+c)/2^t.
// Check nonnegative log slopes and normalized intercept <=64 at every step.
function early(x,H,n) {
  let y=x, pow=1, den=1, c=0, q=0;
  for(let t=1;t<=n;t++) {
    if(y%2) { c=3*c+den; pow*=3; ++q; }
    y=T(y); den*=2;
    if(pow<den || c>64*pow) return null;
    if(y>H) {
      check(Number.isSafeInteger(den*y) && den*y===pow*x+c,"formula");
      return {x,t,q,e:y};
    }
  }
  return null;
}
function run(m,mod) {
  const X=2**m, H=16*X, n=m-8, seen=new Map();
  let selected=0, pairs=0, largest=0, maxGap=0;
  for(let x=X+(20-X%mod+mod)%mod;x<2*X;x+=mod) {
    const a=early(x,H,n);
    if(!a) continue;
    ++selected;
    if(mod===81) {
      const v=(32*x-19)/27;
      check(v>X && v<3*X && v%6===5,"test");
      for(let y of [v,3*v]) {
        for(let i=0;i<5;i++) { check(y<=H,"initial height"); y=T(y); }
        check(y===x,"merger");
        for(let i=0;i<a.t;i++) { check(y<=H,"early"); y=T(y); }
        check(y===a.e && y>H,"exit");
      }
    }
    if(!seen.has(a.e)) seen.set(a.e,[]);
    const row=seen.get(a.e);
    for(const b of row) {
      const [l,r]=a.q<=b.q?[a,b]:[b,a];
      const gap=r.q-l.q;
      let z=r.x,w=0;
      for(let count=0;count<gap;) {
        count+=z%2; z=T(z); ++w;
      }
      const d=r.t-l.t-w, h=8*z-2**(d+3)*l.x;
      check(2**w<=3**gap && d>=-3 && Number.isSafeInteger(h),"prefix");
      check(Math.abs(h)<=8*64*7*2**d,"offset");
      check(2**l.t*3**gap<=6*X,"period");
      maxGap=Math.max(maxGap,gap);
    }
    pairs+=2*row.length+1;
    row.push(a); largest=Math.max(largest,row.length);
  }
  let recount=0;
  for(const row of seen.values()) recount+=row.length**2;
  check(recount===pairs && selected**2<=pairs*seen.size,"moment");
  console.log(m,mod,selected,seen.size,pairs,largest,maxGap);
}
console.log("m modulus selected exits squareSum maxClass maxOddGap");
for(const m of [22,24,26]) run(m,81);
for(const m of [16,18,20]) run(m,1);
