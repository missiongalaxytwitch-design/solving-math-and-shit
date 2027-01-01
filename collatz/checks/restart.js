"use strict";
// node collatz/checks/restart.js
function check(ok, label) {
  if (!ok) throw Error(label);
}
function date(m) {
  // n*gamma <= m iff 4^n <= 4^m 3^n.
  let a = 1n, b = 4n**BigInt(m), n = 0;
  while (4n*a <= 3n*b) { n++; a *= 4n; b *= 3n; }
  return n;
}
function pass(d,n) { return d>0 && d*d>=n; }

// Cache exact counts to first arrival or horizon, whichever comes first.
function prepare(limit,n) {
  const times=new Uint32Array(limit), odds=new Uint32Array(limit);
  for (let x=1;x<limit;x++) {
    let y=x,j=0,k=0;
    while (k<n && y!==1) {
      if (y%2) { y=3*y+1; j++; }
      check(Number.isSafeInteger(y),"use BigInt for larger examples");
      y/=2; k++;
    }
    times[x]=k; odds[x]=j;
  }
  return function count(x,k) {
    if (k>=times[x]) return odds[x]+Math.ceil((k-times[x])/2);
    let j=0;
    for (let y=x;k>0;k--) {
      if (y%2) { y=3*y+1; j++; }
      y/=2;
    }
    return j;
  };
}

function run(m,r,direct) {
  const n=date(m);
  check(r>=8 && r<=20 && m>=r && n>=49,"example parameters");
  const getOdds=prepare(2**(r+1),n);
  const powers=[1n];
  for (let j=1; j<=n; j++) powers.push(3n*powers[j-1]);
  const whole=1n<<BigInt(n), grid=1n<<72n;
  let live=new Map([[0,1n]]), total=0n, A=0n, B=0n;
  let low=0, high=0;
  for (let t=0; live.size; t++) {
    check(t<=n,"termination");
    const next=new Map(), k=n-t;
    const shift=BigInt(Math.max(0,m-t));
    const den=1n<<BigInt(Math.max(0,t-m));
    for (const [j,ways] of live) {
      const num=powers[j]<<shift; // 2^w = num/den
      if (num <= (den<<BigInt(r))) {
        const lo=Number((num+den-1n)/den);
        const hi=Number((2n*num+den-1n)/den);
        check(1<=lo && lo<hi && hi<=2**(r+1),"restart size");
        let a=0,b=0;
        for (let y=lo; y<hi; y++) {
          const d=n-2*(j+getOdds(y,k));
          if (d>=7) a++;
          if (pass(d,n)) b++;
        }
        const mass=ways<<BigInt(k);
        A+=mass*grid*BigInt(a)/BigInt(hi-lo);
        B+=mass*grid*BigInt(b)/BigInt(hi-lo);
        total+=mass; low++;
      } else if (num >= (den<<BigInt(2*k))) {
        check(n-2*j<0,"high branch");
        total+=ways<<BigInt(k); high++;
      } else {
        next.set(j,(next.get(j)||0n)+ways);
        next.set(j+1,(next.get(j+1)||0n)+ways);
      }
    }
    live=next;
  }
  check(total===whole,"terminal mass");
  // Each low division loses less than one unit before division by unit.
  const unit=grid*whole;
  function decimal(a) {
    const u=a*1000000n/unit;
    return String(u/1000000n)+"."+String(u%1000000n).padStart(6,"0");
  }
  function report(v) {
    const f=decimal(v);
    check(f===decimal(v+BigInt(low)),"ambiguous truncation");
    return f;
  }
  let exact="-";
  if (direct) {
    let a=0,b=0;
    for (let x=2**m; x<2**(m+1); x++) {
      let y=x,d=n;
      for (let t=0; t<n; t++) {
        if (y%2) { d-=2; y=3*y+1; }
        check(Number.isSafeInteger(y),"direct arithmetic");
        y/=2;
      }
      if (d>=7) a++;
      if (pass(d,n)) b++;
    }
    if (r===m) check(A*BigInt(2**m)===unit*BigInt(a) &&
                    B*BigInt(2**m)===unit*BigInt(b),"exact base");
    exact=a+"/"+b;
  }
  console.log(m,r,n,low,high,report(A),report(B),exact);
}
console.log("m r n lowNodes highNodes modelA modelB directCountsAB");
for (const [m,r] of [[12,12],[16,10],[16,14],[20,12],[20,16],
                    [64,10],[64,14],[128,12],[256,12],[512,12]]) run(m,r,m<=20);
