"use strict";
// node collatz/checks/rotation.js
// All comparisons below are integer comparisons, including rational tests.
function check(ok,s) { if(!ok) throw Error(s); }
const pairs=[[2,1],[3,2],[8,5],[19,12],[65,41],[84,53],[485,306],[1054,665]];
for(const [p,q] of pairs) {
  let a=p,b=q;
  while(b) [a,b]=[b,a%b];
  const z=3n**BigInt(q*q);
  check(a===1 && 2n**BigInt(p*q-1)<z && z<2n**BigInt(p*q+1),"approximation");
}
function assess(D,f) {
  const A=b=>f(3*b+1), C=b=>f(3*b+2);
  const err=b=>A(b)!==C(b);
  const boundary=k=>C(k-1)!==C(k);
  let K=0, zeros=0, thirds=0;
  for(let b=D;b<=6*D;b++) {
    K+=Number(err(b));
    if(b<2*D && !C(b)) ++zeros;
  }
  // The profiles can change only at multiples of 1/3 in the t coordinate.
  for(let s=3*D;s<6*D;s++) {
    const b=Math.floor(s/3), a=Math.floor(s/(s<4*D?2:4));
    if(C(a)!==C(b)) ++thirds;
  }
  check(thirds<=12*K,"rotation length");
  const m=Math.min(zeros,D-zeros), rare=zeros<=D-zeros?0:1;
  let runs=0, short=0;
  for(let k=D;k<2*D;k++) if(C(k)===rare && (k===D || boundary(k))) ++runs;
  let L=0; for(let i=m;i;i=Math.floor(i/2)) ++L;
  const endpoints=new Set(), visited=new Set();
  for(let k=D+1;k<=2*D;k++) if(boundary(k)) {
    if(m>0 && k%2**L!==0) ++short;
    let j=3*k, ok=!(err(k)||err(2*k)||err(2*k-1));
    while(ok && j>2*D) {
      if(err(Math.floor(j/2))||err(j%2?j:j-1)) {ok=false;break;}
      check(!(j%2),"odd boundary"); j/=2;
    }
    if(!ok) {endpoints.add(k);continue;}
    check(j>D && boundary(j) && !visited.has(j),"transition");
    visited.add(j);
  }
  check(endpoints.size<=11*K && short<=L*endpoints.size,"boundary cost");
  if(m) {
    check(K>0 && runs<=short+2 && runs<=13*K*L,"run count");
    for(const [,q] of pairs)
      check(q<=312*K*L || m<=32*K*q,"rotation bound");
  }
  return [K,m,runs,thirds];
}
// Every binary labeling obeying the interior equalities in Note 071,
// for small D. Fixing one component to zero removes complementation.
let count=0;
for(let D=1;D<=4;D++) {
  const parent=Array.from({length:18*D+3},(_,i)=>i);
  function root(i) { while(i!==parent[i]) i=parent[i]; return i; }
  const join=(x,y)=>{parent[root(x)]=root(y);};
  for(let b=D;b<=3*D;b++) {
    join(3*b+1,6*b+2);
    if(2*b+1<=6*D) join(3*b+2,6*b+4);
    if(3*b<=6*D) {
      join(6*b+1,9*b+2);
      if(3*b+2<=6*D) join(6*b+5,9*b+8);
    }
  }
  const ids=new Map();
  for(let b=D;b<=6*D;b++) for(let x of [3*b+1,3*b+2])
    if(!ids.has(root(x))) ids.set(root(x),ids.size);
  check(ids.size<=20,"enumeration size");
  for(let j=0;j<2**(ids.size-1);j++) {
    assess(D,x=>(j>>ids.get(root(x)))&1);
    ++count;
  }
}
console.log("labelings up to complement",count);
// An eventually invariant control, with the single defect at 5.
const answers=new Map([[1,0],[5,1]]);
function visit5(n) {
  const path=[];
  while(!answers.has(n)) {
    path.push(n);
    check(Number.isSafeInteger(3*n+1) && path.length<5000,"orbit limit");
    n=n%2?(3*n+1)/2:n/2;
  }
  for(const x of path) answers.set(x,answers.get(n));
  return answers.get(n);
}
console.log("visit5: D K m runs thirds");
for(const D of [128,1024,8192]) console.log(D,...assess(D,visit5));
