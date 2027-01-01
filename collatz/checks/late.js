"use strict";
// node collatz/checks/late.js
// Exact small cases. No simulation or external packages.
function check(ok, msg) { if (!ok) throw Error(msg); }
const T=x=>x%2?(3*x+1)/2:x/2;
const TB=x=>x%2n?(3n*x+1n)/2n:x/2n;

// Parity strings are stored with the earliest symbol as the low bit.
// The two tables give the forward and inverse maps on all prefixes.
function parity(x,n) {
  let w=0;
  for(let i=0;i<n;i++) {
    check(Number.isSafeInteger(3*x+1),"parity overflow");
    w|=(x%2)<<i;
    x=T(x);
  }
  return w;
}
function tables(n,a,b,c,d) {
  const N=2**n;
  const f=new Int32Array(N).fill(-1), g=new Int32Array(N).fill(-1);
  for(let u=0;u<N;u++) {
    const w=parity(a*u+b,n), v=parity(c*u+d,n);
    check(f[w]===-1 && g[v]===-1,"not bijective");
    f[w]=v; g[v]=w;
  }
  return [f,g];
}
function hit(w,v,n,k) {
  let diff=0;
  for(let i=0;i<n;i++) {
    diff+=((v>>i)&1)-((w>>i)&1);
    if(diff===k) return i+1;
  }
  return 0;
}
// n <= 18, so 3^n and all intermediate integers are exact.
function ballot(w,n,k) {
  let a=1,b=3**k;
  for(let i=0;i<n;i++) {
    if((w>>i)&1) a*=3;
    b*=2;
    if(a>b) return false;
  }
  return 3*a>b; // endpoint has floor(n/log2(3)) + k ones
}
function splice(n) {
  const N=2**n, words=[];
  for(let w=0;w<N;w++) if(ballot(w,n,0)) words.push(w);
  const count=[0,0,0,0];
  for(const pair of [[1,0,3,0],[3,0,1,0],[27,26,9,8],[9,8,27,26]]) {
    const [f,g]=tables(n,...pair);
    for(let k=1;k<=4;k++) {
      const used=new Set();
      for(const w of words) {
        const j=hit(w,f[w],n,k);
        if(!j) continue;
        const mask=(1<<j)-1, out=(f[w]&mask)|(w&~mask);
        check(ballot(out,n,k),"image barrier");
        check(!used.has(out),"collision"); used.add(out);
        const time=hit(g[out],out,n,k);
        const low=(1<<time)-1;
        check(time===j && ((g[out]&low)|(out&~low))===w,"decoder");
      }
      count[k-1]+=used.size;
    }
  }
  console.log(n,words.length,...count);
}
console.log("length ballotWords swappedAcrossFourMapsForLeads1to4");
for(const n of [8,12,16,18]) splice(n);

// Set low bits to reach the prescribed count difference.
function gapPrefix(main,goal) {
  let x=main===1?7n:0n, len=main===1?3:0;
  let a=main===1?26n:0n, b=main===1?8n:0n;
  let p=main===1?3:1, q=main===1?2:0;
  while(p-q<goal) {
    check(len<5000,"prefix limit");
    const delta=a-3n**BigInt(p-q)*b;
    const odd=delta===0n || delta%2n!==0n;
    if(Boolean(a%2n)!==odd) {
      x+=1n<<BigInt(len);
      a+=3n**BigInt(p); b+=3n**BigInt(q);
    }
    check(odd || b%2n===0n,"common even");
    p+=Number(a%2n); q+=Number(b%2n);
    a=TB(a); b=TB(b); len++;
  }
  // Recompute both affine forms at two lifts.
  for(const u of [0n,1n]) {
    const z=x+(u<<BigInt(len));
    let i=BigInt(main)*z, j=BigInt(4-main)*z;
    for(let s=0;s<len;s++) {i=TB(i);j=TB(j);}
    check(i===a+u*3n**BigInt(p) && j===b+u*3n**BigInt(q),"prefix slope");
  }
  console.log(main,goal,len,p,q);
}
console.log("main targetGap length mainExponent otherExponent");
for(const k of [4,8,16]) for(const e of [1,3]) gapPrefix(e,k);

// At distance j before the first visit to 1 the tilted score is
// strictly larger than the score at 1 iff value^16 > 2^j.
// Cache the least passing value by exact bisection.
const cut=[];
function larger(x,j) {
  if(cut[j]===undefined) {
    let lo=0n, hi=1n<<BigInt(1+Math.floor(j/16)), target=1n<<BigInt(j);
    while(hi-lo>1n) {
      const m=(hi+lo)/2n;
      if(m**16n>target) hi=m; else lo=m;
    }
    cut[j]=hi<=BigInt(Number.MAX_SAFE_INTEGER)?Number(hi):Infinity;
  }
  return x>=cut[j];
}
function censored(m) {
  const Y=2**m,H=6*Y,dates=[0,3,6,9,12,18,24,36,60,90,120];
  const rows=dates.map(t=>[t,0,0,0,0]);
  function trace(z) {
    let first=Infinity;
    const path=[];
    while(z!==1) {
      check(path.length<5000 && Number.isSafeInteger(3*z+1),"trace limit");
      if(z>H && first===Infinity) first=path.length;
      path.push(z); z=T(z);
    }
    return {first,path};
  }
  function atOne(path) {
    return path.every((z,i)=>larger(z,path.length-i));
  }
  for(let x=Y;x<2*Y;x++) {
    const a=trace(x),b=trace(3*x);
    if((a.first===Infinity)===(b.first===Infinity)) continue;
    const side=a.first===Infinity?1:2, exit=Math.min(a.first,b.first);
    const same=atOne(a.path) && atOne(b.path);
    for(const row of rows) if(row[0]<exit) {
      row[side]++;
      if(same) row[side+2]++;
    }
  }
  console.log("t originalOnly tripleOnly bothHeadsOneOriginalOnly bothHeadsOneTripleOnly");
  for(const row of rows) console.log(...row);
  check(rows[2][1]===15966 && rows[2][2]===9488,"Note 079");
}
censored(18);
