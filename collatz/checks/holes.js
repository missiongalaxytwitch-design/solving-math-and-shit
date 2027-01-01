"use strict";
// Run with node collatz/checks/holes.js
function check(ok,label) { if (!ok) throw Error(label); }
function legal(x) {
  const out=[];
  for(let e=1n;e<=6n;e++) {
    const v=(x<<e)-1n;
    if (v%3n===0n && v%9n) out.push([e,v/3n]);
  }
  check(out.length===2,"two choices");
  return out;
}
function decode(n,a,b) {
  const labels=[];
  for(let j=n-1;j>=1;j--) {
    b-=3n**BigInt(j);
    check(b>0n && !(b%2n),"positive even remainder");
    let e=0n;
    while(!(b%2n)) { b/=2n; e++; }
    labels.push(e); a-=e;
  }
  check(a>=1n && b===1n,"initial term");
  labels.push(a);
  return labels.reverse().join("");
}
function tree(root,n) {
  const seen=new Set();
  function visit(t,x,a,b,word) {
    if(t===n) {
      check((root<<a)-b===3n**BigInt(t)*x,"inverse");
      check(decode(n,a,b)===word,"recovery");
      seen.add(String(a)+"/"+b);
      return;
    }
    for(const [e,y] of legal(x)) {
      visit(t+1,y,a+e,(b<<e)+3n**BigInt(t),word+e);
    }
  }
  visit(0,root,0n,0n,"");
  check(seen.size===2**n,"injection");
  return seen.size;
}
for(const x of [1n,5n,704623n]) console.log("root",String(x),"decoded",tree(x,12));

let comparisons=0;
for(let w=1;w<3**9;w++) {
  const a=w.toString(3).padStart(9,"0").split("").map(Number);
  if (!a.includes(0)) continue;
  for(let d=1;d<9;d++) {
    if(d%3===0)continue;
    const distance=a.reduce((s,x,i)=>s+(x-a[(i+d)%9])**2,0);
    check(distance*9>=Math.max(...a)**2,"translation");
    comparisons++;
  }
}
console.log("unit translation comparisons",comparisons);
function rectangle(L,M,R) {
  const H=R*(L+M);
  let starts=0;
  for(let j=0;j<2*R;j++)for(let s=L+1;s<=H;s++)
    if(j===0 || s+L>H)starts++;
  check(starts<=2*R*L+H,"diagonal bound");
  for(let r=1;r<=R;r++) {
    const next=(4*(L+M)+1)*r;
    check(r*(L+M)<L+Math.ceil(next/4),"disjoint");
  }
}
for(let L=1;L<=6;L++)for(let M=L;M<=2*L;M++)
  for(const R of [2,3,5,8,16])rectangle(L,M,R);
console.log("diagonals and disjoint scales passed");
