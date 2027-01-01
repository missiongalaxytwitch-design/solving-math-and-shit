"use strict";
// Integer comparisons and a separate count of the lists in Note 150.
const ok=b=>{if(!b)throw Error("comparison failed");};
const h={228:280,229:183,230:178,231:171,233:161,235:154};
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
  let left=0,right=0;
  for(let m=f;m<top;m++){
    const M=top-m;
    if(m>f)right+=count(M,4,7,117*m)+count(M,5,7,117*m);
    if(m>N)continue;
    right+=count(M,2,3,117*m)+count(M,4,7,117*m);
    ++left;
    const b=117*m-200*D[2];
    for(let i=2;i<M;i++)for(const [a,x] of divs[i]){
      if(x>=b)continue;
      ++left;
      for(let l=2;l+i<M;l++)for(const [c,y] of divs[l])
        if(a!==c && x+y<b)left+=2;
    }
  }
  console.log(N,w,left,right);
}
const cases=[
  [132,39,36,[0,0,22,22,29,39,46,51],[132]],
  [103,18,33,[0,0,10,10,56,58,63,68],[103,98,93]]
];
for(const delta of [0,1]){
  for(const [N,f,old,D,values] of cases){
    const w=old+(N===132?6*delta:0);
    const offsets=D.map(x=>x-delta);
    for(const x of values){
      const j=({132:236,103:237,98:238,93:239})[x];
      for(let p=2;p<=7;p++)ok(H(j-p)-x>=offsets[p]);
      ok(200*x+117*(f-1)-83<=200*H(j-2));
      ok(317*x-815<=200*H(j-8));
      ok(200*x+117*(N+w)-332<=200*H(j-8));
      h[j]=x;
    }
    inventory(N,f,w,offsets);
  }
}
for(const [j,N,E,f,A] of [[240,87,41,20,98],[241,82,43,20,93],[242,78,52,15,87]]){
  ok(H(j-2)>=A && 200*N+117*(f-1)-83<=200*A);
  ok(317*N-815<=200*H(j-7) && 317*N+117*E-249<=200*H(j-7));
  h[j]=N;
}
for(const [B,k,n] of [[74,105,6],[77,102,5]]){
  ok(317*B<200*132 && 200*B+117*k-200*n<200*132);
}
const J=261-13;
ok(261-54<=207 && H(J+10-22)>=81 && H(J-10)>=89);
ok(H(J-19)>=183 && 260n*10n**27n<2n**113n);
ok(H(J+5-14)>=93 && H(J-10)>=93);
for(const [j,c] of [[248,[77,77,77,77,78,82,87,93,98,103,132]],
                    [246,[77,77,78,82,87,93,98,103,132]]])
  c.forEach((v,i)=>ok(Math.max(77,H(j-i-2))>=v));
console.log("height and period comparisons pass");

// Alternative using the original last cut 154. The later heights
// already in h can be kept since they are all smaller.
const D154=[0,0,0,0,7,17,24,29];
for(let p=2;p<=7;p++)ok(H(236-p)>=154+D154[p]);
ok(317*154-815<=200*H(228));
ok(200*154+117*(154+36)-332<=200*H(228));
h[236]=154;
for(const [j,c] of [[248,[77,77,77,77,78,82,87,93,98,103,154]],
                    [246,[77,77,78,82,87,93,98,103,154]]])
  c.forEach((v,i)=>ok(Math.max(77,H(j-i-2))>=v));
inventory(154,1,36,D154);
// Use original odd labels to reproduce the two modular candidates.
function trace(h){
  let x=(247184558905118140391400279168077n<<BigInt(h+1))-1n;
  const states=[x],runs=[];
  for(let k=1;k<=5000;k++){
    let a=0;
    x=3n*x+1n;
    while(x%2n===0n){x/=2n;a++;}
    if(!runs.length || runs[runs.length-1][0]!==a)runs.push([a,0]);
    runs[runs.length-1][1]++;
    states.push(x);
    if(runs.length>=8 && a>1 && (3n*x+1n)%4n===2n){
      ok(k===153 && (x+1n)/2n<2n**187n);
      console.log(h,k,String((x+1n)/2n));
      return states;
    }
  }
  throw Error("no cut");
}
const a=trace(42),b=trace(43);
ok(a.findIndex((x,i)=>x===b[i])===44 && a[153]===b[153]);
console.log("original terminal cut and both paths pass");

// Continue independently under the original rule, stopping at first 1.
function finish(n) {
  let odds=0, steps=0;
  while(n>1n){
    ok(steps<10000);
    if(n%2n){ n=3n*n+1n; ++odds; }
    else n/=2n;
    ++steps;
  }
  ok(odds===602);
  console.log("arrival at 1",odds,"odd departures,",steps,"steps");
}
finish(a[0]); finish(b[0]);
