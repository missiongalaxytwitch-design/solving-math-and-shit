"use strict";
// node collatz/checks/ceilings.js
// Standard shortcuts. A trajectory hitting a resource limit aborts the run.
function check(v,s) { if(!v) throw Error(s); }
function study(Y) {
  const L=25000*Y, H=132000*Y;
  const memo=new Float64Array(L+1);
  memo[1]=1;
  function peak(x) {
    const path=[];
    while(x>L || memo[x]===0) {
      check(Number.isSafeInteger(3*x+1) && path.length<10000,"orbit guard");
      path.push(x);
      x=x%2?(3*x+1)/2:x/2;
    }
    let h=memo[x];
    while(path.length) {
      x=path.pop();
      h=Math.max(h,x);
      if(x<=L) memo[x]=h;
    }
    return h;
  }
  // First exit from the cap. The zero key denotes a visit to 1.
  // Termination follows from the checked peak computation for both starts.
  const exits=new Map(), groups=new Map();
  function exit(x,h) {
    if(h<=H) return 0;
    for(let j=0;x<=H;j++) {
      check(j<10000 && x!==1,"missing exit");
      x=x%2?(3*x+1)/2:x/2;
    }
    if(exits.has(x)) check(exits.get(x)===h,"peak mismatch");
    exits.set(x,h);
    if(!groups.has(h)) groups.set(h,new Set());
    groups.get(h).add(x);
    return x;
  }
  let sharedExit=0, mergedPeaks=0;
  const caps=[H,2*H,4*H,8*H,16*H,32*H,64*H,128*H];
  const table=caps.map(()=>[0,0,new Set(),new Set(),0,0]);
  const degree=new Map();
  let unequal=0;
  function vertex(u) {
    const h=Math.max(H,u);
    if(!degree.has(h)) degree.set(h,[0,0]);
    return degree.get(h);
  }
  let pairs=0, equalHigh=0, bothDifferent=0, delayed, largest=H;
  for(let v=Y+1;v<=L;v++) if(v%6===5) {
    const a=peak(v), b=peak(3*v);
    check(direct(v)===a && direct(3*v)===b,"replay");
    ++pairs;
    if(Math.max(a,b)<=H) continue;
    largest=Math.max(largest,a,b);
    const u=exit(v,a), w=exit(3*v,b);
    if(u===w) ++sharedExit;
    else if(a===b) ++mergedPeaks;
    vertex(a); vertex(b);
    if(a===b) { ++equalHigh; continue; }
    // Edge 3v -> 3v+1 represents peak(3v) -> peak(v) above H.
    check(Math.max(H,peak(3*v+1))===Math.max(H,a),"test endpoint");
    ++vertex(b)[0]; ++vertex(a)[1];
    if(Math.min(a,b)>H) { ++bothDifferent; if(!delayed) delayed=[v,a,b]; }
    ++unequal;
    for(let i=0;i<caps.length;i++) {
      const cap=caps[i];
      if((a<=cap)===(b<=cap)) continue;
      const t=table[i], k=a<=cap?0:1;
      ++t[k]; t[2+k].add(Math.max(a,b));
      if(Math.min(a,b)>H) ++t[4+k];
    }
  }
  // Replay every pair directly, without cached peaks.
  function direct(x) {
    let top=x;
    for(let j=0;x!==1;j++) {
      check(j<10000 && Number.isSafeInteger(3*x+1),"direct guard");
      x=x%2?(3*x+1)/2:x/2;
      top=Math.max(top,x);
    }
    return top;
  }
  check(unequal===table[0][0]+table[0][1]+bothDifferent,"partition");
  console.log("Y cap pairs equalHigh distinctHigh unequalEdges maximum",Y,H,pairs,equalHigh,bothDifferent,unequal,largest);
  console.log("first delayed v a b",...(delayed||[]));
  console.log("multiplier vOnly tripleOnly peaksTriple peaksV delayedVOnly delayedTripleOnly");
  for(let i=0;i<caps.length;i++) {
    const t=table[i];
    console.log(caps[i]/H,t[0],t[1],t[2].size,t[3].size,t[4],t[5]);
  }
  const high=[...degree].filter(([h])=>h>H);
  high.sort((a,b)=>b[1][0]+b[1][1]-a[1][0]-a[1][1] || a[0]-b[0]);
  check(high.length===groups.size && sharedExit+mergedPeaks===equalHigh,"exit partition");
  console.log("exits sharedExit mergedPeaks",exits.size,sharedExit,mergedPeaks);
  console.log("different high peaks",high.length);
  console.log("peak outgoing incoming exits");
  for(const [h,d] of high.slice(0,4)) console.log(h,...d,groups.get(h).size);
}
study(32);
