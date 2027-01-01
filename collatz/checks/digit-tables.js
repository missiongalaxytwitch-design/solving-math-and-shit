// node collatz/checks/digit-tables.js
// Finite tests for Note 163. Binary table elimination over F_2.
// The test labels in the first part are synthetic.
"use strict";
const assert=require("node:assert/strict");
const bit=j=>1n<<BigInt(j);
function basis(rows) {
  const pivots=new Map(), picked=[];
  function reduce(x) {
    let code=0n;
    while(x) {
      const r=pivots.get(x&-x);
      if(!r)break;
      x^=r.x;
      code^=r.code;
    }
    return {x,code};
  }
  for(let i=1;i<rows.length;i++){
    const {x,code}=reduce(rows[i]);
    if(!x)continue;
    pivots.set(x&-x,{x,code:code^bit(picked.length)});
    picked.push(i);
  }
  function coords(x){
    const y=reduce(x);assert.equal(y.x,0n);return y.code;
  }
  return {picked,coords,r:picked.length};
}
function act(z,images){
  let y=0n;
  for(let j=0;j<images.length;j++)if(z&bit(j))y^=images[j];
  return y;
}
const count=n=>2**(n+1);
let reconstructed=0,lowerP=0,lowerS=0,words=0;
function check(f,p,s) {
  function rect(p,s){
    const rows=[0n];
    for(let i=1;i<count(p);i++) {
      let row=0n;
      for(let w=1;w<count(s);w++){
        // Strip the sentinel leading one to get a zero-padded suffix.
        const a=2**Math.floor(Math.log2(w));
        if(f(i*a+w-a))row|=bit(w-1);
      }
      rows.push(row);
    }
    return {rows,...basis(rows)};
  }
  let tab=rect(p,s);
  if(!tab.r || tab.r>=p || tab.r>s)return false;
  for(;;){
    assert(p>tab.r && s>=tab.r);
    const a=rect(p-1,s),b=rect(p,s-1);
    if(p<s && b.r<tab.r){s--;lowerS++;tab=b;continue;}
    if(a.r<tab.r){p--;lowerP++;tab=a;continue;}
    if(b.r<tab.r){s--;lowerS++;tab=b;continue;}
    break;
  }
  const {picked,rows,coords}=tab;
  assert(picked.every(i=>i<count(p-1)));
  const A=[0,1].map(d=>picked.map(i=>coords(rows[2*i+d])));
  const end=picked.map(i=>rows[i]&1n);
  for(let i=1;i<count(p+s);i++) {
    let z=coords(rows[1]);
    for(const d of i.toString(2).slice(1))z=act(z,A[Number(d)]);
    assert.equal(Number(act(z,end)),f(i));
    words++;
  }
  reconstructed++;
  return true;
}
const parity=n=>n.toString(2).split("1").length%2;
for(const f of [n=>1,n=>n%2,parity,n=>n.toString(2).length%2, n=>Number(n%3===0)]) {
  for(const [p,s] of [[6,5],[5,6]]) {
    assert(check(f,p,s));
    // A late exceptional entry requires a boundary deletion.
    assert(check(n=>f(n)^Number(n===2**(p+s+1)-1),p,s));
    assert(check(n=>f(n)^Number(n===1),p,s));
  }
}
console.log({reconstructed,lowerP,lowerS,words});

// Matrices in M_2(F_2) encoded by the images of the two unit vectors.
// Enumerate *all* products and all exact-length column spaces until
// repetition. Check (4) using product lengths modulo the period.
const I=9;
const apply=(m,x)=>((x&1)?m&3:0)^((x&2)?m>>2:0);
const mul=(a,b)=>apply(a,b&3)+4*apply(a,b>>2);
const rank=m=>!m?0:(m&3)&&(m>>2)&&((m&3)!==(m>>2))?2:1;
function space(xs){
  const out=new Set([0]);
  for(const x of xs)for(const y of [...out])out.add(x^y);
  return [...out].sort();
}
const image=(m,E)=>space(E.map(x=>apply(m,x)));
let cases=0,equalities=0;
for(let a=0;a<16;a++)for(let b=0;b<16;b++){
  const products=new Map([[I,0]]);
  for(const [p,l] of products)for(const h of [a,b]){
    const m=mul(p,h);
    if(!products.has(m))products.set(m,l+1);
  }
  const M=[...products.keys()].sort((x,y)=>rank(x)-rank(y))[0];
  for(let v=1;v<4;v++){
    let E=space([v]);
    const seen=new Map(),seq=[];
    while(!seen.has(E.join())) {
      seq.push(E);seen.set(E.join(),seq.length-1);
      E=space(image(a,E).concat(image(b,E)));
    }
    const start=seen.get(E.join()),period=seq.length-start;
    const at=i=>seq[start+(i-start)%period];
    const pairs=new Set([I*period]);
    for(const code of pairs) {
      const m=Math.floor(code/period),l=code%period;
      for(const h of [a,b])pairs.add(mul(m,h)*period+(l+1)%period);
      for(let j=start;j<seq.length;j++){
        assert.deepEqual(image(mul(M,m),at(j)),image(M,at(j+l)));
        equalities++;
      }
    }
    cases++;
  }
}
console.log({cases,equalities});
