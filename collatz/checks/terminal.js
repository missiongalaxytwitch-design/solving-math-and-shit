"use strict";
// Integer comparisons and a separate count of the lists in Note 154.
const ok=b=>{if(!b)throw Error("comparison failed");};
const h={228:280,229:183,230:178,231:171,233:161,236:154};
const H=i=>Math.max(0,...Object.keys(h).filter(j=>+j>=i).map(j=>h[j]));
// One-run list length vectors, including all divisors of a shift.
function inventory(N,f,w,D){
  const top=N+1+w, divs=[], endings=[];
  for(let t=0;t<=top;t++){
    divs[t]=[];endings[t]=[];
    for(let a=2;a<=t+1;a++){
      if(t%a===0)divs[t].push([a,200*t-317*t/a]);
      for(let k=1;(k-1)*a<t;k++)endings[t].push(k*(200*a-317));
    }
    endings[t].sort((a,b)=>a-b);
  }
  function count(t,p,end,credit){
    const b=credit-200*D[p];
    if(t<=0 || b<=83)return 0;
    const costs=endings[t];
    let lo=0,hi=costs.length;
    while(lo<hi){
      const x=(lo+hi)>>1;
      if(costs[x]<b)lo=x+1;else hi=x;
    }
    if(p===end)return lo;
    let total=lo;
    for(let s=2;s<t;s++)for(const entry of divs[s]){
      const c=entry[1];
      if(c>=b)continue;
      total+=count(t-s,p+1,end,credit-c);
      if(p+2<=end)for(let v=1;v<t-s;v++)
        total+=count(t-s-v,p+2,end,credit-c+117*v);
    }
    return total;
  }
  if(D.length===9){
    let dd=0,ddd=0,dud=0,empty=0,direct=0,reverse=0,prior=0;
    let before=Infinity,maxTab=0;
    const limits=[15,65,83,98,112,126,187],bands=Array(6).fill(0);
    for(let m=f;m<top;m++){
      const M=top-m, start=ddd+dud;
      // A separating rise after two falls uses any earlier DD.
      for(let r=f;r<=Math.min(m,N);r++){
        for(let i=2;i<M;i++)for(const [a,x] of divs[i]){
          if(x>=117*r-200*D[2])continue;
          for(let s=2;i+s<M;s++)for(const [b,y] of divs[s]){
            if(r<m){
              if(x+y<117*m-200*D[4])++dud;
              continue;
            }
            if(a===b || x+y>=117*m-200*D[3])continue;
            ++dd;
            for(let t=2;i+s+t<M;t++)for(const [c,z] of divs[t]){
              if(c!==b && x+y+z<117*m-200*D[4])++ddd;
            }
          }
        }
      }
      if(start<ddd+dud)before=Math.min(before,m);
      if(m<=N)empty+=count(M,2,4,117*m);
      if(prior || start<ddd+dud)direct+=count(M,5,8,117*m);
      if(m>14){
        const size=count(M,6,8,117*m);
        reverse+=size;
        bands[limits.findIndex(x=>x>m)-1]+=size;
      }
      maxTab=Math.max(maxTab,prior+ddd+dud-start);prior=dd;
    }

    console.log({dd,ddd,dud,empty,direct,reverse,bands,maxTab,before});
    ok(before===14 && maxTab===3699119);
    ok(dd===1600226 && ddd===47399319 && dud===105920325);
    ok(empty===193156706 && direct===3768334086 && reverse===69647295);
    ok(bands.join(",")==="12148816,11537228,11435578,11758362,11415064,11352247");
  }
}
const offsets=[0,0,0,0,7,7,17,24,29];
for(let p=2;p<=8;p++)ok(H(237-p)>=154+offsets[p]);
ok(317*154-815<=200*H(228) && 200*154+117*186-83*5<=200*H(228));
h[237]=154;
Object.assign(h,{238:103,239:98,240:93,241:87,242:82,243:78});
for(const [j,c] of [[249,[77,77,77,77,78,82,87,93,98,103,154]],
                    [247,[77,77,78,82,87,93,98,103,154]]])
  c.forEach((v,i)=>ok(Math.max(77,H(j-i-2))>=v));
inventory(154,1,32,offsets);

// Opening length, odd quotient, odd departures at cut, run count, bit length.
// The first ten are from the direct pass. The remainder are from reverse lookup.
const cases=[
  [80,"11246114048063616482353",162,11,203],
  [36,"311639240922705397972298039589616723",166,11,216],
  [79,"33738342144190849447059",161,11,203],
  [24,"510528609025653538718073220952365412887",165,11,216],
  [23,"1531585827076960616154219662857096238661",164,11,216],
  [44,"178926901684126773939933445600967",159,10,203],
  [43,"536780705052380321819800336802901",158,10,203],
  [48,"39754250053738287770706256012735",167,9,221],
  [47,"39754250053738287770706256012735",167,9,221],
  [42,"4160899010568526402971265292636435",157,10,199],
  [78,"41954042822375494326571",167,10,220],
  [77,"41954042822375494326571",167,10,220],
  [77,"125862128467126482979713",166,10,220],
  [15,"235662320463350416125361466915031558581251",148,9,185],
  [14,"706986961390051248376084400745094675743753",147,9,185],
  [13,"2120960884170153745128253202235284027231259",146,9,185],
  [81,"5466625915439087160397",163,10,204],
  [34,"232729865414780899801465636121680967",154,9,199],
  [33,"232729865414780899801465636121680967",154,9,199],
  [8,"26737840544791265134226188266634822249129781",152,11,196],
  [9,"26737840544791265134226188266634822249129781",152,11,196],
  [50,"2429733159409507364034481950779",176,11,228],
  [49,"7289199478228522092103445852337",175,11,228],
  [49,"2429733159409507364034481950779",176,11,228],
  [48,"21867598434685566276310337557011",174,11,228],
  [48,"7289199478228522092103445852337",175,11,228],
  [47,"21867598434685566276310337557011",174,11,228],
  [47,"65602795304056698828931012671033",173,11,228],
  [46,"196808385912170096486793038013099",172,11,228],
  [46,"65602795304056698828931012671033",173,11,228]
];
const riseTotals=[];
function trace([h,z,when,runs,bits]){
  const D=BigInt(z),X=D<<BigInt(h);
  ok((D&1n)===1n && X<=2n**154n);
  let x=2n*X-1n,odds=0,steps=0,cut=false,last=0,p=0,rises=0;
  while(x!==1n){
    ok(steps<50000);
    x=3n*x+1n; ++odds; ++steps;
    let a=0;
    while(x%2n===0n){x/=2n;++a;++steps;}
    if(a!==last)++p;
    if(a===1)++rises;
    last=a;
    if(!cut && p>=9 && last>1 && (3n*x+1n)%4n===2n){
      const y=(x+1n)/2n;
      ok(odds===when && p===runs && y.toString(2).length===bits && y<2n**280n);
      riseTotals.push(rises);
      cut=true;
    }
  }
  ok(cut);
  return [odds,steps];
}
ok(cases.length===30 && new Set(cases.map(a=>a[0]+"/"+a[1])).size===30);
const times=cases.map(trace);
ok(Math.max(...times.map(a=>a[0]))===916 && Math.max(...times.map(a=>a[1]))===2523);
console.log("All 30 reached 1. Odd departures and original step counts:");
console.log(JSON.stringify(times));
ok(Math.min(...riseTotals)===120 && Math.max(...riseTotals)===165);
console.log('Rising steps at the boundary:',JSON.stringify(riseTotals));
