"use strict";
// Run with node collatz/checks/abundance.js
function check(v,m) { if (!v) throw Error(m); }
// Outward bounds in units 1/Q via 80 terms of 2 atanh((p-q)/(p+q)).
const Q=10n**20n;
function logRatio(p,q) {
  const x=p-q, y=p+q;
  check(x>=0n && 2n*x<=y,"series range");
  let sum=0n;
  for(let i=1n;i<161n;i+=2n) sum+=2n*Q*(x**i)/(i*y**i);
  check(3n*Q<2n**161n,"remainder");
  return [sum,sum+81n];
}
const [b,B]=logRatio(2n,1n), [c,C]=logRatio(3n,1n);
const l=16n*c*Q/(15n*B), u=16n*C*Q/(15n*b)+1n;
const [a0]=logRatio(l,Q), [,a1]=logRatio(u,Q);
const [v0]=logRatio(Q,u-Q), [,v1]=logRatio(Q,l-Q);
const lower=l*a0+(l-Q)*v0-C*Q;
const upper=u*a1+(u-Q)*v1-c*Q;
// a_c log 2 - log 3 = (log 3)/15
check(lower*15n*10n**10n > 6113265982n*C*Q,"lower");
check(upper*15n*10n**10n < 6113265983n*c*Q,"upper");
console.log("head count exponent in (0.6113265982, 0.6113265983)");

// Use the same 54 candidates as Note 049. Compute the record test anew.
const examples = [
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

function trace(h){
 let x=BigInt(h),w=[],e=0;
 while(x>1n){
   if (x%2n) {w.push(1);x=(3n*x+1n)/2n}
   else {x=x/2n;w[w.length-1]++}
 }
 return w.reverse()
}
let accepted=0, others=[];
for(const h of examples) {
  const path=trace(h);
  let x=1n,t=0n,j=0n,last=0n,peakNum=1n,peakDen=1n;
  for(const e of path) {
    const y=(x<<BigInt(e))-1n;
    check(y%3n===0n && y%9n!==0n,"legality");
    x=y/3n;
    t+=BigInt(e); j++;
    const num=3n**(16n*j),den=1n<<(15n*t);
    if(num*peakDen>peakNum*den) {
      peakNum=num; peakDen=den; last=j;
    }
  }
  check(x===h,"inverse replay");
  if(last===j) accepted++;
  else others.push(String(h));
}
console.log("strict record examples",accepted,"others",others.join(" "));
