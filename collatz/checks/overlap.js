"use strict";
// node collatz/checks/overlap.js
// Phase 1. Compute the maximum affine correction on every cut
// through six odd steps and verify the independent one-step identities.
const assert=(ok,msg)=>{ if(!ok) throw Error(msg); };
const Q=1n << 728n; // sum of the first six doubling periods is 728
const M=[[0n]];
let states=0;
for(let p=1;p<=6;p++) {
  const m=3**p, K=2*m/3, prev=M[p-1], row=Array(m).fill(null);
  for(let s=0;s<m;s++) {
    let a=s;
    for(let l=1;l<=K;l++) {
      a=2*a%m;
      if(a%3!==1) continue;
      const sub=prev[(a-1)/3];
      if(sub===null) continue;
      const num=Q+3n*sub, den=1n<<BigInt(l);
      assert(num%den===0n,"dyadic precision");
      if(row[s]===null || num/den>row[s]) row[s]=num/den;
    }
    assert(a===s,"period");
  }
  for(let a=0;a<m;a++) {
    const even=row[2*a%m];
    const odd=a%3===2?prev[((2*a-1)/3)%prev.length]:null;
    const e=even===null?-1n:even, o=odd===null?-1n:Q+3n*odd;
    const mx=e>o?e:o;
    assert(row[a]===null ? mx<0n : 2n*row[a]===mx, "first step");
    states++;
  }
  M.push(row);
}
console.log("Checked states",states);
// Phase 2. Initial test from arrival-mass.js.
function follow(b,t) {
  let y=b,J=0;
  for(let i=0;i<t;i++){ J+=y%2; y=y%2 ? (3*y+1)/2 : y/2; }
  return {y,J};
}
function early(b,t,R) {
  const {y,J}=follow(b,t),P=J+R;
  function walk(w,l,p) {
    if(2**l*3**J<=2**t*3**p &&
       (2**l*3**J<2**t*3**p || w<b)) return true;
    if(2**(l+1)>2**t*3**R) return false;
    if(walk(2*w,l+1,p)) return true;
    return p<P && w%3===2 && walk((2*w-1)/3,l+1,p+1);
  }
  return walk(y,0,0);
}

// Group odd-ending prefixes by date and initial ternary digits.
// Pick representatives with 24 odd steps after the common target.
const step=x=>x%2n===0n?x/2n:(3n*x+1n)/2n;
const pow2=i=>1n<<BigInt(i), pow3=i=>3n**BigInt(i);
function test(b,t,R) {
  const {y,J}=follow(b,t), P=J+R, cap=t+14;
  assert(P<=6 && !early(b,t,R),"setup");
  const corr=M[P][y%3**P];
  assert(corr!==null,"cut");
  const common=Q*pow3(J), width=corr*pow2(t);
  assert(3n*width<=BigInt(P)*common,"width bound");
  const groups=new Map(), reps=new Map();
  let paths=0, terminals=0, peak=0;
  function check(w,l,j,a) {
    const key=j+"/"+a;
    if(!reps.has(key)) {
      let k=BigInt(a);
      for(let i=1;i<=24;i++)
        if((BigInt(y)+pow3(P)*k+1n)%pow2(i)) k+=pow3(j)*pow2(i-1);
      k+=pow3(j)*pow2(72);
      reps.set(key,k);
    }
    const k=reps.get(key), n=BigInt(b)+pow2(t)*pow3(R)*k;
    const end=BigInt(y)+pow3(P)*k;
    assert((end+1n)%pow2(24)===0n,"odd tail");
    const x=BigInt(w)+pow2(l)*((k-BigInt(a))/pow3(j));
    const ln=pow2(l), ld=pow2(t)*pow3(R+j);
    const center=(n-BigInt(b))*common+BigInt(y)*Q*pow2(t);
    const gap=ln*center-ld*x*common;
    assert(gap>=0n && gap<=ln*(width+5n*common),"interval");
    let v=x;
    for(let s=0;s<=l+24;s++) {
      assert(3n*v>=n,"height");
      if(s===l) assert(v===end,"meeting");
      v=step(v);
    }
    const id=key+"/"+l;
    if(!groups.has(id)) groups.set(id,new Set());
    const seen=groups.get(id);
    assert(!seen.has(x),"duplicate prefix");
    seen.add(x); peak=Math.max(peak,seen.size);
    paths++;
    if(ln<ld) terminals++;
  }
  // charge/2^l sums the gains since the cut, divided by D.
  function visit(w,l,p,a,charge,lastOdd) {
    assert(Number.isSafeInteger(w) && Number.isSafeInteger(charge),"range");
    const j=p-P;
    if (j>=0 && charge>15*2**l) return;
    if (j>0 && lastOdd) {
      check(w,l,j,a);
      if (2**l<2**t*3**(R+j)) return;
    }
    if(l===cap || j===6) return;
    // Stop when even an all-odd continuation could not cross by cap.
    if(2**cap >= 2**t*3**(p+cap-l-J)) return;
    visit(2*w,l+1,p,a,j>=0?2*charge+2**t*3**(R+j):0,false);
    if (j<0) {
      if (w%3===2) visit((2*w-1)/3,l+1,p+1,a,0,true);
    } else {
      let r=0;
      while((w+2**l*r)%3!==2) ++r;
      visit((2*(w+2**l*r)-1)/3,l+1,p+1,a+r*3**j,
            2*charge+2**t*3**(R+j+1),true);
    }
  }
  visit(y,0,0,0,0,false);
  console.log(b,t,R, String(1000000n*width/common),paths,terminals,groups.size,peak);
}
console.log("b t R floor(1e6*maxLoss) prefixes terminals groups largest");
for(const args of [[1,0,1],[3,1,1],[7,0,2],[7,1,2],[7,2,2],[7,3,2],
                   [7,4,2],[27,4,1],[199,7,1],[379,7,1]]) test(...args);
