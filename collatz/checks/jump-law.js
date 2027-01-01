"use strict";
// node collatz/checks/jump-law.js
const assert=(ok,msg)=>{if(!ok)throw Error(String(msg));};
const sum=arr=>arr.reduce((s,x)=>s+x,0n);
const H=15, M=3**Math.floor((H+1)/Math.log2(3));
const denom=2**H;
const scores=new Uint32Array(M);
scores.fill(denom);
// For an inverse word the candidate is (a N - b) / c.
// Enumerate by word, then fill its unique progression.
function visit(h,a,b,c) {
  if (h>0 && a>=c) return;
  if (h>0 && 2*a>c) {
    assert(M%c===0 && Number.isSafeInteger(a*c+b),"word range");
    let r=0;
    while ((a*r-b)%c!==0) ++r;
    assert(r<c,"residue");
    for(let z=r;z<M;z+=c) scores[z]+=denom/a*c;
  }
  if(h<H) {
    visit(h+1,2*a,2*b,c);
    visit(h+1,2*a,2*b+c,3*c);
  }
}
visit(0,1,0,1);
// Direct integer inverses on one positive lift per residue.
// The lift exceeds twice 6^H so every threshold is unambiguous.
const base=BigInt(M)*10n**15n;
assert(base>2n*6n**BigInt(H),"lift");
function inverse(n,x,h,w) {
  let s=2n*x>n?w:0;
  if(h===H) return s;
  if(2n*x<n) s+=inverse(n,2n*x,h+1,w/2);
  if(x%3n===2n) s+=inverse(n,(2n*x-1n)/3n,h+1,w*3/2);
  return s;
}
let total=0n,below=0,above=0,maximum=0;
for(let z=0;z<M;++z){
  const n=base+BigInt(z);
  const u=inverse(n,n,0,denom);
  assert(u===scores[z],"inverse word "+z);
  assert(z%3===2 ? u>=2.5*denom : u===denom,"sign");
  total+=BigInt(u);
  maximum=Math.max(maximum,u);
  if(u>2*denom)++above; else ++below;
}
console.log("H classes negative positive mean_A_H max_A_H");
console.log(H,M,below,above,Number(total)/(M*denom),maximum/denom);

// Exact fair walk survival in each direction. A path with j odd
// steps at date n has multiplier 3^j / 2^n.
const depth=1024;
const p3=[1n];
for(let n=1;n<=depth;++n)p3.push(3n*p3[n-1]);
let up=[1n],down=[1n],two=1n;
for(let n=1;n<=depth;++n){
  two*=2n;
  const u=Array(n+1).fill(0n),v=Array(n+1).fill(0n);
  for(let j=0;j<=n;++j) {
    if(p3[j]>two && n<=H+1)u[j]=(up[j]||0n)+(up[j-1]||0n);
    if(p3[j]<two)v[j]=(down[j]||0n)+(down[j-1]||0n);
  }
  up=u; down=v;
  if(n===H+1)assert(total*two===2n*(two-sum(up))*BigInt(M*denom),"walk identity");
  if(n===128 || n===256 || n===512 || n===depth) {
    const hi=sum(down)*two;
    const lo=hi-sum(down.map((c,j)=>c*p3[j]));
    const d=two*two, scale=10n**14n;
    const floor=lo*scale/d,ceil=(hi*scale+d-1n)/d;
    console.log("rho bounds in 1e-14 units",n,floor.toString(),ceil.toString());
  }
}
