"use strict";
// node collatz/checks/popularity.js
// Counts, ranks and discrepancies use exact integer arithmetic.
// Natural logarithms are only for the displayed entropy values.
function check(ok,msg) {if(!ok)throw Error(msg);}
function T(v) {
  check(Number.isSafeInteger(3*v+1),"precision");
  return v%2?(3*v+1)/2:v/2;
}
function entryCounts(R) {
  const X=R*R, memo=new Map(), c=Array(R+1).fill(0);
  for(let x=X;x<2*X;x++) {
    let y=x;
    const a=[];
    while(y>R&&!memo.has(y)){
      check(a.length<5000,"long trace");
      a.push(y); y=T(y);
    }
    const [r,tail]=y<=R?[y,0]:memo.get(y);
    check(a.length+tail<=64*(R.toString(2).length-1),"entrance deadline");
    check(2*r>R&&r<=R,"entry band");
    if(r%3===0){
      let v=x;
      while(v>R){check(v%2===0,"multiple of 3");v/=2;}
      check(v===r,"nonunit");
    }
    let steps=tail;
    while(a.length)memo.set(a.pop(),[r,++steps]);
    if(x%401===0) {
      y=x;
      while(y>R)y=T(y);
      check(y===r,"entry replay");
    }
    c[r]++;
  }
  check(c.reduce((a,b)=>a+b)===X,"octave size");
  return c;
}
function entropy(counts) {
  const n=counts.reduce((a,b)=>a+b,0);
  check(n>0,"empty law");
  let h=0;
  for(const c of counts)if(c)h-=(c/n)*Math.log(c/n);
  return h;
}
function trial(m) {
  const R=2**m,X=R*R,c=entryCounts(R);
  const sites=[];
  let success=0,hit5=0,short=0;
  for(let r=R/2+1;r<=R;r++) {
    let v=r,t=0,five=false;
    while(v!==1) {
      check(t<5000,"path guard");
      if(v===5)five=true;
      v=T(v); t++;
    }
    if(t<=32*m)success+=c[r];
    if(t<=4*m)short+=c[r];
    if(five)hit5+=c[r];
    if(r%3)sites.push({r,c:c[r],five:Number(five)});
  }
  check(success===X,"unexpected deadline failure");
  sites.sort((a,b)=>b.c-a.c||a.r-b.r);
  const n=sites.length,K=sites.reduce((sum,e)=>sum+e.five,0);
  // Max discrepancy across *all* popularity intervals from the
  // unweighted visit-5 fraction on eligible sites. Compare two methods.
  let max=0,min=0,running=0,brute=0;
  for(let i=0;i<n;i++){
    running+=sites[i].five*n-K;
    max=Math.max(max,running);min=Math.min(min,running);
    let acc=0;
    for(let j=i;j<n;j++){
      acc+=sites[j].five*n-K;
      brute=Math.max(brute,Math.abs(acc));
    }
  }
  check(running===0&&max-min===brute,"rank discrepancy");
  const fiveCounts=sites.filter(s=>s.five).map(s=>s.c);
  const q=sites.reduce((a,b)=>a+b.c,0);
  const H=entropy(c),h=entropy(fiveCounts);
  // The eligibility restriction is used only on the second entropy.
  // Report the weight excluded by this restriction.
  console.log(R,X,success,short,n,K,hit5,X-q,brute+"/"+(n*n),
     (Math.log(R)-H).toFixed(6),(H-h).toFixed(6));
}
console.log("R X pass32 pass4 units unitsVisit5 weightVisit5 nonunitWeight rankError deficit gap5");
for(let m=5;m<=9;m++)trial(m);
