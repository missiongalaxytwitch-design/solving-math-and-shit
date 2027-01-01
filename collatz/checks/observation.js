"use strict";
// Run with node collatz/checks/observation.js
function check(ok, why) { if (!ok) throw Error(why); }
const Y=1n<<26n, p=3n**16n, A=Y**16n, B=(Y-12n)**16n;
check((3n*Y+1n)**16000n < ((2n*Y)**16000n<<9361n),"mean time");
check(2183*10361<22619*1000,"move cutoff");
let belowTilt=1n, belowOrdinary=1n, two=1n;
for (let t=1;t<=22619;t++) {
  const a=1n<<BigInt(15*t);
  if (belowTilt*p<a) belowTilt*=p;
  check(belowTilt*A<a*B && a<belowTilt*p,"tilted margin at "+t);
  two*=2n;
  if (belowOrdinary*3n<two) belowOrdinary*=3n;
  check(belowOrdinary<two && two<belowOrdinary*3n,"bracket");
  const ok=3n*Y*belowOrdinary<(3n*Y-BigInt(t))*two;
  check(ok===(t<22619),"ordinary margin at "+t);
}
console.log("both margins pass through 22618, ordinary estimate inconclusive at 22619");

// Solve 3^H u = -1 mod 2^(L+1), H divisible by 2*3^(a-1).
function power(x,n,M) {
  let z=1n;
  while(n) {
    if (n&1n) z=z*x%M;
    n>>=1n;
    x=x*x%M;
  }
  return z;
}
function exponent(u,L,P) {
  let h=0n, period=P;
  for (let bits=4;bits<=L+1;bits++) {
    const M=1n<<BigInt(bits);
    if ((power(3n,h,M)*u+1n)%M) h+=period;
    check((power(3n,h,M)*u+1n)%M===0n,"lifting");
    period*=2n;
  }
  return h+period;
}
for (const a of [2,4,12,34]) {
  const M=3n**BigInt(a), P=2n*(M/3n);
  for (const residue of [2n,8n,11n,13n,22n,M-1n]) {
    let u=residue+1n;
    while (u%8n!==7n) u+=M;
    for (const L of [4,12,32,64,128]) {
      const H=exponent(u,L,P);
      check(P<<BigInt(L-2) <= H && H < P<<BigInt(L-1),"size");
      check((power(2n,H,M)*u-1n)%M===residue%M,"ternary class");
      check((power(3n,H,1n<<BigInt(L+1))*u+1n)%(1n<<BigInt(L+1))===0n,"extra odds");
    }
  }
}
console.log("120 modular constructions passed");

// Compatible one-step moves into the same projected class 8 mod 9
// are realized here at different sizes. Compare all tilted values directly.
for (const L of [6,9,12]) {
  const u=63n, H=exponent(u,L,2n), y=(u<<H)-1n;
  const z=(2n*y-1n)/3n;
  check(y%9n===8n && z%3n && (3n*z+1n)/2n===y && z<y, "inverse");
  const top=3n**(16n*(H+BigInt(L)));
  let end=H+1n+BigInt(L);
  while ((1n<<(15n*(end+1n)))<top) end++;
  const initial=y**16n;
  let x=y;
  for (let i=1n;i<=end;i++) {
    if (i<=H+1n+BigInt(L)) check(x%2n===(i===H+1n?0n:1n),"odd runs");
    x=x%2n?(3n*x+1n)/2n:x/2n;
    check((x**16n<<i)>initial,"finite minimum");
  }
  console.log("L",L,"H",String(H),"endpoint bits",y.toString(2).length,"steps checked",String(end));
}
