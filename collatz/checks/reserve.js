"use strict";
// Run with node collatz/checks/reserve.js
function check(v,s) { if (!v) throw Error(s); }
function choose(n,k) {
  let a=1n;
  for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);
  return a;
}
const count=choose(398,239);
check(count>2n*3n**240n && 399*3<240*5,"large block");
console.log("large block inequalities passed");

// Tiny test of the algebra, L=2, A=4, r=2, one lookahead block.
// This toy size does not satisfy the entropy hypothesis.
const q=9, M=q**3, n=5, rootMod=3**(n+1);
const inv=[1];
for(let i=1;i<=128;i++)inv.push(inv[i-1]*((3*M+1)/2)%(3*M));
const correction=new Map();
for(let d=0;d<2*q;d+=2)correction.set(((inv[d]-1)/3)%q,d);
check(correction.size===q,"all displacements");
const trit=(z,j)=>Math.floor(z/q**j)%q;
function replay(modes,comp,request) {
  let z=0,s=0,Y=0;
  const T=[],out=[];
  for(let j=0;j<3;j++) {
    const u=comp[j], b=modes[j];
    const B=(inv[b+u]+3*inv[b+4])%M;
    const C=(z+B)%q;
    const target=b?trit(request,j):C;
    const d=correction.get((target-C+q)%q);
    const D=(inv[d]-1)/3;
    check((C+D)%q===target && d<=b,"corrected");
    Y=(Y+q**j*inv[s]*(B+D))%M;
    T.push(1+s+d,1+s+b+u);
    z=((z+B-C)/q)*(2**(4+b) % M)%(q**(2-j));
    s+=b+4;
    out.push([b,u]);
  }
  const root=(1+3*Y)*inv[1]%rootMod;
  check(root%3===2,"root class");
  let x=BigInt(root);
  for(let i=0;i<n;i++){
    const gap=T[i]-(i?T[i-1]:0);
    check(gap>=1 && gap<=4+2*q,"cost");
    const next=(x<<BigInt(gap))-1n;
    check(next%3n===0n && next%9n!==0n,"legal label");
    x=next/3n;
  }
  const reserves=j=>Math.floor((T[2*j]-1-4*j)/(2*q));
  for(let j=0;j<2;j++) {
    const b=2*q*(reserves(j+1)-reserves(j));
    const u=T[2*j+1]-1-4*j-2*q*reserves(j)-b;
    check(b===out[j][0] && u===out[j][1],"decode");
  }
  return root;
}
let cases=0;
for(let i=0;i<27;i++){
  const comp=[1+i%3,1+Math.floor(i/3)%3,1+Math.floor(i/9)];
  const roots=new Map();
  for(let request=0;request<M;request++){
    const root=replay([18,18,18],comp,request);
    roots.set(root,1+(roots.get(root)||0));
    cases++;
  }
  check(roots.size===3**n && [...roots.values()].every(x=>x===3),"uniform");
  for(let mask=0;mask<7;mask++){
    const modes=[0,1,2].map(j=>18*((mask>>j)&1));
    replay(modes,comp,(i+17*mask)%M);
    cases++;
  }
}
console.log("checked",cases,"finite histories, including all 27 uniformity tables");
