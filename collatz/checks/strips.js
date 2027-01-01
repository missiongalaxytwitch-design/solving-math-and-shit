"use strict";
// Run with node collatz/checks/strips.js. No imports.
function check(b,label) { if (!b) throw Error(label); }
const Q = 10n**14n;
function lnBounds(d) {
  // ln((d+1)/(d-1)) from the first 30 terms, remainder < 3/d^61.
  let a=0n;
  for (let i=1n; i<61n; i+=2n) a+=2n*Q/(i*d**i);
  check(d**61n>3n*Q,"log remainder");
  return [a,a+31n];
}
const [l2,u2]=lnBounds(3n), [l3,u3]=lnBounds(2n);
function root(z,d) {
  let a=0n,b=Q;
  check(z<b**d,"root bracket");
  while (b-a>1n) {
    const m=(a+b)/2n;
    if (m**d<=z) a=m;
    else b=m;
  }
  return a;
}
const p=3n**16n, D=6048;
let floor=0, pow=1n, row=[1n], sum=0n, count=0n, slope=0n, right=0n;
let below=0n;
for (let t=1; t<=D; t++) {
  const T=BigInt(t);
  if (pow*p < (1n<<(15n*T))) {
    floor++;
    pow*=p;
    row.push(0n);
  } else {
    const J=BigInt(floor+1), c=Q*row[floor];
    const v=root((c**7n>>(5n*T))/3n**(2n*J),7n);
    const L=J*l3-T*u2, U=J*u3-T*l2;
    below+=L*(L<0n?v+1n:v);
    slope+=U*(U>0n?v+1n:v);
    sum+=v;
    count++;
    if (t<=1000) right+=root((c**4n>>(3n*T))/3n**J,4n);
  }
  for (let i=floor;i>0;i--) row[i]+=row[i-1];
}
const upper=sum+count+(1200n*Q>>36n)+1n;
console.log("Q",String(Q),"finite lower",String(sum),"full upper",String(upper),
            "lower at 3/4",String(right));
console.log("derivative in Q^2",String(below),String(slope));
check(upper*10000n<7561n*Q && right>upper,"upper and right");
check(slope<0n && 1000n*(28n*sum*Q+below)>756n*28n*Q*Q,"tangent");
check(757n**16n*3n**7n<1000n**16n*2n**6n,"geometric ratio");

// Label each ternary cylinder by exponent and least residue.
// Extend inverse words by prepending a new shortcut to the current suffix.
function words(k,cut) {
  const list=[];
  function extend(t,j,a,b) {
    const T=BigInt(t);
    if (t && a**16n > (1n<<(15n*T))) {
      if (a*3n**BigInt(k-1)>1n<<BigInt(t+k-1)) list.push({t,j,a,b});
      return;
    }
    if (t>=cut) return;
    if ((a*3n**BigInt(cut-t))**16n < (1n<<BigInt(15*cut))) return;
    extend(t+1,j,a,2n*b);
    extend(t+1,j+1,3n*a,2n*b+a);
  }
  extend(0,0,1n,0n);
  return list;
}
function solve(k,cap) {
  let cut=1;
  while (3n**BigInt(16*k) > 1n<<BigInt(16*k+cut)) cut++;
  // Each length is at most cut by the bound A <= (3/2)*2^(-(t-1)/16).
  cut=Math.min(cut,cap);
  while (cut>1) {
    let j=1;
    while (3n**BigInt(16*j)<1n<<BigInt(15*cut)) j++;
    if (3n**BigInt(j+k-1)>1n<<BigInt(cut+k-1)
        && 3n**BigInt(16*(j-1))<1n<<BigInt(15*(cut-1))) break;
    cut--;
  }
  const letters=words(k,cut), events=[];
  function visit(i,t,j,a,b) {
    if (i<k) {
      for (const w of letters) {
        const A=w.a*a, T=t+w.t;
        if (A>(1n<<BigInt(T))) visit(i+1,T,j+w.j,A,w.a*b+(w.b<<BigInt(t)));
      }
      return;
    }
    // Reconstruct a positive backward start for each unit lift using CRT.
    const M=3n*a;
    for (let x=1n;x<=2n;x++) {
      let y=(a*x+b)%M;
      for (let n=0;n<t;n++) y=(y+(y%2n)*M)/2n;
      check(y%3n && (((y<<BigInt(t))-b)%a===0n),"residue");
      let endpoint=y;
      while (endpoint%4n!==3n || (endpoint<<BigInt(t))<=b) endpoint+=M;
      let z=((endpoint<<BigInt(t))-b)/a;
      check(z%3n===x,"lift");
      for (let n=0;n<t;n++) z=z%2n?(3n*z+1n)/2n:z/2n;
      check(z===endpoint,"replay");
      events.push([j+1,y]);
    }
  }
  visit(0,0,0,1n,0n);
  events.sort((a,b)=>a[0]-b[0]);
  const max=events.at(-1)[0], seen=Array.from({length:max+1},()=>new Set());
  let union=0n, raw=0n;
  for (const [d,y] of events) {
    const mass=3n**BigInt(max-d);
    raw+=mass;
    let ok=true;
    for (let l=2;l<=d;l++) {
      if (seen[l].has(y%(3n**BigInt(l)))) { ok=false; break; }
    }
    if (ok) { seen[d].add(y); union+=mass; }
  }
  const units=2n*3n**BigInt(max-1);
  console.log("k",k,"cap",cap,"histories",events.length/2,"raw",String(raw),
              "union",String(union),"units",String(units));
  return [events.length/2,raw,union,units];
}
for (let k=1;k<=3;k++) solve(k,Infinity);
for (let k=2;k<=5;k++) solve(k,8);
