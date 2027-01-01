"use strict";
// node collatz/checks/scales.js
// Reproduce the numerical inequalities and test the local steps of Note 072.
function check(v,name) { if(!v) throw Error(name); }
check(7n**136n > 1200000000n * 6n**136n, "cover");
check(11n**7n < 2n*10n**7n, "geometric bound for runs");
check(3n**7n < 2n**6n*2n**7n, "geometric bound for drift");
check(3n**3n*3000n**4n > 2048n**3n*13n**4n, "supply");
check(749*2136===1599864 && 2+4*11===46 && 46*24===1104, "constants");
check(2*16*6+1===193 && 2*16*2===64, "endpoint comparison");
function verify(g,h,k,l,a,b) {
  // gamma=g/h, kappa=k/l. Balance at t=n/d.
  const n=6*h*l, d=n+7*g*k;
  check(7*(n*g*k+n*h*l-d*h*l)===-(d-n)*h*l,"balance");
  check(b*(7*n*g+(d-n)*h)===a*7*d*h,"exponent");
  console.log(g+"/"+h,k+"/"+l,a+"/"+b);
}
console.log("gamma kappa exponent (endpoint parameters included)");
verify(3,4,133,10,193,1011);
verify(3,4,4117,1000,10117,36819);
verify(3,4,2,1,4,11);
verify(1,1,4117,1000,10117,34819);
verify(1,1,2,1,2,5);
// The rows with gamma=1 or kappa=2 are limits only.

// Color by reaching 1 before escaping a height cap. The small model tests
// sections and doubling. It does not assume enough height for the path tables.
function color(H) {
  const label = new Int8Array(H+1).fill(-1);
  const step=x=>x%2?(3*x+1)/2:x/2;
  label[1]=1;
  for(let x=2;x<=H;x++) {
    if(label[x]>=0) continue;
    const path=[];
    let y=x;
    while(y<=H && label[y]===-1) {
      label[y]=-2; path.push(y); y=step(y);
    }
    const v=Number(y<=H && label[y]===1);
    for(const u of path) label[u]=v;
  }
  for(let x=1;x<=H;x++)
    if(step(x)<=H) check(label[x]===label[step(x)], "component color");
  return label;
}
function model(H,D,F) {
  check(18*F+2<=H && F%D===0,"height");
  const f=color(H), A=b=>f[3*b+1], C=b=>f[3*b+2], E=b=>A(b)!==C(b);
  const boundary=b=>C(b-1)!==C(b);
  const K=d=>{
    let k=0;
    for(let b=d;b<=6*d;b++) k+=Number(E(b));
    return k;
  };
  let ones=0, both=0, residual=0;
  const charged=new Map();
  for(let b=D;b<2*D;b++) {
    ones+=C(b); both+=C(b)+A(b);
    if(b===D || !boundary(b)) continue;
    let j=b;
    while(j>2) {
      const a=Math.floor(j/2), c=j%2?j:j-1;
      if(E(a)||E(c)) {
        const i=E(a)?a:c;
        check(i>0 && i<2*D,"charged range");
        charged.set(i,(charged.get(i)||0)+1);
        break;
      }
      check(j%2===0 && boundary(a),"descent");
      j=a;
    }
    if(j===2) ++residual;
  }
  check(residual<=1,"bottom boundary");
  for(const x of charged.values()) check(x<=4,"charge multiplicity");
  const M=Math.min(both,2*D-both), m=Math.min(ones,D-ones);
  check(M<=2*m+K(D),"count transfer");
  let cover=0;
  for(let d=1;d<=D;d*=2) cover+=K(d);
  check(charged.size<=cover,"dyadic cover");
  const rare=Number(ones<=D-ones);
  let runs=0;
  for(let b=D;b<2*D;b++)
    if(C(b)===rare && (b===D || boundary(b))) ++runs;
  check(runs<=2+4*cover,"runs");
  let paid=0;
  for(let d=D;d<F;d*=2) {
    check(F%(2*d)===0,"dyadic step");
    let cost=0;
    for(let b=2*d;b<4*d;b++)
      cost+=Number(C(b)!==C(Math.floor(b/2)));
    check(cost<=2*K(d),"two halves");
    paid+=cost*(F/(2*d));
  }
  let drift=0, thirds=0;
  for(let i=F;i<2*F;i++)
    drift+=Number(C(i)!==C(Math.floor(i*D/F)));
  for(let i=3*F;i<6*F;i++)
    thirds+=Number(C(Math.floor(i/3))!==C(Math.floor(i/(i<4*F?2:4))));
  check(drift<=paid && thirds<=12*K(F),"fine comparison");
  check(m>0 && drift>0,"nontrivial example");
  console.log(H,D,F,M,m,runs,drift,paid,thirds);
}
console.log("height D F M m runs drift sum_of_drifts thirds");
model(300000,513,16416);
model(1048576,1703,54496);
