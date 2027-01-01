// node collatz/checks/scale-ladder.js
// Finite controls for Note 167. No precision claims about the asymptotic rate.
"use strict";
const assert=require("node:assert/strict");
const step=x=>x%2?(3*x+1)/2:x/2;
function path(x,t) {
  let j=0,w=0;
  for(let i=0;i<t;i++){
    w+=(x%2)*2**i;
    j+=x%2; x=step(x);
  }
  return {x,j,w};
}
// Use distinct unused signs for the moving count difference and centered sum.
// Accumulate the probability of each pair of counts by branching over two
// independent full sign words, including unused signs at their ends.
function stacks(t,I){
  const N=2**t,hist=Array((t+1)**2).fill(0),byResidue=hist.slice();
  const lifts=Array.from({length:t},(_,i)=>
    Array.from({length:2**i},(_,r)=>{
      const x=path(r,i).x,y=path(r+I,i).x;
      return [x%2,(y-x)%2!==0];
    }));
  for(let r=0;r<N;r++)byResidue[(t+1)*path(r,t).j+path(r+I,t).j]++;
  for(let a=0;a<N;a++)for(let b=0;b<N;b++) {
    let r=0,D=0,C=0,i1=0,i2=0;
    for(let i=0;i<t;i++){
      const [p,move]=lifts[i][r];
      let first;
      if(move){
        const bit=(a>>i1++)&1;
        D+=2*bit-1; first=1-bit;
      }else{
        first=(b>>i2++)&1; C+=2*first-1;
      }
      r+=(first^p)*2**i;
    }
    const j=(t+C-D)/2,k=(t+C+D)/2;
    assert.equal(j,path(r,t).j);assert.equal(k,path(r+I,t).j);
    hist[(t+1)*j+k]++;
  }
  assert.deepEqual(hist,byResidue.map(x=>x*N));
}
let pairs=0;
for(const t of [6,8,9])for(const I of [1,2,5,19]){
  stacks(t,I);pairs+=4**t;
}
console.log({pairs});
// Check the affine change of scale with rational fractional parts s/8.
// All divisions here are by powers of two.
let samples=0;
for(const n of [4,8,12]){
  const M=2**n;
  let total=0;
  for(let e=0;e<M;e++){
    const z=path(e,n);
    total+=M*z.x-3**z.j*e;
    for(const s of [0,1,3,7])for(const u of [1,17,29]){
      const x=M*u+e;
      const y=j=>Math.floor(3**j*(8*x+s)/(8*M));
      const r=Math.max(0,z.j-2);
      const g=z.j-r;
      const rem=y(z.j)-3**g*y(r);
      assert(0<=rem && rem<3**g);
      assert.equal(path(x,n).x,3**z.j*u+z.x);
      assert.equal(y(z.j)-path(x,n).x,
        Math.floor(3**z.j*(8*e+s)/(8*M))-z.x);
      samples++;
    }
  }
  assert.equal(4*total,n*M*M);
}
console.log({samples});
// Check the last rotation identity without evaluating logarithms.
let maxLoss=0;
for(let s=0;s<8*65536;s++){
  const v=8*65536+s;
  const j=3*v<4*8*65536?1:2;
  const loss=Math.floor(3*v/8)-2**j*Math.floor(3*v/(8*2**j));
  assert(loss>=0 && loss<=3);maxLoss=Math.max(maxLoss,loss);
}
console.log({maxLoss});
