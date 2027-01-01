// node mixtures.js  (no packages). Finite identities, not asymptotics.
"use strict";
const assert = require("node:assert/strict");
const pow2 = k => 2n ** BigInt(k), pow3 = k => 3n ** BigInt(k);
const abs = x => x < 0n ? -x : x;
const step = x => (x & 1n) ? (3n*x + 1n)/2n : x/2n;
function walk(x,t) {
  let j = 0;
  for (let i=0; i<t; ++i) {
    j += Number(x & 1n);
    x = step(x);
  }
  return [x,j];
}
// Fix the low bits one at a time. Check both branches including
// pure multiples, a repeated slope, and negative intercepts.
function prefix(p,b,r,others) {
  const s = 16*r, H = 2*s+1;
  let n = 0n;
  for (let i=0; i<H; ++i) {
    if (Number(walk(pow3(p)*n+b,i)[0]&1n) !== Number(i===s))
      n += pow2(i);
  }
  const x = pow3(p)*n+b, [U,one] = walk(x,H);
  assert.equal(one,1);
  assert.equal(U*pow2(H),3n*x+pow2(s));
  assert.equal(walk(x+pow3(p)*pow2(H),H)[0]-U,pow3(p+1));
  const list = [[p+1,U],[p+1+r,pow3(r)*U]];
  for (const [a,I] of others) {
    assert(a>0 || I!==0n);
    assert(abs(I)<pow2(s/2) && pow3(a)<pow2(s/2));
    const y = pow3(a)*x+I, [V,j] = walk(y,H), z = j+a;
    assert(z >= 4*r);
    for (const h of [0,r]) {
      const ratio = pow3(z-1-h);
      assert(abs(V-ratio*pow3(h)*U) <= 4n*(1n+ratio));
    }
    const [vNext,jNext] = walk(y+pow3(p+a)*pow2(H),H);
    assert.equal(vNext-V,pow3(p+z));
    assert.equal(jNext,j);
    list.push([p+z,V]);
  }
  return list;
}
let cases = 0;
for (let r=1; r<=4; ++r)
  for (const p of [0,2,7])
    for (const b of [-177n,0n,21n]) {
      const others = [];
      for (let a=0; a<=5; ++a)
        for (const I of [-255n,-17n,-1n,0n,1n,9n,255n])
          if (a || I) others.push([a,I]);
      prefix(p,b,r,others);
      cases += others.length;
    }
console.log("Forced target/competitor pairs:",cases);

// Sum over the full binary sample, without stochastic sampling.
function enumerate(list,t,c) {
  const M = 2**t, size = list.length;
  assert.equal(c.length,size);
  assert.equal(c.reduce((a,b)=>a+b),0);
  const gap = Array.from(list,()=>Array(size).fill(0));
  const moves = gap.map(row=>row.slice());
  let energy=0, isolated=0, badTotal=0, separated=0;
  for (let u=0; u<M; ++u) {
    const x = list.map(([p,b])=>pow3(p)*BigInt(u)+b);
    const z = list.map(([p])=>p);
    for (let j=0; j<t; ++j) {
      for (let i=0; i<size; ++i)
        for (let h=0; h<i; ++h)
          if (z[i]===z[h] && ((x[i]^x[h])&1n)) ++moves[i][h];
      for (let i=0; i<size; ++i) {
        z[i] += Number(x[i]&1n);
        x[i] = step(x[i]);
      }
    }
    const dist = (i,h)=>Math.abs(z[i]-z[h]);
    let lhs=0, rhs=0, bad=0;
    for (let i=0; i<size; ++i) {
      for (let h=0; h<i; ++h) {
        lhs -= c[i]*c[h]*dist(i,h);
        gap[i][h] += dist(i,h);
      }
      if (i>=2) bad += (dist(0,1)+dist(i,1)-dist(0,i))/2;
    }
    let directBad=0, alone=0;
    for (let k=Math.min(...z); k<Math.max(...z); ++k) {
      const side=z.map(v=>v<=k);
      rhs += c.reduce((a,v,i)=>a+(side[i]?v:0),0)**2;
      if (side[0]===side[1]) continue;
      const count=side.slice(2).filter(b=>b===side[0]).length;
      directBad+=count;
      if (!count) ++alone;
    }
    assert.equal(lhs,rhs);
    assert.equal(bad,directBad);
    assert(alone>=dist(0,1)-bad);
    isolated += alone;
    badTotal += bad;
    separated += dist(0,1);
    energy += rhs;
  }
  for (let i=0; i<size; ++i)
    for (let h=0; h<i; ++h)
      assert.equal(gap[i][h],M*Math.abs(list[i][0]-list[h][0])+moves[i][h]);
  console.log({t,words:M,separated,badTotal,isolated,energy});
}
const c = [3,0,-2,1,-1,-1];
enumerate([[0,0n],[1,1n],[2,4n],[0,-1n],[0,1n],[1,0n]],14,c);
enumerate(prefix(1,-7n,2,[[0,-9n],[0,1n],[1,0n],[2,0n]]),14,c);

// Confirm the contraction proof's synchronization construction
// by applying every selected parity to the actual integer pair.
function merge(h) {
  let u=0n,k=0;
  function choose(bit) {
    if ((walk(u,k)[0]&1n)!==bit) u+=pow2(k);
    ++k;
  }
  let d=h;
  while (d) {
    const prev=d;
    choose(0n);
    if (d%2n===0n) d/=2n;
    else {
      d=(3n*d+1n)/2n;
      while (!(d&1n)) {choose(0n); d/=2n;}
      choose(1n);
      d=(d-1n)/2n;
    }
    assert(d<prev);
  }
  assert.deepEqual(walk(u,k),walk(u+h,k));
  return k;
}
let longest=0;
for(let h=1n; h<=1024n; ++h) longest=Math.max(longest,merge(h));
console.log("Longest constructed merger, gaps 1..1024:",longest);
