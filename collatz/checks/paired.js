"use strict";
// node collatz/checks/paired.js
// Signed T_+. Running at -x records the parity of T_- at x.
function check(c,s) {if(!c) throw Error(s);}
const T=x=>(x&1)?(3*x+1)/2:x/2;
function word(z,n) {
  let q=0,C=0,bits=0;
  for(let j=0;j<n;j++) {
    if(z&1) {q++;C=3*C+2**j;bits+=2**j;}
    z=T(z);
  }
  return {q,C,bits,z};
}
function algebra(A,a,B,b) {
  let tested=0;
  for(let j=1;j<=13;j++) {
    const table=new Map(), N=2**j;
    for(let x=0;x<N;x++) {
      const U=word(A*x+a,j), V=word(B*x+b,j);
      for(const w of [U,V]) {
        const key=w.q+" "+w.C;
        if(table.has(key))check(table.get(key)===w.bits,"numerator collision");
        table.set(key,w.bits);
      }
      const rev=U.q<V.q,[u,v]=rev?[V,U]:[U,V];
      const [P,m,Q,l]=rev?[B,b,A,a]:[A,a,B,b];
      const h=u.q-v.q, r=3**h, d=Q*u.z-P*r*v.z;
      const lhs=N*d, rhs=3**u.q*(Q*m-P*l)+Q*u.C-P*r*v.C;
      check(Number.isSafeInteger(lhs)&&Number.isSafeInteger(rhs),"overflow");
      check(lhs===rhs&&(lhs-Q*u.C)%r===0,"congruence");
      const diff=Q-P*r;
      check(diff!==0,"resonant pair");
      let s=0;
      for(let D=diff;D%2===0;D/=2) s++;
      check(s<30,"valuation");
      const mod=2**(s+1);
      // Lifting the *input* by 2^j raises u.z,v.z by odd slopes.
      // The difference divided by 2^s changes parity when integral.
      const shift=3**v.q*(P*r-Q);
      check(shift%mod!==0&&shift%(mod/2)===0,"shift");
      tested++;
    }
    check(table.size===N,"word coverage");
  }
  console.log(A,a,B,b,tested);
}
console.log("A a B b checkedPrefixes");
for(const P of [[1,0,-1,0],[1,0,5,0],[3,2,7,-4],[9,-8,-3,5]]) algebra(...P);

// Total variation of empirical paired patterns of length r.
// Each row averages over ALL N-bit starts with no simulation.
function sample(B,N,r) {
  const M=2**N, K=4**r, counts=new Int32Array(K);
  let cov=0, signed=0, ab=0, peak=0, tv=0, equal=0;
  for(let x=0;x<M;x++) {
    let u=x,v=B*x,z=0,p=0,q=0,s=0,top=0;
    counts.fill(0);
    for(let j=0;j<N;j++) {
      const i=u&1,k=v&1;
      p+=2*i-1; q+=2*k-1; s+=i===k?1:-1;
      top=Math.max(top,Math.abs(s));
      z=(4*z+2*i+k)%K;
      if(j>=r-1) counts[z]++;
      u=T(u);v=T(v);
    }
    cov+=p*q; signed+=s; ab+=Math.abs(s); peak+=top;
    if(p===q)equal++;
    for(const f of counts) tv+=Math.abs(K*f-(N-r+1));
  }
  check(cov===signed,"bracket identity");
  const dec=z=>z.toFixed(6);
  console.log(B,N,dec(ab/(M*N)),dec(peak/(M*N)),dec(tv/(2*M*K*(N-r+1))),equal);
}
console.log("B N meanAbsOverN meanMaxOverN meanTV2 equalCounts");
for(const N of [8,12,16,18])for(const B of [-1,5,3])sample(B,N,2);
