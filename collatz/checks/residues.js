"use strict";
// node collatz/checks/residues.js
function check(ok,why){if(!ok)throw Error(why);}
const S=24;
const p2=Array.from({length:S+1},(_,j)=>2**j);
const p3=Array.from({length:S+1},(_,j)=>3**j);
const floor=Array.from({length:S+1},(_,h)=>{
  let j=0;
  while(3n**BigInt(64*j)<2n**BigInt(63*h))j++;
  return j;
});
function inversePower(h,n){
  let r=1;
  for(let i=0;i<h;i++) r=(r+n*(r%2))/2;
  return r;
}
const byDate=Array.from({length:S+1},()=>({all:new Map(),out:new Map(),n:0,u:0,p:0}));
function walk(i,j,b,max,mj,min,lj){
  if(i===S)return;
  const h=i+1;
  for(let bit=0;bit<=1;bit++){
    const p=j+bit;
    if(p<floor[h])continue;
    const B=bit?3*b+p2[i]:b;
    check(Number.isSafeInteger(B),"affine numerator");
    const record=p2[h-max]>p3[p-mj],low=p2[h-min]<p3[p-lj];
    if(record){
      const n=p3[p],raw=(B%n)*inversePower(h,n);
      check(Number.isSafeInteger(raw),"residue product");
      const z=raw%n,d=byDate[h];
      check(d.p===0||d.p===p,"single count at this date");
      d.p=p; d.n++;d.all.set(z,1+(d.all.get(z)||0));
      if(3*p2[h-min]>32*p3[p-lj]){
        check(BigInt(p2[h])<=BigInt(n)*BigInt(h+1)**24n,"terminal limit");
        d.u++;d.out.set(z,1+(d.out.get(z)||0));
      }
    }
    walk(h,p,B,record?h:max,record?p:mj,low?h:min,low?p:lj);
  }
}
walk(0,0,0,0,0,0,0);

// Independent inverse replay at the two maximizing classes for each cutoff.
function replay(z,H){
  const root=BigInt(z)+3n**BigInt(H);
  let sum=0,out=0;
  function extend(y,h,n,top2,top3,low2,low3){
    if(h===H)return;
    for(let e=0;e<=1;e++){
      if(e && y%3n!==2n)continue;
      const child=e?(2n*y-1n)/3n:2n*y;
      const p=n+e,i=h+1;
      if(p2[i]<=p3[p])continue;
      // If R is the full reverse ratio and R_b a previous one,
      // the corresponding forward prefix ratio is R/R_b.
      const changed=power(i,p)<=power(low2,low3);
      let a=top2,b=top3;
      if(p2[i-top2]>p3[p-top3]){a=i;b=p;}
      if(changed){
        sum+=p3[p]*p2[H-i];
        if(3*p2[a]>32*p3[b])out+=p3[p]*p2[H-i];
      }
      extend(child,i,p,a,b,changed?i:low2,changed?p:low3);
    }
  }
  const power=(i,p)=>2n**BigInt(63*i)*3n**BigInt(64*(H-p));
  extend(root,0,0,0,0,0,0);
  return [sum,out];
}

// Sweep at the largest ternary modulus. For S<=24, every earlier
// residue class repeats an integer number of times in this period.
for(const H of [8,16,24]){
  const d=byDate[H],M=p3[d.p];
  const events=byDate.map((v,h)=>[v,h]).filter(([v,h])=>v.n && h<=H);
  const a=events.map(([v,h])=>{
    const n=p3[v.p],factor=n*p2[H-h];
    const all=new Float64Array(n),out=new Float64Array(n);
    for(const [r,c] of v.all)all[r]=factor*c;
    for(const [r,c] of v.out)out[r]=factor*c;
    return {all,out,n};
  });
  let peak=0,peakOut=0,arg=0,argOut=0,sum=0,sumOut=0;
  for(let z=0;z<M;z++){
    let g=0,f=0;
    for(const u of a){g+=u.all[z%u.n];f+=u.out[z%u.n];}
    if(g>peak){peak=g;arg=z;}
    if(f>peakOut){peakOut=f;argOut=z;}
    sum+=g;sumOut+=f;
  }
  const w=events.reduce((s,[v,h])=>s+v.n*p2[H-h],0);
  const u=events.reduce((s,[v,h])=>s+v.u*p2[H-h],0);
  check(Number.isSafeInteger(sum)&&sum===M*w && sumOut===M*u,"mean identity");
  check(replay(arg,H)[0]===peak && replay(argOut,H)[1]===peakOut,"inverse replay");
  console.log("H,modulus,words at H,outside at H",H,M,d.n,d.u);
  console.log("total: mean numerator,peak numerator,first maximizer",w,peak,arg);
  console.log("outside: mean numerator,peak numerator,first maximizer",u,peakOut,argOut);
  console.log("denominator",p2[H]);
}
