"use strict";
// node collatz/checks/minima.js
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
const counts=[], expanded=[];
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

// Rigorous binary intervals for ln 2 and ln 3, in units of 2^-260.
// Sum 2/(j*a^j) over odd j<201. The omitted tail is bounded by
// 2/(201*a^201) times 1/(1-a^-2).
const B = 1n << 260n;
function logBounds(a) {
  let l=0n;
  for (let j=1n; j<201n; j+=2n) l+=2n*B/(j*a**j);
  return [l, l+100n+ceil(2n*B*a*a,201n*a**201n*(a*a-1n))];
}
const [l2,h2]=logBounds(3n), [l3,h3]=logBounds(2n);

// Adjacent fractions bracketing log_2 3. Keep every successive
// improvement on the upper side, with its full range of validity.
let a=2n, b=1n, c=1n, d=1n;
const rows=[];
for (;;) {
  const h=a+c, k=b+d;
  requireTrue(a*d-b*c===1n && a*l2>b*h3 && c*h2<d*l3, "bracket");
  if (h*l2>k*h3) {
    const lower=2n*F*(a*l2-b*h3), upper=2n*F*(a*h2-b*l3);
    requireTrue(lower/B===upper/B, "log precision");
    if (lower/B+1n<100n) break;
    if (h+k>100000000000n) rows.push([h+k,k,lower/B+1n,a,b,c,d]);
    a=h; b=k;
  } else {
    requireTrue(h*h2<k*l3, "mediant sign");
    c=h; d=k;
  }
}
console.log("ordinary_below,odd_below,minima_at_least,a,b,c,d");
for (const row of rows) console.log(row.join(","));
