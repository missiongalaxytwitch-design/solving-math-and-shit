"use strict";
// node collatz/checks/defects.js
// Weights indexed by z mod 243. Zero is reserved for nonunits.
const h=[
  0,4162,7093,0,3396,3890,0,1609,5754,0,6543,4967,
  0,6182,2705,0,1507,7409,0,3907,11147,0,4786,1902,
  0,1083,9545,0,4550,5462,0,2575,2534,0,1139,3326,
  0,4563,6583,0,4553,2703,0,2115,8112,0,3199,7984,
  0,4264,1821,0,1164,5173,0,3133,7786,0,2192,3920,
  0,1472,4355,0,4262,5720,0,3959,1915,0,1613,10725,
  0,2828,7774,0,8618,2013,0,1000,7718,0,4547,5875,
  0,2613,3557,0,1573,4724,0,7121,5399,0,6899,3381,
  0,1666,7228,0,3063,10151,0,6878,1958,0,1109,12225,
  0,4448,5318,0,2347,2816,0,1090,3706,0,6593,5288,
  0,6572,2475,0,2313,9213,0,2943,7223,0,4370,2323,
  0,1131,6731,0,3220,8979,0,1965,2713,0,1607,4833,
  0,4712,4777,0,3045,1863,0,2331,11845,0,3385,8995,
  0,6326,1682,0,1197,11810,0,3447,7760,0,2790,4234,
  0,2010,4425,0,5983,5551,0,8974,2645,0,1674,7672,
  0,3137,10841,0,5436,1750,0,1381,11816,0,5686,5236,
  0,2855,2802,0,1108,3887,0,5284,5164,0,7990,2050,
  0,2518,10706,0,3293,8005,0,4525,1865,0,1040,6329,
  0,3084,7576,0,2298,3142,0,1219,3968,0,4736,5212,
  0,3722,1834,0,1868,11232,0,3086,10253,0,6623,1835,
  0,1091,9914
];
function check(ok,detail) { if (!ok) throw Error(detail); }
const S=1000000, P=3**5, Q=3**12;
check(h.length===P && h.every((v,i)=>i%3 ? v>=1000 && v<=13000 : v===0),
      "weight range");
const cache=new Map();
function discount(j,E) {
  const key=32*j+E;
  if (cache.has(key)) return cache.get(key);
  const a=2n**BigInt(3*E), b=BigInt(S)**4n*3n**BigInt(3*j);
  let lo=0n,hi=BigInt(S);
  while (hi-lo>1n) {
    const c=(lo+hi)/2n;
    if (c**4n*a<=b) lo=c;
    else hi=c;
  }
  check(lo**4n*a<=b && (lo+1n)**4n*a>b,"discount");
  cache.set(key,Number(lo));
  return Number(lo);
}
let terms=0, maxClock=0, minTerms=Infinity;
// For a fixed input class, extend only words not yet at slope 4/3.
function walk(z,j,E) {
  let total=0;
  for(let e=1;e<=12;e++) {
    const v=z*2**e-1;
    if(v%3 || v%9===0) continue;
    const t=v/3, k=j+1, s=E+e;
    if(3*2**s>=4*3**k) {
      ++terms;
      maxClock=Math.max(maxClock,s);
      check(s<=21 && 2**s<2048*3**k,"slope or clock");
      total+=h[t%P]*discount(k,s);
    } else if(k<7) total+=walk(t,k,s);
  }
  check(Number.isSafeInteger(total),"score range");
  return total;
}
let cases=0, minimum=Infinity, where;
for(let z=1;z<Q;z++) if(z%3) {
  const before=terms;
  const margin=walk(z,0,0)-S*h[z%P];
  check(margin>=0,"weight failed at "+z);
  if(margin<minimum) {minimum=margin; where=z;}
  minTerms=Math.min(terms-before,minTerms);
  ++cases;
}
console.log("classes, terminal words, smallest family, maximum clock",
            cases,terms,minTerms,maxClock);
console.log("minimum scaled margin, attained at",minimum,where);

// Concrete control, with actual starts and checks of both trajectory arms.
function T(x) { return x%2===0 ? x/2 : (3*x+1)/2; }
function family(Y,z0,want5) {
  const leaves=new Set();
  let maxTime=0;
  function emit(z) {
    while (z<=Y) z*=2;
    check(z<=2*Y && z>Y && !leaves.has(z),"duplicate or bad leaf");
    leaves.add(z);
    let x=z, saw5=false, j=0;
    while (x!==8) {
      if(x===5) saw5=true;
      x=T(x); ++j;
      check(x<=2*Y && j<=72*Math.log2(Y),"time or height");
    }
    check(saw5===want5,"wrong label");
    maxTime=Math.max(maxTime,j);
  }
  function branch(z) {
    if (z>Y/2048) {emit(z);return;}
    function extend(x,j,E) {
      for(let e=1;e<=12;e++){
        const num=x*2**e-1;
        if (num%3 || num%9===0) continue;
        const t=num/3;
        check(t>5,"defect reached inside block");
        if(3*2**(E+e)>=4*3**(j+1)) {
          check(t<=Y && t*4>=5*z,"block range");
          branch(t);
        } else if (j+1<7) extend(t,j+1,E+e);
      }
    }
    extend(z,0,0);
  }
  branch(z0);
  return [leaves.size,maxTime];
}
for(const Y of [2**21,2**24,2**27])
  console.log("Y, count/time via 5, count/time avoiding 5",
              Y, ...family(Y,640,true), ...family(Y,512,false));
