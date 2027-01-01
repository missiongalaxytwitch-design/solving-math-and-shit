"use strict";
// Exact arithmetic check of selected modular rows of Note 148.
// No floating point fractions, truncation to 64 bits or diagonal sharing.
// Node.js, no dependencies. See collatz/notes/148-shifted-cuts.md.
function audit(j,N,E,f,w){
  let visits=0, checks=0;
  const J=Math.floor(200*(E-w)/317);
  for(let h=f;h<=N;h+=J+1){
    const M=N+1+w+Math.ceil(117*J/200)-h;
    const base=1n<<BigInt(2*M), mask=base-1n, shift=BigInt(2*M-w-1);
    const unit=1n<<shift,inv=(2n*base+1n)/3n;
    const P=[1n],Q=[1n];
    for(let i=1;i<=h+2*M+1;i++){
      P.push((3n*P[i-1])&mask); Q.push((inv*Q[i-1])&mask);
    }
    // A list is represented by (translation, length, total shift).
    const runs=[];
    for(let b=2;b<=M+1;b++){
      const c=1n-(1n<<BigInt(b-1));
      let r=0n;
      for(let i=1;b*(i-1)<M;i++){
        r=(((r<<BigInt(b))+c)*inv)&mask;
        runs.push({r,n:i,l:b*i,b});
      }
    }
    runs.sort((a,b)=>a.l-b.l);
    const one=new Map(), two=new Map();
    function insert(map,r,n,l,b){
      const target=(-(r*P[n]*Q[h]<<BigInt(M-l)))&mask;
      const list=map.get(target>>shift) || [];
      list.push({target,n,l,b});
      map.set(target>>shift,list);
    }
    insert(two,0n,0,0,0);
    for(const a of runs){
      if(a.l>=M)break;
      insert(one,a.r,a.n,a.l,a.b);
      const k=Q[a.n]<<BigInt(a.l);
      for(const b of runs){
        if(a.l+b.l>=M)break;
        if(a.b!==b.b)insert(two,(a.r+k*b.r)&mask,a.n+b.n,a.l+b.l,b.b);
      }
    }
    function probe(map,y,first){
      visits++;
      const k1=y>>shift, k2=((y-unit)&mask)>>shift;
      for(const key of [k1,k2]){
        const list=map.get(key);
        if(!list)continue;
        for(const x of list){
          if(x.b===first)continue;
          const gap=(y-x.target)&mask;
          if(!gap || gap>unit)continue;
          checks++;
          const delta=P[x.n]<<BigInt(M-x.l);
          if(gap<=delta<<BigInt(M-w-1) && gap%delta===0n)
            throw Error("unexcluded "+[j,h,x.b,first,String(gap/delta)]);
        }
      }
    }
    // Rebuild every list for every opening block. Generate all
    // right runs independently, including overshoots of precision.
    for(let u=0;u<M;u++){
      const c=Q[h+u]<<BigInt(M+u);
      for(const a of runs){
        if(a.b>M-u+1 || a.l-a.b>=M-u)continue;
        const y=(c*a.r)&mask;
        if(u>0)probe(one,y,1);
        probe(two,y,u===0?a.b:1);
        if(a.l+u>=M)continue;
        const d=c*Q[a.n]<<BigInt(a.l);
        for(const b of runs){
          if(b.l-b.b>=M-u-a.l || b.b>M-u-a.l+1)continue;
          probe(u?one:two,(y+d*b.r)&mask,u?1:a.b);
        }
      }
    }
  }
  console.log(j,visits,checks);
}
// Verify that a discarded row really does raise a flag.
let flagged=false;
try { audit(0,280,62,1,49); }
catch (error) {
  if(!error.message.startsWith("unexcluded 0,1,"))throw error;
  flagged=true;
}
if(!flagged)throw Error("missed positive control");
console.log("control flagged");
// Row number, queries, exact candidates in the fractional interval.
for(const r of [[227,183,37,167,37],[228,178,39,176,38],[238,78,52,15,43],[237,82,43,20,40],[236,87,41,20,39],[235,93,42,18,39],[234,98,40,97,36],[233,103,35,88,35],[232,154,63,13,46]])audit(...r);
