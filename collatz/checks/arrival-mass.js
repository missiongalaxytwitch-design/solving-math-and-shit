"use strict";
// node collatz/checks/arrival-mass.js
const assert=(ok,m)=>{if(!ok)throw Error(m);};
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
// List late crossings through length L as ternary congruences.
function crossings(b,t,R,L) {
  const {y,J}=follow(b,t),P=J+R, list=[];
  assert(!early(b,t,R),"early visitor");
  // Site w+Q*k on the progression n=b+2^t 3^R*(a+3^s k).
  // Here Q is 2^l 3^max(P-p,0) and s=max(p-P,0).
  function visit(w,l,p,a,s) {
    assert(Number.isSafeInteger(w),"range");
    if(p>P && 2**l<2**t*3**(p-J)) {
      list.push([a,s]); return;
    }
    if(l>=L) return;
    visit(2*w,l+1,p,a,s);
    if(p<P) {
      if(w%3===2) visit((2*w-1)/3,l+1,p+1,a,s);
    } else {
      let r=0;
      while((w+2**l*r)%3!==2) r++;
      visit((2*(w+2**l*r)-1)/3,l+1,p+1,a+r*3**s,s+1);
    }
  }
  visit(y,0,0,0,0);
  const depth=list.reduce((m,x)=>Math.max(m,x[1]),0);
  const span=3**depth;
  const intervals=list.map(([a,s])=>{
    let start=0;
    for(let j=0;j<s;j++){start=3*start+a%3; a=Math.floor(a/3);}
    const size=3**(depth-s); return [start*size,(start+1)*size];
  }).sort((x,y)=>x[0]-y[0]);
  let total=0,end=0,weight=0;
  for(const [x,y] of intervals) {
    total+=Math.max(0,y-Math.max(end,x)); end=Math.max(end,y); weight+=y-x;
  }
  return {count:list.length,total,weight,span};
}
// Direct inverse search, one large representative of every cut class.
function explicit(b,t,R,L,span) {
  let hits=0;
  for(let k=0;k<span;k++) {
    const x=BigInt(b)+(2n**BigInt(t))*(3n**BigInt(R))*(BigInt(k)+(BigInt(span)<<64n));
    let y=x;
    for(let j=0;j<t;j++) y=y%2n ? (3n*y+1n)/2n : y/2n;
    function test(z,left) {
      if(z<x) return true;
      if(left===0) return false;
      return test(z*2n,left-1) || (z%3n===2n && test((2n*z-1n)/3n,left-1));
    }
    if(test(y,L)) hits++;
  }
  return hits;
}

// Compute F_p exactly with one shared denominator for each p.
// Fold the gaps using 2^(2*3^(p-1)) = 1 mod 3^p.
const levels=[{den:1n,nums:[1n]}];
for(let p=1;p<=6;p++) {
  const M=3**p,K=2*M/3,prev=levels[p-1],factor=4n**BigInt(K)-1n;
  const nums=[];
  for(let a=0;a<M;a++) {
    let z=a,n=0n;
    for(let i=1;i<=K;i++) {
      z=2*z%M; n*=4n;
      if(z%3===1) n+=9n*prev.nums[(z-1)/3];
    }
    assert(z===a,"period"); nums.push(n);
  }
  for(let a=0;a<M;a++) {
    const extra=a%3===2 ? 9n*factor*prev.nums[((2*a-1)/3)%(M/3)] : 0n;
    assert(4n*nums[a]===nums[(2*a)%M]+extra,"first inverse step");
  }
  levels.push({nums,den:prev.den*factor});
}
function mass(b,t,R) {
  const {y,J}=follow(b,t),P=J+R;
  const {nums,den}=levels[P];
  return [nums[y%nums.length]*4n**BigInt(t),den*9n**BigInt(J)];
}
function floor6(a,b) {return String(1000000n*a/b);}
console.log("b t R, floor(million*S), floor(million*lower), exact finite union, before merging");
for(const [b,t,R] of [[1,0,1],[3,1,1],[7,0,2],[7,1,2],[7,2,2],[7,3,2],[7,4,2],[27,4,1]]) {
  const {y,J}=follow(b,t),[a,d]=mass(b,t,R);
  const {total,weight,span}=crossings(b,t,R,t+16);
  assert(Number.isSafeInteger(weight) && BigInt(weight)*d<=BigInt(span)*a,"first crossing upper bound");
  assert(explicit(b,t,R,t+16,span)===total,"direct visitor count");
  const denB=3n**BigInt(J),numB=BigInt(y)*2n**BigInt(t);
  console.log(b,t,R,floor6(a,d),floor6(2n*denB*a,33n*(numB+7n*denB)*d),total+"/"+span,weight+"/"+span);
}
assert(early(1,2,1) && early(7,7,1),"cycle or direct drop");
