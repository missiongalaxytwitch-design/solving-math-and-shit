"use strict";
// Note 174u: two exact searches, originally from Notes 135 and 138.
{
"use strict";
// Adapted from collatz/checks/minima.js (Note 135).
// All admission and pruning decisions use integers.
const F = 1n << 71n, U = 1000000n, A = U / 2n, E = U * F;
const cap = 1n << 130n;
function requireTrue(test, what) { if (!test) throw Error(what); }
function ceil(a,b) { return a <= 0n ? 0n : 1n + (a - 1n)/b; }
function bits(x) { return x.toString(2).length; }

const mod = 1n << 400n;
const inv3 = (2n * mod + 1n) / 3n;
requireTrue(3n * inv3 % mod === 1n, "inverse");
const inv = [1n];
function invPower(k) {
  while (inv.length <= k) inv.push(inv[inv.length-1] * inv3 % mod);
  return inv[k];
}

// Table ordered by the leading slope p/M. The state at any visit is
// x_i = z_i + stride_i * t, 0 <= t <= T. The last stride is 2*3^K.
const moves = [];
for (let d=1; d<=132; ++d) {
  const p=3n ** BigInt(d), q=2n ** BigInt(d);
  for (let b=1; b<=264; ++b) {
    const M=q << BigInt(b);
    if ((F+1n)*p > cap*M+q || (cap+1n)*p < F*M+q) continue;
    const halfResidue = ((q+M)/2n) * invPower(d) % M;
    moves.push({d,b,p,q,M,halfResidue});
  }
}
moves.sort((v,w) => {
  const diff=v.p*w.M-w.p*v.M;
  return diff>0n ? 1 : diff<0n ? -1 : 0;
});
function startIndex(Z) {
  let l=0, r=moves.length;
  while (l<r) {
    const i=(l+r)>>1, v=moves[i];
    if ((Z+1n)*v.p < v.M*F) l=i+1;
    else r=i;
  }
  return l;
}
const counts=[], expanded=[], maxExcess=[]; let globalExcess=0n, refinedExcess=0n, refinements=0, dTrials=0; const refinedMax=[];
function visit(zs, strides, runs, K, T) {
  const j=runs.length, z=zs[j], Z=z+strides[j]*T;
  counts[j]=(counts[j] || 0)+1;
  requireTrue(z>F && Z<=cap && z%2n===1n, "state");
  let S=0n;
  for (let i=0; i<j; ++i) {
    const {p,q}=runs[i];
    S+=ceil(E*(p-q),zs[i]*p);
    if (S <= A*BigInt(i+1)) return;
  }
  S+=ceil(E,z);
  if (S <= A*BigInt(j+1)) return;
  const e=S-A*BigInt(j+1); if (maxExcess[j]===undefined || maxExcess[j]<e) maxExcess[j]=e; if(globalExcess<e)globalExcess=e;
  let refined=e;
  if(e>730000n) {
    refinements++;
    let best=0n;
    const invK=invPower(K);
    // Fix v2(x_j+1)=d. For each such residue take the smallest
    // available t, which simultaneously maximizes all known weights.
    for(let d=1;d<bits(Z+1n);++d) {
      const M=1n<<BigInt(d), want=(M/2n-(z+1n)/2n)*invK & (M-1n);
      if(want>T)continue;
      dTrials++;
      const x=z+strides[j]*want, p=3n**BigInt(d);
      requireTrue((x+1n)%(M*2n)===M,"terminal exact rise");
      let total=ceil(E*(p-M),x*p);
      for(let i=0;i<j;++i) {
        const v=runs[i],xi=zs[i]+strides[i]*want;
        total+=ceil(E*(v.p-v.q),xi*v.p);
      }
      if(best<total)best=total;
    }
    refined=best-A*BigInt(j+1);
    requireTrue(refined<=e,"refinement upper bound");
  }
  if(refinedMax[j]===undefined || refinedMax[j]<refined)refinedMax[j]=refined;
  if(refinedExcess<refined)refinedExcess=refined;
  requireTrue(j<18, "survivor");
  expanded[j]=(expanded[j] || 0)+1;
  const D=bits(Z+1n), need=A*BigInt(j+2)-S;
  const H=need>0n ? E/need : 3n**BigInt(D);
  requireTrue(H<=cap, "cap");
  const invK=invPower(K);
  for (let l=startIndex(Z); l<moves.length; ++l) {
    const v=moves[l], {d,b,p,q,M,halfResidue}=v;
    if (p*(z+1n) > (H+1n)*M) break;
    if (d>D || (Z+1n)*p < F*M+q || (z+1n)*p > H*M+q) continue;
    const xFloor=b===1 ? F+1n : 2n*F+1n;
    const yFloor=b%2 ? F+1n : 3n*F/2n+1n;
    // Intersect both lower cuts with the progression before lifting.
    const minimumX=ceil(M*yFloor+q,p)-1n;
    const tMin=ceil((xFloor>minimumX ? xFloor : minimumX)-z,strides[j]);
    if (tMin>T) continue;
    const r=tMin + (((halfResidue-(z+1n)/2n)*invK-tMin) & (M-1n));
    if (r>T) continue;
    const x=z+strides[j]*r, num=(x+1n)*p-q, y=num/M;
    if (y>H) continue;
    requireTrue(x>=xFloor && y>=yFloor && y%2n===1n && y*M===num, "lift");
    const stride=strides[j]*p;
    const t1=(T-r)/M, t2=(H-y)/stride;
    const next=zs.map((w,i)=>w+strides[i]*r);
    next.push(y);
    const nextStrides=strides.map(s=>s*M);
    nextStrides.push(stride);
    visit(next,nextStrides,runs.concat(v),K+d,t1<t2?t1:t2);
  }
}
visit([F+1n],[2n],[],0,(F-2n)/2n);
console.log("Visits by prefix length", counts.join(" "));
console.log("Expanded", expanded.join(" "));
console.log("Total", counts.reduce((x,y)=>x+y,0));


console.log("Maximum rounded surplus by length", maxExcess.join(" ")); console.log("Global upper surplus",globalExcess.toString());


console.log("Refined maximum",refinedExcess.toString(),"nodes",refinements,"rise cases",dTrials); console.log("Refined by length",refinedMax.join(" "));

requireTrue(counts.reduce((x,y)=>x+y,0)===1480593,"visit count");
requireTrue(refinedExcess===735547n&&globalExcess===821251n,"surplus replay");
requireTrue(refinements===20&&dTrials===149,"terminal refinement replay");

}
{
"use strict";
// Adapted from collatz/checks/affine-minima.js (Note 138).
// External hypothesis: all starts through F reach 1.
// The search uses the log threshold 7/15 - 1/F.
// All values that can change a pruning decision are integers.
const F=1n<<71n, S=1n<<55n;
const up=(x,y)=>(x+y-1n)/y;
const assert=(v,m)=>{if(!v)throw Error(m);};
const smaller=(a,b)=>a<b?a:b;
function search(num,den) {
  const counts=[], expanded=[], limits=[];
  let nodes=0, maxSurplus=0n; const maxByDepth=[]; const U=1000000n;
  for(let j=1;j<=64;j++) limits[j]=1n+up(den*F,num*BigInt(j));

  // At boundary j: odd sites z+2Pt <= X. R/S bounds the additive term.
  function visit(z,X,P,R,j) {
    assert(j<64,"a branch survived to the depth limit");
    nodes++;
    counts[j]=(counts[j]||0)+1;
    if(j>0){
      assert(S*z>R,'positive denominator for prefix log bound');
      const bound=up(U*F*R,S*z-R)-(U*num*BigInt(j))/den;
      if(maxByDepth[j]===undefined||maxByDepth[j]<bound)maxByDepth[j]=bound;
      if(maxSurplus<bound)maxSurplus=bound;
    }
    X=smaller(X,((R+S)*limits[j+1])/S);
    if(z>X)return;
    expanded[j]=(expanded[j]||0)+1;

    // Start one rise. The current progression is odd initially.
    // After each step it has odd stride P and can split by parity.
    let w=z, W=X, L=2n*F+1n;
    do {
      if(w%2n===0n)w+=P;
      if(w>W)break;
      w=(3n*w+1n)>>1n;
      W=(3n*W+1n)>>1n;
      L=(3n*L+1n)>>1n;
      R=(3n*R+S+1n)>>1n;
      P*=3n;

      // If the rise ends here, v is the least even peak.
      let v=w%2n===0n?w:w+P;
      if(v>W)continue;
      let V=W, M=R, low=L;
      for(let b=1;v<=V;b++) {
        v>>=1n; V>>=1n; low>>=1n;
        M=(M+1n)>>1n;
        if(V<=F || M*limits[j+1]<=F*S)break;
        let y=v%2n===0n?v+P:v;
        let floor=b%2===0?F*3n/2n+1n:F+1n;
        if(b>=2 && floor<low)floor=low;
        if(y<floor)y+=2n*P*up(floor-y,2n*P);
        const Y=smaller(V,(M*limits[j+1])/S);
        if(y<=Y)visit(y,Y,P,M,j+1);

        // Another halving would require the rise to start above 2F.
        if(low>V)break;
        if(v%2n)v+=P;
      }
    }while(w<=W);
  }
  visit(F+1n,limits[1],1n,0n,0);
  console.log("Visited",nodes,counts.join(" "));
  console.log("Expanded by depth",expanded.join(" "));
  console.log("Prefix surplus cap",maxSurplus.toString(),"by depth", maxByDepth.slice(1).join(" "));
  return [nodes,maxSurplus];
}
const half=search(1n,2n); assert(half[0]===1237216&&half[1]===720867n,"half-affine replay");
const seven=search(7n*F-15n,15n*F); assert(seven[0]===37038720&&seven[1]===946267n,"seven-fifteenths replay");



}
