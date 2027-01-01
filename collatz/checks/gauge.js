"use strict";
// node collatz/checks/gauge.js
// Small clocks test identities, not the asymptotic probabilities.
function assert(b, name) { if(!b) throw Error(name); }
function iterate(u,t) {
  let j=0;
  for(let i=0;i<t;i++) {
    if(u%2n) {u=3n*u+1n; ++j;}
    u/=2n;
  }
  return [u,j];
}
const pow = (b,n)=>BigInt(b)**BigInt(n);
const shift = n=>pow(2,n);
// Check the congruence predictor for each low word and four blocks.
let checked=0, bounds=0;
for(let j=1;j<=5;j++) for(let c=0n;c<shift(j);c++) {
  const [C,k]=iterate(c,j);
  const q=pow(3,k);
  assert(C>=0n && C<q,"prefix");
  const d=9, D=shift(d);
  for(let b=1n;b<=4n;b++) {
    const seen=new Set();
    for(let i=0n;i<D;i++) {
      const y=q*(b*D+i)+C;
      const [out,h]=iterate(y,d);
      const offset=out*D-y*pow(3,h);
      const mod=q*pow(3,h);
      const left=b*mod;
      assert((D*out-offset-pow(3,h)*C)%mod===0n,"prediction class");
      const predicted=left+out%mod;
      const [full,count]=iterate((b*D+i)*shift(j)+c,j+d);
      assert(out===full && count===k+h,"composition");
      seen.add(h+":"+offset);
      ++checked;
      const [past,ph]=iterate(y-(b+1n)*D*q,d);
      assert(ph===h && past<0n && past===out-left-mod,"negative translate");
      assert(out===predicted,"exact prediction");
      ++bounds;
    }
    assert(seen.size===Number(D),"word recovery");
  }
}
console.log("predictions",checked,"negative translates",bounds);
// Synchronized arms for an octave far above the test horizon.
const m=20, X=shift(m), n=15;
let R=6, ties=0, matches=0, many=0, crossings=0;
const a=Array.from({length:R+1},(_,r)=>pow(3,r).toString(2).length-1);
const B=a[R]+1;
for(let x=X+1n;x<X+shift(n);x+=2n) {
  const arms=[];
  const seen=new Set();
  for(let r=0;r<=R;r++) {
    const q=pow(3,r), scale=shift(a[r]);
    const w=2n*(q*x/(2n*scale))+1n;
    assert(w%2n && (w-1n)*scale<=q*x && (w+1n)*scale>q*x,"rounding");
    assert(!seen.has(w),"separation");
    seen.add(w);
    const rows=[];
    for(let t=B;t<=n;t++) {
      const [u,h]=iterate(w,t-a[r]);
      const lift=x+shift(t);
      const z=2n*(q*lift/(2n*scale))+1n;
      const [v,g]=iterate(z,t-a[r]);
      assert(g===h && v-u===pow(3,r+h),"unused-bit slope");
      rows.push({u,h:r+h});
    }
    arms.push(rows);
  }
  const e=arms[0].findIndex((v,i)=>v.h===arms[R][i].h);
  let aligned=0;
  for(let r=1;r<=R;r++) {
    const A=arms[0], C=arms[r], E=arms[R];
    if(e>=0 && A[0].h<=C[0].h && C[0].h<=E[0].h) {
      assert(C.slice(0,e+1).some((u,i)=>u.h===A[i].h || u.h===E[i].h),"crossing");
      ++crossings;
    }
    if(C.some((u,i)=>u.h===A[i].h)) ++ties;
    const u=A[n-B], v=C[n-B];
    if(u.u===v.u && u.h===v.h) {
      // Scaled scores share the same remaining product.
      const w=2n*(pow(3,r)*x/(2n*shift(a[r])))+1n;
      const numA=pow(3,u.h)*x, denA=shift(n)*u.u;
      const numC=pow(3,v.h-r)*w, denC=shift(n-a[r])*v.u;
      assert(numC*denA*pow(3,r)*x===numA*denC*w*shift(a[r]),"ratio");
      ++aligned;
      ++matches;
    }
  }
  if(aligned>=3) ++many;
}
console.log("bracket tests",crossings,"ties to first",ties,"synchronized pairs",matches,"three or more",many);
