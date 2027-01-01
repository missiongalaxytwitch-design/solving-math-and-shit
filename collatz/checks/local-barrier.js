"use strict";
// node collatz/checks/local-barrier.js
// All inequalities use integers. A rational site is stored as its
// numerator, with common positive denominator H prime to 6.
const assert=(ok,msg)=>{if (!ok) throw Error(msg);};
function gcd(x,y) { while(y) [x,y]=[y,x%y]; return x; }
const two=n=>1n<<BigInt(n), three=n=>3n**BigInt(n);
let visited=0, tails=0;
function ancestors(X,H,F,r) {
  assert(X>F*H && X%2n===1n,"ancestor");
  visited++;
  if (!r) return;
  for (let e=1; ; e++) {
    const a=(X<<BigInt(e))-H;
    // Even the smallest r-1 subsequent exponents cannot reach F.
    // The same inequality holds at every larger e.
    if ((a+3n*H)*two(r-1)>three(r)*(F+1n)*H) { tails++; return; }
    if (a%3n===0n) ancestors(a/3n,H,F,r-1);
  }
}
function rise(X,H,F,D,d,b) {
  const q=two(d);
  assert((X+H)%q===0n && ((X+H)/q)%2n===1n,"odd run");
  const P=three(d)*((X+H)/q)-H;
  assert(P%two(b)===0n && (P/two(b))%2n===1n,"even run");
  let v=X;
  for(let i=0;i<d;i++) {
    if ((v+H)*two(D)>(F+1n)*H*three(D)) { tails++; break; }
    ancestors(v,H,F,D);
    v=(3n*v+H)/2n;
  }
  return P/two(b);
}
function score(X,Y,H,F,d) {
  const p=three(d), q=two(d);
  return 1000000n*F*H*(65n*p*Y+81n*(p-q)*X)/(162n*p*X*Y);
}
function sample(k,b,D,N) {
  const d=k-4, H=two(k+b+1)-three(k), X=97n*three(d)-32n*two(d);
  assert(H>0n && gcd(H,6n*N)===1n && X%H!==0n,"denominator");
  const F=X/H-4n;
  assert(F>=12n && (X-H)%three(D)===0n && d>=D,"surrogate");
  const Y=rise(X,H,F,D,4,1);
  assert(rise(Y,H,F,D,d,b)===X,"closure");
  console.log(k,b,D,String(N),String(F),String(score(X,Y,H,F,d)));
  return {k,d,b,D,N,F,H,X};
}
console.log("k b D N F floor(1e6*mean)");
const small=sample(612,357,2,5n);
const mid=sample(16572,9693,3,5n*7n*13n);
sample(94936,55533,1,5n);
sample(71160,41625,3,5n*7n*11n*13n*31n*61n);
sample(131964,77193,5,5n*7n*13n);
sample(66052,38637,7,5n);

// Five different pairs. Compose the affine maps over a common power of 2.
function mixed(list,F,D,N) {
  let C=0n, h=0, odds=0;
  assert(new Set(list.map(x=>x[0])).size===list.length,"primitive");
  for (const [k,b] of list) {
    const d=k-4, a=three(k), c=97n*three(d)-32n*two(d);
    const den=two(k+b+1)-a;
    assert(den>0n && c>(F+4n)*den && c<(F+5n)*den,"fixed point");
    C=a*C+(c<<BigInt(h));
    h+=k+b+1; odds+=k;
  }
  const H=two(h)-three(odds);
  assert(gcd(H,6n*N)===1n,"mixed denominator");
  let X=C, lower=1000000n;
  for (const [k,b] of list) {
    assert((X-H)%three(D)===0n && (F+4n)*H<X && X<(F+5n)*H,"mixed minimum");
    const Y=rise(X,H,F,D,4,1);
    const s=score(X,Y,H,F,k-4);
    if(s<lower) lower=s;
    X=rise(Y,H,F,D,k-4,b);
  }
  assert(X===C,"mixed closure");
  console.log("Mixed cycle minima, period, minimum pair score",2*list.length,h,String(lower));
}
mixed([[5296,3097],[7956,4653],[10616,6209],[67700,39601],[70360,41157]],40n,1,5n);

// Lift the rational start into a long ordinary integer segment.
// Find the CRT representative by inverting H modulo the power of two,
// then matching the remaining odd modulus.
function lift({k,d,b,D,N,H,X},J,expectDrop=false) {
  const n=J*(k+b+1), A=two(n+1), mask=A-1n, C=three(D)*N;
  let inv=1n;
  for(let bits=1;bits<=n;bits*=2) inv=(inv*(2n-H*inv)) & mask;
  assert((H*inv & mask)===1n,"binary lift");
  const F=two(n+120), base=F+F/100n;
  let x=base+((X*inv-base)&mask);
  const delta=(A*H)%C;
  let r=((x*H-X)%C+C)%C;
  while(r!==0n) { r=(r+delta)%C; x+=A; }
  assert((x*H-X)%(C*A)===0n,"congruence");
  const start=x;
  let minScore=1000000n;
  for(let i=0;i<J;i++) {
    assert(x>F+4n && (x-1n)%three(D)===0n,"integer minimum");
    const y=rise(x,1n,F,D,4,1);
    const s=score(x,y,1n,F,d);
    if(s<minScore) minScore=s;
    x=rise(y,1n,F,D,d,b);
    assert((x-start)%N===0n,"return class");
  }
  if (expectDrop) {
    assert(x<F,"expected failed trial");
    console.log("Failed trial, final / floor in millionths",String(1000000n*x/F));
    return;
  }
  ancestors(x,1n,F,D);
  assert(x<start && x>F+4n,"open integer segment");
  console.log("pairs, steps, F exponent, D, N, minimum score in millionths",
              J,n,n+120,D,String(N),String(minScore));
}
lift(small,5,true);
lift(small,4);
lift(mid,4);
console.log("Recursion visits and tails discarded by exact bounds",visited,tails);
