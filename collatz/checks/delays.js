"use strict";
// node collatz/checks/delays.js
function check(ok, label) {
  if (!ok) throw Error(label);
}
function date(m) {
  // n*gamma <= m iff 4^n <= 4^m 3^n.
  let lo=0,hi=5*m+1;
  while (hi-lo>1) {
    const t=Math.floor((hi+lo)/2);
    if (4n**BigInt(t) <= (3n**BigInt(t) << BigInt(2*m))) lo=t;
    else hi=t;
  }
  return lo;
}
function step(y) {
  return y%2n ? (3n*y+1n)/2n : y/2n;
}
// Earliest minimum of 2^t times the sixteenth power of the site.
function label(x) {
  let z=x,v=x,min=v**16n,h=0;
  for (let i=1; (1n<<BigInt(i))<min; i++) {
    v=step(v);
    const score=(v**16n)<<BigInt(i);
    if (score<min) { z=v; min=score; h=i; }
  }
  return [z,h];
}
function track(x,cap) {
  let y=x,t=0,j=0;
  while (t<cap && y!==1n) {
    j+=Number(y%2n); t++;
    y=step(y);
  }
  return { t,j,hit:y===1n };
}
// Generate labels through 2^22 with the prefix sieve from Note 044.
function sieve(depth) {
  const out=[];
  let keep=[1];
  for (let k=1;k<depth;k++) {
    const period=2**k, next=[];
    for (const u of keep) {
      let y=period+u, reject=false;
      for (let t=1;t<=k;t++) {
        y=y%2 ? (3*y+1)/2 : y/2;
        check(Number.isSafeInteger(y),"prefix arithmetic");
        if (y<period+u && (BigInt(y)**16n << BigInt(t)) < BigInt(period+u)**16n) {
          reject=true; break;
        }
      }
      if (reject) continue;
      next.push(u,u+period);
      const z=BigInt(period+u);
      if (z%3n && label(z)[0]===z) out.push(z);
    }
    keep=next;
  }
  return [1n,...out];
}
const H=sieve(22);
check(H.length===11,"label census");
// Same fixed truncation for each observation time.
function queue(m) {
  const L=BigInt(Math.sqrt(m)), grid=10n**19n;
  check(L*L===BigInt(m),"square height");
  let lower=0n, heads=0, late=0;
  for (const z of H) {
    const a=track(z,Number(L));
    if (!a.hit) late++;
    heads++;
    lower+=grid*BigInt(a.t)/(z*L);
  }
  const div=grid/1000000000000n;
  check(lower/div===(lower+BigInt(heads))/div,"truncation");
  return [heads,late,String(lower/div)];
}
// The integer K is the least K with 4^K >= 3^(K+ceil(sqrt(N))).
function audit(m,r) {
  const n=date(m);
  let a=0,K=0;
  while (a*a<n) a++;
  while (4n**BigInt(K)<3n**BigInt(K+a)) K++;
  check(K>43 && 3n**BigInt(a)>2n**12n,"large threshold");
  const cache=new Map();
  function arrival(x) {
    if (!cache.has(x)) cache.set(x,track(x,2000));
    const u=cache.get(x);
    check(u.hit,"test range");
    return u;
  }
  for (let x=1n<<BigInt(r-1); x<(1n<<BigInt(r+1)); x++) {
    const u=arrival(x), [z,l]=label(x);
    check(z%2n===1n && label(z)[0]===z,"fixed label");
    check(l<=16*(r+1) && u.t===l+arrival(z).t,"time split");
    // Compare R_{tau+d}^2 to 3^a exactly. After tau both
    // subsequences with a fixed time parity increase geometrically.
    function test(d,allowance) {
      const j=u.j+Math.ceil(d/2);
      return (1n<<BigInt(2*(u.t+d)+allowance)) >= x*x*3n**BigInt(2*j+a);
    }
    check(!test(K-42,4) && !test(K-41,4),"early");
    check(test(K+40,0) && test(K+41,0),"late");
  }
  console.log(m,n,K,r,3*2**(r-1),...queue(m));
}
console.log("m N K r audited heads late floor(10^12 Qcut)");
for (const [m,r] of [[256,8],[1024,9],[4096,10],[16384,11],[65536,12]]) audit(m,r);
for(const m of [90000,102400,129600,160000,262144,1048576]) console.log("cut only",m,...queue(m));
