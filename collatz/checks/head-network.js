// node collatz/checks/head-network.js
// A scaled-down experiment. The exact window theorem is asymptotic.
"use strict";
const assert=require("node:assert/strict");
const step=x=>x%2?(3*x+1)/2:x/2;
const R=2**20, limit=2**22;
const head=new Uint32Array(limit), age=new Uint16Array(limit);
head[1]=1;
// Compare x^16 to 2^d y^16 exactly by bit lengths, then directly if close.
function better(y,d,x){
  if(x<=y) return false;
  if(x<2**32){
    const gap=Math.clz32(y)-Math.clz32(x);
    if(d>=16*(gap+1)) return false;
    if(d<=16*(gap-1)) return true;
  }
  return (BigInt(y)**16n<<BigInt(d))<BigInt(x)**16n;
}
// On the finite sample we continue until 1 or a vertex with known suffix.
// The earlier minimizer wins any tie with the suffix.
let arrivals=0, maxSite=1;
const path=[];
function get(x){
  if(x<limit&&head[x]) return head[x];
  let z=x;
  while(z>=limit||!head[z]){
    assert(path.length<5000&&Number.isSafeInteger(3*z+1));
    path.push(z);
    z=step(z);
    if(z>maxSite) maxSite=z;
  }
  let y=head[z],d=age[z];
  while(path.length){
    z=path.pop();
    d++;
    if(!better(y,d,z)){ y=z; d=0; }
    if(z<limit){
      assert(y<=z&&d<65536);
      head[z]=y; age[z]=d; arrivals++;
    }
  }
  return y;
}
// Independent forward computation with the cutoff in the definition.
function direct(x){
  let y=x,score=BigInt(x)**16n;
  for(let t=1;(1n<<BigInt(t))<score;t++){
    x=step(x);assert(Number.isSafeInteger(x));
    const s=BigInt(x)**16n<<BigInt(t);
    if(s<score){y=x;score=s;}
  }
  return y;
}
const nodes=[];
for(let h=1;h<=R;h++) if(h%3 && get(h)===h) nodes.push(h);
console.log("unit heads",nodes.join(","));
for(const h of nodes) assert.equal(direct(h),h);
assert.deepEqual(nodes,[1,704623,837799]);
const weights=nodes.map(()=>nodes.map(()=>0));
let checked=0;
console.log("i, v count, out of range, loops, nonloops, weight per edge in common units");
for(let i=20;i<24;i++){
  const N=2**i, delta=2**(23-i);
  // ceil(sqrt(i))=5 throughout. The common denominator is 5 times 2^23.
  let over=0,loops=0,edges=0,n=0;
  for(let v=N+(5-N%6+6)%6;v<2*N;v+=6){
    const a=get(v),b=get(3*v);
    if(n%8192===0 || (a!==b&&a<=R&&b<=R)){
      assert.equal(a,direct(v)); assert.equal(b,direct(3*v)); checked+=2;
    }
    n++;
    if(a>R||b>R){over++; continue;}
    if(a===b){loops++;continue;}
    const s=nodes.indexOf(a),t=nodes.indexOf(b);
    assert(s>=0&&t>=0);
    weights[s][t]+=delta; edges++;
  }
  assert.equal(over+loops+edges,n);
  console.log(i,n,over,loops,edges,delta);
}
assert.deepEqual(weights,[[0,40,23],[29,0,0],[4,0,0]]);
console.log("rows",weights);
console.log("direct comparisons",checked,"memoized starts above 1",arrivals,"peak",maxSite);
// All nonempty proper cuts and both available routes for each ordered pair.
function cut(mask){
  let s=0;
  for(let i=0;i<3;i++) for(let j=0;j<3;j++)
    if((mask>>i&1)&&!(mask>>j&1)) s+=weights[i][j];
  return s;
}
for(let a=0;a<3;a++) for(let b=0;b<3;b++) if(a!==b){
  const c=3-a-b;
  const route=weights[a][b]+Math.min(weights[a][c],weights[c][b]);
  const mincut=Math.min(cut(1<<a),cut((1<<a)|(1<<c)));
  assert.equal(route,mincut);
  console.log(nodes[a],nodes[b],mincut,"/",5*2**23);
}
