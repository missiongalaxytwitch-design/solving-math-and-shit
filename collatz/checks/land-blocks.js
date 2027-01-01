// node collatz/checks/land-blocks.js
// Deterministic witness search and independent replay. The prefix routine is
// adapted from steer.js. Its greedy length is used only for this example.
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
function construct(R) {
  const initial=Array.from({length:2**R},(_,i)=>({p:0,a:BigInt(i)}));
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
  // Pad minimally to an exact half odd departures.
  const p=Math.max(rows[0].p,t-rows[0].p);
  while(t<2*p)take(Number(rows[0].a&1n)^Number(rows[0].p<p));
  const B=rows[0].a;
  assert.equal(rows[0].p,p);
  assert(0n<B && B<pow(p));
  return {m:t,p,r:word,B};
}

// Seek one common prefix and six lifts landing at different targets.
// X=2^(m+18), each lift v lies in [2^18,2^19).
const R=12,W=2**R,M=7n,lo=2**18;
const {m,p,r,B}=construct(R),q=pow(p),X=two(m+18);
console.log({m,p,r,B,X,W});
const left=new Set(["1","5","7","1c","5c","7c"]);
const chunk=Array.from({length:4096},(_,i)=>{
  let x=BigInt(i),k=0;
  for(let j=0;j<12;j++){k+=Number(x&1n); x=step(x);}
  return [x,k];
});
for(let v=lo;v<2*lo && left.size;v++) {
  const n=r+two(m)*BigInt(v), y=B+q*BigInt(v);
  // A shortcut can at most halve its input. Skip whole safe chunks.
  let x=y,t=0,h=0;
  while(x>two(12)*M && t<4096) {
    const [z,k]=chunk[Number(x&4095n)];
    x=(x>>12n)*pow(k)+z;
    t+=12; h+=k;
  }
  while((x>M || !(x&1n)) && t<4096) {
    h+=Number(x&1n); x=step(x); t++;
  }
  const a=x,N=m+t,J=p+h;
  // A narrower integer subinterval of the window (5) for X and M.
  const key=String(a)+(J>=805 && J<=839?"c":"");
  if(!left.has(key))continue;
  if(4n*two(N)*a<5n*X*pow(J) || 4n*two(N)*a>7n*X*pow(J))continue;
  // Require the final halvings from z, and a strict coefficient path
  // to z. Verify the strict inequality with integer powers.
  let z=a,d=0;
  while(z<64n*M){z*=2n;d++;}
  const path=[];
  x=y;
  for(let i=0;i<t-d;i++){path.push(x);x=step(x);}
  if(x!==z)continue;
  let k=0,ok=true;
  for(let i=1;i<=path.length;i++) {
    k+=Number(path[path.length-i]&1n);
    if(pow(16*k)>=two(15*i)){ok=false;break;}
  }
  if(!ok)continue;
  assert.equal(k,h);
  assert(n>=X && n+BigInt(W)<=2n*X);
  for(let i=0;i<W;i++) {
    // Independent ordinary Collatz, including the extra step on odd.
    let u=n+BigInt(i),j=0;
    for(let b=0;b<N+J;b++) {
      assert(u>a);
      if(b===m+p){assert.equal(u,y);assert.equal(j,p);}
      if(u%2n===0n)u/=2n;
      else {assert(u>M);j++;u=3n*u+1n;}
    }
    assert.equal(j,J); assert.equal(u,a);
  }
  left.delete(key);
  console.log({a,v,n,z,d,N,J,ordinary:N+J});
}
assert.equal(left.size,0);
