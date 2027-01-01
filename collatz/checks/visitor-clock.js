"use strict";
// node collatz/checks/visitor-clock.js
const assert=(ok,m)=>{if(!ok)throw Error(m);};
const den=100000n,r=96593n;
const gap=4n*r*r-2n*den*den;
assert(gap>0 && gap**2n>3n*den**4n,"square root");
assert(2n*r**20n<den**20n && r<32n*(den-r),"tail");
function deadline(t,R,s) {
  return 20*(t+(3n**BigInt(R)).toString(2).length+s+5);
}
// Frequencies on n=b+2^t 3^R*k. Merge in trit-reversed order.
function probability(b,t,R,L) {
  const base=BigInt(b), step=(2n**BigInt(t))*(3n**BigInt(R));
  let y=base, delta=step;
  for(let i=0;i<t;i++) {
    if(y%2n) { y=3n*y+1n; delta*=3n; }
    y/=2n; delta/=2n;
  }
  // Detect the all-class crossing before branching on trits.
  function fixed(A,C,d) {
    if(C<step || (C===step && A<base)) return true;
    if(d===0) return false;
    if(C%3n===0n && A%3n===2n && fixed((2n*A-1n)/3n,2n*C/3n,d-1)) return true;
    return fixed(2n*A,2n*C,d-1);
  }
  if(fixed(y,delta,Math.min(L,t+2*R))) return [1n,1n];
  const span=3n**BigInt(L), ranges=[];
  // Source A+C*l on k=a+u*l, reversed trits start at left.
  function walk(A,C,a,u,left,size,d) {
    if(C<step*u || (C===step*u && A<base+step*a)) {
      ranges.push([left,left+size]);return;
    }
    if(d===0 || C*(2n**BigInt(d))>step*u*(3n**BigInt(d))) return;
    walk(2n*A,2n*C,a,u,left,size,d-1);
    if(C%3n===0n) {
      if(A%3n===2n) walk((2n*A-1n)/3n,2n*C/3n,a,u,left,size,d-1);
    } else {
      let j=0n; while((A+j*C)%3n!==2n) j++;
      walk((2n*(A+j*C)-1n)/3n,2n*C,a+j*u,3n*u,left+j*(size/3n),size/3n,d-1);
    }
  }
  walk(y,delta,0n,1n,0n,span,L);
  ranges.sort(([a],[b])=>a===b ? 0 : a<b ? -1 : 1);
  let covered=0n,right=0n;
  for(const [lo,hi] of ranges) {
    if(hi>right) { covered+=hi-(right>lo?right:lo); right=hi; }
  }
  let div=span;
  while(div>1n && covered%3n===0n) { div/=3n;covered/=3n; }
  return [covered,div];
}
for(const [b,t,R,x,y] of [[1,0,1,2584,6561],[3,1,1,92,6561],[7,0,2,14,2187],
   [7,1,2,91,2187],[7,2,2,91,2187],[7,3,2,91,2187],[7,4,2,91,2187],[27,4,1,566,6561]]) {
  const [a,d]=probability(b,t,R,t+16);
  assert(a*BigInt(y)===d*BigInt(x),"agreement with Note 130");
  console.log(b,t,R,"finite check",t+16,String(a)+"/"+String(d),"deadline for 2^-8",deadline(t,R,8));
}
for(const [b,t,R,s] of [[1,2,1,8],[7,7,3,10],[27,8,3,12],[31,5,2,12],[511,9,6,14]]) {
  const L=deadline(t,R,s);
  assert(32n*3n**BigInt(R)*2n**BigInt(t+s)<=2n**BigInt(L/20),"precision");
  if(b===1 || b===7 || b===31) {
    const [a,d]=probability(b,t,R,L);
    assert(a===d,"early visitor in full deadline");
    console.log(b,t,R,"probability 1 through",L);
  }
}
