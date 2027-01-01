"use strict";
// node collatz/checks/depth-bias.js
// Certified enclosures for the limiting fixed-depth bias only.
const T=224, cut=18, scale=10n**20n;
function check(p,msg){if(!p)throw Error(msg);}
const two=n=>1n<<BigInt(n);
const pow3=[1n];
for(let n=0;n<=T+10;n++)pow3.push(3n*pow3[n]);
// An interval endpoint is [numerator,denominator].
function compare([a,b],[c,d]){const z=a*d-b*c;return z>0n?1:z<0n?-1:0;}
function logScaled([a,b]){
  // -ln(b/a) with error <=91 grid units for 1/3 <= a/b <= 1.
  check(3n*a>=b && a<=b,"log domain");
  let p=b-a,q=b+a, sum=0n;
  for(let i=1n;i<=89n;i+=2n){
    sum+=scale*p/(q*i);p*=(b-a)**2n;q*=(b+a)**2n;
  }
  check(8n*scale<3n*two(91),"log tail");
  return -2n*sum;
}
const mid=[2n,3n], logMid=logScaled(mid);
function twiceTail(u){
  const [a,b]=u;
  if(compare(u,mid)>=0)return scale*b/a+logScaled(u)-scale;
  return scale+2n*logMid-logScaled(u)-scale*b/(3n*a);
}
const K2=twiceTail([1n,3n]), pad=300n;
let choose=1n, tail=0n;
for(let j=0;j<=T;j++){
  tail+=choose*(pow3[j]<two(T)?pow3[j]:two(T));
  choose=choose*BigInt(T-j)/BigInt(j+1);
}
const denTail=two(2*T), tailNum=tail+two(2*T-cut);
let previous=1000000n;
function compute(N){
  const M=3**(N-1), inv2=(M+1)/2;
  const next=Array.from({length:M},(_,r)=>[r*inv2%M,(3*r+1)*inv2%M]);
  // Reverse paths are determined by N-1 ternary digits. For each residue
  // retain the least ratio 2^l/3^q and the indices giving that ratio.
  const words=[], best=[];
  for(let r=0;r<M;r++){
    let h=0,k=0;
    function walk(z,t,j){
      if(two(t)*pow3[k]<two(h)*pow3[j]){h=t;k=j;}
      if(t===N-1)return;
      walk(z*2,t+1,j);
      if(z%3===2)walk((2*z-1)/3,t+1,j+1);
    }
    walk(r || M,0,0);
    let index=words.findIndex(([a,b])=>h===a && k===b);
    if(index<0){index=words.length;words.push([h,k]);}
    best.push(index);
  }
  // Check a separate direct graph against the limiting sink test at
  // integer targets, away from the narrow O(1) affine boundary strip.
  const X=20000, marked=new Set();
  for(let x=1;x<=X;x++){
    let y=x;
    for(let l=0;l<N;l++){marked.add(y);y=y%2?(3*y+1)/2:y/2;}
  }
  let tests=0;
  for(let z=1;z<=4*X;z++){
    const [l,j]=words[best[z%M]], y=z*2**l/3**j;
    if(y>X && y<=X+2**N)continue;
    check(marked.has(z)===(y<=X),"direct graph sink");
    tests++;
  }
  console.log("direct checks outside boundary strip",tests);
  const cells=[[1n,3n],[1n,1n]];
  for(let m=1-N;m<=T;m++){
    if(m===0)continue;
    let a=two(Math.max(m,0)),b=two(Math.max(-m,0));
    while(b<a)b*=3n;
    while(3n*a<b)a*=3n;
    cells.push([a,b]);
  }
  cells.sort(compare);
  const w=cells.map(twiceTail);
  const indexOf=([a,b])=>{
    let lo=0,hi=cells.length;
    while(lo<hi){
      const k=(lo+hi)>>1;
      if(compare(cells[k],[a,b])<0)lo=k+1;else hi=k;
    }
    if(lo>0 && lo<cells.length)check(compare(cells[lo],[a,b])===0,"missing endpoint");
    return lo;
  };
  // A crossing is the strict test u > 2^(t-l)/3^(j-q).
  // Intervals are indexed by their left endpoint, boundaries have zero mass.
  const bands=[];
  for(let t=0;t<=T;t++){
    const band=[];
    for(let j=0;j<=t;j++){
      if((pow3[j]<<BigInt(cut))<two(t))continue;
      const thresholds=words.map(([l,q])=>indexOf([two(t)*pow3[q],pow3[j]*two(l)]));
      if(t>0 && pow3[j]*two(N-1)> 6n*pow3[N-1]*two(t))continue;
      band.push([j,best.map(k=>thresholds[k])]);
    }
    bands.push(band);
  }
  let low=0n,high=0n;
  const unit=M=>Array(M).fill(0n);
  for(let i=0;i+1<cells.length;i++){
    let live=new Map([[0,Array(M).fill(1n)]]),hit=0n;
    for(let t=0;t<=T;t++){
      const moved=new Map();
      for(const [j,cross] of bands[t]){
        const v=live.get(j);
        if(!v)continue;
        if(!moved.has(j))moved.set(j,unit(M));
        if(!moved.has(j+1))moved.set(j+1,unit(M));
        const even=moved.get(j), odd=moved.get(j+1);
        for(let r=0;r<M;r++){
          const a=v[r];if(!a)continue;
          if(i>=cross[r])hit+=a<<BigInt(T-t);
          else if(t<T){even[next[r][0]]+=a;odd[next[r][1]]+=a;}
        }
        live.delete(j);
      }
      // Only the lower pruning boundary may discard live paths.
      for(const [j,v] of live)if((pow3[j]<<BigInt(cut))>=two(t))
        check(v.every(x=>x===0n),"unjustified upper pruning");
      live=moved;
    }
    const mass=w[i]-w[i+1];
    check(mass>=2n*pad && hit<=BigInt(M)*two(T),"interval mass");
    low+=(mass-2n*pad)*hit;
    high+=(mass+2n*pad)*hit;
  }
  const f=1000000n, denom=BigInt(M)*two(T);
  const a=f*low/((K2+pad)*denom);
  const b=f*high/((K2-pad)*denom)+1n+f*tailNum/denTail+1n;
  check(a>0n && a<b && b<previous,"interval order");previous=a;
  console.log("N, intervals, residues, normalized lower and upper in millionths",
    N,cells.length-1,M,String(a),String(b));
}
console.log("pruning and time allowance, upper millionths",String(1n+1000000n*tailNum/denTail));
for(let N=1;N<=4;N++)compute(N);
