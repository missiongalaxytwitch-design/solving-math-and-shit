"use strict";
// node collatz/checks/ordered.js
// A nonsymmetric array invisible to binary cuts. Both arrays have
// diagonal zero. Only off-diagonal comparisons are being modeled.
const u=[[0,2,2],[2,0,2],[2,2,0]];
const v=[[0,3,1],[1,0,3],[3,1,0]];
function check(p,msg) { if(!p) throw Error(msg); }
function cut(a,m) {
  let n=0;
  for(let i=0;i<3;i++) for(let j=0;j<3;j++)
    if((m>>i&1) && !(m>>j&1)) n+=a[i][j];
  return n;
}
for(let m=0;m<8;m++) check(cut(u,m)===cut(v,m),"binary cut");
check(u[0][1]!==v[0][1],"distinct arrays");
let strings=0, intervals=0;
for(let n=1;n<=10;n++) {
  const a=new Uint8Array(n);
  for(let j=0;j<3**n;j++) {
    let q=j,N=0;
    for(let k=0;k<n;k++) {
      a[k]=q%3; q=Math.floor(q/3);
      if(k && a[k]!==a[k-1]) ++N;
    }
    const loss=N-Number(a[0]!==a[n-1]);
    ++strings;
    for(let k=0;k<n;k++) {
      let fwd=0,rev=0;
      for(let l=k+1;l<n;l++) {
        fwd+=Number(a[l-1]===0 && a[l]===1);
        rev+=Number(a[l-1]===1 && a[l]===0);
        check(Math.abs(fwd-Number(a[k]===0 && a[l]===1))<=loss,"forward");
        check(Math.abs(rev-Number(a[l]===0 && a[k]===1))<=loss,"reverse");
        ++intervals;
      }
    }
  }
}
console.log("strings",strings,"intervals in each direction",intervals);
