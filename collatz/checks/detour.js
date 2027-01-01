"use strict";
// node collatz/checks/detour.js
function check(ok,why) { if (!ok) throw Error(why); }
const B=2n**11n, C=3n**15n, step=B*C;
let r=15n;
while ((r+1n)%B) r+=C;
check(0n<r && r<step && r%18n===15n,"CRT");
const X=[step,r];
function row(m,e,f) {
  const h=2n**e,d=3n**f;
  check(step%d===0n && (r-15n)%d===0n,"division");
  const a=h*(step/d), b=m+h*((r-15n)/d);
  check(a%18n===0n && b%18n===15n && b>0n,"test location");
  check((a>step && b>r)||(a<step && b<r),"excluded original");
  return [a,b];
}
const F=row(159n,24n,13n), P=row(519n,18n,11n), Q=row(-57n,16n,12n);
for (const [a,b] of [P,Q]) check(a<F[0] && b<F[1],"cap");
function plus([a,b]) { return [a,b+1n]; }
function run([a,b],j) {
  for (let i=0;i<j;i++) {
    check(a%2n===0n,"parity changes");
    if (b%2n) { a*=3n; b=3n*b+1n; }
    a/=2n; b/=2n;
  }
  return [a,b];
}
function meet(p,t,q,j) {
  check(t+j<=64,"length");
  const [a,b]=run(p,t), [c,d]=run(q,j);
  check(a===c && b===d,"different sites");
  console.log("meeting",t,j,String(a),String(b));
}
meet(X,1,F,25);
meet(plus(F),35,P,29);
meet(plus(P),28,Q,26);
meet(plus(Q),25,plus(X),9);

// Enumerate every possible positive-time visit of a formal input
// to a cut (A+1)*3^ell-d, allowing the full range 1<=d<=2^ell.
const hits=[];
for (const A of [15,71]) for(let m=15; m<=168; m+=18) {
  let x=m, odds=0;
  for(let j=1;;j++) {
    check(j<10000 && Number.isSafeInteger(3*x+1),"orbit");
    odds+=x%2;
    x=x%2 ? (3*x+1)/2 : x/2;
    for(let ell=0; ;ell++) {
      const diff=(A+1)*3**ell-x;
      if(diff>2**ell) break; // lower endpoint strictly increasing
      if(diff>=1) hits.push([A,m,j,x,ell,diff,odds]);
    }
    if(x===1) break;
  }
}
check(JSON.stringify(hits)==="[[15,159,24,46,1,2,14]]","cut list");
check(16n*2n**24n < 169n*3n**13n,"formal cap");
console.log("formal hits",JSON.stringify(hits));

// A longer detour starting at the cheapest test, for comparison.
const U=[9n*step,9n*r+6n], V=row(195n,10n,4n), W=row(1905n,18n,7n);
check(U[0]<F[0] && U[1]<F[1] && F[0]<V[0] && F[1]<V[1],"cost order");
meet(X,3,U,3);
meet(plus(U),1,V,11);
meet(plus(V),10,W,18);
meet(plus(W),18,plus(X),0);
