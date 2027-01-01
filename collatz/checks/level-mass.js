"use strict";
// node collatz/checks/level-mass.js
// Finite segments may end on the ordinary 1-cycle. W at their endpoint is
// normalized to the endpoint. No escape or infinite series is simulated.
const ok=(b,name)=>{if(!b) throw Error(name);};
const two=n=>1n<<BigInt(n), three=n=>3n**BigInt(n);
const bits=x=>x.toString(2).length;
const N=10, lattice=new Map();
let paths=0, checks=0, changed=0, heads=0, roots=0;
for(let x=1n; x<32768n; x+=2n) if(x%3n){
  const a=[x],t=[0];
  for(let i=0;i<N;i++){
    let z=3n*a[i]+1n, d=0;
    while(!(z%2n)){z/=2n;d++;}
    a.push(z); t.push(t[i]+d);
  }
  // All W's have common denominator 3^N.
  const w=a.map((_,i)=>a[N]*two(t[N]-t[i])*three(i));
  const scale=three(N);
  for(let i=0;i<N;i++){
    ok(3n*w[i]===two(t[i+1]-t[i])*w[i+1],"transition");
    ok(w[i]>=scale*a[i],"score");
  }
  function cut(b){
    // Minimize 2^(bt) W using b = 0 or 1/16.
    const key=w.map((v,i)=>b?v**16n*two(t[i]):v);
    let j=0;
    for(let i=1;i<=N;i++) if(key[i]<key[j]) j=i;
    for(let i=0;i<=N;i++) if(i!==j) {
      const d=t[j]-t[i], k=j-i;
      if(i<j) {
        ok(two((16-b)*d)>three(16*k),"strict reverse prefix"); ++checks;
      } else {
        ok(two((16-b)*(-d))<three(16*(-k)),"future barrier"); ++heads;
      }
    }
    return j;
  }
  const j=cut(0), r=cut(1);
  if(j!==r) ++changed;
  ok(r<=j,"tilted order");
  ok(3n*(w[j]-scale*a[j])<=BigInt(N-j)*scale,"root width");
  const key=[a[N],j,bits(w[j])].join("/");
  if(!lattice.has(key)) lattice.set(key,{w:w[j],v:new Set()});
  const row=lattice.get(key);
  ok(row.w===w[j],"one value per octave");
  row.v.add(a[j]);
  ok(row.v.size<=1+Math.floor((N-j)/3),"shell count");
  ++paths;
}
console.log({paths,strictPrefixes:checks,futureTests:heads,differentCuts:changed,shells:lattice.size});

// At depth k use one root per unit class mod 3^k. Last nonunits are
// allowed. Keep the geometric tail outside total cost 6k separate.
let words=0, bins=0;
for(let k=1;k<=6;k++){
  const L=6*k, A=three(k), cap=two(L);
  for(let u=1n;u<A;u++) if(u%3n){
    ++roots;
    const sets=new Map();
    function extend(x,i,t,f){
      if(i===k){
        if(!sets.has(t)) sets.set(t,new Set());
        const bucket=sets.get(t);
        ok(!bucket.has(x),"deterministic recovery");
        ok(3n*A*x<=3n*two(t)*u && 3n*two(t)*u<=3n*A*x+BigInt(k)*two(t),"endpoint width");
        bucket.add(x); ++words; return;
      }
      if(x%3n===0n) return;
      let y=x;
      for(let h=1;t+h+(k-i-1)<=L;h++){
        y*=2n;
        if(y%3n===1n && two(t+h)>3n*f) extend((y-1n)/3n,i+1,t+h,3n*f);
      }
    }
    extend(u,0,0,1n);
    let mass=0n;
    for(const [t,set] of sets){
      const n=BigInt(set.size);
      ok(3n*A*(n-1n)<=BigInt(k)*two(t),"single duration");
      mass+=A*n*two(L-t); ++bins;
    }
    ok(3n*mass<=BigInt(L*(3+k))*cap,"truncated first moment");
    // C(t-1,k-1) <= 4^k (4/3)^(t-k). With t>=6k,
    // 3^k 2^-t C(t-1,k-1) <= 9^k (2/3)^t.
    ok(9n**BigInt(k)*two(L)<three(L),"tail below one");
  }
}
console.log({roots,strictWords:words,nonemptyBins:bins});

// Numerical cross-check of the optimizer, separate from integer assertions.
const log=Math.log2, th=log(3), P=s=>th*(s-1)-log(2**s-1);
const H=q=>q*log(q)-(q-1)*log(q-1);
let points=0;
for(let p=0;p<=50;p++){
  const c=(th-1)*p/50;
  let a=th-1,b=1;
  for(let it=0;it<60;it++){
    const s=(a+b)/2;
    if(P(s)>c*s) a=s; else b=s;
  }
  const s=(a+b)/2,q=1/(1-2**(-s));
  ok(q>=2-1e-10 && q<=3+1e-10,"mean cost");
  ok(Math.abs(H(q)-th-s*(q-th)-P(s))<1e-10,"entropy transform");
  for(let l=0;l<=40;l++){
    const lambda=c ? (l/41)/c : l/10;
    const u=(1+lambda*(q-th))/(q-th+c);
    const k=u-lambda;
    ok(k>0 && Math.abs(c*u+k*(q-th)-1)<1e-10,"budget");
    ok(Math.abs(k*(H(q)-th)-s*(1-c*lambda))<1e-10,"count exponent");
    for(let n=1;n<100;n++){
      const d=n/100;
      ok(d*(1-c*u)+P(d)*k>=s*(1-c*lambda)-1e-10,"tangent");
      ++points;
    }
  }
}
console.log({tangents:points});
