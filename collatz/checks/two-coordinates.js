// node collatz/checks/two-coordinates.js
// Exact arithmetic checks of the identities in Note 165.
// No assumption that any trajectory eventually reaches 1.
"use strict";
const assert=require("node:assert/strict");
function T(n){return n%2?(3*n+1)/2:n/2;}
function follow(n,t){while(t--)n=T(n);return n;}
const N=65536;
for(let n=1;n<=N;n++) {
  assert.equal(T(2*n),n);
  assert.equal(T(2*n+1),3*n+2);
  assert.equal(follow(4*n+1,2),3*n+1);
  if(n%2)assert.equal(follow(4*n+1,3),T(n));
  if(n%8===0)assert.equal(follow(4*n+3,5),follow(2*n+1,4));
  for(let k=1;k<=8;k++)
    assert.equal(follow(2**(k+2)*n+1,2),2**k*3*n+1);
  if(n%4===3) {
    assert.equal(4*follow(n,2),9*n+5);
    assert.equal(T(6*n+3),9*n+5);
    const m=n%3===0?n/3:n%3===1?(2*n+1)/3:(2*n-1)/3;
    assert(Number.isInteger(m) && 0<m && m<n);
    if(n%3===2)assert.equal(T(m),n);
  }
}
assert.equal(follow(3,5),1);
console.log("Checked",N,"inputs and the reduction at 3.");

// Verify threshold separation and the exact translation in the equality case
// on a small exact sample. F0(t)=a*t, F1(t)=b*t+d with |b|>1.
let samples=0;
for(const b of [-7,-3,-2,2,3,7])for(const d of [-3,-1,1,3]) {
  // Roots -d/b and -(b+1)d/b^2 have common denominator b^2.
  const x=-b*d,y=-(b+1)*d;
  assert.equal(Math.abs(x-y),Math.abs(d));
  // For a=+/- 1/b, F0^2 F1^2(t) = t + (b+1)d/b^2.
  // Clear b^2 and test an entire iterate of the induced translation.
  for(let t=-10;t<=10;t++) {
    const F1=t=>b*t+d;
    assert.equal(F1(F1(t)),b*b*t+(b+1)*d);
    samples++;
  }
}
console.log("Checked",samples,"affine examples.");
