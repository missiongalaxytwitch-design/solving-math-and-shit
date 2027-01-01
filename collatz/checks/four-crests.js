"use strict";
// node collatz/checks/four-crests.js
const assert=(flag,msg)=>{if(!flag)throw Error(msg);};
const step=x=>x%2 ? (3*x+1)/2 : x/2;

// Compute odd visitors as x=(P*m+C)/Q. All arithmetic here uses
// small integer parameters with exact powers of 2 and 3.
const table=[];
function add(j,P,C,Q,kind) {
  assert(P<19*Q && P>=Q && C>=0 && C<P,"coefficients");
  table.push({j,P,C,Q,kind});
}
// Negative magnitudes with e even steps to 1 and s odd.
const neg=[];
function inverse(s,e,p) {
  if(e>12) return;
  if(s%2===1) neg.push({s,e,p});
  if(s!==1 && (2*s+1)%3===0) inverse((2*s+1)/3,e,p+1);
  inverse(2*s,e+1,p);
}
inverse(1,0,0);
for(let j=0;j<=3;j++) {
  for(const {s,e,p} of neg) {
    const A=2**(e+j);
    for(let r=0;A*3**r<=19*2**r;r++) {
      assert(p+r<=9+j,"padding at 1");
      add(j,A*3**r,A*3**r-s*2**r,2**r,"direct");
    }
  }
  for(let w=1;w<19;w+=2) {
    let a=w,d=0,L=0;
    while(2**L*a<19*3**d) {
      d+=a%2; a=step(a); L++;
      assert(L<=30 && d<=20 && 4*a<2**12,"range");
      if(a%2===0) continue;
      for(const {s,e,p} of neg) {
        if(a+s!==2**(e+j)) continue;
        assert(p<=9+j,"lift to crest");
        const P=2**(e+j+L),Q=3**d;
        assert(Number.isSafeInteger(P) && Number.isSafeInteger(Q*w),"parameter range");
        if(P<=19*Q) add(j,P,w*Q,Q,"extra");
      }
    }
  }
}
function bigStep(x) { return x%2n ? (3n*x+1n)/2n : x/2n; }
function iterate(x,n) {
  for(let j=0;j<n;j++) x=bigStep(x);
  return x;
}
const V0=3n**129n;
for(const t of [9,10,21,64]) {
  const pow=2n**BigInt(t);
  let v=1n;
  // Pick the trits of v one at a time to solve 2^t v = 1 mod 3^129.
  let mod=1n;
  for(let i=1;i<=129;i++) {
    while((pow*v-1n)%(3n*mod)!==0n) v+=mod;
    mod*=3n;
  }
  while((3n**BigInt(t)*v)%4n!==3n) v+=mod;
  const m=pow*v-1n,U=6n*m+5n,V=512n*m/81n+5n;
  assert(m%V0===0n && m%2n===1n,"CRT");
  assert(iterate(3n*U,3)===iterate(2n*m+1n,3),"first test");
  assert(iterate(3n*V,8)===U && iterate(V,8)===2n*m/3n+1n,"second test");
  const all=new Set(), hits=[], rows=[0,0,0,0], direct=[0,0,0,0], odd=[0,0,0,0];
  for(const {j,P,C,Q,kind} of table) {
    const num=BigInt(P)*m+BigInt(C),q=BigInt(Q);
    assert(num%q===0n,"integrality");
    let x=num/q;
    assert(x%2n===1n && x>=m && x<=19n*m,"range and parity");
    let y=x, crest=3n**BigInt(t+j)*v-1n;
    for(let k=0;k<t+100 && y!==crest;k++) y=bigStep(y);
    assert(y===crest,"visitor");
    if(x%18n===15n) hits.push([j,x/3n]);
    odd[j]++; if(kind==="direct") direct[j]++;
    let scale=1;
    for(;x<=19n*m;x*=2n) {
      assert(scale*P<19*Q,"slope"); scale*=2;
      assert(!all.has(x),"duplicate");
      all.add(x); rows[j]++;
    }
    assert(scale*P>19*Q,"no missed doubling");
  }
  const claimed=[[0,3n*m+2n],[0,9n*(m+1n)/2n-1n],[1,U],[2,V]];
  assert(hits.length===4 && claimed.every(([a,b])=>hits.some(([i,z])=>a===i && b===z)),"boundary");
  assert(all.size===111 && all.has(U) && !all.has(V),"total");
  if(t===9) console.log("by crest: direct, odd, total",direct.join(","),odd.join(","),rows.join(","));
  console.log("t",t,"distinct visitors",all.size,"tests",hits.length);
}

// Bound the residual probability with 129 accelerated odd steps.
// A table skips 12 ordinary steps by an exact affine identity.
function tail() {
  const R=129, W=2**22, block=4096, hist=new Map();
  const odd=new Uint8Array(block), mul=new Float64Array(block), add=new Float64Array(block);
  for(let x=0;x<block;x++) {
    let z=x;
    for(let j=0;j<12;j++) { odd[x]+=z%2; z=step(z); }
    mul[x]=3**odd[x]; add[x]=z;
  }
  for(let w=1;w<W;w+=2) {
    let z=w,p=0,B=0;
    while(p<R) {
      if(z===1) { B+=2*(R-p); p=R; break; }
      const r=z%block;
      if(p+odd[r]<=R) {
        z=(z-r)/block*mul[r]+add[r]; p+=odd[r]; B+=12;
      } else {
        assert(3*z+1<=Number.MAX_SAFE_INTEGER,"single step");
        p+=z%2; z=step(z); B++;
      }
      assert(Number.isSafeInteger(z) && z>0 && B<5000,"table step");
    }
    while(z%2===0) { z/=2; B++; }
    let n=B;
    while(z>=1) { n++; z=Math.floor(z/2); }
    hist.set(n,(hist.get(n)||0)+1);
  }
  const upper=BigInt(Math.max(...hist.keys()));
  assert(Math.min(...hist.keys())===222 && 2n**222n>19n*3n**129n,"cut slope");
  let num=0n;
  for(const [n,count] of hist) num+=BigInt(count)*4n**(upper-BigInt(n));
  num*=4n*19n**2n*9n**129n;
  const den=3n*4n**upper;
  // Odd w > W give at most (2/3)*19^2/(W-1) by decreasing integrals.
  const s=3n*BigInt(W-1);
  assert(num*10n**12n<=878485n*den,"partial sum");
  assert((num*s+722n*den)*1000000n<59n*den*s,"density");
  console.log("odd samples",W/2,"minimum exponent",Math.min(...hist.keys()),
    "ceiling of partial loss in trillionths",String((10n**12n*num+den-1n)/den));
}
tail();
