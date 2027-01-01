// node steer.js   -- constructs and replays particular words
// Finite construction uses greedy choices for speed. The general length
// proof uses additional averaging, as explained in Note 160.
"use strict";
const assert = require("node:assert/strict");
const two=n=>1n<<BigInt(n);
const three=[1n];
function pow(n){while(three.length<=n)three.push(3n*three.at(-1));return three[n];}
const step=n=>n&1n?(3n*n+1n)>>1n:n>>1n;
const order=(x,y)=>x.p-y.p || (x.a<y.a?-1:x.a>y.a?1:0);
function next(rows,bit) {
  const a=rows.map(({p,a})=>{
    const n=bit?pow(p)+a:a;
    return {p:p+Number(n&1n),a:step(n)};
  }).sort(order);
  return a.filter((x,i)=>!i || order(a[i-1],x)!==0);
}
const spread=rows=>rows.at(-1).p-rows[0].p;
function construct(R,full) {
  const initial=[];
  for(let p=0;p<=R;p++){
    for(let b=full?-(2**R):1;b<=(full?2**R:2);b++)
      initial.push({p,a:BigInt(b)});
  }
  let rows=initial,word=0n,t=0;
  function take(bit,image=next(rows,bit)) {
    if(bit) word|=two(t);
    rows=image;
    t++;
    if(t>100000)throw Error("demonstration length budget exceeded");
  }
  // Break a tie between next-bit choices by alternating a preference.
  for(let j=0;j<2*R && rows.length>1;j++) {
    const a=next(rows,0),b=next(rows,1);
    if((a.length-b.length || spread(a)-spread(b) || (j%2?1:-1))>0)take(1,b);
    else take(0,a);
  }
  const after=rows.length;
  while(rows.length>1) {
    let pair;
    for(let i=1;i<rows.length;i++) {
      const x=rows[i-1],y=rows[i];
      if(x.p===y.p && (!pair || y.a-x.a<pair[1].a-pair[0].a)) pair=[x,y];
    }
    if(pair) {
      let [x,y]=pair;
      function left(bit){
        const b=Number(x.a&1n)^bit;
        const map=({p,a})=>{
          const z=a+(b?pow(p):0n);
          return {p:p+Number(z&1n),a:step(z)};
        };
        x=map(x);y=map(y);take(b);
      }
      while(x.a!==y.a || x.p!==y.p) {
        assert(x.p===y.p && x.a<y.a);
        const odd=(y.a-x.a)&1n;
        left(0);
        if(odd) {
          while(!((y.a-3n*x.a)&1n)) left(0);
          left(1);
        }
      }
    } else {
      const d=spread(rows);
      let v=0,z=pow(d)-1n;
      while(!(z&1n)){v++;z>>=1n;}
      // The trial suffix is either 0 or 1. Follow it only until the
      // first parity difference, when we can select the direction.
      for(let j=0;;j++) {
        const lo=rows[0],hi=rows.at(-1);
        if((hi.a-lo.a)&1n) {
          take(1-Number(lo.a&1n));
          assert(spread(rows)<d);
          break;
        }
        assert(j<v);
        const bit=Number(!j && (hi.a-lo.a)%two(v+1)===0n);
        const n=rows.length;
        take(bit);
        if(rows.length<n || rows.some((r,i)=>i && r.p===rows[i-1].p))break;
      }
    }
  }
  // Independent replay on two concrete lifts, without merging any paths.
  const final=rows[0];
  for(const high of [0n,1n]) {
    const u=word+two(t)*high;
    for(const {p,a} of initial) {
      let x=pow(p)*u+a,j=p;
      for(let i=0;i<t;i++){
        if(x%2n===0n)x/=2n;
        else {x=(3n*x+1n)/2n;j++;}
      }
      assert.equal(j,final.p);
      assert.equal(x,final.a+pow(final.p)*high);
    }
  }
  const stats={R,full,start:initial.length,after,t,finalExponent:final.p};
  if(R<=8)stats.lowBitsHex=word.toString(16);
  console.log(JSON.stringify(stats));
  return {t,word};
}
for(const r of [1,2,4,6,8,10])construct(r,true);
for(const r of [8,16,32,64,128,256])construct(r,false);

// Make one translation for Note 158 using the two intercepts at R=50.
// Round m upward to allow whole verification chunks.
const ans=construct(50,false);
const m=16*Math.ceil(Math.max(50,ans.t)/16), width=262144;
const factor=pow(10*m-25);
let u=two(m);
for(let j=0;j<ans.t;j++)
  if((factor*u-ans.word)&two(j))u+=two(j);
assert.equal((factor*u-ans.word)%two(ans.t),0n);
console.log("Shift parameter u, hex:",u.toString(16));
const block=16n, mask=(1n<<block)-1n;
const lookup=Array.from({length:65536},(_,a)=>{
  let v=BigInt(a), slope=1n;
  for(let j=0;j<16;j++) {
    if(v&1n){v=(3n*v+1n)>>1n;slope*=3n;}
    else v>>=1n;
  }
  return [slope,v];
});
// Every entry means 2^16 w + a -> slope*w + v.
const h=u<<BigInt(20*m);
function* starts(){for(let i=1;i<=width;i++) yield h+BigInt(i);}
let now=starts();
const counts=[[0,width]];
for(let t=16;t<=21*m;t+=16){
  const next=new Set();
  for(const x of now) {
    const [a,b]=lookup[Number(x&mask)];
    next.add(a*(x>>block)+b);
  }
  now=next;
  if(t<=64 || t===20*m || now.size===1) counts.push([t,now.size]);
  if(now.size===1) break; // all further sites coincide
}
assert.equal(now.size,1);
console.log(JSON.stringify({m,width,counts}));
