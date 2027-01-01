"use strict";
// Run with node collatz/checks/reach.js. Each witness stands on its own.
const witnesses = [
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
function check(ok,label) { if (!ok) throw Error(label); }
function replay(x) {
  const threshold=x**16n;
  let z=x, t=0n;
  while(z!==1n && t<2048n) {
    z=z%2n ? (3n*z+1n)/2n : z/2n;
    t++;
    check((z**16n<<t)>=threshold,"earlier minimum "+x);
  }
  check(z===1n, "timeout");
  return Number(t);
}
const seen=new Set();
let longest=0;
for(const x of witnesses) {
  check(x>1n && x%3n && x%4n===3n,"class");
  seen.add(Number(x%81n));
  longest=Math.max(longest,replay(x));
}
for(let r=1;r<81;r++)check(seen.has(r)===(r%3!==0),"missing residue "+r);
console.log("distinct unit classes mod 81",seen.size,"longest replay",longest);

// Check both rise tests when their terminal congruences are met.
let first=0,second=0;
for(const y of witnesses) {
  if([2n,8n].includes(y%9n)) {
    const x=(2n*y-1n)/3n;
    check(x%3n && (3n*x+1n)/2n===y && x<y,"one");
    replay(x);
    first++;
  }
  if([13n,22n].includes(y%27n)) {
    const x=(8n*y-5n)/9n, m=(3n*x+1n)/2n;
    check(x%3n && m%2n && (3n*m+1n)/2n===2n*y && x<y,"three");
    check(m**16n>4n*y**16n,"earliest");
    replay(x);
    second++;
  }
}
check(first===18 && second===6,"rise classes");
check(3n**16n>2n**25n && 3n**16n<2n**30n,"score signs");
console.log("one-step rises",first,"three-step rises",second);
