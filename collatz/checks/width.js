"use strict";
// node collatz/checks/width.js
// Exact finite Collatz identities. No synthetic escaping integer is used.
const ok = (v,name) => {if (!v) throw Error(name);};
const pow = (n,k) => BigInt(n)**BigInt(k);
const step = x => x%2n ? (3n*x+1n)/2n : x/2n;
const two = k => pow(2,k);
let anchors=0, discarded=0, prefixes=0, jumps=0, placed=0;
function path(x) {
  const a=[];
  for(let t=0;x!==1n;t++) {
    ok(t<2000,"finite path budget");
    if(x%2n) a.push({x,t});
    x=step(x);
  }
  return a;
}
function checkPath(x) {
  const a=path(x), n=a.length;
  if(!n) return;
  const last=a[n-1], H=last.t+1;
  let b=step(last.x), s=H;
  while (b>1n) {b=step(b);++s;}
  // Dividing by 2^s gives the scores. D is the increment at each odd site.
  const den=two(s);
  for(let i=0;i<n;i++) {
    const v=a[i];
    v.D=pow(3,n-i-1)*two(v.t);
    v.Z=3n*v.D*v.x;
    if(i>0) ok(a[i-1].Z+a[i-1].D===v.Z,"increment");
  }
  ok(last.Z+last.D===den,"terminal");
  for(const J of new Set([Math.min(n,4),Math.min(n,12),n])) {
    const tail=J===n ? 0n : den-a[J].Z;
    let i=0;
    for(let h=1;h<J;h++) if(a[h].D>a[i].D) i=h;
    const u=a[i];
    for(const m of [3,7,13]) {
      const scale=two(m);
      if(3n*u.D*scale<den || 3n*u.D<tail) continue;
      // This is W(u) <= 1/max(2^-m, tail).
      ok(den-u.Z<=(BigInt(J)+3n)*u.D,"anchor proximity");
      let h=0;
      while(3n*a[h].D*scale*BigInt(J)<den) ++h;
      ok(h<=i && 3n*scale*(a[h].Z-a[0].Z)<=den,"affordable cut");
      discarded+=h;
      const t=u.t-a[h].t, k=i-h;
      ok(two(t)*a[h].D===pow(3,k)*u.D,"budget");
      let z=a[h].x, count=k;
      for(let l=t;l>0;l--) {
        ok(two(l)>pow(3,count),"strict suffix");
        count-=Number(z%2n);
        z=step(z); ++prefixes;
      }
      ok(z===u.x && count===0,"root");
      ++anchors;
    }
  }
}
for(let x=5n;x<7000n;x+=2n) if(x%3n) checkPath(x);
console.log("anchors",anchors,"discarded odd sites",discarded,"strict prefixes",prefixes);
// Put a subfamily in the right half of each single jump. From the
// alternative root enumerate 3 complete odd gaps of lengths 2 through 7.
let grids=0;
for(let v=5n;v<3000n;v+=2n) if(v%3n) {
  let y=3n*v+1n,e=0;
  while(y%2n===0n) {++e; y/=2n;}
  const parent=two(e)*y;
  const choice=[];
  for(let c=8;c<14;c++) {
    const q=two(c)*parent-1n;
    if(q%3n || q%9n===0n) continue;
    choice.push(c);
    const u=q/3n, dots=new Set(), M=21;
    // All scores here are divided by the common endpoint score Z(y).
    function walk(w,k,s) {
      if(k===3) {
        const dot=w*pow(3,k)*two(M-s);
        const den=parent*two(c+M);
        const num=3n*dot;
        ok(num<den && 2n*parent*(den-num)<den,"inside jump");
        ok(!dots.has(dot),"lattice collision");
        dots.add(dot);
        ++placed;
        return;
      }
      for(let gap=2;gap<=7;gap++) {
        const z=two(gap)*w-1n;
        if(z%3n===0n && z%9n!==0n) walk(z/3n,k+1,s+gap);
      }
    }
    walk(u,0,0); ++grids;
  }
  ok(choice.length===2,"six gaps");
  ++jumps;
}
console.log("jumps",jumps,"grids",grids,"placed endpoints",placed);
// Floating-point cross-checks of the calculus, separate from the integer tests.
const log=Math.log2, theta=log(3), g=theta-1;
const h=p=>p<=0?0:-p*log(p)-(1-p)*log(1-p);
const beta=p=>-log(1-p);
const alpha=p=>theta*beta(p)+log((1-p)/(3*p));
function phi(R,j) {
  if(R<=0 || j<=0) return 0;
  const k=Math.min(j,R/(2-theta)), t=R+theta*k;
  return t*h(k/t)-theta*k;
}
let mesh=0;
for(let r=0;r<=96;r++) for(let j=0;j<=96;j++) {
  const R=r*0.5, v=phi(R,j);
  const d=phi(R+0.125,j)-v;
  ok(d>=-1e-9 && d<=0.125+1e-9,"slope");
  if(R && j) {
    const p=Math.min(0.5,j/(R+theta*j));
    ok(Math.abs(v-beta(p)*R-alpha(p)*j)<1e-9,"tangent");
  }
  for(let i=1;i<=50;i++) {
    const p=i/100;
    ok(v<=beta(p)*R+alpha(p)*j+1e-9,"majorant");
    ++mesh;
  }
}
console.log("tangent comparisons",mesh);
for(const c of [0,0.1,0.25,0.4,g]) {
  let lo=1/3,hi=1/2;
  for(let i=0;i<55;i++) {
    const p=(lo+hi)/2;
    if(alpha(p)>c*beta(p)) lo=p; else hi=p;
  }
  const p=(lo+hi)/2, s=1/(1/p-theta+c);
  ok(Math.abs(beta(p)-phi(1-c*s,s))<1e-10,"optimizer");
  console.log("linear slope",c.toFixed(6),"dimension",beta(p).toFixed(8));
}
