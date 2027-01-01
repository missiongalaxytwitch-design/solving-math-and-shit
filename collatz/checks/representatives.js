"use strict";
// node collatz/checks/representatives.js
// BigInt only. The proxy algorithm does not need to know how the
// original path ends. The comparison experiment checks that separately.
function check(v,s) { if(!v) throw Error(s); }
const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
const power=x=>x**16n;
function head(x) {
  let z=x, best=power(x);
  for(let w=2n;w<best;w*=2n) {
    x=T(x);
    const score=w*power(x);
    if(score<best) { best=score; z=x; }
    if(x===1n) break;
  }
  return z;
}
function under(x,K) {
  for(let i=0n;i<K && x<=K;i++) {
    if(x===1n) return true;
    x=T(x);
  }
  return false;
}
function proxy(x,K) { return under(head(x),K); }

// Independent finite oracle for the samples: follow the whole path to 1.
// If the guard trips, abort instead of inferring a counterexample.
function reference(x) {
  const seq=[x];
  while(x!==1n) {
    check(seq.length<5000,"orbit limit");
    x=T(x); seq.push(x);
  }
  let best=seq.length-1;
  for(let j=best-1;j>=0;j--)
    if(power(seq[j])<=(power(seq[best])<<BigInt(best-j))) best=j;
  const z=seq[best];
  let peak=z;
  for(let j=best;j<seq.length;j++) if(seq[j]>peak) peak=seq[j];
  return {z,peak};
}
function sample(m) {
  const Y=2**m;
  const caps=[BigInt(m),BigInt(m*m),BigInt(Y)];
  const rows=caps.map(()=>[0,0,0]);
  let distinct=0;
  for(let k=Y;k<2*Y;k++) {
    const reps=[];
    for(const x of [BigInt(k),3n*BigInt(k)]) {
      const z=head(x), ref=reference(x);
      check(z===ref.z && head(z)===z,"minimum");
      check(head(2n*x)===z,"halving");
      for(const K of caps) check(under(z,K)===(ref.peak<=K),"cap");
      reps.push(ref);
    }
    if(reps[0].z!==reps[1].z) ++distinct;
    for(let j=0;j<caps.length;j++) {
      const a=reps[0].peak<=caps[j], b=reps[1].peak<=caps[j];
      if(a!==b) ++rows[j][a?0:1];
      if(!a && !b) ++rows[j][2];
    }
  }
  for(let j=0;j<caps.length;j++) {
    check(rows[j][0]+rows[j][1]<=distinct,"cut");
    console.log(Y,distinct,String(caps[j]),...rows[j]);
  }
}
console.log("Y differentHeads K originalOnly tripleOnly bothRejected");
for(const m of [8,12]) sample(m);
// Deliberately nonrandom. These 54 heads are from Note 049.
const witnesses=[
  704623n,  3542887n,  6355687n,  9533531n,  10386151n,  10725223n,
  12600767n,  13348351n,  13421671n,  14062459n,  15820267n,  16497899n,
  18901151n,  19504127n,  19925503n,  28351727n,  29921759n,  35184731n,
  37869727n,  39582823n,  40075007n,  42293455n,  43587199n,  44481895n,
  46436255n,  46912975n,  47283767n,  53433343n,  53823983n,  53911711n,
  55644487n,  56703455n,  59338495n,  59374235n,  59843519n,  60356327n,
  63791387n,  64040575n,  66117247n,  70369463n,  86246267n,  91140127n,
  95592191n,  132022271n,  136710191n,  246975647n,  338644991n,  365477167n,
  443015807n,  587766271n,  588488447n,  1053475327n,  1968165887n,  5606939647n
];
console.log('chosen differentHeads K originalOnly tripleOnly bothRejected bothPass');
for(const K of [64n,10000000n,1000000000n,10000000000000n]) {
  const count=[0,0,0,0];
  let different=0;
  for(const x of witnesses) {
    const a=reference(x), b=reference(3n*x);
    check(head(x)===x && a.z===x && b.z===head(3n*x),"witness");
    const u=proxy(x,K), v=proxy(3n*x,K);
    check(u===(a.peak<=K) && v===(b.peak<=K),"pair");
    if(a.z!==b.z) ++different;
    ++count[u?(v?3:0):(v?1:2)];
  }
  console.log("chosen",different,String(K),...count);
}
