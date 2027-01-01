"use strict";
// node collatz/checks/reciprocal-law.js
// Gains and marks use denominator 2^t. No assumption about an escaping root.
const insist = ok => {if (!ok) throw Error("identity failed")};
const T = x => x%2n ? (3n*x+1n)/2n : x/2n;
const H=36, power=Array.from({length:H+1},(_,i)=>3n**BigInt(i));
const strict=Array.from({length:H+1},(_,t)=>power.map(q =>
  q**16n < (1n << BigInt(15*t))));  // g < 2^(-t/16)

// Build affine numerators in forward order and test remaining suffixes.
function forward(v,t){
  const list=[];
  function visit(i,j,P) {
    if(i<t) {
      visit(i+1,j,P);
      visit(i+1,j+1,3n*P+(1n<<BigInt(i)));
      return;
    }
    const N=(v<<BigInt(t))-P;
    if(N<=0n || N%power[j]) return;
    const x=N/power[j];
    let u=x,q=power[j];
    for(let r=t;r>0;r--) {
      if((1n<<BigInt(15*r))<=q**16n) return;
      if(u%2n) q/=3n;
      u=T(u);
    }
    insist(u===v && q===1n);
    list.push([x,j].join("/"));
  }
  visit(0,0,0n);
  return list.sort().join(" ");
}

function layers(v){
  let row=[{x:v,j:0,loss:0n,last:false}], den=1n;
  const intervals=[[0,256],[0,1],[1,8],[8,16],[16,32],[32,64],[64,256]];
  const zeros=()=>Array(H+1).fill(0n);
  const clips=intervals.map(()=>({total:zeros(),stopped:zeros(),old:zeros(),errors:0n}));
  let peak=0, seen=0;
  for(let t=0;t<=H;t++) {
    if(t<=11) insist(row.map(a=>[a.x,a.j].join("/")).sort().join(" ")===forward(v,t));
    seen+=row.length;
    const next=[], cells=intervals.map(zeros);
    for(const c of clips)for(let j=0;j<=t;j++){c.total[j]*=2n;c.stopped[j]*=2n;}
    const marks=new Set();
    for(const {x,j,loss,last} of row){
      const q=power[j], mark=q*x;
      insist(mark+loss===v*den && !marks.has(j+"/"+mark));
      marks.add(j+"/"+mark);
      for(let i=0;i<intervals.length;i++){
        const [lo,hi]=intervals[i].map(BigInt);
        if(lo*den<=16n*loss && 16n*loss<hi*den){
          cells[i][j]+=q;
          if(last || !t) clips[i].stopped[j]+=q;
        }
      }
      if(t===H) continue;
      insist(strict[t+1][j]);
      next.push({x:2n*x,j,loss:2n*loss,last:false});
      if(x%3n===2n && strict[t+1][j+1])
        next.push({x:(2n*x-1n)/3n,j:j+1,loss:2n*loss+q,last:true});
    }
    for(let i=0;i<intervals.length;i++){
      const c=clips[i];
      let mass=0n;
      c.errors*=2n;
      for(let j=0;j<=t;j++){
        const now=cells[i][j];
        mass+=now; c.total[j]+=now;
        c.errors+=now-c.old[j]-(j?c.old[j-1]:0n);
        insist(2n*c.stopped[j]===c.total[j]+now);
        const width=BigInt(intervals[i][1]-intervals[i][0]);
        insist(16n*now<=width*den+16n*power[j]);
      }
      insist(c.errors===mass);
      c.old=cells[i];
    }
    insist(clips.slice(1).reduce((a,c)=>a+c.errors,0n)===clips[0].errors);
    peak=Math.max(peak,row.length);
    den*=2n; row=next;
  }
  console.log(String(v),seen,peak,clips.map(c=>String(c.errors)).join(","));
}
console.log("root, cumulative nodes, peak width, mass numerators (total then 6 bins, denominator 2^36)");
for(const v of [3n,5n,11n,41n,77n,199n,1457n]) layers(v);

// Freeze the product at the first visit to 1. Back-propagate an
// artificial terminal value of one and check the local identities.
let moves=0,pairs=0;
for(const start of [27n,97n,871n,6171n,77031n,837799n]){
  const path=[];
  for(let x=start;x!==1n;x=T(x)){insist(path.length<1000);path.push(x);}
  const jumps=[];
  let n=1n,d=1n;
  for(let i=path.length-1;i>=0;i--){
    const x=path[i], y=T(x);
    if(x%2n===0n) continue;
    insist(y%3n!==0n);
    // Z(Tx)-Z(x) = Z(Tx)/(2Tx). Check by cross multiplication.
    const N=n*3n*x,D=d*(3n*x+1n),jump=n*D-N*d,base=D*d;
    insist(jump*2n*y===n*D);
    if(jumps.length) {
      const [a,b]=jumps[jumps.length-1];
      insist(3n*a*base>=2n*jump*b);
      pairs++;
    }
    jumps.push([jump,base]);
    n=N;d=D;moves++;
  }
}
console.log("odd increments, adjacent comparisons",moves,pairs);

let branches=0;
for(let v=1n;v<=10000n;v+=2n){
  if(v%3n===0n) continue;
  const k=v%3n===1n?1n:2n, m=4n**k, w=m*v+(m-1n)/3n;
  insist(w%3n!==0n && w%2n===1n && T(w)===m*T(v));
  // Normalize Z(Tv)=1, so Z(w)-Z(v)=(m-1)/(2m Tv).
  insist(3n*w*(3n*v+1n)-3n*v*(3n*w+1n)===(m-1n)*2n*T(v));
  branches++;
}
console.log("alternative unit predecessors",branches);
